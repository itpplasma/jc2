"""Finite-field search at the first changed carry boundary.

For fixed beta and s, sample monic D of degree beta, monic L of degree s,
and arbitrary E of degree < beta, set A=D^6+LD+E, and solve the complete
linear tail system for constant Magnus coefficients a_{-5},...,a_8 with
a_9=1.  The modular calculation is a fast search filter; a modular
inconsistency is not by itself a characteristic-zero certificate because a
rational solution can have a denominator divisible by the search prime.

This is a search/control tool, not a characteristic-zero theorem.  It keeps
the two boundary cases beta=9,s=5 and beta=11,s=6 separate and records every
tested sample hash in the compact evidence ledger.
"""
from __future__ import annotations

import hashlib
import json
import random
from dataclasses import dataclass
from pathlib import Path


UNKNOWN = tuple(r for r in range(-5, 9) if r not in (0, 6))
FIXED = 9


def add(a, b, p):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        out[i] = ((a[i] if i < len(a) else 0) +
                  (b[i] if i < len(b) else 0)) % p
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def mul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] = (out[i + j] + x * y) % p
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def power(a, n, p):
    out = [1]
    while n:
        if n & 1:
            out = mul(out, a, p)
        a = mul(a, a, p)
        n >>= 1
    return out


def sample_polynomial(beta, s, rng, p, sparse=False):
    D = [rng.randrange(p) for _ in range(beta)] + [1]
    L = [rng.randrange(p) for _ in range(s)] + [1]
    E = [rng.randrange(p) for _ in range(beta)]
    if sparse:
        D = [0] * beta + [1]
        D[rng.randrange(beta)] = rng.randrange(1, p)
        L = [0] * s + [1]
        L[rng.randrange(s)] = rng.randrange(1, p)
        E = [0] * beta
        E[rng.randrange(beta)] = rng.randrange(1, p)
    A = add(power(D, 6, p), add(mul(L, D, p), E, p), p)
    return D, L, E, A


def series_coefficients(A, exponent, K, p):
    """Coefficients of (reverse(A))**(exponent/6) through q^K."""
    N = len(A) - 1
    b = [0] * (K + 1)
    for j in range(1, min(K, N) + 1):
        b[j] = A[N - j] % p
    inv6 = pow(6, -1, p)
    e = exponent * inv6 % p
    out = [0] * (K + 1)
    out[0] = 1
    for k in range(1, K + 1):
        total = 0
        for j in range(1, min(k, N) + 1):
            total += (((e + 1) * j - k) % p) * b[j] * out[k - j]
        out[k] = total * pow(k, -1, p) % p
    return out


def tail_matrix(A, beta, p):
    rows = 6 * beta - 2
    columns = []
    for r in UNKNOWN + (FIXED,):
        K = rows + r * beta
        columns.append(series_coefficients(A, r, max(K, 0), p))
    matrix = []
    for ell in range(1, rows + 1):
        row = []
        for r, coeffs in zip(UNKNOWN + (FIXED,), columns):
            index = ell + r * beta
            row.append(coeffs[index] if index >= 0 else 0)
        matrix.append(row)
    return matrix


def consistent(matrix, p):
    width = len(UNKNOWN)
    augmented = [row[:width] + [(-row[width]) % p] for row in matrix]
    rank = 0
    pivots = []
    for col in range(width):
        pivot = next((i for i in range(rank, len(augmented))
                      if augmented[i][col] % p), None)
        if pivot is None:
            continue
        augmented[rank], augmented[pivot] = augmented[pivot], augmented[rank]
        inv = pow(augmented[rank][col], -1, p)
        augmented[rank] = [(x * inv) % p for x in augmented[rank]]
        for i in range(len(augmented)):
            if i == rank:
                continue
            scale = augmented[i][col] % p
            if scale:
                augmented[i] = [(x - scale * y) % p
                                for x, y in zip(augmented[i], augmented[rank])]
        pivots.append(col)
        rank += 1
    inconsistent_rows = [row for row in augmented
                         if not any(row[:width]) and row[width] % p]
    return not inconsistent_rows, rank, len(inconsistent_rows)


def digest_case(D, L, E, p):
    data = json.dumps({'D': D, 'L': L, 'E': E, 'prime': p},
                      separators=(',', ':')).encode()
    return hashlib.sha256(data).hexdigest()


def run_case(beta, s, rng, p, sparse=False):
    D, L, E, A = sample_polynomial(beta, s, rng, p, sparse=sparse)
    matrix = tail_matrix(A, beta, p)
    ok, rank, defects = consistent(matrix, p)
    return {
        'beta': beta, 's': s, 'remainder_degree': beta + s,
        'prime': p, 'sparse': sparse, 'digest': digest_case(D, L, E, p),
        'consistent': ok, 'rank': rank, 'inconsistent_rows': defects,
        'D': D, 'L': L, 'E': E,
    }


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--samples', type=int, default=1000)
    parser.add_argument('--seed', type=int, default=20260910)
    parser.add_argument('--prime', type=int, default=1009)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    records = []
    for beta, s in ((9, 5), (11, 6)):
        for sparse in (False, True):
            for _ in range(args.samples):
                records.append(run_case(beta, s, rng, args.prime, sparse))
    result = {
        'schema': 'jc2-boundary-scalar-search/1',
        'status': 'SEARCH_COMPLETE',
        'seed': args.seed, 'prime': args.prime, 'samples_per_sector': args.samples,
        'total_cases': len(records),
        'unknown_magnus_indices': list(UNKNOWN), 'fixed_index': FIXED,
        'consistent_cases': sum(r['consistent'] for r in records),
        'scope': ('Finite-field search filter for constant Magnus solutions at '
                  'the first 2s>=beta boundary; modular inconsistency is search '
                  'evidence, while consistency is not a survivor.'),
        'records': records,
    }
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: result[k] for k in
                      ('status', 'prime', 'samples_per_sector', 'total_cases',
                       'consistent_cases')}))


if __name__ == '__main__':
    main()
