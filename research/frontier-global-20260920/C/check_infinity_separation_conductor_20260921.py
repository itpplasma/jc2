#!/usr/bin/env python3
"""Exact controls for infinity-separation families.

The Laurent oracle uses formal residues. The independent finite-delta oracle
uses the polynomial inclusion matrix C[p,q] -> C[t] over C[p]. Topological
assertions remain proof obligations in the companion note.
"""
from __future__ import annotations

import json
import math
import unittest

import sympy as S

T, U, V = S.symbols("t u v")
COUNTS: dict[str, int] = {}


def laurent_monomial(n: int, lower: int, j: int, k: int) -> S.Expr:
    """[z^k] tau(z)^j for p=t^n+t^lower, p(tau)=z^n, k!=0.

    Formal residue/change of variables gives (j/k) times the coefficient of
    w^(j-k) in (1+w^(n-lower))^(-k/n). The k=0 case is never needed in a
    root-of-unity separation condition.
    """
    if k == 0:
        raise ValueError("separation conditions do not require k=0")
    if j == 0 or j < k or (j-k) % (n-lower):
        return S.Integer(0)
    return S.Rational(j, k)*S.binomial(S.Rational(-k, n), (j-k)//(n-lower))


def coefficient(n: int, lower: int, f: S.Expr, k: int) -> S.Expr:
    poly = S.Poly(f, T)
    return S.simplify(sum(c*laurent_monomial(n, lower, j[0], k)
                          for j, c in poly.terms()))


def profile(n: int, lower: int, q: S.Expr, cutoff: int = -20) -> dict[int, int]:
    s = int(S.degree(q, T))
    ans = {}
    for d in S.divisors(n):
        if d == 1:
            continue
        for k in range(s, cutoff-1, -1):
            if k % d and coefficient(n, lower, q, k) != 0:
                ans[int(d)] = k
                break
        else:
            raise ValueError("no certified separation found before cutoff")
    return ans


def direction_matrix(n: int, lower: int, s: int, orders: dict[int, int],
                     drop_negative: bool = False) -> S.Matrix:
    exponents = sorted({k for d, e in orders.items()
                        for k in range(e, s) if k % d})
    if drop_negative:
        exponents = [k for k in exponents if k > 0]
    return S.Matrix([[laurent_monomial(n, lower, j, k) for j in range(s)]
                     for k in exponents]) if exponents else S.zeros(0, s)


def vector(f: S.Expr, size: int) -> S.Matrix:
    return S.Matrix([S.expand(f).coeff(T, j) for j in range(size)])


def same_kernel(matrix: S.Matrix, polynomials: list[S.Expr]) -> bool:
    basis = S.Matrix.hstack(*[vector(f, matrix.cols) for f in polynomials])
    return (basis.rank() == matrix.cols-matrix.rank()
            and matrix*basis == S.zeros(matrix.rows, basis.cols))


def index_determinant(p: S.Expr, q: S.Expr) -> S.Expr:
    n = int(S.degree(p, T))
    columns = []
    for j in range(n):
        rem = S.rem(q**j, p-U, T)
        columns.append(S.Matrix([rem.coeff(T, i) for i in range(n)]))
    return S.factor(S.Matrix.hstack(*columns).det(method="domain-ge"))


class ExactControls(unittest.TestCase):
    def test_01_residue_coefficients_preserve_p_exactly(self):
        for n, lower in [(3, 1), (4, 1), (4, 2), (6, 1)]:
            p = T**n+T**lower
            for k in range(-12, n+1):
                if k:
                    self.assertEqual(coefficient(n, lower, p, k), int(k == n))

    def test_02_deepest_negative_orders(self):
        p = T**4+T
        q6 = T**6+S.Rational(3, 2)*T**3
        q10 = T**10+S.Rational(5, 2)*T**7+S.Rational(15, 8)*T**4+S.Rational(5, 16)*T
        self.assertEqual(profile(4, 1, q6), {2:-3, 4:6})
        self.assertEqual(profile(4, 1, q10), {2:-5, 4:10})
        self.assertTrue(same_kernel(direction_matrix(4, 1, 6, profile(4, 1, q6)),
                                    [S.Integer(1), p]))
        self.assertTrue(same_kernel(direction_matrix(4, 1, 10, profile(4, 1, q10)),
                                    [S.Integer(1), p, p*p]))

    def test_03_negative_tail_mutation_fails(self):
        q = T**6+S.Rational(3, 2)*T**3
        orders = profile(4, 1, q)
        correct = direction_matrix(4, 1, 6, orders)
        wrong = direction_matrix(4, 1, 6, orders, drop_negative=True)
        m = vector(T*T, 6)
        self.assertNotEqual(correct*m, S.zeros(correct.rows, 1))
        self.assertEqual(wrong*m, S.zeros(wrong.rows, 1))
        COUNTS["negative_tail_mutations"] = 1

    def test_04_generic_noncoprime_space_is_large(self):
        q = T**10+T**9
        orders = profile(4, 1, q)
        self.assertEqual(orders, {2:9, 4:10})
        matrix = direction_matrix(4, 1, 10, orders)
        self.assertTrue(same_kernel(matrix, [T**j for j in range(9)]))
        self.assertEqual(matrix.rank(), 1)

    def test_05_independent_index_oracle(self):
        cases = [
            (4, 1, T**6+S.Rational(3, 2)*T**3),
            (4, 1, T**10+S.Rational(5, 2)*T**7+S.Rational(15, 8)*T**4+S.Rational(5, 16)*T),
            (4, 1, T**10+T**9),
            (4, 2, T**10+T**9+T*T),
        ]
        for n, lower, q in cases:
            orders = profile(n, lower, q)
            discriminant_degree = sum(S.totient(d)*e for d, e in orders.items())
            actual_index = index_determinant(T**n+T**lower, q)
            self.assertEqual(2*S.degree(actual_index, U), discriminant_degree-n+1)
        COUNTS["independent_index_comparisons"] = len(cases)

    def test_06_trace_discriminant_identity(self):
        p, q = T**4+T, T**6+S.Rational(3, 2)*T**3
        minimum = S.resultant(p-U, V-q, T)
        disc_a = S.discriminant(minimum, V)
        disc_b = S.discriminant(p-U, T)
        determinant = index_determinant(p, q)
        self.assertEqual(S.expand(disc_a-determinant**2*disc_b), 0)

    def test_07_literal_nonnodal_calibration(self):
        x, y = S.symbols("x y")
        p = lambda z:z**4+z**2
        q = lambda z:z**10+z**9+z**2
        self.assertEqual(S.gcd(S.diff(p(x), x), S.diff(q(x), x)), x)
        c = x*x+y*y+1
        d = S.div(q(x)-q(y), x-y, x)[0]
        jac = S.diff(p(x), x)*S.diff(q(y), y)-S.diff(q(x), x)*S.diff(p(y), y)
        self.assertEqual(list(S.groebner([c, d, x-y], y, x)), [1])
        self.assertEqual(list(S.groebner([c, d, jac], y, x)), [1])
        self.assertEqual(S.expand(q(x)-q(-x)), 2*x**9)
        self.assertEqual(q(S.I), -2+S.I)
        self.assertEqual(q(-S.I), -2-S.I)
        COUNTS["exact_unit_ideal_checks"] = 2

    def test_08_calibration_local_membership_and_index(self):
        p, q = T**4+T*T, T**10+T**9+T*T
        approximation = p-p*p+2*p**3-5*p**4
        # The remainder has order 10, above the cusp conductor 8.
        remainder = S.Poly(S.expand(T*T-approximation), T)
        self.assertEqual(min(k[0] for k, _ in remainder.terms()), 10)
        expected = U**4*(U+1)**2*(4*U**7+60*U**6+324*U**5+852*U**4
                                +1088*U**3+704*U**2+220*U+25)
        self.assertEqual(S.expand(index_determinant(p, q)-expected), 0)
        self.assertLess(4, 10-2-(10-1)//4)

    def test_09_direction_members_preserve_the_index(self):
        p = T**4+T*T
        for lam in [-3, -1, 0, 2, 7]:
            q = T**10+T**9+(1+lam)*T*T
            self.assertEqual(profile(4, 2, q), {2:9, 4:10})
            self.assertEqual(S.degree(index_determinant(p, q), U), 13)
        COUNTS["all_parameter_theorem_calibrations"] = 5

    def test_10_coprime_profile_has_no_infinity_constraint(self):
        count = 0
        for n in range(2, 7):
            for s in range(n+1, 3*n+1):
                if math.gcd(n, s) != 1:
                    continue
                orders = {int(d):s for d in S.divisors(n) if d > 1}
                self.assertEqual(direction_matrix(n, 1, s, orders).rows, 0)
                count += 1
        COUNTS["coprime_specializations"] = count


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=1).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(ExactControls))
    print(json.dumps({"passed": result.wasSuccessful(), "tests": result.testsRun,
                      "controls": COUNTS}, sort_keys=True))
    raise SystemExit(0 if result.wasSuccessful() else 1)
