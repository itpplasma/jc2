#!/usr/bin/env python3
"""Exact control replay; not a search and not a proof of degree coverage.

Coefficient field: QQ, extended by symbolic lambda and c2 for family46.
Polynomial variable order: (c,u) or (z,u); Laurent localization: u only.
No saturation, numerical roots, sampling, or omitted parameter cases.
Hand-derived identities in 02-result.md are the behavioral oracle.
"""

import json
import sympy as sp

c, u, z, x, y, lam, c2 = sp.symbols("c u z x y lam c2")


def jac(a, b, first=c):
    return sp.expand(sp.diff(a, first) * sp.diff(b, u)
                     - sp.diff(a, u) * sp.diff(b, first))


def is_monomial_j(a, b):
    value = jac(a, b)
    if value == 0 or value.has(c):
        return False
    return len(sp.Poly(value, u).terms()) == 1


def polynomial(expr, *variables):
    return sp.Poly(sp.expand(expr), *variables)


def laurent_terms(expr):
    result = []
    for term in sp.Add.make_args(sp.expand(expr)):
        powers = term.as_powers_dict()
        zi, ui = powers.get(z, 0), powers.get(u, 0)
        coeff = sp.cancel(term / (z ** zi * u ** ui))
        assert not coeff.has(z, u)
        result.append((int(zi), int(ui), coeff))
    return result


def lowest(expr):
    """Weight(u)=1, weight(z)=-1, used only for the exact (8,12) control."""
    terms = laurent_terms(expr)
    weight = min(ui - zi for zi, ui, _ in terms)
    face = sum(coeff * z ** zi * u ** ui
               for zi, ui, coeff in terms if ui - zi == weight)
    return weight, sp.expand(face)


# Boundary-only control: an actual rational inverse on the image.
boundary_a, boundary_b = c ** 2, c ** 4 + c
assert sp.expand(boundary_b - boundary_a ** 2) == c
assert sp.gcd(sp.degree(boundary_a, c), sp.degree(boundary_b, c)) == 2

# The frozen (4,6) producing family; independently differentiate its formula.
t = u ** 4 - 2 * lam * u
a1 = -lam * u ** 3
r = lam * u ** 5 - 2 * lam ** 2 * u ** 2 - sp.Rational(2, 3) * c2
root = c ** 2 + t
linear = a1 * c + r
a46 = root ** 2 + linear
b46 = (root ** 3 + sp.Rational(3, 2) * root * linear
       + sp.Rational(3, 8) * a1 ** 2
       + 2 * lam ** 2 * (c ** 3 + sp.Rational(3, 2) * t * c
                        + sp.Rational(3, 4) * a1) + c2 * root)
j46 = jac(a46, b46)
oracle46 = (24 * lam ** 5 * u ** 2 - sp.Rational(207, 2) * lam ** 4 * u ** 5
            + sp.Rational(423, 4) * lam ** 3 * u ** 8 - 30 * lam ** 2 * u ** 11)
assert sp.expand(j46 - oracle46) == 0
assert sp.Poly(j46, u).degree() == 11
assert not j46.has(c, c2)
assert j46.subs(lam, 0) == 0
assert not is_monomial_j(a46, b46)

# Positive composite-gcd, single-root leading, monomial-J control.
h = u ** 2 * c + 1
apos = h ** 4 + u
bpos = apos ** 2 + h
assert jac(apos, bpos) == -u ** 2
assert sp.expand(apos - (bpos - apos ** 2) ** 4 - u) == 0
assert (sp.degree(apos, c), sp.degree(bpos, c)) == (4, 8)
assert sp.Poly(apos, c).LC() == u ** 8
assert sp.Poly(bpos, c).LC() == u ** 16
assert is_monomial_j(apos, bpos)
assert not is_monomial_j(apos, bpos + c)
# n=2, e=3 would require q=-1; it is deliberately not a source control.
assert 2 - 3 < 1

# Same-source (8,12) control: transform the original source, then substitute.
ss, tt, hh, jj, gg, vv = sp.symbols("ss tt hh jj gg vv")
relations = (hh ** 2 - tt * jj, tt * gg - hh * (jj + 1),
             hh * gg - jj * (jj + 1))
retained = {tt: tt, hh: ss * tt, jj: ss ** 2 * tt, gg: ss ** 3 * tt + ss}
infinity = {tt: vv ** 2 * (vv * gg - 1), hh: vv * (vv * gg - 1),
            jj: vv * gg - 1, gg: gg}
for relation in relations:
    assert sp.expand(relation.subs(retained, simultaneous=True)) == 0
    assert sp.expand(relation.subs(infinity, simultaneous=True)) == 0
integral_j = jj * (jj + 1) ** 2 - tt * gg ** 2
assert sp.expand(integral_j.subs(retained, simultaneous=True)) == 0
assert sp.expand(integral_j.subs(infinity, simultaneous=True)) == 0
cusp = gg ** 6 - (gg ** 2 + tt) ** 3
assert sp.expand(cusp + tt * (3 * gg ** 4 + 3 * gg ** 2 * tt + tt ** 2)) == 0
assert sp.Poly(sp.expand(cusp.subs(infinity, simultaneous=True)), vv).nth(2) == 3 * gg ** 4

source_g = (x - y) ** 3 * y + x - y
source_p, source_q = source_g ** 2 + y, -source_g ** 3
assert (polynomial(source_p, x, y).total_degree(),
        polynomial(source_q, x, y).total_degree()) == (8, 12)
assert sp.Poly(source_p, y).LC() == 1
assert sp.Poly(source_q, y).LC() == 1
source_j = sp.expand(sp.diff(source_p, x) * sp.diff(source_q, y)
                     - sp.diff(source_p, y) * sp.diff(source_q, x))
assert sp.expand(source_j - 3 * source_g ** 2 * (3 * (x - y) ** 2 * y + 1)) == 0

ych = u ** 3 * c - u ** 2
gch = sp.expand(source_g.subs({x: u ** -1, y: ych}, simultaneous=True))
ach = sp.expand(gch ** 2 + ych)
bch = sp.expand(-gch ** 3)
polynomial(gch, c, u)
polynomial(ach, c, u)
polynomial(bch, c, u)
assert (sp.degree(gch, c), sp.degree(ach, c), sp.degree(bch, c)) == (4, 8, 12)
assert (sp.Poly(ach, c).LC(), sp.Poly(bch, c).LC()) == (u ** 24, u ** 36)
assert (gch.subs(u, 0), ach.subs(u, 0), bch.subs(u, 0)) == (c, c ** 2, -c ** 3)
jch = jac(ach, bch)
chain_j = sp.expand(3 * u * gch ** 2 * (3 * (u ** -1 - ych) ** 2 * ych + 1))
assert sp.expand(jch - chain_j) == 0
assert polynomial(jch / u, c, u).as_expr().subs(u, 0) == -6 * c ** 2
assert not is_monomial_j(ach, bch)

# Independent substitution route for the Laurent forms and their initial faces.
abar = sp.expand(source_p.subs({x: u ** -1, y: z - u ** 2}, simultaneous=True))
bbar = sp.expand(source_q.subs({x: u ** -1, y: z - u ** 2}, simultaneous=True))
assert sp.expand(abar.subs(z, u ** 3 * c) - ach) == 0
assert sp.expand(bbar.subs(z, u ** 3 * c) - bch) == 0
wa, fa = lowest(abar)
wb, fb = lowest(bbar)
face_root = z * (z - u ** -1) ** 3
assert (wa, wb) == (-8, -12)
assert sp.expand(fa - face_root ** 2) == 0
assert sp.expand(fb - face_root ** 3) == 0
assert jac(fa, fb, z) == 0
assert lowest(abar - fa)[0] - wa == 3
assert lowest(bbar - fb)[0] - wb == 3

eta_terms = []
for expr, degree in ((abar, 8), (bbar, 12)):
    for zi, ui, _ in laurent_terms(expr):
        assert ui >= -(degree - zi), "source total-degree pole bound"
        assert ui + 3 * zi >= 0, "actual chart polynomiality"
        if zi < degree:
            eta_terms.append(sp.Rational(-ui, degree - zi))
assert max(eta_terms) == 1
assert sp.degree(ach.subs(u, 0), c) == sp.Rational(8, 4)
assert sp.degree(bch.subs(u, 0), c) == sp.Rational(12, 4)

root_ch = sp.expand(face_root.subs(z, u ** 3 * c))
assert sp.expand(root_ch - c * (u ** 4 * c - 1) ** 3) == 0
assert sp.expand(sp.diff(root_ch, c)
                 - (u ** 4 * c - 1) ** 2 * (4 * u ** 4 * c - 1)) == 0
assert sp.degree(sp.diff(root_ch, c), c) > 0
assert sp.degree(ach - gch ** 2, c) == 1
assert jac(root_ch ** 2, root_ch ** 3) == 0
assert not is_monomial_j(root_ch ** 2, root_ch ** 3)

# Congruence oracle for the remainder lemma: the discarded linear terms
# are divisible by H^(min(2,3)-1)=H for this exact example, independently
# of whether the full Jacobian is monomial.
linear_j = sp.expand(jac(abar, bbar, z) - jac(abar - fa, bbar - fb, z))
quotient = sp.cancel(linear_j / face_root)
assert not sp.denom(quotient).has(z)

print(json.dumps({
    "status": "EXACT-COMPUTATION-SCOPED",
    "sympy_version": sp.__version__,
    "boundary_control": "birational; gcd=2; no two-variable source claimed",
    "family46": "four nonzero u coefficients for lambda!=0; J=0 for lambda=0",
    "positive_control": {"degrees": [4, 8], "J": "-u^2", "u_in_target_ring": True,
                         "source_q_would_be": -1},
    "source_control": {"degrees": [8, 12], "q": 1, "n": 3, "e": 2,
                       "eta": 1, "g": 4, "m": 1, "boundary_degrees": [2, 3],
                       "relative_gaps": [3, 3], "Delta": 18,
                       "monomial_J": False, "J_over_u_at_boundary": "-6*c^2",
                       "common_root_coordinate": False},
    "mutations": "zero-J faces, lambda=0, and B->B+c correctly rejected",
    "non_claim": "No universal degree theorem, geometry verification, or independent proof review."
}, indent=2, sort_keys=True))
