#!/usr/bin/env python3
"""Independent replay of all post-125 dual inconsistency certificates."""

import gzip
import json
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONFIGS = {(36, 48): 28424, (40, 44): 9576, (34, 50): 34560}


def support(A, B):
    qa, qb = 3 * A // 2, 3 * B // 2
    strip = 3 * (B - A) // 2
    return [(i, j) for i in range(qa) for j in range(i + strip + 1) if i or j] + [(qa, qb)]


def main():
    seen = {config: set() for config in CONFIGS}
    identities = 0
    for path in sorted((HERE / "general-returned").glob("*/*/*/certificates.jsonl.gz")):
        parts = path.parts
        label = parts[-3]
        A, B = (int(term[1:]) for term in label.split("-"))
        config = (A, B)
        q_support = support(A, B)
        with gzip.open(path, "rt") as stream:
            for line in stream:
                record = json.loads(line)
                case_id = record["id"]
                assert case_id not in seen[config]
                seen[config].add(case_id)
                assert record["status"] == "excluded"
                functional = {(a, b): Fraction(value) for a, b, value in record["certificate"]}
                assert functional.get((0, 0)) == 1
                adjoint = {}
                for a, b, coefficient in record["p"]:
                    for i, j in q_support:
                        exponent = (a + i - 1, b + j - 1)
                        value = functional.get(exponent, 0) * coefficient * (a * j - b * i)
                        if value:
                            adjoint[(i, j)] = adjoint.get((i, j), 0) + value
                assert not {key: value for key, value in adjoint.items() if value}, (config, case_id)
                identities += len(q_support)
    for config, count in CONFIGS.items():
        assert seen[config] == set(range(count)), config
    print(json.dumps({
        "verdict": "PASS",
        "records": sum(map(len, seen.values())),
        "dual_identities": identities,
        "counts": {f"A{A}-B{B}": len(seen[(A, B)]) for A, B in CONFIGS},
    }, sort_keys=True))


if __name__ == "__main__":
    main()
