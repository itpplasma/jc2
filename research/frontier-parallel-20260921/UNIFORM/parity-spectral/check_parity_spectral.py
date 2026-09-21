#!/usr/bin/env python3
"""Exact bounded regression for 01-parity-spectral-template-theorem.md.

No floating eigenvalues; no source/Keller or independent-review claim.
Run: python3 check_parity_spectral.py --binary-max 4 --weighted-max 3
"""
from __future__ import annotations
import argparse
from fractions import Fraction
from itertools import product
import json
from time import monotonic

Matrix = list[list[int]]


def square_matrix(c: Matrix) -> None:
    n = len(c)
    if n < 1 or any(len(row) != n for row in c):
        raise ValueError('a nonempty square matrix is required')
    if any(type(x) is not int or x < 0 for row in c for x in row):
        raise ValueError('entries must be nonnegative integers')


def invertible_mod2(c: Matrix) -> bool:
    n = len(c)
    rows = [sum((x & 1) << j for j, x in enumerate(row)) for row in c]
    rank = 0
    for j in range(n):
        pivot = next((i for i in range(rank, n) if (rows[i] >> j) & 1), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(rank + 1, n):
            if (rows[i] >> j) & 1:
                rows[i] ^= rows[rank]
        rank += 1
    return rank == n


def determinant(c: Matrix) -> int:
    """Integer Bareiss elimination, independent of the mod-two rank test."""
    a = [row[:] for row in c]
    n = len(a)
    previous, sign = 1, 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[pivot], a[k] = a[k], a[pivot]
            sign = -sign
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * p - a[i][k] * a[k][j]
                if numerator % previous:
                    raise ArithmeticError('non-exact Bareiss division')
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = p
    return sign * a[-1][-1]


def psd(a: Matrix) -> bool:
    """Exact rational Schur test, including singular zero-pivot cases."""
    b = [[Fraction(x) for x in row] for row in a]
    while b:
        p = b[0][0]
        if p < 0:
            return False
        if p == 0:
            # A PSD matrix with zero diagonal must have a zero row/column.
            if any(b[0][j] for j in range(1, len(b))):
                return False
            b = [row[1:] for row in b[1:]]
        else:
            b = [[b[i][j] - b[i][0] * b[0][j] / p
                  for j in range(1, len(b))] for i in range(1, len(b))]
    return True


def spectral_at_most_two(c: Matrix) -> bool:
    # ||C||_2 <= 2 iff 4I-C^t C is positive semidefinite.
    n = len(c)
    gram = [[(4 if i == j else 0) - sum(c[k][i] * c[k][j] for k in range(n))
             for j in range(n)] for i in range(n)]
    return psd(gram)


def templates(c: Matrix) -> list[str] | None:
    """Independent shape test: no determinant or spectral calculation here."""
    n = len(c)
    if any(x not in (0, 1) for row in c for x in row):
        return None
    adj = [set() for _ in range(2 * n)]
    for i, row in enumerate(c):
        for j, x in enumerate(row):
            if x:
                adj[i].add(n + j)
                adj[n + j].add(i)
    unseen = set(range(2 * n))
    names = []
    while unseen:
        root = min(unseen)
        comp, stack = set(), [root]
        while stack:
            v = stack.pop()
            if v not in comp:
                comp.add(v)
                stack.extend(adj[v] - comp)
        unseen -= comp
        if sum(v < n for v in comp) * 2 != len(comp):
            return None
        edges = sum(len(adj[v]) for v in comp) // 2
        if edges != len(comp) - 1:
            return None
        degrees = [len(adj[v]) for v in comp]
        if max(degrees) <= 2:
            names.append(f'A{len(comp)}')
            continue
        centers = [v for v in comp if len(adj[v]) == 3]
        if max(degrees) != 3 or len(centers) != 1:
            return None
        center = centers[0]
        lengths = []
        for start in adj[center]:
            last, cur, length = center, start, 1
            while len(adj[cur]) == 2:
                nxt = next(iter(adj[cur] - {last}))
                last, cur, length = cur, nxt, length + 1
            lengths.append(length)
        arms = tuple(sorted(lengths))
        if arms == (1, 2, 2):
            names.append('E6')
        elif arms == (1, 2, 4):
            names.append('E8')
        else:
            return None
    return sorted(names)


def spider(lengths: tuple[int, ...]) -> Matrix:
    """Build and colour a spider; pad a deficient colour by isolated vertices."""
    edges, colours, next_vertex = [], {0: 0}, 1
    for length in lengths:
        previous = 0
        for _ in range(length):
            v = next_vertex
            next_vertex += 1
            colours[v] = 1 - colours[previous]
            edges.append((previous, v))
            previous = v
    left = [v for v, colour in colours.items() if colour == 0]
    right = [v for v, colour in colours.items() if colour == 1]
    n = max(len(left), len(right))
    li, ri = {v: i for i, v in enumerate(left)}, {v: i for i, v in enumerate(right)}
    c = [[0] * n for _ in range(n)]
    for u, v in edges:
        if colours[u]:
            u, v = v, u
        c[li[u]][ri[v]] = 1
    return c


def controls() -> dict[str, object]:
    expected = [
        ('A2', [[1]], True),
        ('disconnected_A2_A2', [[1, 0], [0, 1]], True),
        ('E6', spider((1, 2, 2)), True),
        ('E8', spider((1, 2, 4)), True),
        ('double_edge', [[2]], False),
        ('four_cycle', [[1, 1], [1, 1]], False),
        ('triple_edge', [[3]], False),
        ('D4', spider((1, 1, 1)), False),
        ('affine_E6', spider((2, 2, 2)), False),
        ('affine_E7', spider((1, 3, 3)), False),
        ('affine_E8', spider((1, 2, 5)), False),
        ('E10_above_threshold', spider((1, 2, 6)), False),
    ]
    records = {}
    for name, c, accepted in expected:
        square_matrix(c)
        odd = invertible_mod2(c)
        small = spectral_at_most_two(c)
        shape = templates(c)
        assert (odd and small) == accepted, name
        assert (shape is not None) == accepted, name
        assert odd == (determinant(c) % 2 == 1), name
        records[name] = {'det': determinant(c), 'odd': odd,
                         'spectrum_at_most_two': small, 'templates': shape}
    # Mutation: rational nondegeneracy must not replace odd determinant.
    assert determinant([[2]]) != 0 and spectral_at_most_two([[2]])
    # Mutation: dropping the spectrum restriction wrongly admits E10.
    e10 = spider((1, 2, 6))
    assert invertible_mod2(e10) and not spectral_at_most_two(e10)
    # Mutation: connectedness must not be inferred from the theorem.
    assert len(templates([[1, 0], [0, 1]]) or []) == 2
    # Matrix-only sign/cancellation control, NOT asserted a surface or source.
    signed_m, geometric_c = [[1, 0], [0, 1]], [[1, 2], [0, 1]]
    assert all((signed_m[i][j] - geometric_c[i][j]) % 2 == 0
               for i in range(2) for j in range(2))
    assert determinant(signed_m) == 1
    assert spectral_at_most_two(signed_m) and not spectral_at_most_two(geometric_c)
    # Singular PSD and non-PSD zero-pivot controls.
    assert psd([[0, 0], [0, 1]]) and not psd([[0, 1], [1, 0]])
    return records


def exhaustive(max_n: int, alphabet: tuple[int, ...]) -> list[dict[str, int]]:
    records = []
    for n in range(1, max_n + 1):
        tested = odd_count = accepted = 0
        for entries in product(alphabet, repeat=n * n):
            c = [list(entries[i * n:(i + 1) * n]) for i in range(n)]
            tested += 1
            odd = invertible_mod2(c)
            odd_count += odd
            shape = templates(c)
            if odd:
                small = spectral_at_most_two(c)
                if small:
                    accepted += 1
                    assert shape is not None, ('theorem counterexample', c)
                    assert abs(determinant(c)) == 1, ('unit determinant', c)
                else:
                    assert shape is None, ('converse spectral failure', c)
            else:
                assert shape is None, ('converse parity failure', c)
        records.append({'n': n, 'tested': tested, 'odd': odd_count, 'accepted': accepted})
    return records


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--binary-max', type=int, default=4)
    p.add_argument('--weighted-max', type=int, default=3)
    args = p.parse_args()
    if not 1 <= args.binary_max <= 4 or not 1 <= args.weighted_max <= 3:
        p.error('bounded harness supports binary-max 1..4 and weighted-max 1..3')
    start = monotonic()
    report = {'status': 'PASS', 'scope': 'bounded regression, not proof or independent review',
              'controls': controls(),
              'binary': exhaustive(args.binary_max, (0, 1)),
              'weighted': exhaustive(args.weighted_max, (0, 1, 2))}
    report['elapsed_seconds'] = round(monotonic() - start, 3)
    print(json.dumps(report, indent=2, sort_keys=True))

if __name__ == '__main__':
    main()
