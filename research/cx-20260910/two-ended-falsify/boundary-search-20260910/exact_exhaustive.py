"""Exact-QQ replay of the one-monomial boundary search."""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

import boundary_search as modular


def add_int(a, b):
    n = max(len(a), len(b))
    out = [(a[i] if i < len(a) else 0) +
           (b[i] if i < len(b) else 0) for i in range(n)]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def mul_int(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def power_int(a, n):
    out = [1]
    while n:
        if n & 1:
            out = mul_int(out, a)
        a = mul_int(a, a)
        n >>= 1
    return out


def vectors(length, coefficient):
    for position in range(length):
        value = [0] * length
        value[position] = coefficient
        yield position, value


def exact_series(A, exponent, K):
    N = len(A) - 1
    e = Q(exponent, 6)
    values = [Q(0)] * (K + 1)
    values[0] = Q(1)
    for k in range(1, K + 1):
        total = Q(0)
        for j in range(1, min(k, N) + 1):
            total += ((e + 1) * j - k) * A[N - j] * values[k - j]
        values[k] = total / k
    return values


def exact_matrix(A, beta):
    row_count = 6 * beta - 2
    indices = modular.UNKNOWN + (modular.FIXED,)
    columns = [exact_series(A, r, max(row_count + r * beta, 0))
               for r in indices]
    return [[column[ell + r * beta] if ell + r * beta >= 0 else Q(0)
             for r, column in zip(indices, columns)]
            for ell in range(1, row_count + 1)]


def exact_consistent(matrix):
    width = len(modular.UNKNOWN)
    rows = [row[:width] + [-row[width]] for row in matrix]
    rank = 0
    for col in range(width):
        pivot = next((i for i in range(rank, len(rows))
                      if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        pivot_value = rows[rank][col]
        rows[rank] = [value / pivot_value for value in rows[rank]]
        for i in range(rank + 1, len(rows)):
            scale = rows[i][col]
            if scale:
                rows[i] = [x - scale * y
                           for x, y in zip(rows[i], rows[rank])]
        rank += 1
    defects = sum(int(not any(row[:width]) and row[width] != 0)
                  for row in rows)
    return defects == 0, rank, defects


def one_case(args):
    beta, s, cd, cl, dpos, lpos, epos, ce = args
    D = [0] * beta
    D[dpos] = cd
    D.append(1)
    L = [0] * s
    L[lpos] = cl
    L.append(1)
    E = [0] * beta
    if epos is not None:
        E[epos] = ce
    A = add_int(power_int(D, 6), add_int(mul_int(L, D), E))
    ok, rank, defects = exact_consistent(exact_matrix(A, beta))
    return {
        'beta': beta, 's': s, 'remainder_degree': beta + s,
        'D_lower_position': dpos, 'D_lower_coefficient': cd,
        'L_lower_position': lpos, 'L_lower_coefficient': cl,
        'E_position': epos, 'E_coefficient': ce,
        'consistent': ok, 'rank': rank, 'inconsistent_rows': defects,
    }


def all_cases():
    for beta, s in ((9, 5), (11, 6)):
        for cd, cl in itertools.product((-1, 1), repeat=2):
            for dpos in range(beta):
                for lpos in range(s):
                    for epos, ce in [(None, 0),
                                     *((position, coefficient)
                                       for position in range(beta)
                                       for coefficient in (-1, 1))]:
                        yield (beta, s, cd, cl, dpos, lpos, epos, ce)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--workers', type=int, default=8)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as pool:
        records = list(pool.map(one_case, all_cases(), chunksize=8))
    result = {
        'schema': 'jc2-boundary-sparse-exhaustive-qq/1',
        'status': 'SEARCH_COMPLETE', 'total_cases': len(records),
        'consistent_cases': sum(record['consistent'] for record in records),
        'workers': args.workers,
        'scope': ('Exact QQ exhaustive one-lower-monomial D, L, and E, all signs '
                  'and positions, with E=0 or one nonzero monomial. This tests '
                  'constant Magnus solvability at the complete tail level; it '
                  'does not assert a universal theorem or original-plane descent.'),
        'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'records': records,
    }
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in
                      ('status', 'total_cases', 'consistent_cases', 'workers')}))


if __name__ == '__main__':
    main()
