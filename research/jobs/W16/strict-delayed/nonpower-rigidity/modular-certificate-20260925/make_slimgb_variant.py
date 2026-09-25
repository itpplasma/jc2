#!/usr/bin/env python3
"""Build an independent Singular slimgb run for the exact 53-variable ideal."""
import hashlib
from pathlib import Path

OUT = Path(__file__).resolve().parent
SOURCE = OUT / "iterated_linear_modstd.sing"
EXPECTED_SHA256 = "edd8cdae6d43e341aa7d08be5eb07c523609bc5dd652f4638a7c5f238490c66a"
raw = SOURCE.read_bytes()
digest = hashlib.sha256(raw).hexdigest()
if digest != EXPECTED_SHA256:
    raise SystemExit(f"exact dp input hash mismatch: {digest}")
text = raw.decode()
text = text.replace("ideal G=modStd(I,1);", "ideal G=slimgb(I);")
text = text.replace("iterated-quotient-certificate.txt",
                    "iterated-quotient-slimgb-certificate.txt")
target = OUT / "iterated_linear_slimgb.sing"
target.write_text(text)
print(f"source_sha256={digest}")
print(f"output={target}")
