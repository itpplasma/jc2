#!/usr/bin/env python3
"""Exact integer checks for the slack algebra; geometric proofs are in result.md."""
import json
from pathlib import Path

count=0
for d in range(4,80):
    for mu in range(2,d):
        for eta in range(1,8):
            for C in range(1,40):
                lhs=(d-1)*(d-2-mu)
                rhs=(d-2)*(eta-1)+C
                if mu <= (d-2)*(d-mu-eta)-C:
                    assert lhs >= rhs
                    assert mu <= d-3
                    count += 1
                if lhs >= rhs:
                    # equivalent rearrangement of the displayed inequality
                    assert mu <= (d-2)*(d-mu-eta)-C
                    count += 1

out={
  "status":"PASS",
  "total_checks":count,
  "scope":"Integer rearrangements only; the same-source geometric identities are proved in result.md.",
  "independent_review":"NOT RUN",
  "repository_ci":"NOT RUN"
}
Path(__file__).with_name("verification.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out))
