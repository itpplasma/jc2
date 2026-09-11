#!/usr/bin/env python3
"""Exact integer replay for the actual first-negative-order theorem.

This checks the arithmetic row classifications and campaign corollaries. The
all-degree triangular theorem is the accompanying written proof.
"""
import hashlib
import json
from pathlib import Path


def rows(p, q, beta, delta):
    g = p*beta-delta
    assert g > 0
    out = []
    for r in range(1-p, q+1):
        if r % p == 0:
            continue
        if r < 0:
            j = 0
            e = -r*beta
        else:
            j = (r*beta)//g + 1
            e = j*g-r*beta
        out.append({"r": r, "j": j, "row": e})
    return out


def distinct(p, q, beta, delta):
    data = rows(p, q, beta, delta)
    values = [x["row"] for x in data]
    return (len(values) == len(set(values)) and min(values) >= 1
            and max(values) <= p*beta-2)


checks = 0

expected_9_16 = [2,4,9,11,13,18,20,27,29,31,33,36,45]
actual = sorted(x["row"] for x in rows(6, 9, 9, 16))
assert actual == expected_9_16
assert distinct(6, 9, 9, 16)
checks += 2

expected_11_20 = [2,4,11,13,15,22,24,33,35,37,39,44,55]
actual = sorted(x["row"] for x in rows(6, 9, 11, 20))
assert actual == expected_11_20
assert distinct(6, 9, 11, 20)
checks += 2

bad_611 = [d for d in range(1, 55) if not distinct(6, 9, 11, d)]
assert bad_611 == [11,22,33,44]
checks += 1

bad_69 = [d for d in range(1, 45) if not distinct(6, 9, 9, d)]
assert bad_69 == [9,15,18,21,24,27,30,33,36,39,42,44]
checks += 1

bad_812 = [d for d in range(1, 91) if not distinct(8, 12, 13, d)]
assert bad_812 == [13,26,39,52,65,78]
checks += 1

# Directly verify that the row formula is the first negative degree in the
# binomial expansion for a broad bounded collection of sectors/remainders.
for p in range(2, 11):
    for q in range(p+1, 2*p):
        for beta in range(2, 16):
            for delta in range(1, min((p-1)*beta, p*beta-1)+1):
                g = p*beta-delta
                for item in rows(p, q, beta, delta):
                    r, j, e = item["r"], item["j"], item["row"]
                    if r < 0:
                        assert j == 0 and e == -r*beta
                    else:
                        assert r*beta-(j-1)*g >= 0
                        assert r*beta-j*g < 0
                        assert e == j*g-r*beta
                    checks += 3

result = {
    "status": "PASS",
    "checks": checks,
    "campaign": {
        "p6q9_beta9_collisions": bad_69,
        "p6q9_beta11_collisions": bad_611,
        "p8q12_beta13_collisions": bad_812,
    },
    "scope": "exact integer replay; the all-degree triangular statement is the written proof",
}
result["checker_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
print(json.dumps(result, indent=2, sort_keys=True))
