#!/usr/bin/env python3
"""Check the empirical first-order skeleton against raw search artifacts.

This is a conjecture-mining check over finite-field samples.  It does not
prove the order formula over characteristic zero and it does not certify a
universal determinant.
"""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path


def predicted(r, p, q, beta, s):
    if r < 0:
        return (-r) * beta
    if 1 <= r <= p - 2:
        return max(1, (p - 1 - r) * beta - s)
    if r == p - 1:
        return 1
    if p + 1 <= r <= q:
        return max(1, (2 * p - 2 - r) * beta - 2 * s)
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    groups = defaultdict(list)
    unknown = {}
    individual = modal = total = 0
    lower_bound_violations = []
    for path in sorted(args.root.glob("*.json")):
        if path.name.endswith(".receipt.json"):
            continue
        data = json.loads(path.read_text())
        par = data["parameters"]
        if par["mode"] != "dense":
            continue
        key = (par["p"], par["q"], par["beta"], par["s"])
        groups[key].extend(data["records"])
        unknown[key] = data["unknown_indices"]
        for record in data["records"]:
            for index, r in enumerate(data["unknown_indices"]):
                expected = predicted(r, par["p"], par["q"], par["beta"],
                                     par["s"])
                if expected is None:
                    continue
                total += 1
                observed = record["first_nonzero_orders"][index]
                if observed < expected:
                    lower_bound_violations.append({
                        "file": path.name, "index": r,
                        "expected_lower_bound": expected,
                        "observed": observed,
                    })

    for key, records in sorted(groups.items()):
        p, q, beta, s = key
        for index, r in enumerate(unknown[key]):
            expected = predicted(r, p, q, beta, s)
            if expected is None:
                continue
            values = [record["first_nonzero_orders"][index]
                      for record in records]
            total_value = Counter(values)
            modal_value = min(value for value, count in total_value.items()
                               if count == max(total_value.values()))
            modal += modal_value == expected
            individual += 1

    result = {
        "schema": "jc2-general-pq-order-pattern-check/1",
        "mode": "dense",
        "settings": len(groups),
        "individual_columns": total,
        "lower_bound_violations": len(lower_bound_violations),
        "modal_columns": modal,
        "modal_columns_tested": individual,
        "status": "PASS" if not lower_bound_violations and modal == individual
                   else "FAIL",
        "conjecture": {
            "r<0": "(-r)*beta",
            "1<=r<=p-2": "max(1,(p-1-r)*beta-s)",
            "r=p-1": "1",
            "p+1<=r<=q": "max(1,(2*p-2-r)*beta-2*s)",
        },
        "violations": lower_bound_violations[:20],
    }
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text, end="")
    raise SystemExit(0 if result["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
