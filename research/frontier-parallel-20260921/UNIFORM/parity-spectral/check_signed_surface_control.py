#!/usr/bin/env python3
"""Exact genus-three control: finite H1 monodromy, hyperbolic geometric action.

This is a surface construction, not a polynomial pencil or Keller source.
No floating-point eigenvalues and no independent-review claim.
"""
from __future__ import annotations
from collections import defaultdict
import hashlib
import json
from pathlib import Path
from check_parity_spectral import determinant, psd, spectral_at_most_two

Matrix = list[list[int]]
Dart = tuple[int, str, int]


def eye(n: int) -> Matrix:
    return [[int(i == j) for j in range(n)] for i in range(n)]


def transpose(a: Matrix) -> Matrix:
    return [list(row) for row in zip(*a)]


def multiply(a: Matrix, b: Matrix) -> Matrix:
    if not a or not b or len(a[0]) != len(b):
        raise ValueError('incompatible matrices')
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def subtract(a: Matrix, b: Matrix) -> Matrix:
    return [[x - y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def power(a: Matrix, k: int) -> Matrix:
    if k < 0:
        raise ValueError('this checker uses nonnegative powers')
    result, base = eye(len(a)), [row[:] for row in a]
    while k:
        if k & 1:
            result = multiply(result, base)
        k >>= 1
        if k:
            base = multiply(base, base)
    return result


def block(a: Matrix, b: Matrix, c: Matrix, d: Matrix) -> Matrix:
    return [ar + br for ar, br in zip(a, b)] + [cr + dr for cr, dr in zip(c, d)]


def charpoly(a: Matrix) -> list[int]:
    """Faddeev--LeVerrier with exact integer-division checks, descending order."""
    n = len(a)
    b, coefficients = eye(n), [1]
    for k in range(1, n + 1):
        b = multiply(a, b)
        numerator = -sum(b[i][i] for i in range(n))
        if numerator % k:
            raise ArithmeticError('nonintegral characteristic coefficient')
        ck = numerator // k
        coefficients.append(ck)
        for i in range(n):
            b[i][i] += ck
    assert b == [[0] * n for _ in range(n)]
    return coefficients


def ribbon_control(m: Matrix) -> dict[str, object]:
    """Rotation/edge permutations for oriented circle plumbing."""
    intersections = [(i, j, m[i][j]) for i in range(len(m))
                     for j in range(len(m)) if m[i][j]]
    rotation: dict[Dart, Dart] = {}
    reversal: dict[Dart, Dart] = {}
    circle_orders: dict[tuple[str, int], list[int]] = defaultdict(list)
    for e, (i, j, sign) in enumerate(intersections):
        assert sign in (-1, 1)
        around = [(e, 'a', 1), (e, 'b', sign),
                  (e, 'a', -1), (e, 'b', -sign)]
        for dart, nxt in zip(around, around[1:] + around[:1]):
            rotation[dart] = nxt
        circle_orders['a', i].append(e)
        circle_orders['b', j].append(e)
    for (axis, _), order in circle_orders.items():
        for e, nxt in zip(order, order[1:] + order[:1]):
            u, v = (e, axis, 1), (nxt, axis, -1)
            reversal[u], reversal[v] = v, u
    darts = set(rotation)
    assert set(rotation.values()) == darts == set(reversal)
    assert all(reversal[reversal[x]] == x and reversal[x] != x for x in darts)
    # Face permutation: cross an edge, then follow the cyclic vertex order.
    boundary = {x: rotation[reversal[x]] for x in darts}
    cycles = []
    unseen = set(darts)
    while unseen:
        first = min(unseen)
        cycle, v = [], first
        while v not in cycle:
            cycle.append(v)
            unseen.remove(v)
            v = boundary[v]
        assert v == first
        cycles.append(cycle)
    vertices, edges, faces = len(intersections), len(darts) // 2, len(cycles)
    chi = vertices - edges
    twice_genus = 2 - faces - chi
    assert twice_genus % 2 == 0
    assert (vertices, edges, faces, twice_genus // 2) == (6, 12, 2, 3)
    assert sorted(map(len, cycles)) == [10, 14]
    # Connectivity of the circle-intersection graph.
    graph = {('a', i): set() for i in range(3)} | {('b', j): set() for j in range(3)}
    for i, j, _ in intersections:
        graph['a', i].add(('b', j))
        graph['b', j].add(('a', i))
    seen, todo = set(), [('a', 0)]
    while todo:
        u = todo.pop()
        if u not in seen:
            seen.add(u)
            todo.extend(graph[u] - seen)
    assert len(seen) == 6
    return {'intersections': intersections,
            'circle_orders': {f'{axis}{i}': order for (axis, i), order in circle_orders.items()},
            'ribbon_vertices': vertices, 'ribbon_edges': edges,
            'boundary_cycles': cycles, 'boundary_lengths': sorted(map(len, cycles)),
            'genus': twice_genus // 2,
            'boundary_components_before_capping': faces,
            'boundary_components_after_capping_one_disk': faces - 1}


def main() -> None:
    m = [[1, 1, 1], [1, 0, 0], [1, 0, -1]]
    c = [[abs(x) for x in row] for row in m]
    i, z = eye(3), [[0] * 3 for _ in range(3)]
    mt = transpose(m)
    ta = block(i, m, z, i)
    tb = block(i, z, [[-x for x in row] for row in mt], i)
    t = multiply(ta, tb)
    j = block(z, m, [[-x for x in row] for row in mt], z)
    assert determinant(m) == 1 and determinant(c) == -1
    assert determinant(j) == 1
    assert multiply(multiply(transpose(ta), j), ta) == j
    assert multiply(multiply(transpose(tb), j), tb) == j
    assert charpoly(t) == [1, 0, 0, -1, 0, 0, 1]
    assert power(t, 18) == eye(6)
    assert all(power(t, k) != eye(6) for k in (1, 2, 3, 6, 9))
    signed_gram = subtract([[4 * x for x in row] for row in i], multiply(mt, m))
    geometric_gram = subtract([[4 * x for x in row] for row in i],
                              multiply(transpose(c), c))
    minors = [determinant([row[:k] for row in signed_gram[:k]]) for k in (1, 2, 3)]
    assert minors == [1, 2, 3] and psd(signed_gram)
    assert determinant(geometric_gram) == -13
    assert not spectral_at_most_two(c)
    ribbon = ribbon_control(m)
    print(json.dumps({'status': 'PASS',
                      'scope': 'exact surface countercontrol, not a Keller map or independent review',
                      'M': m, 'C': c, 'det_M': determinant(m), 'det_C': determinant(c),
                      'T': t, 'characteristic_polynomial_descending': charpoly(t),
                      'exact_H1_order': 18,
                      'signed_gram_leading_minors': minors,
                      'geometric_gram_determinant': determinant(geometric_gram),
                      'ribbon': ribbon,
                      'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
                     indent=2, sort_keys=True))

if __name__ == '__main__':
    main()
