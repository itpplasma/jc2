#!/usr/bin/env python3
"""Materialize sealed exact JSON artifacts; standard library only."""
import base64
import hashlib
import json
import lzma
from pathlib import Path

BASE = Path(__file__).resolve().parent
COMPRESSED_SHA256 = "37b281cee135d1175de96e0f15fe88a4ec1498f1462b4b4279bdb6ce89f072bf"

def main():
    encoded = (BASE / "exact-outputs.json.xz.b64").read_bytes()
    compressed = base64.b64decode(b"".join(encoded.split()), validate=True)
    if hashlib.sha256(compressed).hexdigest() != COMPRESSED_SHA256:
        raise ValueError("Compressed output checksum mismatch")
    files = json.loads(lzma.decompress(compressed))
    if not isinstance(files, dict):
        raise ValueError("Invalid output archive")
    for name, content in files.items():
        if not isinstance(name, str) or Path(name).name != name or not name.endswith(".json"):
            raise ValueError("Invalid archive path")
        if not isinstance(content, str):
            raise ValueError("Invalid text payload")
        (BASE / name).write_text(content, encoding="utf-8")
    for line in (BASE / "SHA256SUMS").read_text().splitlines():
        expected, name = line.split("  ", 1)
        actual = hashlib.sha256((BASE / name).read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f"Checksum mismatch: {name}")
    print(f"PASS: {len(files)} exact JSON artifacts materialized; full seal verified")

if __name__ == "__main__":
    main()
