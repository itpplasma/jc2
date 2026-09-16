#!/usr/bin/env python3
"""Sparse finite-field rank discovery for the fixed-P Jacobian map.

This is intentionally independent of SymPy. It reports modular rank only;
the characteristic-zero dual certificates remain the proof-bearing objects.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
import time
from pathlib import Path


P_TERMS = ((1, 0, 1), (8, 20, None), (16, 56, None))
NX, NY = 24, 84


def inv(a, p):
    return pow(a, p - 2, p)


def rows_for(lam, mu, p):
    terms = ((1, 0, 1), (8, 20, mu % p), (16, 56, lam % p))
    rows = {}
    for k in range(NX + 1):
        for ell in range(NY + 1):
            for i, j, c in terms:
                factor = i * ell - j * k
                if not factor or not c:
                    continue
                row = (i + k - 1, j + ell - 1)
                row_map = rows.setdefault(row, {})
                col = (k, ell)
                row_map[col] = (row_map.get(col, 0) + factor * c) % p
    rows.setdefault((0, 0), {})
    return [dict((col, value % p) for col, value in row.items() if value % p)
            for _, row in sorted(rows.items())]


def rank_sparse(rows, p):
    basis = {}
    for row in rows:
        while row:
            pivot = min(row)
            value = row[pivot] % p
            old = basis.get(pivot)
            if old is None:
                scale = inv(value, p)
                basis[pivot] = {c: (v * scale) % p for c, v in row.items()}
                break
            factor = value
            for col, coeff in old.items():
                row[col] = (row.get(col, 0) - factor * coeff) % p
                if not row[col]:
                    row.pop(col, None)
    return len(basis)


def run(primes):
    records = []
    for p in primes:
        for lam, mu in [(0, 0), (1, 0), (0, 1), (1, 1)]:
            rows = rows_for(lam, mu, p)
            records.append({"prime": p, "lambda": lam, "mu": mu,
                            "rows": len(rows), "rank": rank_sparse(rows, p)})
    return records


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--primes", nargs="+", type=int, default=[101, 1009, 32003])
    args = ap.parse_args()
    start = time.perf_counter()
    records = run(args.primes)
    result = {
        "result": "DISCOVERY_ONLY",
        "python": platform.python_version(),
        "primes": args.primes,
        "records": records,
        "algorithm": "sparse Gaussian elimination over F_p; exact integer source map",
        "proof_boundary": "modular rank does not prove characteristic-zero emptiness",
        "elapsed_seconds": round(time.perf_counter() - start, 6),
    }
    text = json.dumps(result, indent=2) + "\n"
    args.output.write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
