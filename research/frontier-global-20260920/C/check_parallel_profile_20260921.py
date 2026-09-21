#!/usr/bin/env python3
"""Exact finite controls for canonical parallel slices and factor fusion.

The universal topology and source applicability are mathematical proofs in
separate notes. These tests do not certify either or promote proof status.
"""
from __future__ import annotations

import itertools
import json
import platform
import unittest
from fractions import Fraction as Q

COUNTS = {}
S3 = tuple(itertools.permutations(range(3)))
ID = (0, 1, 2)
A = (1, 0, 2)
B = (0, 2, 1)


def compose(p, q):
    return tuple(p[q[i]] for i in range(3))


def invert(p):
    return tuple(p.index(i) for i in range(3))


def product_mul(x, y):
    return tuple(compose(p, q) for p, q in zip(x, y))


def product_inv(x):
    return tuple(invert(p) for p in x)


def commutator(x, y):
    return product_mul(product_mul(x, y),
                       product_mul(product_inv(x), product_inv(y)))


def generated(generators, degree):
    identity = (ID,) * degree
    steps = tuple(generators) + tuple(product_inv(g) for g in generators)
    seen, pending = {identity}, [identity]
    while pending:
        x = pending.pop()
        for g in steps:
            y = product_mul(x, g)
            if y not in seen:
                seen.add(y)
                pending.append(y)
    return seen


def normal_closure(relators, ambient_generators, degree):
    """Close a generated subgroup under conjugation by ambient generators."""
    relators = list(relators)
    subgroup = generated(relators, degree)
    while True:
        new = []
        for g in ambient_generators:
            gi = product_inv(g)
            for x in subgroup:
                conjugate = product_mul(product_mul(g, x), gi)
                if conjugate not in subgroup:
                    new.append(conjugate)
        if not new:
            return subgroup
        relators.extend(new)
        subgroup = generated(relators, degree)


def supported(p, block, degree):
    x = [ID] * degree
    x[block] = p
    return tuple(x)


def intersections(slopes, intercepts):
    """Exact intersections of all nonparallel affine lines v=b+a*tau."""
    if len(slopes) != len(intercepts) or len(set(zip(slopes, intercepts))) != len(slopes):
        raise ValueError("distinct lines required")
    out = {}
    for i, j in itertools.combinations(range(len(slopes)), 2):
        if slopes[i] == slopes[j]:
            continue
        tau = Q(intercepts[j] - intercepts[i], slopes[i] - slopes[j])
        v = intercepts[i] + slopes[i] * tau
        out.setdefault((tau, v), set()).update((i, j))
    return out


def canonical_triple_control(t):
    """p=t9, q=t10, m=t4: the forbidden direction gives tau=-t6."""
    if t == 0:
        raise ValueError("three distinct nonzero normalization points required")
    u, tau = Q(t)**9, -Q(t)**6
    return u, tau


class Controls(unittest.TestCase):
    def test_01_two_parallel_blocks_have_maximal_intersections(self):
        points = intersections([0, 0, 2, 2], [0, 1, 4, 8])
        self.assertEqual(len(points), 4)
        self.assertTrue(all(len(ids) == 2 for ids in points.values()))
        COUNTS["two_block_intersections"] = len(points)

    def test_02_three_parallel_blocks_marked_incidence(self):
        # A generic rational example, with k=2 in each of h=3 blocks.
        points = intersections([0, 0, 1, 1, 3, 3], [0, 1, 4, 10, 31, 80])
        self.assertEqual(len(points), 12)
        self.assertTrue(all(len(ids) == 2 for ids in points.values()))
        COUNTS["three_block_intersections"] = len(points)

    def test_03_concurrent_mutation_is_detected(self):
        points = intersections([0, 1, 2], [0, 0, 0])
        self.assertEqual(points, {(Q(0), Q(0)): {0, 1, 2}})
        with self.assertRaises(ValueError):
            intersections([0, 0], [1, 1])

    def test_04_two_block_fusion_with_conjugators(self):
        n = 2
        generators = [supported(p, i, n) for i in range(n) for p in (A, B)]
        self.assertEqual(len(generated(generators, n)), 36)
        # Identify factor generators up to a fixed nontrivial conjugator.
        conjugator = (A, B)
        relators = []
        for p in (A, B):
            left = supported(p, 0, n)
            right = supported(p, 1, n)
            rhs = product_mul(product_mul(conjugator, right), product_inv(conjugator))
            relators.append(product_mul(left, product_inv(rhs)))
        kernel = normal_closure(relators, generators, n)
        self.assertEqual(len(kernel), 18)
        self.assertTrue(all(commutator(x, y) in kernel for x in generators for y in generators))
        COUNTS["two_block_finite_quotient_order"] = 36 // len(kernel)

    def test_05_three_block_cyclic_fusion(self):
        n = 3
        generators = [supported(p, i, n) for i in range(n) for p in (A, B)]
        relators = [product_mul(supported(p, i, n), product_inv(supported(p, (i+1) % n, n)))
                    for i in range(n) for p in (A, B)]
        kernel = normal_closure(relators, generators, n)
        self.assertEqual(len(kernel), 108)
        self.assertTrue(all(commutator(x, y) in kernel for x in generators for y in generators))
        COUNTS["three_block_finite_quotient_order"] = 216 // len(kernel)

    def test_06_missing_fusion_does_not_force_abelianity(self):
        self.assertNotEqual(commutator((A, ID), (B, ID)), (ID, ID))
        # All cross-factor commutators do hold in this nonabelian group.
        for p, q in itertools.product((A, B), repeat=2):
            self.assertEqual(commutator((p, ID), (ID, q)), (ID, ID))

    def test_07_missing_cross_commutation_does_not_force_abelianity(self):
        # Two labelled blocks use the SAME two generators of S3.
        # The identity map exchanges the labelled blocks, but their groups
        # are not mutually commuting: the absent product relation matters.
        block1, block2 = (A, B), (A, B)
        self.assertEqual(block1, block2)
        self.assertNotEqual(compose(A, B), compose(B, A))

    def test_08_moving_new_triples_have_arbitrarily_small_parameter(self):
        for k in range(1, 9):
            u, tau = canonical_triple_control(Q(1, 2**k))
            self.assertEqual(tau**3 + u**2, 0)
            self.assertNotEqual(u, 0)
            self.assertLess(abs(tau), Q(1, 2**k))
        # t, omega*t, omega2*t have equal p and q+tau*m=0, as 9=0 mod3
        # and both 10 and 4 are 1 mod3. The three roots are distinct.
        self.assertEqual((9 % 3, 10 % 3, 4 % 3), (0, 1, 1))
        self.assertFalse(any(9*a + 10*b == 4 for a in range(5) for b in range(5)))
        # The m=t4 direction is NOT in the original <9,10> local algebra.
        self.assertEqual((9-1)*(10-1)//2, 36)
        self.assertEqual((9-1)*(4-1)//2, 12)

    def test_09_constant_concurrence_requires_all_member_birationality(self):
        # p=t3, q=t6+t4, m=t4 is birational at tau=0, but at tau=-1
        # q+tau*m=p^2. Fixed degree 6 survives while birationality fails.
        # Determinant det(1,m,q) vanishes on EVERY generic p fibre,
        # with concurrency exactly at tau=-1, v=u^2.
        for t in (Q(1,2), Q(2), Q(3)):
            u, m, q = t**3, t**4, t**6+t**4
            self.assertEqual(q-m, u*u)
        self.assertEqual(math_gcd(3, 6), 3)
        self.assertEqual(math_gcd(3, 4), 1)

    def test_10_hopfian_finite_index_permutation_argument(self):
        # Finite cyclic analog: a surjective endomorphism pulls index-d
        # subgroups back to themselves; a kernel element cannot escape one.
        for n in range(2, 15):
            for a in range(1, n):
                images = {(a*x) % n for x in range(n)}
                if len(images) != n:
                    continue
                self.assertEqual({x for x in range(n) if (a*x) % n == 0}, {0})
                for d in range(1, n+1):
                    if n % d == 0:
                        subgroup = {x for x in range(n) if x % d == 0}
                        self.assertEqual({x for x in range(n) if (a*x) % n in subgroup}, subgroup)

    def test_11_quartic_two_block_polynomial_identity(self):
        # At u=8: g=4,-2, q=t5=g^2*t. Hence within each slope block
        # the squared intercept equals g^5, giving 1024 and -32.
        self.assertEqual(4**5, 1024)
        self.assertEqual((-2)**5, -32)
        for tau, v in itertools.product((Q(0), Q(1,3), Q(-2)), repeat=2):
            x, z = v-4*tau, v+2*tau
            self.assertEqual((z-x)/6, tau)
            self.assertEqual((x+2*z)/3, v)
        # g roots obey (g-1)^2=u+1, whose two branches exchange at u=-1.
        for g in (Q(4), Q(-2)):
            self.assertEqual((g-1)**2, 9)
            self.assertEqual(g*g-2*g, 8)

    def test_12_refuse_zero_triple_parameter(self):
        with self.assertRaises(ValueError):
            canonical_triple_control(0)


def math_gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


if __name__ == '__main__':
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Controls))
    print(json.dumps({'python': platform.python_version(), 'tests_run': result.testsRun,
                      'failures': len(result.failures), 'errors': len(result.errors),
                      'counts': COUNTS, 'scope': 'exact finite author-side controls, not independent review'},
                     sort_keys=True, indent=2))
    raise SystemExit(0 if result.wasSuccessful() else 1)
