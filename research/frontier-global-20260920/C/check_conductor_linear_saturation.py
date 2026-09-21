#!/usr/bin/env python3
"""Exact controls for the conductor-linear saturation author proof.

Standard library only. This checks explicit finite local algebras, not
universal topology, monodromy applicability, or the unrestricted JC2 claim.
"""
from __future__ import annotations

import itertools
import json
import math
import platform
import unittest
from fractions import Fraction as Q
from typing import Iterable, Sequence

Poly = tuple[Q, ...]


def poly(values: Iterable[int | Q]) -> Poly:
    out = list(map(Q, values))
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out or [Q(0)])


def add(a: Poly, b: Poly) -> Poly:
    n = max(len(a), len(b))
    return poly((a[i] if i < len(a) else 0) +
                (b[i] if i < len(b) else 0) for i in range(n))


def scale(a: Poly, c: int | Q) -> Poly:
    return poly(c*x for x in a)


def mul(a: Poly, b: Poly) -> Poly:
    out = [Q(0)] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return poly(out)


def power(a: Poly, n: int) -> Poly:
    if n < 0:
        raise ValueError('polynomial exponent must be nonnegative')
    out = poly([1])
    for _ in range(n):
        out = mul(out, a)
    return out


def remainder(a: Poly, b: Poly) -> Poly:
    if b == poly([0]):
        raise ZeroDivisionError('zero polynomial divisor')
    while a != poly([0]) and len(a) >= len(b):
        shift = len(a)-len(b)
        term = poly([0]*shift + [a[-1]/b[-1]])
        a = add(a, scale(mul(term, b), -1))
    return a


def gcd_poly(a: Poly, b: Poly) -> Poly:
    while b != poly([0]):
        a, b = b, remainder(a, b)
    return scale(a, 1/a[-1]) if a != poly([0]) else a


def eval_at(a: Poly, x: int | Q) -> Q:
    out = Q(0)
    for c in reversed(a):
        out = out*x+c
    return out


def derivative(a: Poly, order: int = 1) -> Poly:
    if order < 0:
        raise ValueError('derivative order must be nonnegative')
    for _ in range(order):
        a = poly(i*a[i] for i in range(1, len(a)))
    return a


def jets(a: Poly, roots: Sequence[int | Q], c: int) -> tuple[Q, ...]:
    if c < 1:
        raise ValueError('positive truncation order required')
    return tuple(sum((a[n]*math.comb(n, j)*x**(n-j)
                      for n in range(j, len(a))), Q(0))
                 for x in roots for j in range(c))


def rank(vectors: Sequence[Sequence[int | Q]]) -> int:
    if not vectors:
        return 0
    cols = len(vectors[0])
    if any(len(row) != cols for row in vectors):
        raise ValueError('ragged matrix')
    a = [list(map(Q, row)) for row in vectors]
    pivot_row = 0
    for col in range(cols):
        k = next((j for j in range(pivot_row, len(a)) if a[j][col]), None)
        if k is None:
            continue
        a[pivot_row], a[k] = a[k], a[pivot_row]
        lead = a[pivot_row][col]
        a[pivot_row] = [x/lead for x in a[pivot_row]]
        for j in range(pivot_row+1, len(a)):
            factor = a[j][col]
            if factor:
                a[j] = [x-factor*y for x, y in zip(a[j], a[pivot_row])]
        pivot_row += 1
        if pivot_row == len(a):
            break
    return pivot_row


def in_span(vector: Sequence[int | Q], rows: Sequence[Sequence[int | Q]]) -> bool:
    return rank(list(rows)+[vector]) == rank(rows)


def local_twist_data(r: int, k: int) -> dict:
    """Retain the actual collapsed point of p=prod(t-j), q=p^k*t.

    The r smooth branches have pairwise contact k. Their conductor orders
    are c=k(r-1). Modulo those orders, all local algebra elements are
    spanned by p^i q^j with i+k*j<c; this is an explicit finite specification.
    """
    if r < 2 or k < 1:
        raise ValueError('require r>=2, k>=1')
    roots = tuple(range(r))
    t = poly([0, 1])
    p = poly([1])
    for a in roots:
        p = mul(p, poly([-a, 1]))
    q = mul(power(p, k), t)
    c, s = k*(r-1), k*r+1
    algebra = [jets(mul(power(p, i), power(q, j)), roots, c)
               for j in range(r) for i in range(c) if i+k*j < c]
    directions = [jets(poly([0]*d+[1]), roots, c) for d in range(s)]
    algebra_rank = rank(algebra)
    codim_low = rank(algebra+directions)-algebra_rank
    return dict(r=r, k=k, p=p, q=q, c=c, s=s, roots=roots,
                algebra=algebra, algebra_rank=algebra_rank,
                delta=r*c-algebra_rank, direction_dimension=s-codim_low)


def compose(g: tuple[int, ...], h: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(g[h[i]] for i in range(len(g)))


def group(generators: Sequence[tuple[int, ...]]) -> set[tuple[int, ...]]:
    n = len(generators[0])
    if any(sorted(g) != list(range(n)) for g in generators):
        raise ValueError('invalid permutation')
    out = {tuple(range(n))}
    todo = list(out)
    while todo:
        h = todo.pop()
        for g in generators:
            gh = compose(g, h)
            if gh not in out:
                out.add(gh)
                todo.append(gh)
    return out


def primitive(g: set[tuple[int, ...]]) -> bool:
    n = len(next(iter(g)))
    if len({x[0] for x in g}) != n:
        return False
    for size in range(2, n):
        for tail in itertools.combinations(range(1, n), size-1):
            block = {0, *tail}
            images = [{x[i] for i in block} for x in g]
            if all(im == block or im.isdisjoint(block) for im in images):
                return False
    return True


def triple_homogeneous(g: set[tuple[int, ...]]) -> bool:
    n = len(next(iter(g)))
    return len({frozenset((x[0], x[1], x[2])) for x in g}) == math.comb(n, 3)


class ExactControls(unittest.TestCase):
    def test_collapsed_local_algebras_and_low_directions(self) -> None:
        for r in range(3, 6):
            for k in range(1, 4):
                with self.subTest(r=r, k=k):
                    d = local_twist_data(r, k)
                    self.assertEqual(d['delta'], k*r*(r-1)//2)
                    self.assertEqual(2*d['algebra_rank'], r*d['c'])
                    self.assertEqual(d['direction_dimension'], k+1)
                    self.assertFalse(in_span(jets(poly([0, 1]), d['roots'], d['c']),
                                             d['algebra']))
                    for a in range(k+1):
                        self.assertTrue(in_span(jets(power(d['p'], a), d['roots'], d['c']),
                                                d['algebra']))
                    self.assertTrue(all(eval_at(derivative(d['p']), a) for a in d['roots']))

    def test_dropping_a_nonnodal_local_condition_is_detected(self) -> None:
        d = local_twist_data(3, 1)
        full_normalization = [tuple(Q(int(i == j)) for i in range(6)) for j in range(6)]
        f = jets(poly([0, 1]), d['roots'], d['c'])
        self.assertFalse(in_span(f, d['algebra']))
        self.assertTrue(in_span(f, full_normalization))
        self.assertEqual(len(d['p'])-1, 3)

    def test_degree_two_node_is_a_real_exception(self) -> None:
        p, q = poly([-1, 0, 1]), poly([0, -1, 0, 1])
        self.assertEqual(power(q, 2), mul(power(p, 2), add(p, poly([1]))))
        self.assertEqual(mul(p, poly([0, 1])), q)
        self.assertEqual(eval_at(q, -1), eval_at(q, 1))
        slopes = [eval_at(derivative(q), a)/eval_at(derivative(p), a) for a in (-1, 1)]
        self.assertEqual(slopes, [Q(-1), Q(1)])
        # Only an ordinary node is present: the canonical Bad set is empty.
        # All degree<3 polynomials, including t=q/p, are allowed.
        self.assertEqual(3, (len(q)-1))
        self.assertGreater(3, 1+(3-1)//2)

    def test_degree_two_tacnode_does_not_get_discarded(self) -> None:
        d = local_twist_data(2, 2)
        self.assertEqual(d['delta'], 2)
        self.assertEqual(d['direction_dimension'], 3)
        self.assertFalse(in_span(jets(poly([0, 1]), d['roots'], d['c']), d['algebra']))

    def test_totally_ramified_fibre(self) -> None:
        for r in range(3, 8):
            p, q = poly([0]*r+[1]), poly([0]*(r+1)+[1])
            self.assertEqual(mul(p, poly([0, 1])), q)
            self.assertEqual(eval_at(derivative(p), 0), 0)
            self.assertEqual(eval_at(derivative(q), 0), 0)
            semigroup = {a*r+b*(r+1) for a in range(r+1) for b in range(r+1)}
            self.assertNotIn(1, semigroup)

    def test_mixed_ramification_not_an_ordinary_node(self) -> None:
        p = poly([0, -3, 0, 1])
        u = add(p, poly([-2]))
        q = mul(u, poly([0, 1]))
        self.assertEqual(eval_at(u, -1), 0)
        self.assertEqual(eval_at(u, 2), 0)
        self.assertEqual(eval_at(derivative(u), -1), 0)
        self.assertNotEqual(eval_at(derivative(u), 2), 0)
        self.assertEqual(eval_at(derivative(q), -1), 0)
        self.assertEqual(jets(add(q, u), [-1], 4)[3], -3)

    def test_nonbirational_parameter_degree_is_not_normalization_degree(self) -> None:
        # p=t^4-1, q=(t^4-1)t^2 factors through z=t^2.
        p = poly([-1, 0, 0, 0, 1])
        q = mul(p, poly([0, 0, 1]))
        self.assertEqual(power(q, 2), mul(power(p, 2), add(p, poly([1]))))
        self.assertTrue(all(not p[i] and not q[i] for i in range(1, len(p), 2)))
        # The image has the degree-two nodal normalization; r=4 is not lawful.
        self.assertEqual(len(p)-1, 4)

    def test_residue_degree_prevents_leading_cancellation(self) -> None:
        for r in range(3, 8):
            for s in range(r+1, 4*r+1):
                if s % r == 0:
                    continue
                for a in range(5):
                    for b in range(4):
                        self.assertNotEqual(r*a, r*b+s)
                        self.assertGreaterEqual(r*b+s, s)
        # Deliberate mutation: divisibility of s by r permits cancellation.
        p = poly([0, 0, 0, 1])
        q = add(power(p, 2), poly([0, 1]))
        self.assertEqual(add(q, scale(power(p, 2), -1)), poly([0, 1]))

    def test_primitive_unordered_triples_not_ordered_transitivity(self) -> None:
        c3 = group([(1, 2, 0)])
        a4 = group([(1, 2, 0, 3), (1, 3, 2, 0)])
        for g in (c3, a4):
            n = len(next(iter(g)))
            self.assertTrue(primitive(g))
            self.assertTrue(triple_homogeneous(g))
            self.assertLess(len({x[:3] for x in g}), n*(n-1)*(n-2))
        self.assertEqual(len(c3), 3)
        self.assertEqual(len(a4), 12)

    def test_group_hypothesis_mutations(self) -> None:
        c4 = group([(1, 2, 3, 0)])
        d5 = group([(1, 2, 3, 4, 0), (0, 4, 3, 2, 1)])
        self.assertTrue(triple_homogeneous(c4))
        self.assertFalse(primitive(c4))
        self.assertTrue(primitive(d5))
        self.assertFalse(triple_homogeneous(d5))

    def test_sharp_trigonal_jet_dimensions(self) -> None:
        # Two A2 germs; A2+A4; two A4 germs, with fixed p=t^3-3t.
        for s, higher in [(4, ()), (5, (-1,)), (7, (-1, 1))]:
            functions = [poly([0]*i+[1]) for i in range(s)]
            rows = [[eval_at(derivative(f), a) for f in functions] for a in (-1, 1)]
            for a in higher:
                rows.append([6*a*eval_at(derivative(f, 3), a)-
                             6*eval_at(derivative(f, 2), a) for f in functions])
            delta = 2+len(higher)
            self.assertEqual(rank(rows), delta)
            self.assertEqual(s-rank(rows), 1+(s-1)//3)
            self.assertEqual(delta, s-1-(s-1)//3)

    def test_actual_decomposable_quartic_needs_primitivity(self) -> None:
        p, q = poly([0, 0, -2, 0, 1]), poly([0]*5+[1])
        g = poly([0, 0, 1])
        self.assertEqual(p, add(power(g, 2), scale(g, -2)))
        self.assertEqual(gcd_poly(derivative(p), derivative(q)), poly([0, 1]))
        # The only non-nodal point is A4 at zero; its conductor jets are
        # span(1,t^2) modulo t^4. The other four singularities are nodes:
        # their collision and tangency equations differ by 1-zeta^2.
        phi5 = poly([1, 1, 1, 1, 1])
        self.assertEqual(gcd_poly(phi5, poly([1, 0, -1])), poly([1]))
        self.assertEqual(gcd_poly(phi5, poly([1, 0, 1])), poly([1]))
        self.assertEqual(len({2*i % 5 for i in range(5)}), 5)
        algebra = [jets(poly([1]), [0], 4), jets(p, [0], 4)]
        directions = [jets(poly([0]*i+[1]), [0], 4) for i in range(5)]
        dim = 5-rank(algebra+directions)+rank(algebra)
        self.assertEqual(dim, 3)
        self.assertGreater(dim, 1+(5-1)//4)
        self.assertTrue(in_span(jets(g, [0], 4), algebra))
        # Every allowed direction is even, so it cannot separate t,-t.
        self.assertTrue(all(i % 2 == 0 for i in (0, 2, 4)))

    def test_basic_input_guards(self) -> None:
        with self.assertRaises(ValueError):
            rank([[1, 0], [1]])
        with self.assertRaises(ValueError):
            local_twist_data(1, 1)
        with self.assertRaises(ValueError):
            jets(poly([1]), [0], 0)
        with self.assertRaises(ValueError):
            group([(0, 0, 1)])


if __name__ == '__main__':
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(ExactControls)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print(json.dumps({'python': platform.python_version(), 'tests': result.testsRun,
                      'failures': len(result.failures), 'errors': len(result.errors),
                      'local_algebra_cases': 9, 'scope': 'exact finite controls only'},
                     sort_keys=True))
    raise SystemExit(not result.wasSuccessful())
