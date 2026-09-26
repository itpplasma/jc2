#!/usr/bin/env python3
"""Generate a Maple exact-F4 membership query from the frozen Q ideal."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent
SOURCE = OUT / "unsaturated_radical_quotient.sing"
METADATA = OUT / "radical_quotient.json"
EXPECTED_SOURCE_SHA256 = "84787867cb59aaa99102d71ee7a301ad49f041fa7c1e3ec2f0b87c9baf34e8a6"
EXPECTED_METADATA_SHA256 = "a939baeac3e911666a04af3b62f590aacee5ee543a26eec7b8aa22805c474d5b"

source_bytes = SOURCE.read_bytes()
metadata_bytes = METADATA.read_bytes()
source_hash = hashlib.sha256(source_bytes).hexdigest()
metadata_hash = hashlib.sha256(metadata_bytes).hexdigest()
if source_hash != EXPECTED_SOURCE_SHA256:
    raise SystemExit(f"source hash mismatch: {source_hash}")
if metadata_hash != EXPECTED_METADATA_SHA256:
    raise SystemExit(f"metadata hash mismatch: {metadata_hash}")

lines = source_bytes.decode("utf-8").splitlines()
if not lines[0].startswith("ring R=0,("):
    raise SystemExit("unexpected Singular ring declaration")
names = lines[0].split("(", 1)[1].split(")", 1)[0].split(",")
if len(names) != 50 or "rho" in names:
    raise SystemExit("expected the unsaturated 50-variable quotient")
start = lines.index("ideal I=") + 1
rows = [line.rstrip(",;").strip() for line in lines[start:] if line.strip()]
if len(rows) != 177:
    raise SystemExit(f"expected 177 generators, found {len(rows)}")

metadata = json.loads(metadata_bytes)
if metadata.get("input_sha256") != "11862796850ac9b49acc13654cee0e249d7fff078203190c37b1a2c806674423":
    raise SystemExit("reduced ideal is detached from the reviewed 51-variable source")
if metadata.get("remaining_variables") != 50 or metadata.get("remaining_generators") != 177:
    raise SystemExit("metadata dimensions changed")

aliases = {name: f"v{i:02d}" for i, name in enumerate(names, start=1)}
token = re.compile(r"\b[A-Za-z][A-Za-z0-9_]*\b")

def mapleize(expression: str) -> str:
    expression = expression.replace("**", "^")
    return token.sub(lambda m: aliases.get(m.group(), m.group()), expression)

variables = ",".join(aliases[name] for name in names)
maple_rows = ",\n  ".join(mapleize(row) for row in rows)
image = mapleize(metadata["gamma_kappa_image"])
query = f'''restart:
interface(prettyprint=0):
with(Groebner):
infolevel[GroebnerBasis] := 1:
V := [{variables}]:
T := tdeg(op(V)):
J := [
  {maple_rows}
]:
f := {image}:
printf("VARIABLES=%d GENERATORS=%d\\n", nops(V), nops(J)):
G := Basis(J, T, method=maplef4):
printf("MAPLEF4_BASIS_SIZE=%d\\n", nops(G)):
save G, J, f, V, T, "maple_basis.m":
found := 0:
for n from 1 to 8 do
  target := expand(f^n):
  rem := NormalForm(target, G, T, 'qBasis'):
  if evalb(rem=0) then
    found := n:
    printf("BASIS_MEMBERSHIP_N=%d\\n", n):
    if evalb(expand(target-add(qBasis[i]*G[i],i=1..nops(G)))=0) then
      printf("BASIS_QUOTIENT_CHECK=PASS\\n"):
      remSource := NormalForm(target, J, T, 'qSource'):
      if evalb(remSource=0) then
        if evalb(expand(target-add(qSource[i]*J[i],i=1..nops(J)))=0) then
          printf("SOURCE_QUOTIENT_CHECK=PASS\\n"):
          save G, J, f, V, T, n, qBasis, qSource, "maple_membership_certificate.m":
        else
          printf("SOURCE_QUOTIENT_CHECK=FAIL\\n"):
        end if:
      else
        printf("SOURCE_DIRECT_REMAINDER_NONZERO\\n"):
      end if:
    else
      printf("BASIS_QUOTIENT_CHECK=FAIL\\n"):
    end if:
    break:
  else
    printf("BASIS_POWER_REMAINDER_NONZERO_N=%d\\n", n):
  end if:
end do:
if found=0 then printf("NO_MEMBERSHIP_FOUND_THROUGH_N=8; NO NEGATIVE VERDICT\\n") end if:
quit:
'''
(OUT / "maple_exact_membership.mpl").write_text(query)
print(f"source_sha256={source_hash}")
print(f"metadata_sha256={metadata_hash}")
print("exact quotient: 50 variables, 177 generators over Q")
print("algorithm: Maple 2023 MapleF4 exact implementation; powers 1..8")
print(f"wrote {OUT / 'maple_exact_membership.mpl'}")
