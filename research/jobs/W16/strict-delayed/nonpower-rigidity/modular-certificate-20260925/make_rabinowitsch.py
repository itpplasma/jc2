#!/usr/bin/env python3
"""Build a full-system Rabinowitsch ideal for exact modular modStd."""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
SOURCE = ROOT / "research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/fixed_profile_system.sing"
EXPECTED_SHA256 = "c7084e18116829c804047833a46dbe9954d1f7b8f9db6501c3a8d0ecefc66ed4"
OUT = Path(__file__).resolve().parent / "rabinowitsch_modstd.sing"

raw = SOURCE.read_bytes()
actual = hashlib.sha256(raw).hexdigest()
if actual != EXPECTED_SHA256:
    raise SystemExit(f"frozen ideal hash mismatch: {actual}")
lines = raw.decode().splitlines()
ring = lines[0]
if not ring.endswith("),dp;"):
    raise SystemExit("unexpected frozen ring header")
ring = ring[:-5] + ",rho),dp;"
ideal_line = next(i for i, line in enumerate(lines) if line == "ideal I=")
library_line = next(i for i, line in enumerate(lines) if line == 'LIB "elim.lib";')
body = lines[ideal_line+1:library_line]
if not body or not body[-1].endswith(";"):
    raise SystemExit("unexpected frozen ideal terminator")
body[-1] = body[-1][:-1] + ","
body.append("  rho*kappa*gamma-1;")
out = [ring, "ideal I=", *body,
       'LIB "modstd.lib";',
       "option(redSB);",
       "ideal G=modStd(I,1);",
       'print("GB_SIZE="+string(size(G)));',
       'print("UNIT="+string(reduce(1,G)==0));',
       "int unitIndex=0;",
       "for(int j=1;j<=size(G);j++){if(G[j]==1){unitIndex=j;break;}}",
       "if(unitIndex>0){",
       "  matrix L=lift(I,G);",
       "  poly C=0;",
       "  for(int i=1;i<=size(I);i++){C=C+I[i]*L[i,unitIndex];}",
       '  print("CERT_CHECK="+string(C==1));',
       '  write("research/jobs/W16/strict-delayed/nonpower-rigidity/modular-certificate-20260925/unit-certificate.txt",C);',
       "}",
       "quit;"]
OUT.write_text("\n".join(out)+"\n")
print(f"input_sha256={actual}")
print(f"ideal_generators_including_rabinowitsch={len(body)}")
print(f"output={OUT}")
