#!/usr/bin/env python3
"""Independent sparse-adjoint replay of all returned certificates."""

import gzip
import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUPPORT = [(i, j) for i in range(48) for j in range(i + 13) if i or j] + [(48, 60)]


def main():
    seen = set()
    records = 0
    for path in sorted((HERE / "returned").glob("*/*/certificates.jsonl.gz")):
        with gzip.open(path, "rt") as source:
            for line in source:
                record = json.loads(line)
                case_id = record["id"]
                assert case_id not in seen
                seen.add(case_id)
                records += 1
                assert record["status"] == "excluded"
                functional = {(a, b): F(value) for a, b, value in record["certificate"]}
                assert functional.get((0, 0)) == 1
                adjoint = {}
                for a, b, coefficient in record["p"]:
                    for i, j in SUPPORT:
                        exponent = (a + i - 1, b + j - 1)
                        value = functional.get(exponent, 0) * coefficient * (a * j - b * i)
                        if value:
                            adjoint[(i, j)] = adjoint.get((i, j), 0) + value
                assert not {key: value for key, value in adjoint.items() if value}, case_id
    assert seen == set(range(14280))
    print(json.dumps({
        "verdict": "PASS",
        "records": records,
        "support": len(SUPPORT),
        "dual_identities": records * len(SUPPORT),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
