#!/usr/bin/env python3
"""Independent Sonnet review of R30_PRIMARY_INFINITY_FORMULA.

Independent method: recompute the selected-infinity local intersection
number for r=2,3 with Singular's local standard basis (ds ordering) +
vdim, which is an entirely different algorithm from the sympy resultant
valuation used by check_general_polar_rules.py (Groebner-style local
multiplicity vs. Sylvester-resultant order). Also uses DIFFERENT concrete
members of the (2r)x(3r) deformation family than the note's own test
instances (which use coefficients ((i+2*test)%5)-2 for test in {0,1}); here
random integer combinations of the same basis are used instead, so this is
not a replay of the note's own witnesses.

The deformation-basis CONSTRUCTION (which monomials/nullspace define "the
family") is taken as given -- it is a definitional bookkeeping step, not the
disputed claim -- but the resulting polynomial family members and the
disputed VALUE of the selected-infinity intersection number are independently
recomputed end to end.

Also checks the stated exact scope: F(X,0) must be a pure X-monomial (no
other root of F escapes to a different point, or to X=infinity, at s=0),
which is the chart-completeness precondition needed for the resultant-order
reading (and the Singular local vdim reading) to equal the FULL selected-
infinity contribution rather than a subset of it.
Deterministic, no network. No sorry/JC2 claim.
"""
from __future__ import annotations
import random
import subprocess
import sympy as S

x, y, X, s = S.symbols('x y X s')
random.seed(20260919)


def deformation_basis(r):
    """Reused definitional construction from research/r30-general-polar-rules/
    check_general_polar_rules.py: the nullspace basis defining the complete
    (2r)x(3r) deformation family. This defines WHICH family is being tested,
    not the disputed intersection-number claim."""
    mon = [(i, j) for i in range(2 * r + 1) for j in range(3 * r + 1)]
    cols = []
    keys = set()
    for i, j in mon:
        terms = {}
        for h in range(max(0, (1 - i + 2 * j) // 4 + 1)):
            exponent = i - 2 * j + 4 * h
            coeff = S.binomial(i - j, h)
            if exponent <= 1 and coeff:
                terms[exponent, h] = coeff
                keys.add((exponent, h))
        cols.append(terms)
    keys = sorted(keys)
    mat = S.Matrix([[col.get(key, 0) for col in cols] for key in keys])
    return [S.expand(sum(c * x**i * y**j for c, (i, j) in zip(vec, mon)))
            for vec in mat.nullspace()]


def primary_chart(P, D):
    pp = S.Poly(P, x, y)
    phi = S.expand(sum(c * X**i * s**(D - i - j) for (i, j), c in pp.terms()))
    F = S.diff(phi, X)
    G = S.expand(D * phi - s * S.diff(phi, s) - X * S.diff(phi, X))
    return F, G


def to_singular(expr, gens=(X, s)):
    p = S.Poly(S.expand(expr), *gens)
    terms = []
    for mono, c in p.terms():
        c = S.nsimplify(c)
        parts = [f"({c})"]
        for g, e in zip(gens, mono):
            if e == 1:
                parts.append(str(g))
            elif e > 1:
                parts.append(f"{g}^{e}")
        terms.append("*".join(parts))
    return "+".join(terms) if terms else "0"


def singular_local_vdim(F, G):
    script = (
        "ring rr = 0, (X,s), ds;\n"
        f"poly F = {to_singular(F)};\n"
        f"poly G = {to_singular(G)};\n"
        "ideal I = F, G;\n"
        "ideal J = std(I);\n"
        "int d = vdim(J);\n"
        '"VDIM=", d;\n'
        "exit;\n"
    )
    path = '/tmp/claude-1000/-home-ert-proj-jc2-formal/c333489d-497e-4203-ae29-661a47b4840f/scratchpad/_r30_primary_infty.sing'
    with open(path, 'w') as fh:
        fh.write(script)
    out = subprocess.run(['Singular', '-q', path], capture_output=True,
                          text=True, timeout=250)
    assert out.returncode == 0, out.stderr
    for line in out.stdout.splitlines():
        if 'VDIM=' in line:
            return int(line.split('VDIM=')[1].strip())
    raise RuntimeError('vdim not found: ' + out.stdout)


def val(poly, var):
    p = S.Poly(S.expand(poly), var)
    return None if p.is_zero else min(m[0] for m, c in p.terms() if c)


results = []
for r in (2, 3):
    basis = deformation_basis(r)
    assert len(basis) == {2: 12, 3: 27}[r]
    base = (y**2 * (x * x * y - 1))**r + x
    D = 5 * r
    expected = 10 * r * r - 6 * r - 1
    # Two independent, differently-seeded family members per r, distinct
    # from the note's own ((i+2*test)%5)-2 pattern.
    for trial in range(2):
        coeffs = [random.randint(-3, 3) for _ in basis]
        P = S.expand(base + sum(c * b for c, b in zip(coeffs, basis)))
        F, G = primary_chart(P, D)
        F0 = S.expand(F.subs(s, 0))
        # Chart-completeness precondition: F(X,0) must be a pure monomial,
        # i.e. all of F's roots at s=0 collapse to the single point X=0
        # (otherwise the resultant order would aggregate several distinct
        # selected-infinity points, or a branch could sit at X=infinity).
        F0_poly = S.Poly(F0, X)
        F0_terms = [m for m, c in F0_poly.terms() if c != 0]
        pure_monomial = len(F0_terms) == 1
        deg_F = S.degree(S.Poly(F, X), X)
        lead_coeff_F = S.LC(S.Poly(F, X), X)
        no_infinity_branch = (lead_coeff_F.subs(s, 0) != 0)
        via_resultant = val(S.resultant(F, G, X), s)
        via_singular = singular_local_vdim(F, G)
        results.append((r, trial, coeffs[:4], pure_monomial, no_infinity_branch,
                         via_resultant, via_singular, expected))
        assert pure_monomial, ('F(X,0) not a pure monomial -- chart', r, trial)
        assert no_infinity_branch, ('X=infinity branch present', r, trial)
        assert via_resultant == expected, ('resultant mismatch', r, trial, via_resultant)
        assert via_singular == expected, ('SINGULAR VDIM MISMATCH', r, trial, via_singular)

print('r, trial, coeffs[:4], F(X,0) pure monomial, no X=infinity branch, '
      'resultant-order, Singular-local-vdim, expected(10r^2-6r-1)')
for row in results:
    print(row)
print('ALL PASS: review_20260919_sonnet_primary-infinity-formula')
