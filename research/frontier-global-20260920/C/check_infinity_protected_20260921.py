#!/usr/bin/env python3
"""Exact finite controls for the infinity-protected conductor adapter.

Requires SymPy. No numerical roots, topology oracle, or inferred conductor.
Every conductor supplied below is justified separately in the companion note.
"""
from __future__ import annotations

import json
import platform
import unittest
from typing import Iterable

import sympy as S

T, W = S.symbols('t w')
COUNTS: dict[str, int] = {}


def truncate(expr: S.Expr, length: int) -> S.Expr:
    if not isinstance(length, int) or length < 1:
        raise ValueError('a positive jet length is required')
    ans = S.series(expr, W, 0, length).removeO().expand()
    poly = S.Poly(ans, W)
    if not poly.is_zero and min(k[0] for k, _ in poly.terms()) < 0:
        raise ValueError('the requested jet is not regular')
    return ans


def vector(expr: S.Expr, length: int) -> S.Matrix:
    expr = truncate(expr, length)
    return S.Matrix([expr.coeff(W, j) for j in range(length)])


def order(expr: S.Expr, length: int = 40) -> int:
    poly = S.Poly(truncate(expr, length), W)
    if poly.is_zero:
        raise ValueError('order not detected at this jet length')
    return min(j[0] for j, _ in poly.terms())


def validate_pair(p: S.Expr, q: S.Expr) -> tuple[int, int]:
    ppoly, qpoly = S.Poly(p, T, domain=S.QQ), S.Poly(q, T, domain=S.QQ)
    n, s = int(ppoly.degree()), int(qpoly.degree())
    if not (1 <= n < s) or ppoly.LC() != 1 or qpoly.LC() != 1:
        raise ValueError('expected monic polynomials of degrees 1<=n<s')
    return n, s


def infinity_columns(p: S.Expr, q: S.Expr, length: int) -> S.Matrix:
    """All monomials in the TWO ACTUAL coordinate jets, not their orders alone."""
    n, s = validate_pair(p, q)
    if length < 1:
        raise ValueError('positive jet length required')
    x = p.subs(T, 1/W) / q.subs(T, 1/W)
    z = 1 / q.subs(T, 1/W)
    cols = [vector(x**a * z**b, length)
            for a in range((length-1)//(s-n)+1)
            for b in range((length-1)//s+1)
            if a*(s-n)+b*s < length]
    return S.Matrix.hstack(*cols)


def infinity_constraints(p: S.Expr, q: S.Expr, length: int) -> S.Matrix:
    """Finite membership matrix; length is NOT silently certified as a conductor."""
    _, s = validate_pair(p, q)
    a = infinity_columns(p, q, length)
    fractions = S.Matrix.hstack(*(
        vector(W**(-j) / q.subs(T, 1/W), length) for j in range(s)))
    annihilators = a.T.nullspace()
    if not annihilators:
        return S.zeros(0, s)
    return S.Matrix.hstack(*annihilators).T * fractions


def coefficients(m: S.Expr, s: int) -> S.Matrix:
    mp = S.Poly(m, T, domain=S.QQ)
    if not mp.is_zero and mp.degree() >= s:
        raise ValueError('direction must have degree strictly below q')
    return S.Matrix([mp.nth(j) for j in range(s)])


def accepted(c: S.Matrix, m: S.Expr) -> bool:
    return c * coefficients(m, c.cols) == S.zeros(c.rows, 1)


def kernel_polynomials(c: S.Matrix) -> list[S.Expr]:
    return [sum(v[j]*T**j for j in range(c.cols)).expand() for v in c.nullspace()]


def same_span(first: Iterable[S.Matrix], second: Iterable[S.Matrix]) -> bool:
    first, second = list(first), list(second)
    a, b = S.Matrix.hstack(*first), S.Matrix.hstack(*second)
    return a.rank() == b.rank() == a.row_join(b).rank()


def common_map_degree(p: S.Expr, q: S.Expr) -> int:
    y = S.Symbol('y')
    domain = S.QQ.frac_field(T)
    common = S.gcd(S.Poly(p.subs(T,y)-p,y,domain=domain),
                   S.Poly(q.subs(T,y)-q,y,domain=domain))
    return int(common.degree())


def total_truncate(expr: S.Expr, x: S.Symbol, z: S.Symbol, degree: int) -> S.Expr:
    return S.Add(*(coef*x**a*z**b for (a,b),coef in S.Poly(S.expand(expr),x,z).terms()
                   if a+b <= degree))


class Controls(unittest.TestCase):
    def test_01_radial_inverse_by_homogeneous_recursion(self):
        x,z = S.symbols('x z')
        for lam in [-2,-1,0,3]:
            h = S.Integer(1)
            for _ in range(6):
                h = total_truncate(1+lam*(x*h+z*h+x*z*h*h),x,z,5)
            residual = total_truncate(h-1-lam*(x*h+z*h+x*z*h*h),x,z,5)
            self.assertEqual(residual,0)
            self.assertEqual(h.subs({x:0,z:0}),1)
        COUNTS['radial_inverse_parameters'] = 4

    def test_02_exact_projective_substitution(self):
        lam = S.Symbol('lam')
        p,q,m = T**4+T,T**6+T**5,T**2-T+1
        x,z,f = p/q,1/q,m/q
        self.assertEqual(S.cancel(x/(1+lam*f)-p/(q+lam*m)),0)
        self.assertEqual(S.cancel(z/(1+lam*f)-1/(q+lam*m)),0)

    def test_03_positive_exact_protected_space(self):
        p,q = T**4+T,T**6+T**5
        c = infinity_constraints(p,q,6)
        self.assertEqual(c.rank(),3)
        basis = [1+0*T,p,T**2-T]
        self.assertTrue(same_span(c.nullspace(),[coefficients(b,6) for b in basis]))
        self.assertTrue(accepted(c,T**2-T+1))
        COUNTS['positive_space_dimension'] = 3

    def test_04_membership_is_not_a_valuation_only_test(self):
        p,q = T**4+T,T**6+T**5
        c = infinity_constraints(p,q,6)
        self.assertEqual(order((T**2/q).subs(T,1/W)),4)
        self.assertFalse(accepted(c,T**2))
        self.assertTrue(accepted(c,T**2-T+1))

    def test_05_positive_conductor_tail_identity(self):
        p,q,m = T**4+T,T**6+T**5,T**2-T+1
        x,z = (p/q).subs(T,1/W),(1/q).subs(T,1/W)
        self.assertEqual(order(x),2)
        self.assertEqual(order(z-x**3),7)
        residue = S.cancel((m/q).subs(T,1/W)-x**2)
        self.assertEqual(S.cancel(residue+W**7*(1+W**3)/(1+W)**2),0)
        self.assertEqual(order(residue),7)
        # c=6 follows from the proved (2,7) local normal form, not these ranks.
        for cut in [6,10,14]:
            c=infinity_constraints(p,q,cut)
            self.assertEqual(c.rank(),3)
            self.assertTrue(accepted(c,m))
        COUNTS['positive_membership_cutoffs'] = 3

    def test_06_positive_curve_has_only_seven_nodes(self):
        x,y=S.symbols('x y')
        p=lambda x:x**4+x
        q=lambda x:x**6+x**5
        a=S.cancel((p(x)-p(y))/(x-y)).expand()
        b=S.cancel((q(x)-q(y))/(x-y)).expand()
        gb=S.groebner([a,b],y,x)
        self.assertEqual(len(gb.polys),2)
        self.assertEqual(S.degree(gb.polys[0].as_expr(),y),1)
        self.assertEqual(S.diff(gb.polys[0].as_expr(),y),1)
        elim=gb.polys[1].as_expr()
        self.assertEqual(S.degree(elim,x),14)
        self.assertEqual(S.gcd(elim,S.diff(elim,x)),1)
        self.assertEqual(S.gcd(S.diff(p(x),x),S.diff(q(x),x)),1)
        jac=S.diff(p(x),x)*S.diff(q(y),y)-S.diff(q(x),x)*S.diff(p(y),y)
        self.assertEqual(list(S.groebner([a,b,jac],y,x)),[1])
        self.assertEqual(common_map_degree(p(T),q(T)),1)
        COUNTS['positive_ordered_node_preimages'] = 14

    def test_07_entire_regular_fibre_certificate_without_numerical_roots(self):
        x,y,z,u=S.symbols('x y z u')
        slope=lambda a:a*a-a+1
        intercept=lambda a:-a**3+(u-1)*a*a+u*a
        det=S.det(S.Matrix([[1,slope(a),intercept(a)] for a in [x,y,z]]))
        vdm=(y-x)*(z-x)*(z-y)
        formula=-(x*y+x*z+y*z)+(x+y+z)+1-2*u
        self.assertEqual(S.expand(det-vdm*formula),0)
        # For the triple excluding root a of t^4+t-u, e1=-a and e2=a^2.
        root=T**4+T-1
        self.assertEqual(S.gcd(root,S.diff(root,T)),1)
        self.assertEqual(S.gcd(root,T**2+T+1),1)
        # Equal slopes for two distinct roots imply x+y=1 and xy=1, so u=0.
        p=lambda a:a**4+a
        pdiff=S.cancel((p(x)-p(y))/(x-y)).expand()
        equal_slope_condition=S.expand(pdiff.subs(y,1-x))
        self.assertEqual(S.gcd(p(x)-1,equal_slope_condition),1)
        COUNTS['complete_nonnumerical_fibre_certificates'] = 1

    def test_08_every_tested_protected_parameter_is_birational(self):
        p,q,m = T**4+T,T**6+T**5,T**2-T+1
        for lam in [-3,-1,0,1,2]:
            ql=q+lam*m
            self.assertEqual(common_map_degree(p,ql),1)
        COUNTS['protected_birational_parameters'] = 5

    def test_09_embedded_infinity_algebra_equality_at_finite_jets(self):
        p,q,m = T**4+T,T**6+T**5,T**2-T+1
        old=infinity_columns(p,q,12)
        for lam,a,b in [(-1,2,3),(1,-1,0),(2,1,-4)]:
            new=infinity_columns(p,q+lam*m+a*p+b,12)
            self.assertEqual(old.rank(),new.rank())
            self.assertEqual(old.row_join(new).rank(),old.rank())
        COUNTS['embedded_ring_parameter_tests'] = 3

    def test_10_known_nonbirational_parameter_is_rejected(self):
        p,q,m = T**3,T**6+T**4,T**4
        self.assertEqual(S.expand(q-p**2),m)  # m is legal at the affine cusp.
        self.assertEqual(common_map_degree(p,q),1)
        self.assertEqual(common_map_degree(p,q-m),3)
        self.assertEqual(order((m/q).subs(T,1/W)),2)
        self.assertEqual(order((p/q).subs(T,1/W)),3)
        c=infinity_constraints(p,q,3)
        self.assertFalse(accepted(c,m))

    def test_11_deepest_control_has_only_shears(self):
        p,q=T**4+T,T**6+S.Rational(3,2)*T**3
        x,z=(p/q).subs(T,1/W),(1/q).subs(T,1/W)
        y=S.cancel(z+S.Rational(3,4)*z*z-x**3)
        self.assertEqual(S.cancel(y-S.Rational(1,8)*W**15/(1+S.Rational(3,2)*W**3)**3),0)
        self.assertEqual(order(x),2)
        self.assertEqual(order(y),15)
        c=infinity_constraints(p,q,14)
        self.assertEqual(c.rank(),4)
        self.assertTrue(same_span(c.nullspace(),[coefficients(b,6) for b in [S.Integer(1),p]]))
        self.assertFalse(accepted(c,T**2))
        COUNTS['deepest_space_dimension'] = 2

    def test_12_short_jet_mutation_falsely_accepts_a_direction(self):
        p,q=T**4+T,T**6+S.Rational(3,2)*T**3
        self.assertTrue(accepted(infinity_constraints(p,q,7),T**2))
        self.assertFalse(accepted(infinity_constraints(p,q,14),T**2))

    def test_13_finite_local_algebras_must_also_be_retained(self):
        # Infinity is smooth for (9,10), but t^4 is not in C[[t^9,t^10]].
        p,q,m=T**9,T**10,T**4
        self.assertTrue(accepted(infinity_constraints(p,q,1),m))
        local_orders={9*a+10*b for a in range(9) for b in range(9)}
        self.assertNotIn(4,local_orders)
        self.assertLess(4,9)

    def test_14_protected_space_is_not_a_p_module(self):
        p,q=T**2,T**7
        c=infinity_constraints(p,q,5)
        self.assertTrue(accepted(c,S.Integer(1)))
        self.assertTrue(accepted(c,p))
        self.assertFalse(accepted(c,p*p))
        self.assertEqual(order((p*p/q).subs(T,1/W)),3)
        self.assertEqual(order((p/q).subs(T,1/W)),5)

    def test_15_reject_degree_and_input_mutations(self):
        p,q=T**4+T,T**6+T**5
        c=infinity_constraints(p,q,6)
        with self.assertRaises(ValueError):
            accepted(c,q)
        for badp,badq in [(T**6,T**4),(2*T**4,T**6),(T**4,2*T**6)]:
            with self.assertRaises(ValueError):
                infinity_constraints(badp,badq,6)
        with self.assertRaises(ValueError):
            infinity_constraints(p,q,0)


if __name__ == '__main__':
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(Controls)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    print(json.dumps({'python':platform.python_version(),'sympy':S.__version__,
                      'tests_run':result.testsRun,'failures':len(result.failures),
                      'errors':len(result.errors),'counts':COUNTS,
                      'scope':'exact finite controls; conductor proofs and topology require separate review'},
                     sort_keys=True,indent=2))
    raise SystemExit(0 if result.wasSuccessful() else 1)
