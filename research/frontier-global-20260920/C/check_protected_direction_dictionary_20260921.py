#!/usr/bin/env python3
"""Exact controls for the protected-direction dictionary; not a universal proof.

The independent monomial oracle uses the literal numerical semigroup of
C[[w^(s-n),w^s]], rather than the dictionary construction. Nonmonomial
controls use the separately authored conductor-jet membership implementation.
"""
from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path
import unittest

import sympy as S

T, W = S.symbols("t w")
SPEC = importlib.util.spec_from_file_location(
    "original_protected_checker",
    Path(__file__).with_name("check_infinity_protected_20260921.py"),
)
assert SPEC is not None and SPEC.loader is not None
OLD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(OLD)
COUNTS: dict[str, int] = {}


def dictionary(p: S.Expr, q: S.Expr) -> list[S.Expr]:
    n, s = int(S.degree(p, T)), int(S.degree(q, T))
    if not (1 <= n < s):
        raise ValueError("expected 1 <= deg p < deg q")
    k = (s - 1) // (s - n)
    result = []
    for j in range(1, k + 1):
        h, remainder = S.div(p**j, q**(j-1), T)
        if remainder != 0:
            assert S.degree(remainder, T) < S.degree(q**(j-1), T)
        assert S.degree(h, T) == s-j*(s-n) > 0
        result.append(S.expand(h))
    return result


def monomial_oracle(n: int, s: int) -> set[int]:
    """Exact allowed degrees from membership in the ORIGINAL monomial ring."""
    a = s-n
    return {
        j for j in range(s)
        if any(a*x+s*y == s-j
               for x in range(s//a+1) for y in range(2))
    }


def span_of_polynomials(polys: list[S.Expr], degree: int) -> S.Matrix:
    return S.Matrix.hstack(*[
        S.Matrix([S.expand(p).coeff(T, j) for j in range(degree)])
        for p in polys
    ])


class ExactControls(unittest.TestCase):
    def test_01_literal_monomial_oracle(self):
        count = 0
        for n in range(1, 10):
            for s in range(n+1, 3*n+4):
                if math.gcd(n, s) != 1:
                    continue  # These controls must be birational.
                hs = dictionary(T**n, T**s)
                degrees = {0} | {int(S.degree(h, T)) for h in hs}
                self.assertEqual(degrees, monomial_oracle(n, s))
                count += 1
        COUNTS["monomial_pairs"] = count

    def test_02_boundary_X_squared_is_the_Z_jet(self):
        p, q = T**2, T**4+T
        x, z = (p/q).subs(T, 1/W), (1/q).subs(T, 1/W)
        self.assertEqual(S.series(x*x-z, W, 0, 5).removeO(), 0)
        self.assertEqual(S.cancel(x*x-z + W**7/(1+W**3)**2), 0)
        self.assertEqual(dictionary(p, q), [p])
        self.assertEqual(q-p*p, T)  # Explicit birational recovery.

    def test_03_boundary_actual_ring_not_just_orders(self):
        # ord X=2 and ord(X^2-Z)=7 prove type (2,7), conductor 6,
        # by the even/odd normal form used in the reviewed controls.
        p, q = T**2, T**4+T
        constraints = OLD.infinity_constraints(p, q, 6)
        self.assertTrue(OLD.same_span(
            constraints.nullspace(),
            [OLD.coefficients(m, 4) for m in [S.Integer(1), p]],
        ))
        self.assertFalse(OLD.accepted(constraints, T))

    def test_04_positive_boundary_is_strict(self):
        p, q = T**2, T**3+T
        hs = dictionary(p, q)
        self.assertEqual(hs, [T**2, T])
        # The infinity parameter X has order 1: A_inf=C[[w]].
        self.assertEqual(OLD.order((p/q).subs(T, 1/W)), 1)
        self.assertEqual(span_of_polynomials([S.Integer(1)]+hs, 3).rank(), 3)

    def test_05_noncoprime_positive_candidate(self):
        p, q = T**4+T, T**6+T**5
        hs = dictionary(p, q)
        self.assertEqual(hs, [p, T**2-T+1])
        constraints = OLD.infinity_constraints(p, q, 6)
        self.assertTrue(OLD.accepted(constraints, hs[1]))
        self.assertTrue(OLD.same_span(
            constraints.nullspace(),
            [OLD.coefficients(m, 6) for m in [S.Integer(1)]+hs],
        ))

    def test_06_noncoprime_rigid_candidate(self):
        p, q = T**4+T, T**6+S.Rational(3, 2)*T**3
        hs = dictionary(p, q)
        self.assertEqual(hs, [p, T**2])
        constraints = OLD.infinity_constraints(p, q, 14)
        self.assertFalse(OLD.accepted(constraints, hs[1]))
        self.assertTrue(OLD.same_span(
            constraints.nullspace(),
            [OLD.coefficients(m, 6) for m in [S.Integer(1), p]],
        ))

    def test_07_short_jet_mutation_is_rejected(self):
        p, q = T**4+T, T**6+S.Rational(3, 2)*T**3
        self.assertTrue(OLD.accepted(OLD.infinity_constraints(p, q, 7), T**2))
        self.assertFalse(OLD.accepted(OLD.infinity_constraints(p, q, 14), T**2))

    def test_08_inclusive_K_mutation_adds_no_direction(self):
        p, q = T**2, T**4+T
        wrong_extra, _ = S.div(p*p, q, T)
        self.assertEqual(wrong_extra, 1)
        self.assertEqual(span_of_polynomials(
            [S.Integer(1), p, wrong_extra], 4).rank(), 2)
        self.assertEqual(S.div(T**4, T**5+T, T)[0], 0)
        COUNTS["deliberate_mutations"] = 2

    def test_09_multiplier_independence(self):
        count = 0
        for r in range(1, 12):
            for s0 in range(r+1, 3*r+2):
                if math.gcd(r, s0) != 1:
                    continue
                reduced_k = (s0-1)//(s0-r)
                for multiplier in [1, 2, 3, 7, 31]:
                    n, s = multiplier*r, multiplier*s0
                    self.assertEqual((s-1)//(s-n), reduced_k)
                    count += 1
        COUNTS["multiplier_checks"] = count

    def test_10_unbounded_nodal_control_identities(self):
        u, v = S.symbols("u v")
        for k in range(2, 9):
            p, q = T**2, T**(2*k+1)+T
            f = v*v-u*(u**k+1)**2
            self.assertEqual(S.expand(f.subs({u:p, v:q})), 0)
            self.assertEqual(S.cancel(q/(p**k+1)), T)
            self.assertEqual(S.gcd(u**k+1, k*u**(k-1)), 1)
            self.assertEqual(S.diff(f, u).subs({u:0, v:0}), -1)
            self.assertEqual(dictionary(p, q), [p])
        COUNTS["nodal_identity_parameters"] = 7


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(ExactControls)
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    print(json.dumps({"passed": result.wasSuccessful(),
                      "tests": result.testsRun, "controls": COUNTS}, sort_keys=True))
    raise SystemExit(0 if result.wasSuccessful() else 1)
