#!/usr/bin/env python3
"""Generate exact power-membership queries in the frozen 50-variable quotient."""
import hashlib
import json
from pathlib import Path
import sympy as sp

OUT = Path(__file__).resolve().parent
SOURCE = OUT / "unsaturated_radical_quotient.sing"
META = OUT / "radical_quotient.json"
EXPECTED_SHA256 = "84787867cb59aaa99102d71ee7a301ad49f041fa7c1e3ec2f0b87c9baf34e8a6"
raw = SOURCE.read_bytes()
source_hash = hashlib.sha256(raw).hexdigest()
if source_hash != EXPECTED_SHA256:
    raise SystemExit(f"radical quotient hash mismatch: {source_hash}")
lines = raw.decode().splitlines()
names = lines[0].split("(", 1)[1].split(")", 1)[0].split(",")
if len(names) != 50 or "rho" in names:
    raise SystemExit("expected 50-variable quotient without saturation coordinate")
metadata = json.loads(META.read_text())
local = {name: sp.Symbol(name) for name in names}
image = sp.sympify(metadata["gamma_kappa_image"], locals=local)
image = sp.expand(image)

def singular_poly(expression):
    polynomial = sp.Poly(sp.expand(expression), *(local[name] for name in names))
    output = ""
    for monomial, coefficient in polynomial.terms():
        coefficient = sp.Rational(coefficient)
        factors = [name if exponent == 1 else f"{name}^{exponent}"
                   for name, exponent in zip(names, monomial) if exponent]
        magnitude = abs(coefficient)
        term = str(magnitude) if magnitude != 1 or not factors else ""
        if factors:
            term += ("*" if term else "") + "*".join(factors)
        output += (("-" if coefficient < 0 else "+") if output else
                   ("-" if coefficient < 0 else "")) + term
    return output or "0"

query = raw.decode()
query += '\nLIB "modstd.lib";\noption(redSB);\nideal G=modStd(I,1);\n'
query += 'print("GB_SIZE="+string(size(G)));\n'
query += "poly f=" + singular_poly(image) + ";\n"
query += "int found=0; int power; poly target=1; poly remValue;\n"
query += "for(power=1;power<=8;power++){\n"
query += "  target=target*f;\n  remValue=reduce(target,G);\n"
query += '  print("POWER="+string(power)+" REM_ZERO="+string(remValue==0));\n'
query += "  if(remValue==0){\n"
query += "    matrix L=lift(I,target); poly C=0;\n"
query += "    for(int i=1;i<=size(I);i++){C=C+I[i]*L[i,1];}\n"
query += '    print("QUOTIENT_CERT_CHECK="+string(C==target));\n'
query += '    write("research/jobs/W16/strict-delayed/nonpower-rigidity/nilpotence-membership-20260925/radical-power-certificate.txt",C);\n'
query += "    found=power; break;\n  }\n}\n"
query += 'print("FIRST_POWER_CERTIFICATE="+string(found));\nquit;\n'
target = OUT / "radical_power_membership.sing"
target.write_text(query)
print(f"source_sha256={source_hash}")
print("quotient: exact 50-variable, 177-generator ideal over Q")
print("target: image(gamma*kappa)^n, n=1..8; original exponent after transfer: 11*n")
print(f"wrote {target}")
