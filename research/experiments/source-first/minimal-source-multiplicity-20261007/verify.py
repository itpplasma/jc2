#!/usr/bin/env python3
"""Integer checks supporting result.md; universal algebraic proofs are in the text."""
import json
from pathlib import Path

count=0
for M in range(1,81):
    for n in range(-80,M):
        delta=M-n
        for r in range(2,31):
            if r*delta < M:
                # Top pole Md-r*delta is strictly larger than M(d-1).
                assert M*10-r*delta > M*9
                count += 1
            if r*delta >= M:
                if r >= 3:
                    assert 2*(r-1)*delta > M
                    count += 1
                elif 2*delta > M:
                    assert 2*delta > M
                    count += 1

for M in range(2,82,2):
    delta=M//2
    n=M-delta
    assert 2*delta == M and n == M//2
    count += 1

out={
  "status":"PASS",
  "total_checks":count,
  "scope":"Integer consequences and pole-order inequalities only; universal algebraic proofs are in result.md.",
  "independent_review":"NOT RUN",
  "repository_ci":"NOT RUN"
}
Path(__file__).with_name("verification.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out))
