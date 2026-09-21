#!/usr/bin/env python3
"""Exact algebraic certificates for INFINITY-CORE/proof.md.

This checks finite rational polynomial identities and Sturm certificates.
It does not certify the based topology, a Keller realization, or universal
special-infinity coverage. See check-spec.md for the specification boundary.
Run: python3 check_six_sheet_core.py
"""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path
import unittest

import sympy as S

T, U, W = S.symbols("t u w")
R = S.Rational
P0 = T**6 + T**4
Q0 = T**9 + R(3, 2)*T**7 + R(3, 8)*T**5 - R(19, 64)*T**3 - R(3, 32)*T
P = T**4 - T**6
H = T**9 - R(3, 2)*T**7 + R(3, 8)*T**5 + R(19, 64)*T**3 - R(3, 32)*T
F = 64*W**4 - 96*W**3 + 24*W**2 + 19*W - 6
J = 2304*W**4 - 1536*W**3 - 944*W**2 + 576*W + 225
STURM_F = [F, 256*W**3-288*W**2+48*W+19,
           32*W**2-40*W+9, -8*W-5, S.Integer(-1)]
STURM_J = [J, 288*W**3-144*W**2-59*W+18,
           1992*W**2-1060*W-747, -11257*W-4482, S.Integer(1)]


def equal(a: S.Expr, b: S.Expr) -> bool:
    return S.cancel(a-b) == 0


def positive_rational_ratio(a: S.Expr, b: S.Expr) -> bool:
    if b == 0:
        return False
    ratio = S.cancel(a/b)
    return bool(ratio.is_Rational and ratio > 0)


def verify_sturm(sequence: list[S.Expr], polynomial: S.Expr) -> bool:
    """Verify the literal signed Euclidean remainders, not guessed signs."""
    if len(sequence) < 2 or not equal(sequence[0], polynomial):
        return False
    if not positive_rational_ratio(sequence[1], S.diff(polynomial, W)):
        return False
    for a, b, c in zip(sequence, sequence[1:], sequence[2:]):
        remainder = S.rem(a, b, W)
        if not positive_rational_ratio(c, -remainder):
            return False
    return S.degree(sequence[-1], W) == 0 and sequence[-1] != 0


def variations(sequence: list[S.Expr], endpoint: S.Expr) -> int:
    signs = []
    for f in sequence:
        value = S.Poly(f, W).LC() if endpoint == S.oo else f.subs(W, endpoint)
        sign = S.sign(value)
        if sign not in (-1, 0, 1):
            raise ValueError("an exact real sign was not determined")
        if sign:
            signs.append(int(sign))
    return sum(a != b for a, b in zip(signs, signs[1:]))


def divided_difference(f: S.Expr) -> S.Expr:
    quotient, remainder = S.div(f-f.subs(T, U), T-U, U)
    if remainder != 0:
        raise ValueError("division by t-u was not exact")
    return quotient


def positive_binomial_part(exponent: S.Rational) -> S.Expr:
    """Positive t-part of (t^6+t^4)^exponent on the monic infinity branch."""
    leading = 6*exponent
    if not leading.is_Integer or leading <= 0:
        raise ValueError("expected positive integer leading degree")
    return S.expand(sum(S.binomial(exponent, j)*T**(int(leading)-2*j)
                        for j in range((int(leading)+1)//2)))


class SixSheetCertificates(unittest.TestCase):
    def test_01_literal_source_preserving_coordinate_change(self):
        self.assertEqual(S.expand(P0.subs(T, S.I*T)), P)
        self.assertEqual(S.expand(Q0.subs(T, S.I*T)/S.I), H)
        self.assertEqual((S.degree(P0, T), S.degree(Q0, T)), (6, 9))
        self.assertEqual(S.gcd(6, 9), 3)
        self.assertEqual(S.expand(64*H-T*F.subs(W, T*T)), 0)

    def test_02_deepest_positive_part_on_actual_six_sheets(self):
        self.assertEqual(positive_binomial_part(R(1, 2)), T**3+T/2)
        self.assertEqual(S.expand(positive_binomial_part(R(3, 2))
                                 - R(15, 64)*positive_binomial_part(R(1, 2))), Q0)
        # First discarded coefficient, independently read from the binomial formula.
        self.assertEqual(S.binomial(R(3, 2), 5)
                         - R(15, 64)*S.binomial(R(1, 2), 2), R(9, 512))

    def test_03_all_critical_points_and_cusp_jets(self):
        self.assertEqual(S.factor(S.diff(P, T)), -2*T**3*(3*T*T-2))
        expected = R(3, 64)*(3*T*T-2)*(4*T*T+1)*(16*T**4-12*T*T+1)
        self.assertTrue(equal(S.diff(H, T), expected))
        self.assertEqual(S.diff(H, T).subs(T, 0), -R(3, 32))
        self.assertEqual(S.gcd(S.diff(P, T), S.diff(H, T)), T*T-R(2, 3))
        determinant = S.diff(P, T, 2)*S.diff(H, T, 3)-S.diff(H, T, 2)*S.diff(P, T, 3)
        self.assertEqual(S.rem(determinant, 3*T*T-2, T), -135)
        self.assertEqual(S.rem(S.diff(P, T, 2), 3*T*T-2, T), -R(16, 3))

    def test_04_complete_critical_fibres(self):
        self.assertTrue(equal(P-R(4, 27), -(3*T*T-2)**2*(3*T*T+1)/27))
        self.assertEqual(S.rem(H, 3*T*T-2, T), R(31, 1296)*T)
        self.assertEqual(S.rem(H, 3*T*T+1, T), -R(431, 5184)*T)
        self.assertEqual(H.subs(T, 1), R(5, 64))
        self.assertEqual(H.subs(T, -1), -R(5, 64))
        self.assertEqual(H.subs(T, 0), 0)
        self.assertEqual(S.factor(P), -T**4*(T-1)*(T+1))

    def test_05_normalization_and_complete_collision_certificate(self):
        resultant = S.resultant(divided_difference(P), divided_difference(H), U)
        expected = (3*T*T-2)**2*F.subs(W, T*T)*J.subs(W, T*T)/2**30
        self.assertTrue(equal(resultant, expected))
        self.assertNotEqual(resultant, 0)
        self.assertEqual(S.gcd(F, S.diff(F, W)), 1)
        self.assertEqual(S.gcd(J, S.diff(J, W)), 1)
        self.assertEqual(S.gcd(F, J), 1)
        for value in [0, R(2, 3), 1, -R(1, 3)]:
            self.assertNotEqual(F.subs(W, value), 0)
            self.assertNotEqual(J.subs(W, value), 0)
        self.assertEqual(S.degree(F.subs(W, T*T)*J.subs(W, T*T), T), 16)
        self.assertEqual(S.gcd(F.subs(W, T*T)*J.subs(W, T*T),
                               S.diff(F.subs(W, T*T)*J.subs(W, T*T), T)), 1)

    def test_06_literal_sturm_certificate_and_unique_positive_zero(self):
        self.assertTrue(verify_sturm(STURM_F, F))
        points = [S.Integer(0), R(31, 100), R(8, 25), R(2, 3), S.Integer(1), S.oo]
        self.assertEqual([variations(STURM_F, p) for p in points], [2, 2, 1, 1, 1, 1])
        self.assertLess((R(8, 25))**2*(1-R(8, 25)), R(1, 8))
        self.assertLess(R(1, 8), R(4, 27))
        # x(w)=w^2(1-w) is strictly increasing for 0<w<2/3.
        self.assertTrue(equal(S.diff(W**2*(1-W), W), W*(2-3*W)))

    def test_07_no_other_real_collision_and_positive_V(self):
        self.assertTrue(equal(S.diff(J, W), 32*(3*W-2)*(96*W*W+16*W-9)))
        self.assertEqual(J.subs(W, 0), 225)
        self.assertEqual(J.subs(W, R(2, 3)), R(1705, 9))
        self.assertEqual(S.discriminant(96*W*W+16*W-9, W), 3712)
        # A separate signed-remainder check also excludes every nonnegative root.
        self.assertTrue(verify_sturm(STURM_J, J))
        self.assertEqual([variations(STURM_J, p) for p in [S.Integer(0), S.oo]], [2, 2])

    def test_08_imaginary_punctures_do_not_reach_the_real_axis(self):
        expected = R(3, 64)*(4*T*T-1)*(3*T*T+2)*(16*T**4+12*T*T+1)
        self.assertTrue(equal(S.diff(Q0, T), expected))
        self.assertEqual(S.rem(Q0, 3*T*T-1, T), -R(431, 5184)*T)
        self.assertEqual(Q0.subs(T, 0), 0)
        self.assertTrue(equal(H.subs(T, S.I*T)/S.I, Q0))
        self.assertLess(R(1, 4), R(1, 3))

    def test_08b_actual_reference_fibre(self):
        self.assertTrue(equal(P-R(1, 8), -(2*T*T-1)*(4*T**4-2*T*T-1)/8))
        self.assertEqual(F.subs(W, R(1, 2)), R(3, 2))
        self.assertEqual(S.rem(F, 4*W*W-2*W-1, W), 7*W-4)

    def test_09_source_euler_exact_cancellation(self):
        mu, d, nodes, n_plus, n_minus = S.symbols("mu d nodes n_plus n_minus")
        ledger = mu*nodes+d*(1-2*nodes-2)+nodes*(2*d-mu)+n_plus+n_minus
        self.assertEqual(S.expand(ledger), n_plus+n_minus-d)
        self.assertEqual(S.expand(ledger.subs(nodes, 8)), n_plus+n_minus-d)
        self.assertEqual(4+1+1, int(S.degree(P, T)))
        self.assertNotEqual(2+4-1, int(S.degree(P, T)))  # one cusp is insufficient
        self.assertNotEqual(2, int(S.degree(P, T)))      # reduced r is not N

    def test_10_mutated_cusp_and_sturm_claims_are_rejected(self):
        self.assertEqual(S.gcd(S.diff(P, T), S.diff(H+T, T)), 1)
        broken = STURM_F.copy()
        broken[2] = -broken[2]
        self.assertFalse(verify_sturm(broken, F))

    def test_11_nonbirational_negative_control(self):
        p = T**4+T*T
        q = T**6+R(3, 2)*T**4+R(3, 8)*T*T
        field = S.QQ.frac_field(T)
        common = S.Poly(p.subs(T, U)-p, U, domain=field).gcd(
            S.Poly(q.subs(T, U)-q, U, domain=field))
        self.assertEqual(common.as_expr(), U*U-T*T)
        self.assertEqual(common.degree(), 2)
        self.assertEqual(S.resultant(divided_difference(p), divided_difference(q), U), 0)

    def test_12_endpoint_jets_do_not_imply_imaginary_separation(self):
        # TARGET-ONLY mutation, not asserted to remain deepest.
        change = R(135, 968)*T*(T*T-R(2, 3))**2
        hm = H+change
        self.assertEqual(S.rem(S.diff(change, T), 3*T*T-2, T), 0)
        self.assertEqual(S.simplify(hm.subs(T, S.I/2)), 0)
        self.assertEqual(S.simplify(hm.subs(T, -S.I/2)), 0)
        self.assertEqual(P.subs(T, S.I/2), R(5, 64))
        self.assertTrue(0 < R(5, 64) < R(4, 27))
        determinant = (S.diff(P, T).subs(T, S.I/2)*S.diff(hm, T).subs(T, -S.I/2)
                       - S.diff(hm, T).subs(T, S.I/2)*S.diff(P, T).subs(T, -S.I/2))
        self.assertEqual(S.simplify(determinant), -R(345, 1024)*S.I)
        self.assertEqual(S.diff(hm, T).subs(T, 0), -R(123, 3872))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(SixSheetCertificates)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print(json.dumps({
        "passed": result.wasSuccessful(), "tests": result.testsRun,
        "python": platform.python_version(), "sympy": S.__version__,
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "exact algebra and mutations; topology/source composition are paper proofs",
        "actual_projection_degree": 6, "reduced_slope_denominator": 2,
        "node_parameter_degree": 16, "expected_nodes": 8, "expected_cusps": 2,
        "negative_controls": ["one-cusp count", "r-for-N", "cusp-jet change", "Sturm sign",
                              "nonbirational parametrization", "endpoint-only separation"]
    }, sort_keys=True))
    raise SystemExit(0 if result.wasSuccessful() else 1)
