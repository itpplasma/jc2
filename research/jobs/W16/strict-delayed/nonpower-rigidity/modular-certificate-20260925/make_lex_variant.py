#!/usr/bin/env python3
"""Switch the exact 53-variable quotient input to Singular's lex order."""
import hashlib
from pathlib import Path

OUT = Path(__file__).resolve().parent
SOURCE = OUT / "iterated_linear_modstd.sing"
EXPECTED_SHA256 = "edd8cdae6d43e341aa7d08be5eb07c523609bc5dd652f4638a7c5f238490c66a"
raw = SOURCE.read_bytes()
digest = hashlib.sha256(raw).hexdigest()
if digest != EXPECTED_SHA256:
    raise SystemExit(f"linear quotient hash mismatch: {digest}")
text = raw.decode()
if text.count("),dp;") != 1:
    raise SystemExit("expected exactly one dp ring declaration")
text = text.replace("),dp;", "),lp;")
text = text.replace("iterated-quotient-certificate.txt",
                    "iterated-quotient-lp-certificate.txt")
target = OUT / "iterated_linear_modstd_lp.sing"
target.write_text(text)
print(f"source_sha256={digest}")
print(f"output={target}")
