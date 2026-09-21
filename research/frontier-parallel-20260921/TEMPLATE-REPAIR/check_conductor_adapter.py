#!/usr/bin/env python3
"""Exact finite controls for the conductor-jet member-adapter AUTHOR proof.

Requires Python 3.10+ and SymPy. This checks explicitly supplied local germs
and discriminants, not arbitrary conductor computation or fundamental groups.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import gcd
import json
import platform

import sympy as sp

T, U, V, W, ELL, A = sp.symbols("t u v w ell a")


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


@dataclass(frozen=True)
class JetAlgebra:
    cuts: tuple[int, ...]

    def __post_init__(self) -> None:
        if not self.cuts or any(c <= 0 for c in self.cuts):
            raise ValueError("Positive conductor cutoffs are required")

    @property
    def dimension(self) -> int:
        return sum(self.cuts)

    def vector(self, branches: tuple[sp.Expr, ...]) -> sp.Matrix:
        if len(branches) != len(self.cuts):
            raise ValueError("One germ per normalization branch is required")
        entries = []
        for f, c in zip(branches, self.cuts):
            pp = sp.Poly(f, T, domain=sp.QQ)
            entries.extend(pp.nth(i) for i in range(c))
        return sp.Matrix(entries)

    def multiply(self, x: sp.Matrix, y: sp.Matrix) -> sp.Matrix:
        if x.shape != (self.dimension, 1) or y.shape != x.shape:
            raise ValueError("Jet vector has the wrong normalization passport")
        result = []
        start = 0
        for c in self.cuts:
            for k in range(c):
                result.append(sum(x[start+i]*y[start+k-i] for i in range(k+1)))
            start += c
        return sp.Matrix(result)

    def generated(self, generators: tuple[sp.Matrix, ...]) -> sp.Matrix:
        basis = [self.vector(tuple(sp.Integer(1) for _ in self.cuts))]
        index = 0
        while index < len(basis):
            element = basis[index]
            for g in generators:
                product = self.multiply(element, g)
                matrix = sp.Matrix.hstack(*basis)
                if matrix.row_join(product).rank() > len(basis):
                    basis.append(product)
            index += 1
        return sp.Matrix.hstack(*basis)


def contained(basis: sp.Matrix, vector: sp.Matrix) -> bool:
    return basis.row_join(vector).rank() == basis.rank()


def semigroup_member(n: int, a: int, b: int) -> bool:
    return any((n - i*b) >= 0 and (n-i*b) % a == 0 for i in range(n//b + 1))


def check_case(name: str, p: tuple[sp.Expr, ...], q: tuple[sp.Expr, ...],
               cuts: tuple[int, ...], delta: int) -> dict[str, object]:
    jets = JetAlgebra(cuts)
    pv, qv = jets.vector(p), jets.vector(q)
    basis = jets.generated((pv, qv))
    require(jets.dimension == 2*delta, name + ": conductor length mismatch")
    require(basis.rank() == delta, name + ": wrong local-ring jet dimension")
    require(jets.dimension-basis.rank() == delta, name + ": wrong delta")
    require(contained(basis, pv) and contained(basis, qv), name + ": missing coordinates")
    # Legal variations have their complete generated jet algebra inside B_P.
    legal_q = qv + jets.multiply(pv, pv)
    new_basis = jets.generated((pv, legal_q))
    require(new_basis.rank() == basis.rank(), name + ": shear changed the subalgebra")
    require(basis.row_join(new_basis).rank() == basis.rank(), name + ": retention failed")
    bad = next(sp.eye(jets.dimension)[:, i] for i in range(jets.dimension)
               if not contained(basis, sp.eye(jets.dimension)[:, i]))
    require(not contained(basis, qv+bad), name + ": forbidden-jet mutation escaped")
    # A global h-multiple has zero jet on every branch, hence is admissible.
    zero = jets.vector(tuple(T**c for c in cuts))
    require(zero == sp.zeros(jets.dimension, 1), name + ": conductor jet is not zero")
    return {"case": name, "branches": len(cuts), "cuts": cuts,
            "normalization_jet_dimension": jets.dimension,
            "local_ring_jet_dimension": int(basis.rank()), "delta": delta,
            "forbidden_jet_rejected": True}


def main() -> None:
    cases = []
    for name, a, b in (("A2", 2, 3), ("A4", 2, 5), ("E6", 3, 4), ("E8", 3, 5)):
        require(gcd(a, b) == 1, "Nonprimitive monomial control")
        c = (a-1)*(b-1)
        # These a consecutive represented exponents generate all n>=c by
        # multiplication by t^a. The preceding missing exponent proves minimality.
        require(all(semigroup_member(n, a, b) for n in range(c, c+a)), "Conductor tail failed")
        require(not semigroup_member(c-1, a, b), "Conductor is not minimal")
        gaps = [n for n in range(c) if not semigroup_member(n, a, b)]
        require(len(gaps)*2 == c, "Monomial delta mismatch")
        cases.append(check_case(name, (T**a,), (T**b,), (c,), len(gaps)))

    for contact in (2, 3, 4):
        p, q = (T, T), (T**contact, -T**contact)
        # Actual polynomial conductor generators, not just a dimension guess.
        for branch, expression in ((0, (U**contact+V)/2), (1, (U**contact-V)/2)):
            values = tuple(sp.expand(expression.subs({U: pp, V: qq}, simultaneous=True))
                           for pp, qq in zip(p, q))
            expected = tuple(T**contact if j == branch else sp.Integer(0) for j in range(2))
            require(values == expected, "Two-branch conductor isolation failed")
        cases.append(check_case("smooth_contact_"+str(contact), p, q,
                                (contact, contact), contact))

    for branches in (3, 4, 5):
        slopes = tuple(range(branches))
        p = tuple(T for _ in slopes)
        q = tuple(s*T for s in slopes)
        c = branches-1
        # The interpolation product isolates t^(b-1) on a single branch;
        # multiplication by x=t supplies every higher power on that branch.
        for i in slopes:
            separator = sp.prod((V-j*U)/sp.Rational(i-j) for j in slopes if j != i)
            values = tuple(sp.expand(separator.subs({U: pp, V: qq}, simultaneous=True))
                           for pp, qq in zip(p, q))
            expected = tuple(T**c if j == i else sp.Integer(0) for j in slopes)
            require(values == expected, "Ordinary multiple-point conductor isolation failed")
        cases.append(check_case("ordinary_"+str(branches)+"_fold", p, q,
                                (c,)*branches, branches*(branches-1)//2))

    p, q = (T**2, sp.Integer(0)), (T**3, T)
    # Cusp plus a transverse line: conductor (t1^4, t2^2).
    for expression, expected in ((U**2, (T**4, 0)), (U*V, (T**5, 0)),
                                  (V**2-U**3, (0, T**2))):
        values = tuple(sp.expand(expression.subs({U: pp, V: qq}, simultaneous=True))
                       for pp, qq in zip(p, q))
        require(values == expected, "Cusp-plus-line conductor generator failed")
    cases.append(check_case("cusp_plus_transverse_line", p, q, (4, 2), 3))

    # A complete global family where an unverified member transfer is false:
    # p=t^2, q=t^5+a*t^3. For a=1 there is A2 plus a node; a=0 gives A4.
    f = ELL**3*(ELL+A)**2-(W+ELL)**2
    d = sp.factor(sp.discriminant(f, ELL))
    expected_general = W**3*(W-A)**2*(3125*W**3-3750*A*W**2+(825*A**2+108*A**5)*W+16*A**3+108)
    require(sp.expand(d-expected_general) == 0, "Generic family discriminant changed")
    discriminants = {}
    for value, expected_count in ((1, 5), (0, 4)):
        specialized = sp.Poly(d.subs(A, value), W)
        reduced = specialized.sqf_part().monic()
        require(reduced.degree() == expected_count, "Wrong generic/special bifurcation count")
        require(sp.gcd(reduced, reduced.diff()).degree() == 0, "Nonreduced support")
        discriminants[str(value)] = {"distinct_bifurcation_values": reduced.degree(),
                                     "discriminant": str(sp.factor(specialized.as_expr()))}
    require(discriminants['1']['distinct_bifurcation_values'] >
            discriminants['0']['distinct_bifurcation_values'], "Exceptional-member mutation escaped")
    # At the original node t=+/-i the two tangent vectors are transverse.
    original_p, original_q = T**2, T**5+T**3
    tangent_matrix = sp.Matrix([[sp.diff(original_p, T).subs(T, sp.I),
                                -sp.diff(original_p, T).subs(T, -sp.I)],
                               [sp.diff(original_q, T).subs(T, sp.I),
                                -sp.diff(original_q, T).subs(T, -sp.I)]])
    require(tangent_matrix.det() != 0, "The purported node is not transverse")
    require(sp.gcd(sp.Poly(sp.diff(original_p,T),T),
                   sp.Poly(sp.diff(original_q,T),T)).degree() == 1, "Wrong ramification degree")

    print(json.dumps({"status": "PASS (exact finite controls; not independent review)",
                      "python": platform.python_version(), "sympy": sp.__version__,
                      "local_conductor_cases": cases,
                      "global_discriminant_controls": discriminants,
                      "global_node_jacobian_determinant": str(tangent_matrix.det()),
                      "scope": "Explicit local polynomial identities, truncated algebras and discriminants only"},
                     indent=2))


if __name__ == '__main__':
    main()
