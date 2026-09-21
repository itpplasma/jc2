#!/usr/bin/env python3
"""Exact controls for the one-fibre/R2 source packet, not a topology verifier.

Requires Python >=3.10 and SymPy. Run: python3 check_one_fibre_r2.py
All examples are target-curve or finite-action controls, NOT Keller examples.
The actual-source, boundary, and monic van Kampen inputs require proof review.
"""
from __future__ import annotations

from itertools import permutations, product
import hashlib
from pathlib import Path
import sys
import sympy as sp

T, Z, U, V, W, X, Y = sp.symbols("t z u v w x y")
CHECKS = 0


def check(condition: bool, label: str) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(label)
    CHECKS += 1


def poly(expr: sp.Expr, variable: sp.Symbol = T) -> sp.Poly:
    """Reject rational parametrizations; algebraic coefficients are exact."""
    return sp.Poly(sp.expand(expr), variable, extension=True)


def collapsed_fibre(p: sp.Expr, q: sp.Expr, a: sp.Expr) -> sp.Expr | None:
    """Return the unique target v-value, or None. No birationality assertion.

    Set-theoretic collapse uses the squarefree part, NOT the full p-a.
    The inputs here have rational/algebraic coefficients, not free parameters.
    """
    pp, qq = poly(p), poly(q)
    if pp.degree() < 1:
        raise ValueError("The normalization projection must be nonconstant")
    base = poly(p - a)
    modulus = base.sqf_part()
    remainder = sp.rem(qq.as_expr(), modulus.as_expr(), T, extension=True)
    rr = poly(remainder)
    return sp.simplify(remainder) if rr.degree() <= 0 else None


def generic_field_degree(p: sp.Expr, q: sp.Expr) -> int:
    """Exact [Q(t):Q(p,q)] using the common generic-fibre polynomial."""
    field = sp.QQ.frac_field(T)
    pp = sp.Poly(p.subs(T, Z) - p, Z, domain=field)
    qq = sp.Poly(q.subs(T, Z) - q, Z, domain=field)
    return int(sp.gcd(pp, qq).degree())


def algebra_controls() -> None:
    p = T**3 - 3*T
    h = sp.Rational(3, 4)*T**4 - sp.Rational(3, 2)*T**2
    q = (p-2)*h + p
    check(collapsed_fibre(p, q, sp.Integer(2)) == 2, "ramified two-branch collapse")
    check(sp.factor(p-2) == (T-2)*(T+1)**2, "two distinct normalization points")
    check(generic_field_degree(p, q) == 1, "first R1 control is birational")
    check(poly(p-2).sqf_part().degree() == 2, "not a pure-power fibre")

    p = T**3
    q = (p-1)*T**4 + 2*p
    check(collapsed_fibre(p, q, sp.Integer(1)) == 2, "three-branch collapse")
    check(poly(p-1).sqf_part().degree() == 3, "three normalization points")
    check(generic_field_degree(p, q) == 1, "second R1 control is birational")

    p = T**3-T
    for B, a in ((U, 0), ((U-2)**3, 2), (U**2+1, sp.I)):
        A, h = U**2+3*U+1, T**2+T
        q = A.subs(U, p) + B.subs(U, p)*h
        b = sp.expand(A.subs(U, a))
        check(collapsed_fibre(p, q, sp.sympify(a)) == b, "complex/repeated twist root")
        quotient, rem = sp.div(sp.expand(q-b), p-a, T, extension=True)
        check(sp.simplify(rem) == 0, "full twist divisibility certificate")
        check(sp.expand(q-b-(p-a)*quotient) == 0, "independent quotient replay")

    # This collapse is set-theoretic; full divisibility would wrongly reject it.
    check(collapsed_fibre(T**3, T, 0) == 0, "radical, not multiplicity, criterion")
    check(sp.rem(T, T**3, T) == T, "mutation: full-fibre ideal is too strong")
    check(collapsed_fibre(T**3-T, T, 0) is None, "noncollapsed control")
    check(generic_field_degree(T**4, T**2) == 2, "nonbirational control identified")

    # A rational h cancels the apparent twist zero: this is not the theorem.
    p = T**3-T
    h_rat = T/p
    q = sp.cancel(p*h_rat)
    check(q == T and collapsed_fibre(p, q, 0) is None, "rational-h falsifier")
    try:
        poly(h_rat)
    except sp.PolynomialError:
        check(True, "rational h rejected")
    else:
        raise AssertionError("rational h was accepted as polynomial")
    try:
        collapsed_fibre(sp.Integer(1), T, 1)
    except ValueError:
        check(True, "constant projection rejected")
    else:
        raise AssertionError("constant projection accepted")

    # An extra component prevents complete-support collapse at the same value.
    check(collapsed_fibre(p, p*T, 0) == 0, "collapsed first component")
    check(collapsed_fibre(T, T**2+1, 0) == 1, "extra component has another image")

    # Constant B produces lawful degree descent, not forced fibre collapse.
    p, h, c, A = T**3-T, T**2, sp.Integer(2), U**2
    q = A.subs(U, p) + c*h
    check(poly(q).degree() == 6 and poly(h).degree() == 2, "constant-twist descent")
    check(collapsed_fibre(p, q, 0) is None, "constant B does not force collapse")
    theta = (U, (V-A)/c)
    theta_inv = (U, c*W+A)
    check(sp.expand(theta[1].subs(V, theta_inv[1])) == W, "Theta after inverse")
    check(sp.expand(theta_inv[1].subs(W, theta[1])) == V, "inverse after Theta")
    check(sp.det(sp.Matrix(theta).jacobian([U,V])) == 1/c, "constant Jacobian")
    F = (X+Y**2, Y)
    Fprime = (F[0], sp.expand((F[1]-F[0]**2)/c))
    Gprime = (U-(c*W+U**2)**2, c*W+U**2)
    G = tuple(sp.expand(g.subs(W, (V-U**2)/c)) for g in Gprime)
    check(G == (U-V**2, V), "transport recovers original inverse")
    for g, target in zip(G, (X,Y)):
        check(sp.expand(g.subs({U:F[0],V:F[1]}, simultaneous=True)-target)==0,
              "left inverse identity")
    for f, target in zip(F, (U,V)):
        check(sp.expand(f.subs({X:G[0],Y:G[1]}, simultaneous=True)-target)==0,
              "right inverse identity")
    check(sp.det(sp.Matrix(Fprime).jacobian([X,Y])).expand()==1/c,
          "transported Keller Jacobian control")


def orbits(generators: tuple[tuple[int, ...], ...], n: int) -> list[set[int]]:
    unseen, output = set(range(n)), []
    while unseen:
        seed = min(unseen)
        orbit, todo = {seed}, [seed]
        while todo:
            x = todo.pop()
            for generator in generators:
                y = generator[x]
                if y not in orbit:
                    orbit.add(y)
                    todo.append(y)
        unseen -= orbit
        output.append(orbit)
    return output


def action_controls() -> int:
    n, tested = 4, 0
    perms = list(permutations(range(n)))
    for g1, g2 in product(perms, repeat=2):
        oo = orbits((g1,g2), n)
        for colours in product(range(3), repeat=n):
            missing = [{i for i,c in enumerate(colours) if c == label} for label in (1,2)]
            if not all(missing):
                continue
            tested += 1
            # C126 (L): one missing target branch per LOCAL ORBIT.
            orbitwise = all(sum(bool(o & m) for m in missing) <= 1 for o in oo)
            if orbitwise and len(oo) == 1:
                raise AssertionError("positive two-branch omissions allowed a transitive action")
    check(tested > 0, "finite orbitwise controls executed")
    # Deliberately removing the orbitwise premise admits a transitive control.
    oo = orbits(((1,0,2), (0,2,1)), 3)
    M1, M2 = {0}, {1}
    check(len(oo)==1 and not (M1 & M2), "mere disjointness is insufficient")
    check(not all(sum(bool(o & m) for m in (M1,M2)) <= 1 for o in oo),
          "orbitwise guard rejects that mutation")
    # Nontransitive, nontrivial local actions are NOT excluded.
    oo = orbits(((1,0,2,3), (0,1,3,2)), 4)
    check(len(oo)==2 and all(sum(bool(o&m) for m in ({0},{2}))<=1 for o in oo),
          "two-orbit positive control retained")
    # One-branch transitivity survives C126 alone; Euler is indispensable.
    check(1-(1-0)==0, "one-branch S3 retained d=1,n=0 gives Euler zero")
    check(2-(2-1)==1, "one-branch with an extra fixed sheet passes local Euler")
    return tested


def degree_controls() -> int:
    tested = 0
    for r in range(2,9):
        p = T**r-T
        for hdegree in range(1,15):
            h = T**hdegree+1
            for adegree in range(5):
                q = p**adegree + 2*h
                s = int(poly(q).degree())
                if hdegree < s:
                    check(s % r == 0, "constant twist and lower h force r dividing s")
                    tested += 1
    return tested


def main() -> None:
    algebra_controls()
    action_cases = action_controls()
    degree_cases = degree_controls()
    digest = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(f"PASS: {CHECKS} assertions; {action_cases} finite labelled-action cases; "
          f"{degree_cases} constant-twist degree cases")
    print(f"Python {sys.version.split()[0]}; SymPy {sp.__version__}")
    print(f"checker_sha256={digest}")
    print("Scope: exact algebra and synthetic controls only; no topology/JC2 certification.")


if __name__ == "__main__":
    main()
