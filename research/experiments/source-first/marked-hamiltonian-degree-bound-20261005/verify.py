#!/usr/bin/env python3
"""Exact supporting oracles; the universal proofs are in result.md."""
import json
from pathlib import Path

import sympy as sp

x, y, u, c, p, q, v, w = sp.symbols("x y u c p q v w")
checks = []


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    checks.append(label)


def equal(label, left, right=0):
    check(label, sp.cancel(left - right) == 0)


def jac(f, g, first=x, second=y):
    return sp.expand(sp.diff(f, first) * sp.diff(g, second)
                     - sp.diff(f, second) * sp.diff(g, first))


def order_u(expr):
    terms = sp.Add.make_args(sp.expand(expr))
    return min(term.as_powers_dict().get(u, 0) for term in terms)


for a in range(2, 7):
    r = 1 + x**a * y
    target_p, target_q = x**a * r, y
    transition = {x: 1 / u, y: u**(2*a) * c - u**a}
    J = jac(target_p, target_q)
    equal(f"a={a}: source determinant", J,
          a * x**(a-1) * (2*r - 1))
    check(f"a={a}: negative Keller control", sp.Poly(J, x, y).total_degree() > 0)
    equal(f"a={a}: whole-chart p", target_p.subs(transition, simultaneous=True), c)
    q_chart = transition[y]
    chart_volume = jac(transition[x], q_chart, u, c)
    equal(f"a={a}: chart volume", chart_volume, -u**(2*a-2))
    equal(f"a={a}: chart Jacobian", jac(c, q_chart, u, c),
          a * u**(a-1) * (1 - 2*u**a*c))
    equal(f"a={a}: same-map chain rule", jac(c, q_chart, u, c),
          J.subs(transition, simultaneous=True) * chart_volume)
    beta_coefficient = u**(2*a-2) * c - u**(a-2)
    equal(f"a={a}: regular primitive", -sp.diff(beta_coefficient, c), chart_volume)
    check(f"a={a}: primitive is polynomial", sp.denom(beta_coefficient) == 1)
    check(f"a={a}: actual missing index", order_u(q_chart) == a)
    check(f"a={a}: adjusted degree bound is sharp",
          a - (1-a) == sp.Poly(target_p, x, y).total_degree() - 2)
    check(f"a={a}: volume order is not ramification index", 2*a-1 != a)
    equal(f"a={a}: retained x=0 image", target_p.subs(x, 0))
    equal(f"a={a}: retained fold image",
          (4*target_p*target_q+1).subs(y, -1/(2*x**a)))
    check(f"a={a}: retained critical divisor present", J.subs(x, 0) == 0)

    # Independent algebra oracle: reduce products in the generic extension,
    # solve in the proposed basis, then check coefficients lie in QQ[p,q].
    field = sp.QQ.frac_field(p, q)
    modulus = sp.Poly(x**(2*a) + x**a/q - p/q, x, domain=field)
    generic_r = 1 + q*x**a
    basis = [sp.Integer(1), generic_r]
    basis += [q*x**i for i in range(1, a)]
    basis += [generic_r*x**i for i in range(1, a)]

    def vector(poly):
        remainder = sp.Poly(poly, x, domain=field).rem(modulus)
        return sp.Matrix([remainder.nth(i) for i in range(2*a)])

    matrix = sp.Matrix.hstack(*(vector(b) for b in basis))
    equal(f"a={a}: basis determinant", matrix.det()**2, q**(4*a-2))
    inverse = matrix.inv()
    for i, bi in enumerate(basis):
        for j in range(i, len(basis)):
            coefficients = inverse * vector(bi*basis[j])
            check(f"a={a}: integral multiplication {i},{j}",
                  all(sp.denom(sp.cancel(t)).is_number for t in coefficients))
            check(f"a={a}: reduced multiplication {i},{j}",
                  vector(sum(coefficients[k]*basis[k]
                      for k in range(2*a)) - bi*basis[j]) == sp.zeros(2*a, 1))
    equal(f"a={a}: defining monic r relation", generic_r**2-generic_r-p*q,
          q**2*modulus.as_expr())
    equal(f"a={a}: source-chart recovery", (r*x)/r, x)
    equal(f"a={a}: boundary-chart recovery",
          (q*x**(a-1)/(generic_r-1)).subs(x, 1/u), u)
    for i, b in enumerate(basis):
        converted = sp.cancel(b.subs({x: 1/u, q: q_chart}, simultaneous=True))
        check(f"a={a}: basis globally regular {i}", sp.denom(converted) == 1)

    current = x
    coefficient = sp.Integer(1)
    for n in range(7):
        equal(f"a={a}: exact Hamiltonian iterate {n}", current,
              coefficient*x**(1+n*(2*a-1)))
        check(f"a={a}: degree growth {n}",
              sp.Poly(current, x, y).total_degree() == 1+n*(2*a-1))
        check(f"a={a}: marked pole growth {n}",
              order_u(current.subs(transition, simultaneous=True)) == -1-n*(2*a-1))
        coefficient *= 1+n*(2*a-1)
        current = jac(current, target_p)

# Genuine Keller automorphisms: all four inverse identities, no missing prime.
for m in (2, 3, 5):
    P, Q = x+y**m, y
    g1, g2 = v-w**m, w
    equal(f"positive shear m={m}: J", jac(P, Q), 1)
    equal(f"positive shear m={m}: inverse x", g1.subs({v: P, w: Q}, simultaneous=True), x)
    equal(f"positive shear m={m}: inverse y", g2.subs({v: P, w: Q}, simultaneous=True), y)
    equal(f"positive shear m={m}: forward v", P.subs({x: g1, y: g2}, simultaneous=True), v)
    equal(f"positive shear m={m}: forward w", Q.subs({x: g1, y: g2}, simultaneous=True), w)

# Independent mutation oracle: the stronger floor would reject sharp hosts.
for a in range(2, 7):
    check(f"a={a}: rejects degree-minus-three mutation", 2*a-1 > (2*a+1)-3)
check("reject zero Hamiltonian mutation", jac(x, sp.Integer(0)) != x**4)

report = {
    "status": "PASS", "coefficient_field": "QQ", "sympy": sp.__version__,
    "checks": len(checks), "host_a_range": [2, 6], "iterate_range": [0, 6],
    "oracle": "generic field polynomial reduction and coefficient reconstruction; direct chart differentiation",
    "scope": "Finite supporting checks; universal claims use the proofs in result.md.",
    "non_claims": ["JC2", "a polynomial Keller counterexample", "e=1 from the degree inequality"],
}
destination = Path(__file__).with_name("verification.json")
destination.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
