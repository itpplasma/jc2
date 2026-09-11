#!/usr/bin/env python3
"""Block-indexed modular tail search for approximate-root families.

This is a conjecture-mining instrument.  It tests the full linear tail system
for constant Magnus coefficients in many (p,q,beta,s) families and records
block/rank data for later exact interpolation.  A modular inconsistency is
not a characteristic-zero proof; a consistent record is only a lead.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import random
from pathlib import Path


def receipt_path(path):
    if path.suffix == ".gz":
        path = path.with_suffix("")
    return path.with_suffix(".receipt.json")


def add(a, b, prime):
    out = [0] * max(len(a), len(b))
    for i in range(len(out)):
        out[i] = ((a[i] if i < len(a) else 0) +
                  (b[i] if i < len(b) else 0)) % prime
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def mul(a, b, prime):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] = (out[i + j] + x * y) % prime
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def power(a, exponent, prime):
    out = [1]
    while exponent:
        if exponent & 1:
            out = mul(out, a, prime)
        a = mul(a, a, prime)
        exponent >>= 1
    return out


def sample(beta, s, rng, prime, mode):
    if mode == "dense":
        d = [rng.randrange(prime) for _ in range(beta)] + [1]
        ell = [rng.randrange(prime) for _ in range(s)] + [1]
        e = [rng.randrange(prime) for _ in range(beta)]
    elif mode in ("sparse", "sparseE"):
        d = [0] * beta + [1]
        ell = [0] * s + [1]
        d[rng.randrange(beta)] = rng.randrange(1, prime)
        ell[rng.randrange(s)] = rng.randrange(1, prime)
        e = [0] * beta
        if mode == "sparseE":
            e[rng.randrange(beta)] = rng.randrange(1, prime)
    elif mode == "zeroE":
        d = [rng.randrange(prime) for _ in range(beta)] + [1]
        ell = [rng.randrange(prime) for _ in range(s)] + [1]
        e = [0] * beta
    else:
        raise ValueError(mode)
    return d, ell, e


def make_a(d, ell, e, p, prime):
    return add(power(d, p, prime), add(mul(ell, d, prime), e, prime), prime)


def series(A, numerator, denominator, K, prime):
    """Return coefficients of A**(numerator/denominator) at infinity."""
    degree = len(A) - 1
    b = [0] * (K + 1)
    for j in range(1, min(K, degree) + 1):
        b[j] = A[degree - j] % prime
    exponent = numerator * pow(denominator, -1, prime) % prime
    out = [0] * (K + 1)
    out[0] = 1
    for k in range(1, K + 1):
        total = 0
        for j in range(1, min(k, degree) + 1):
            total += (((exponent + 1) * j - k) % prime) * b[j] * out[k - j]
        out[k] = total * pow(k, -1, prime) % prime
    return out


def indices(p, q):
    effective = tuple(r for r in range(1 - p, q + 1) if r % p)
    unknown = tuple(r for r in effective if r != q)
    return unknown, q


def tail_matrix(A, p, q, beta, prime):
    rows = p * beta - 2
    unknown, fixed = indices(p, q)
    all_indices = unknown + (fixed,)
    columns = [series(A, r, p, max(rows + r * beta, 0), prime)
               for r in all_indices]
    matrix = []
    for ell in range(1, rows + 1):
        matrix.append([
            col[ell + r * beta] if ell + r * beta >= 0 else 0
            for r, col in zip(all_indices, columns)
        ])
    return matrix, unknown


def solve(matrix, width, prime):
    rows = [row[:width] + [(-row[width]) % prime] for row in matrix]
    rank = 0
    for col in range(width):
        pivot = next((i for i in range(rank, len(rows))
                      if rows[i][col] % prime), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inv = pow(rows[rank][col], -1, prime)
        rows[rank] = [(x * inv) % prime for x in rows[rank]]
        for i in range(len(rows)):
            if i == rank:
                continue
            scale = rows[i][col] % prime
            if scale:
                rows[i] = [(x - scale * y) % prime
                           for x, y in zip(rows[i], rows[rank])]
        rank += 1
    defects = sum(1 for row in rows
                  if not any(row[:width]) and row[width] % prime)
    return defects == 0, rank, defects


def first_nonzero_orders(matrix, width):
    orders = []
    for col in range(width + 1):
        order = next((i + 1 for i, row in enumerate(matrix)
                      if row[col]), None)
        orders.append(order)
    return orders


def run_one(p, q, beta, s, rng, prime, mode):
    d, ell, e = sample(beta, s, rng, prime, mode)
    A = make_a(d, ell, e, p, prime)
    matrix, unknown = tail_matrix(A, p, q, beta, prime)
    consistent, rank, defects = solve(matrix, len(unknown), prime)
    digest = hashlib.sha256(json.dumps(
        {"p": p, "q": q, "beta": beta, "s": s, "mode": mode,
         "prime": prime, "D": d, "L": ell, "E": e},
        sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    record = {
        "p": p, "q": q, "beta": beta, "s": s,
        "remainder_degree": beta + s, "mode": mode, "prime": prime,
        "unknown_count": len(unknown), "tail_rows": p * beta - 2,
        "consistent_mod_prime": consistent, "rank": rank,
        "rank_defect": len(unknown) - rank, "inconsistent_rows": defects,
        "first_nonzero_orders": first_nonzero_orders(matrix, len(unknown)),
        "case_sha256": digest,
    }
    if consistent:
        record.update({"D": d, "L": ell, "E": e})
    return record


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, required=True)
    parser.add_argument("--q", type=int, required=True)
    parser.add_argument("--beta", type=int, required=True)
    parser.add_argument("--s", type=int, required=True)
    parser.add_argument("--mode", choices=("dense", "sparse", "sparseE", "zeroE"),
                        required=True)
    parser.add_argument("--samples", type=int, default=24)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--prime", type=int, default=1009)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.p < 2 or args.q <= args.p or args.q % args.p == 0:
        raise SystemExit("require p>=2, q>p, and q not divisible by p")
    if args.beta < 2 or not (1 <= args.s < args.beta):
        raise SystemExit("require beta>=2 and 1<=s<beta")
    rng = random.Random(args.seed)
    records = [run_one(args.p, args.q, args.beta, args.s, rng,
                       args.prime, args.mode)
               for _ in range(args.samples)]
    result = {
        "schema": "jc2-general-pq-tail-search/1",
        "status": "SEARCH_COMPLETE",
        "parameters": vars(args) | {"output": str(args.output)},
        "unknown_indices": list(indices(args.p, args.q)[0]),
        "consistent_mod_prime": sum(r["consistent_mod_prime"] for r in records),
        "rank_histogram": {str(k): sum(r["rank"] == k for r in records)
                           for k in sorted({r["rank"] for r in records})},
        "records": records,
        "scope": "Modular conjecture mining for the complete constant-Magnus tail system; no characteristic-zero exclusion is inferred from inconsistency.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    serialized = (json.dumps(result, indent=2) + "\n").encode()
    if args.output.suffix == ".gz":
        with gzip.open(args.output, "wb", compresslevel=6) as stream:
            stream.write(serialized)
        output_sha256 = hashlib.sha256(serialized).hexdigest()
    else:
        args.output.write_bytes(serialized)
        output_sha256 = hashlib.sha256(serialized).hexdigest()
    # The shared bounded batch runner verifies a sidecar receipt.  Keeping
    # it next to the artifact makes completion auditable independently of an
    # exit code or scheduler state.
    receipt = {
        "status": result["status"],
        "output_sha256": output_sha256,
    }
    receipt_file = receipt_path(args.output)
    receipt_tmp = receipt_file.with_suffix(receipt_file.suffix + ".tmp")
    receipt_tmp.write_text(json.dumps(receipt, indent=2) + "\n")
    receipt_tmp.replace(receipt_file)
    print(json.dumps({k: result["parameters"][k] for k in
                      ("p", "q", "beta", "s", "mode")} | {
                          "consistent_mod_prime": result["consistent_mod_prime"],
                          "samples": len(records)}))


if __name__ == "__main__":
    main()
