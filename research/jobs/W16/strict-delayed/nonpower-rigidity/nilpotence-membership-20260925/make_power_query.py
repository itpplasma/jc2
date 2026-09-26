#!/usr/bin/env python3
"""Build bounded exact queries for powers of gamma*kappa."""
import hashlib
from pathlib import Path

OUT = Path(__file__).resolve().parent
SOURCE = OUT / "unsaturated_linear_quotient.sing"
EXPECTED_SHA256 = "d36388ad625504f18c40c673b6348b7a8eb963ffeb08cbcb4864acc940f225fe"
raw = SOURCE.read_bytes()
source_hash = hashlib.sha256(raw).hexdigest()
if source_hash != EXPECTED_SHA256:
    raise SystemExit(f"unsaturated quotient hash mismatch: {source_hash}")
header = raw.decode().splitlines()[0]
names = header.split("(", 1)[1].split(")", 1)[0].split(",")
if "gamma" not in names or "kappa" not in names or "rho" in names:
    raise SystemExit("query input must contain gamma,kappa and no saturation variable")
text = raw.decode()
text += '\nLIB "modstd.lib";\n'
text += "option(redSB);\nideal G=modStd(I,1);\n"
text += 'print("GB_SIZE="+string(size(G)));\n'
text += "int found=0;\nint power;\npoly target;\npoly remValue;\n"
text += "for(power=1;power<=8;power++){\n"
text += "  target=(gamma*kappa)^power;\n"
text += "  remValue=reduce(target,G);\n"
text += '  print("POWER="+string(power)+" REM_ZERO="+string(remValue==0));\n'
text += "  if(remValue==0){\n"
text += "    matrix L=lift(I,target);\n"
text += "    poly C=0;\n"
text += "    for(int i=1;i<=size(I);i++){C=C+I[i]*L[i,1];}\n"
text += '    print("CERT_CHECK="+string(C==target));\n'
text += '    write("research/jobs/W16/strict-delayed/nonpower-rigidity/nilpotence-membership-20260925/power-certificate.txt",C);\n'
text += "    found=power;\n"
text += "    break;\n"
text += "  }\n}\n"
text += 'print("FIRST_POWER_CERTIFICATE="+string(found));\nquit;\n'
target = OUT / "power_membership.sing"
target.write_text(text)
print(f"source_sha256={source_hash}")
print("exact ideal: 59 variables, 239 generators, no Rabinowitsch row")
print("powers queried: (gamma*kappa)^1 through (gamma*kappa)^8")
print(f"wrote {target}")
