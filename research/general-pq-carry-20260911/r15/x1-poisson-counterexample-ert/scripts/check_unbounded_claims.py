#!/usr/bin/env python3
"""Exact replay of finite q-jets and the fixed-q obstruction formula."""
from __future__ import annotations

import json

from poisson_engine import add_term, bracket, pair_rows


def q_jet(n, N):
    # B_N=sum_{k=1}^N (-1)^(k+1) C(2k,k) q^(n(k-1)) r^k,
    # G_N=(w-1/2)B_N.
    B = ({}, {})
    for k in range(1, N + 1):
        B = add_term(B, n * (k - 1), k, 0, (-1) ** (k + 1) * __import__("math").comb(2 * k, k))
    G = (dict((key, -value / 2) for key, value in B[0].items()),
         dict(B[0]))
    got = pair_rows(bracket(({(1, 0): 1}, {}), G, n))
    expected = {(0, 0, 0): 1}
    key = (0, n * N, N)
    expected[key] = expected.get(key, 0) + (-1) ** (N + 1) * (2 * N + 1) * __import__("math").comb(2 * N, N)
    normalized = {k: v for k, v in got.items() if v}
    return normalized == expected, normalized, expected


def main():
    records = []
    for n in (2, 4, 6):
        for N in (1, 2, 3, 4, 5):
            ok, got, expected = q_jet(n, N)
            records.append({"n": n, "N": N, "result": "PASS" if ok else "FAIL", "remainder": str(expected[(0, n * N, N)])})
    output = {
        "result": "PASS" if all(r["result"] == "PASS" for r in records) else "FAIL",
        "records": records,
        "identity": "{q,G_N}-1=(-1)^(N+1)(2N+1)C(2N,N)q^(nN)r^N",
        "scope": "finite q-adic jets; completion is not B_n",
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
