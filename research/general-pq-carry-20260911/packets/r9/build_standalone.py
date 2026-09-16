#!/usr/bin/env python3
"""Build independently copy-pasteable JC2 prompts from versioned plain-text sources."""
from pathlib import Path
import argparse
import hashlib
import json

def build(source_dir: Path, output_dir: Path) -> dict[str, str]:
    contract = (source_dir / "worker-contract.txt").read_text(encoding="utf-8").strip()
    sources = sorted(source_dir.glob("*.strategy.txt"))
    if not sources:
        raise ValueError(f"No strategy files in {source_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest = {}
    bundle = ["# JC2 Round 9: standalone lane prompts\n",
              "Each worker branches from freshly fetched main at its own start.\n"]
    for source in sources:
        text = source.read_text(encoding="utf-8")
        header, separator, body = text.partition("\n\n")
        if not separator or not header.startswith("Repository: "):
            raise ValueError(f"Invalid prompt header: {source}")
        if "\nYour branch: worker/" not in header:
            raise ValueError(f"Missing worker branch: {source}")
        key = source.name.removesuffix(".strategy.txt")
        prompt = header + "\n\n" + contract + "\n\n" + body.rstrip() + "\n"
        data = prompt.encode("utf-8")
        name = key + ".md"
        (output_dir / name).write_bytes(data)
        manifest[name] = hashlib.sha256(data).hexdigest()
        bundle.append(f"## {key}\n\n```text\n{prompt}```\n")
    (output_dir / "all-prompts.md").write_text("\n".join(bundle), encoding="utf-8")
    (output_dir / "SHA256.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args()
    output_dir = args.output_dir or args.source_dir / "standalone"
    result = build(args.source_dir, output_dir)
    print(f"Built {len(result)} standalone prompts in {output_dir}")
