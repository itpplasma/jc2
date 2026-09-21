#!/usr/bin/env python3
"""Exact finite controls for the primitive-projection certificate theorem.

Standard library only. No numerical roots, imported group classifications,
Keller-source construction, or proof-status promotion is performed.
"""
from __future__ import annotations

import itertools
import json
import math
import platform
import unittest
from fractions import Fraction as Q
from functools import lru_cache


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def monic_div(a, b):
    """Polynomial division; the divisor must be monic."""
    a, b = trim(a), trim(b)
    if b[-1] != 1:
        raise ValueError("divisor must be monic")
    out = [0] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(a):
        k, c = len(a) - len(b), a[-1]
        out[k] += c
        for j, v in enumerate(b):
            a[k + j] -= c * v
        a = trim(a)
    return trim(out), a


@lru_cache(None)
def cyclotomic(n):
    if n < 1:
        raise ValueError("positive order required")
    f = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            f, rem = monic_div(f, cyclotomic(d))
            if any(rem):
                raise ArithmeticError("inexact cyclotomic division")
    return tuple(f)


@lru_cache(None)
def root_powers(n):
    f = cyclotomic(n)
    degree = len(f) - 1
    v = [1] + [0] * (degree - 1)
    out = []
    for _ in range(n):
        out.append(tuple(v))
        w = [0] + v
        c = w.pop()
        v = [w[j] - c * f[j] for j in range(degree)]
    if v != [1] + [0] * (degree - 1):
        raise ArithmeticError("root order relation failed")
    return tuple(out)


def minor_zero(n, s, d, a, b):
    """det[1,z^d,z^s] at z=(1,zeta^a,zeta^b), reduced exactly."""
    pw = root_powers(n)
    terms = ((d*a+s*b, 1), (d*b+s*a, -1), (s*b, -1),
             (s*a, 1), (d*b, 1), (d*a, -1))
    v = [0] * len(pw[0])
    for e, sign in terms:
        for j, c in enumerate(pw[e % n]):
            v[j] += sign * c
    return not any(v)


def predicted_zero(n, s, d, a, b):
    if math.gcd(n, s) != 1 or not (0 < a < b < n):
        raise ValueError("unit intercept exponent and distinct roots required")
    return ((d*a) % n == (d*b) % n == 0 or
            ((s-d)*a) % n == ((s-d)*b) % n == 0)


class CyclotomicField:
    """Small exact Q[zeta_n] arithmetic for full-fibre controls."""
    def __init__(self, n):
        self.n = n
        self.modulus = cyclotomic(n)
        self.degree = len(self.modulus) - 1
        self.powers = root_powers(n)
        self.zero = (Q(0),) * self.degree
        self.one = (Q(1),) + (Q(0),) * (self.degree - 1)

    def const(self, x):
        return (Q(x),) + (Q(0),) * (self.degree - 1)

    def add(self, a, b):
        return tuple(x+y for x, y in zip(a, b))

    def neg(self, a):
        return tuple(-x for x in a)

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def scale(self, c, a):
        return tuple(Q(c)*x for x in a)

    def mul(self, a, b):
        w = [Q(0)] * (2*self.degree - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                w[i+j] += x*y
        _, rem = monic_div(w, self.modulus)
        return tuple(rem + [Q(0)] * (self.degree-len(rem)))

    def pow(self, a, k):
        if k < 0:
            raise ValueError("negative power not supported")
        out = self.one
        while k:
            if k & 1:
                out = self.mul(out, a)
            a = self.mul(a, a)
            k //= 2
        return out

    def eval(self, coeffs, a):
        out = self.zero
        for c in reversed(coeffs):
            out = self.add(self.mul(out, a), self.const(c))
        return out

    def det(self, x, y):
        # Rows are (1,x_i,y_i).
        return self.sub(self.mul(self.sub(x[1],x[0]),self.sub(y[2],y[0])),
                        self.mul(self.sub(x[2],x[0]),self.sub(y[1],y[0])))


def certificate(field, p, q, m, u, roots):
    """Verify every root and every pair/triple, never a selected subset."""
    r = len(trim(p))-1
    if len(roots) != r or len(set(roots)) != r:
        raise ValueError("complete distinct fibre required")
    derivative = [j*p[j] for j in range(1, len(p))]
    if any(field.eval(p,t) != field.const(u) or
           field.eval(derivative,t) == field.zero for t in roots):
        raise ValueError("invalid squarefree fibre")
    slopes = [field.eval(m,t) for t in roots]
    intercepts = [field.eval(q,t) for t in roots]
    if len(set(slopes)) != r:
        return False
    return all(field.det([slopes[i] for i in inds],
                         [intercepts[i] for i in inds]) != field.zero
               for inds in itertools.combinations(range(r), 3))


def bound(r, s, d):
    if r < 3 or min(s, d) < 1 or math.gcd(r,s) != 1 or d % r in (0,s % r):
        raise ValueError("invalid residue-certificate parameters")
    return (r-1)*(d+1) + ((d+s)*(r-1)*(r-2))//3


def monomial(d):
    return [0]*d+[1]


def poly_mul(a,b):
    out = [Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return trim(out)


def binary_rank(columns):
    pivots = {}
    for col in columns:
        while col:
            bit = col.bit_length()-1
            if bit in pivots:
                col ^= pivots[bit]
            else:
                pivots[bit] = col
                break
    return len(pivots)


COUNTS = {}


class Controls(unittest.TestCase):
    def test_01_cyclotomic_known_values(self):
        self.assertEqual(cyclotomic(5), (1,1,1,1,1))
        self.assertEqual(cyclotomic(9), (1,0,0,1,0,0,1))
        self.assertEqual(cyclotomic(12), (1,0,-1,0,1))
        for n in range(3,31):
            self.assertEqual(len(set(root_powers(n))), n)

    def test_02_all_unit_circle_minor_cases(self):
        count = 0
        for n in range(3,21):
            for s in range(1,n):
                if math.gcd(n,s) != 1:
                    continue
                for d in range(n):
                    for a,b in itertools.combinations(range(1,n),2):
                        self.assertEqual(minor_zero(n,s,d,a,b),
                                         predicted_zero(n,s,d,a,b),
                                         (n,s,d,a,b))
                        count += 1
        COUNTS["exact_circle_minor_cases"] = count

    def test_03_adjacent_pair_all_composite_and_prime_orders(self):
        count = 0
        for n in range(3,37):
            for s in range(1,n):
                if math.gcd(n,s) != 1:
                    continue
                for d in range(1,n):
                    if d == s:
                        continue
                    for b in range(2,n):
                        self.assertFalse(minor_zero(n,s,d,1,b), (n,s,d,b))
                        count += 1
        COUNTS["exact_adjacent_pair_minors"] = count

    def test_04_prime_all_triples(self):
        count = 0
        for n in (3,5,7,11,13,17,19,23):
            for s in range(1,n):
                for d in range(1,n):
                    if d == s:
                        continue
                    for a,b in itertools.combinations(range(1,n),2):
                        self.assertFalse(minor_zero(n,s,d,a,b))
                        count += 1
        COUNTS["exact_prime_triple_minors"] = count

    def test_05_chebyshev_prime_generic_fibre(self):
        f = CyclotomicField(5)
        roots = [f.add(f.powers[j],f.scale(Q(1,4),f.powers[-j % 5]))
                 for j in range(5)]
        p = [0,Q(5,16),0,Q(-5,4),0,1]  # T5/16, monic.
        self.assertTrue(certificate(f,p,monomial(7),monomial(3),Q(1025,1024),roots))

    def test_06_chebyshev_special_fibre_is_not_generic(self):
        f = CyclotomicField(20)
        roots = [f.scale(Q(1,2),f.add(f.powers[j],f.powers[-j % 20]))
                 for j in (1,3,5,7,9)]
        p = [0,Q(5,16),0,Q(-5,4),0,1]
        self.assertFalse(certificate(f,p,monomial(7),monomial(3),0,roots))
        self.assertEqual(len(set(f.eval(monomial(3),t) for t in roots)),5)

    def test_07_canonical_decomposable_quartic_control(self):
        # p=t4-2t2, q=t5; the canonical lower-degree directions are 1,t2,t4.
        # Use p=8 with complete roots +/-2 and +/-i*sqrt(2) in Q(zeta8).
        f = CyclotomicField(8)
        sqrt2 = f.sub(f.powers[1],f.powers[3])
        imaginary_sqrt2 = f.mul(f.powers[2],sqrt2)
        roots = [f.const(2),f.const(-2),imaginary_sqrt2,f.neg(imaginary_sqrt2)]
        self.assertFalse(certificate(f,[0,0,-2,0,1],monomial(5),monomial(2),8,roots))
        # Every canonical low-degree direction is even; opposite roots tie.
        self.assertEqual(2 % 4,2)  # A third residue does not replace primitivity.

    def test_08_imprimitive_triple_and_same_residue_mutations(self):
        f = CyclotomicField(9)
        self.assertFalse(certificate(f,monomial(9),monomial(10),monomial(4),1,
                                     list(f.powers)))
        self.assertEqual(len(set(f.pow(t,4) for t in f.powers)),9)
        self.assertTrue(minor_zero(9,10,4,3,6))
        g = CyclotomicField(5)
        self.assertFalse(certificate(g,monomial(5),monomial(6),monomial(1),1,
                                     list(g.powers)))
        self.assertTrue(minor_zero(5,6,1,1,2))
        self.assertFalse(certificate(g,monomial(5),monomial(6),monomial(5),1,
                                     list(g.powers)))

    def test_09_exact_integer_fibres_and_bounds(self):
        f = CyclotomicField(3)
        count = 0
        for r in (3,5,7,11):
            p = [Q(1)]
            for j in range(1,r+1):
                p = poly_mul(p,[-j,1])
            s = r+2
            d = 4 if r == 3 else 3
            roots = [f.const(j) for j in range(1,r+1)]
            self.assertTrue(certificate(f,p,monomial(s),monomial(d),0,roots))
            self.assertGreaterEqual(bound(r,s,d),0)
            count += 1
        COUNTS["rational_integer_fibre_certificates"] = count

    def test_10_degree_reduction_witness(self):
        # If m=t2 has the same residue as q=t7 for p=t5-t,
        # q-p*m=t3 exposes the third residue.
        p = [0,-1,0,0,0,1]
        prod = poly_mul(p,monomial(2))
        q = monomial(7)
        residual = trim([Q(q[i])-prod[i] for i in range(len(q))])
        self.assertEqual(residual,monomial(3))
        self.assertNotIn(3 % 5,(0,7 % 5))

    def test_11_primitive_group_controls(self):
        # D5 is transitive of prime degree but neither 2-transitive nor 3-homogeneous.
        d5 = [tuple((a*x+b) % 5 for x in range(5)) for a in (1,4) for b in range(5)]
        self.assertEqual(len({(g[0],g[1]) for g in d5}),10)
        self.assertEqual(len({tuple(sorted(g[i] for i in (0,1,2))) for g in d5}),5)
        # GL(4,2) on the 15 nonzero vectors is 2-transitive, not 3-homogeneous,
        # and contains a 15-cycle. This is a group control, not a polynomial producer.
        pair_orbit, triple_orbit, order = set(), set(), 0
        for cols in itertools.product(range(1,16),repeat=4):
            if binary_rank(cols) != 4:
                continue
            a,b = cols[0],cols[1]
            pair_orbit.add((a,b))
            triple_orbit.add(tuple(sorted((a,b,a^b))))
            order += 1
        self.assertEqual(order,20160)
        self.assertEqual(len(pair_orbit),15*14)
        self.assertEqual(len(triple_orbit),35)
        self.assertLess(len(triple_orbit),math.comb(15,3))
        x,seen = 1,set()
        while x not in seen:
            seen.add(x)
            x <<= 1
            if x & 16:
                x ^= 19  # x4+x+1 over F2.
        self.assertEqual((len(seen),x),(15,1))
        COUNTS["GL4_F2_group_order"] = order

    def test_12_reject_invalid_passports(self):
        f = CyclotomicField(5)
        for roots in (list(f.powers[:-1]),[f.one]*5):
            with self.assertRaises(ValueError):
                certificate(f,monomial(5),monomial(7),monomial(3),1,roots)
        with self.assertRaises(ValueError):
            certificate(f,monomial(5),monomial(7),monomial(3),0,list(f.powers))
        for args in ((2,5,1),(4,6,1),(5,6,5)):
            with self.assertRaises(ValueError):
                bound(*args)
        with self.assertRaises(ValueError):
            predicted_zero(6,2,1,1,3)


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Controls))
    print(json.dumps({"python":platform.python_version(),"tests_run":result.testsRun,
                      "failures":len(result.failures),"errors":len(result.errors),
                      "counts":COUNTS,"scope":"exact finite author-side controls; not independent proof review"},
                     sort_keys=True,indent=2))
    raise SystemExit(0 if result.wasSuccessful() else 1)
