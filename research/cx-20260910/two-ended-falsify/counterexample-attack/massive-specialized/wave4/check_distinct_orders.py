"""Exact integer oracle for the distinct-order theorem and its boundary."""
import json
from pathlib import Path

def rows(p, q, beta, delta):
    result = []
    for r in range(1 - p, q + 1):
        if r == 0 or r % p == 0:
            continue
        j = 0 if r < 0 else (r + p - 1) // p
        result.append({"r": r, "j": j,
                       "row": (p * j - r) * beta - j * delta})
    return result

checks = 0
records = []
for p in range(3, 15):
    for q in range(p + 1, 2 * p - 1):
        if q % p == 0:
            continue
        for beta in range(3, 32, 2):
            for delta in range(1, beta):
                data = rows(p, q, beta, delta)
                values = [item["row"] for item in data]
                assert len(values) == p + q - 1 - (q // p)
                assert len(values) == len(set(values))
                assert min(values) >= 1 and max(values) <= p * beta - 2
                checks += 4
        # Even beta at delta=beta/2 is a genuine collision control.
        beta = 10
        data = rows(p, q, beta, beta // 2)
        values = [item["row"] for item in data]
        assert len(values) != len(set(values))
        checks += 1
for sector in ((6, 9, 9), (6, 9, 11), (8, 12, 13)):
    p, q, beta = sector
    records.append({"sector": sector,
                    "degrees": [{"delta": delta, "rows": rows(p, q, beta, delta)}
                                for delta in range(1, beta)]})
result = {"status": "PASS", "checks": checks, "records": records,
          "scope": "integer distinctness and row bounds; the triangular tail "
                   "argument is the accompanying author proof"}
path = Path(__file__).with_name("distinct-orders-evidence.json")
path.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: value for key, value in result.items() if key != "records"}))
