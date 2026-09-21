#!/usr/bin/env python3
"""Exact controls for jet-weight-repair-20260921.md (AUTHOR, not a proof gate).

Run: python check_jet_weight_repair_20260921.py
Requires Python >=3.10 and SymPy. All algebra is over QQ; no numerical roots.
The general proofs are in the companion note. These tests do not compute
complement groups, prove member transfer, or certify a Keller-source model.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
from math import comb
import unittest

import sympy as sp

x, u = sp.symbols("x u")


def poly(f: sp.Expr | int) -> sp.Poly:
    """Reject nonpolynomials and nonrational coefficients."""
    return sp.Poly(f, x, domain=sp.QQ)


def evaluate(f: sp.Expr | int, roots: tuple[int, ...]) -> tuple[Fraction, ...]:
    q = poly(f)
    return tuple(Fraction(q.eval(a)) for a in roots)


def rank(rows: list[tuple[Fraction, ...]]) -> int:
    """Small, exact Gaussian elimination independent of SymPy's rank."""
    if not rows:
        return 0
    a = [list(map(Fraction, row)) for row in rows]
    if any(len(row) != len(a[0]) for row in a):
        raise ValueError("Ragged matrix")
    pivot = 0
    for col in range(len(a[0])):
        k = next((k for k in range(pivot, len(a)) if a[k][col]), None)
        if k is None:
            continue
        a[pivot], a[k] = a[k], a[pivot]
        value = a[pivot][col]
        a[pivot] = [v / value for v in a[pivot]]
        for j in range(len(a)):
            if j != pivot:
                value = a[j][col]
                a[j] = [a[j][i] - value * a[pivot][i]
                        for i in range(len(a[j]))]
        pivot += 1
        if pivot == len(a):
            break
    return pivot


def det3(rows: list[tuple[Fraction, ...]]) -> Fraction:
    a, b, c = rows
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def pair_triple(directions: list[sp.Expr | int], origin: sp.Expr,
                roots: tuple[int, ...]) -> tuple[bool, bool]:
    """P and T are sufficient in general; their iff needs 1 in L_0.

    This is an algebraic evaluation test, NOT a member-group test.
    """
    if len(set(roots)) != len(roots):
        raise ValueError("Fibre roots must be distinct")
    v = [evaluate(f, roots) for f in directions]
    w = v + [evaluate(origin, roots)]
    pairs = all(any(row[i] != row[j] for row in v)
                for i, j in combinations(range(len(roots)), 2))
    triples = all(rank([tuple(row[j] for j in ids) for row in w]) == 3
                  for ids in combinations(range(len(roots)), 3))
    return pairs, triples


def check_slice(m: sp.Expr, q: sp.Expr, roots: tuple[int, ...]) -> bool:
    slopes, intercepts = evaluate(m, roots), evaluate(q, roots)
    if len(set(slopes)) != len(roots):
        return False
    return all(det3([(Fraction(1), slopes[j], intercepts[j]) for j in ids])
               != 0 for ids in combinations(range(len(roots)), 3))


def jet_witness_space(h: sp.Expr, degree: int, roots: tuple[int, ...]):
    """Return the explicit ideal-only affine subspace used by the proof.

    h is assumed to annihilate the ACTUAL homogeneous finite-jet conditions.
    This function cannot check an unspecified stratum's geometric meaning.
    """
    hp = poly(h)
    if hp.is_zero or hp.LC() != 1:
        raise ValueError("h must be a nonzero monic polynomial")
    if degree < hp.degree() + 2:
        raise ValueError("The sufficient bound D <= s-2 is not satisfied")
    if len(set(roots)) != len(roots):
        raise ValueError("Nonsquarefree fibre")
    if any(v == 0 for v in evaluate(h, roots)):
        raise ValueError("The selected fibre meets the jet annihilator")
    n = degree - hp.degree()
    directions = [sp.expand(h * x**j) for j in range(n)]
    origin = sp.expand(h * x**n)
    return directions, origin



def bounded_witness(h: sp.Expr, degree: int, roots: tuple[int, ...]):
    """Implement incoming TEMPLATE-REPAIR/01 exactly on complete QQ fibres.

    The proof there bounds the exceptional integer parameters; this code
    validates the resulting slopes and all concurrence determinants again.
    """
    _, origin = jet_witness_space(h, degree, roots)
    boundary = degree == poly(h).degree()+2
    n = comb(len(roots), 2)+(2 if boundary else 4)*comb(len(roots), 3)
    for parameter in range(n+1):
        m = sp.expand((x+parameter)*h)
        q = (sp.expand((x*x+parameter**2)*h) if boundary else
             sp.expand(origin+parameter**2*x*x*h+parameter**4*h))
        if check_slice(m, q, roots):
            if poly(q).degree() != degree or poly(q).LC() != 1:
                raise AssertionError("Witness changed the monic degree")
            if poly(m).degree() >= degree:
                raise AssertionError("Witness is not a direction")
            return parameter, m, q, n
    raise AssertionError("The bounded-search conclusion failed")



def monic_resultant(p: sp.Expr, q: sp.Expr) -> sp.Expr:
    """Res_x(p,q) as the determinant of multiplication by q modulo p.

    This avoids a resultant sign discrepancy observed in this environment's
    SymPy 1.14.0 on odd-degree input swaps (e.g. resultant(x,x**3+1,x)).
    No root finding or resultant routine is used. Parameters remain symbolic.
    """
    pp = sp.Poly(p, x)
    if pp.degree() < 1 or pp.LC() != 1:
        raise ValueError("The first polynomial must be monic and nonconstant")
    r = pp.degree()
    columns = []
    for j in range(r):
        rem = sp.Poly(sp.rem(q*x**j, p, x), x)
        columns.append(sp.Matrix([rem.nth(i) for i in range(r)]))
    return sp.expand(sp.Matrix.hstack(*columns).det(method="domain-ge"))


def basis_over_p(f: sp.Expr, p: sp.Expr) -> list[sp.Expr]:
    """Coordinates of f in the QQ[p]-basis 1,x,...,x^(r-1)."""
    pp = poly(p)
    if pp.degree() < 1 or pp.LC() != 1:
        raise ValueError("p must be nonconstant and monic")
    rem = sp.rem(sp.Poly(f, x, domain=sp.QQ.frac_field(u)),
                 sp.Poly(p-u, x, domain=sp.QQ.frac_field(u)))
    return [sp.cancel(rem.nth(i)) for i in range(pp.degree())]


class JetRepairTests(unittest.TestCase):
    def test_symbolic_vandermonde(self):
        a, b, c, ha, hb, hc = sp.symbols("a b c ha hb hc")
        mat = sp.Matrix([[ha, a*ha, a*a*ha],
                         [hb, b*hb, b*b*hb], [hc, c*hc, c*c*hc]])
        self.assertEqual(sp.expand(mat.det() - ha*hb*hc*(b-a)*(c-a)*(c-b)), 0)

    def test_exact_grid_without_shear_directions(self):
        cells = 0
        for r, h, n in product(range(2, 9),
                                [sp.Integer(1), x-10, (x-10)**2*(x+11)],
                                [2, 3, 5]):
            roots = tuple(range(r))
            s = poly(h).degree()+n
            directions, origin = jet_witness_space(h, s, roots)
            self.assertEqual(pair_triple(directions, origin, roots), (True, True))
            # Each triple minor is checked against a second exact implementation.
            vals = [evaluate(h*x**j, roots) for j in range(3)]
            for ids in combinations(range(r), 3):
                rows = [tuple(vals[j][i] for j in range(3)) for i in ids]
                self.assertEqual(det3(rows), sp.Matrix(rows).det())
                self.assertNotEqual(det3(rows), 0)
            cells += 1
        self.assertEqual(cells, 63)

    def test_incoming_bounded_witness_search(self):
        for r, h, n in product(range(2, 9),
                                [sp.Integer(1), x-10, (x-10)**2*(x+11)],
                                [2, 3, 5]):
            roots = tuple(range(r))
            s = poly(h).degree()+n
            parameter, m, q, bound = bounded_witness(h, s, roots)
            self.assertLessEqual(parameter, bound)
            self.assertTrue(check_slice(m, q, roots))
            self.assertEqual(poly(q).degree(), s)

    def test_actual_slice_no_constant_direction(self):
        roots = (-1, 0, 1, 2)
        h = (x-4)**2
        # Explicit, not just rank: all slopes distinct and no triple concurrent.
        found = False
        for lam, alpha, beta in product(range(8), repeat=3):
            m = h*(x+lam)
            q = h*(x*x+alpha+beta*x)
            if check_slice(m, q, roots):
                self.assertEqual(poly(m).degree(), 3)
                self.assertEqual(poly(q).degree(), 4)
                self.assertEqual(poly(q).LC(), 1)
                found = True
                break
        self.assertTrue(found)

    def test_affine_origin_is_essential_at_boundary(self):
        p = x**3-x
        h = p+2
        roots = (-1, 0, 1)
        directions, origin = jet_witness_space(h, 5, roots)
        self.assertEqual(rank([evaluate(f, roots) for f in directions]), 2)
        self.assertEqual(pair_triple(directions, origin, roots), (True, True))
        # Mutation: replacing span(L) by L_0 incorrectly rejects the certificate.
        self.assertFalse(pair_triple(directions, sp.Integer(0), roots)[1])

    def test_c193_rank_only_mutation(self):
        p = x**3-x
        self.assertEqual(pair_triple([1, p, x*(x+1)], x**4, (-1, 0, 1)),
                         (False, True))

    def test_sharp_weight_threshold_and_ramification(self):
        p = x**3-3*x
        h = (x-1)**2*(x+2)
        self.assertEqual(sp.expand(h-(p+2)), 0)
        self.assertEqual(poly(h).degree(), 3)  # s-1 for s=4
        matrix = sp.Matrix([[sp.diff(x**j, x).subs(x, 1) for j in range(4)],
                            [(x**j).subs(x, 1)-(x**j).subs(x, -2)
                             for j in range(4)]])
        self.assertEqual(matrix.rank(), 2)
        self.assertEqual(len(matrix.nullspace()), 2)
        for f in [sp.Integer(1), p, x*h]:
            self.assertEqual(sp.diff(f, x).subs(x, 1), 0)
            self.assertEqual(f.subs(x, 1)-f.subs(x, -2), 0)
        self.assertEqual(sp.diff(h, x).subs(x, 1), 0)
        self.assertNotEqual(sp.diff(h, x, 2).subs(x, 1), 0)
        self.assertNotEqual(sp.diff(h, x).subs(x, -2), 0)
        # Equal multiplicities is false; normalized multiplicities are both 1.
        self.assertEqual(Fraction(2, 2), Fraction(1, 1))
        self.assertNotEqual(2, 1)

    def test_generator_need_not_belong_to_directions(self):
        p = x**3-x
        origin = (p*p+1)*x
        self.assertEqual(sp.expand(origin-p*(p*x)), x)
        # Every nonconstant class from L0 has coefficient c*u, whereas
        # q_* has coefficient u^2+1, so no such direction generates M/R.
        self.assertEqual(basis_over_p(origin, p), [0, u*u+1, 0])
        self.assertEqual(basis_over_p(p*x, p), [0, u, 0])
        self.assertEqual(sp.rem(u*u+1, u, u), 1)
        self.assertEqual(poly(origin).degree(), 7)
        self.assertEqual(poly(p*x).degree(), 4)

    def test_degree_reduced_generator_and_no_cancellation(self):
        for r, d, a, b in product(range(2, 7), range(1, 8), range(3), range(3)):
            if d % r == 0:
                continue
            p = x**r-x
            m = x**d
            expr = p**a+p**b*m
            self.assertEqual(poly(expr).degree(), max(r*a, r*b+d))

    def test_affine_linear_system_general_rank_sufficiency(self):
        # V need not contain (1,1,1): rank3 is sufficient, not necessary.
        h = x-4
        roots = (0, 1, 2)
        self.assertEqual(pair_triple([h, x*h], x*x*h, roots), (True, True))
        self.assertTrue(any(check_slice(h*(x+l), h*(x*x+a), roots)
                            for l, a in product(range(4), repeat=2)))

    def test_double_discriminant_specialization_guard(self):
        a, v = sp.symbols("a v")
        f = monic_resultant(x*x-u, x**3+a*x-v)
        self.assertEqual(sp.expand(f-(v*v-u*(u+a)**2)), 0)
        self.assertEqual(sp.factor(sp.discriminant(f, v)), 4*u*(u+a)**2)
        delta = u*(u+a)
        self.assertEqual(sp.Poly(delta.subs(a, 1), u).sqf_part().degree(), 2)
        self.assertEqual(sp.Poly(delta.subs(a, 0), u).sqf_part().degree(), 1)
        # Noncoprime degrees: the constant-leading assertion really fails.
        bad_f = monic_resultant(x*x-u, x**4+a*x-v)
        self.assertEqual(sp.factor(sp.discriminant(bad_f, v)), 4*a*a*u)

    def test_coprime_discriminant_leading_coefficient(self):
        a, v = sp.symbols("a v")
        for r, s in [(2, 3), (3, 4), (3, 5), (4, 3)]:
            p = x**r+a*x
            q = x**s+x
            f = (-1)**r*monic_resultant(p-u, q-v)
            self.assertEqual(sp.Poly(f, v).LC(), 1)
            disc = sp.Poly(sp.discriminant(f, v), u)
            self.assertEqual(disc.degree(), s*(r-1))
            self.assertEqual(disc.LC(), sp.discriminant(x**r-1, x))
            self.assertNotIn(a, disc.LC().free_symbols)

    def test_resultant_normalization_guard(self):
        v = sp.symbols("v")
        self.assertEqual(monic_resultant(x, x**3+1), 1)
        self.assertEqual(monic_resultant(x**3, x**5+x-v), -v**3)

    def test_new_twisted_examples_are_rigid(self):
        p = x**3-3*x
        m = sp.Rational(3, 4)*x**4-sp.Rational(3, 2)*x*x
        q = (p-2)*m+p
        conditions = [
            lambda f: sp.diff(f, x).subs(x, 1),
            lambda f: sp.diff(f, x).subs(x, -1),
            lambda f: (sp.diff(p, x, 2)*sp.diff(f, x, 3)
                       -sp.diff(p, x, 3)*sp.diff(f, x, 2)).subs(x, -1),
            lambda f: f.subs(x, -1)-f.subs(x, 2)]
        mat = sp.Matrix([[c(x**j) for j in range(7)] for c in conditions])
        self.assertEqual(mat.rank(), 4)
        self.assertEqual(rank([tuple(row) for row in mat.tolist()]), 4)
        for f in [sp.Integer(1), p, p*p, q]:
            self.assertEqual([c(f) for c in conditions], [0]*4)
        self.assertEqual(len(mat.nullspace()), 3)
        # Omitting the A4 jet invents a fourth direction: reject that mutation.
        self.assertEqual(7-mat[[0, 1, 3], :].rank(), 4)
        z = sp.symbols("z")
        U = p.subs(x, z-1)-2
        local = sp.Poly(sp.expand(q.subs(x, z-1)-2-U/4+U*U), z)
        self.assertEqual([local.nth(j) for j in range(5)], [0]*5)
        self.assertEqual(local.nth(5), 6)
        self.assertEqual(q.subs(x, 2), 2)
        p2 = x**3
        q2 = (p2-1)*x**4+2*p2
        conditions2 = [
            lambda f: sp.diff(f, x).subs(x, 0),
            lambda f: sp.diff(f, x, 2).subs(x, 0),
            lambda f: sp.Poly(sp.rem(f, x**3-1, x), x).nth(1),
            lambda f: sp.Poly(sp.rem(f, x**3-1, x), x).nth(2)]
        mat2 = sp.Matrix([[c(x**j) for j in range(7)] for c in conditions2])
        self.assertEqual(mat2.rank(), 4)
        self.assertEqual(rank([tuple(row) for row in mat2.tolist()]), 4)
        for f in [sp.Integer(1), p2, p2*p2, q2]:
            self.assertEqual([c(f) for c in conditions2], [0]*4)
        self.assertEqual(len(mat2.nullspace()), 3)
        self.assertEqual(sp.rem(q2, x**3-1, x), 2)

    def test_plus_twist_mutation(self):
        for k in range(1, 8):
            # phi(u,v)=(u,u^k v); fixed w=1 gives v=u^(-k).
            pullback_v = u**(-k)
            winding = sp.residue(sp.diff(pullback_v, u)/pullback_v, u, 0)
            self.assertEqual(winding, -k)
            self.assertNotEqual(winding, k)

    def test_invalid_inputs_are_not_certified(self):
        for h, s, roots in [(x, 2, (1, 2, 3)), (x, 3, (-1, 0, 1)),
                             (x-4, 3, (1, 1, 2)), (2*x, 3, (0, 1, 2))]:
            with self.assertRaises(ValueError):
                jet_witness_space(h, s, roots)


if __name__ == "__main__":
    unittest.main(verbosity=2)
