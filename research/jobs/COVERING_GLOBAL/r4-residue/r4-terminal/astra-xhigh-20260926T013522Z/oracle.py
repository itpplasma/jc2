#!/usr/bin/env python3
"""Exact regression oracles; not a universal proof or source realization."""
import json
import sympy as sp

ell, c, z = sp.symbols("ell c z")
q = -z**2 / 2 - 2*c*z/(ell-1) + c**2/(2*ell)
expected = c**2*(ell+1)**2/(2*ell*(ell-1)**2)
assert sp.cancel(q.subs(z, -2*c/(ell-1)) - expected) == 0

u, v = sp.symbols("u v")
rows = []
for m in range(2, 9):
    l = 2*m-1
    r = u**2 - sp.Rational(2, m-1)*u*v**l - v**(2*l)/l
    s = u*v
    jac = sp.diff(r, u)*sp.diff(s, v)-sp.diff(r, v)*sp.diff(s, u)
    assert sp.expand(jac-2*(u+v**l)**2) == 0
    residual = -sp.Rational(m*m, (m-1)**2*l)
    assert sp.expand(r-(u-v**l/(m-1))**2-residual*v**(2*l)) == 0

    # Independent local oracle: the derivative ideal's quotient has basis
    # 1,v,...,v^(2*l-2), not an assumed genus value from the rewritten curve.
    gb = sp.groebner([sp.diff(r, u), sp.diff(r, v)], u, v, domain=sp.QQ)
    assert [p.LM(order=gb.order).exponents for p in gb.polys] == [(1, 0), (0, 2*l-1)]
    milnor_number = 2*l-1
    local_branches = 2
    local_genus = (milnor_number-local_branches+1)//2
    assert local_genus == 2*m-2

    # Negative coordinate control: s=epsilon is C*, hence genus zero.
    assert sp.expand(s.subs(u, 1/v)) == 1

    # Deliberately cancel the critical-section coefficient. The mutation
    # must fail the same marked critical-divisor condition, not silently pass.
    g = -u**2/2-sp.Rational(2, l-1)*u*v**l+v**(2*l)/(2*l)
    coeff = sp.Rational((l+1)**2, 2*l*(l-1)**2)
    euler = v*sp.diff(g, v)-u*sp.diff(g, u)
    assert sp.expand(euler-(u-v**l)**2) == 0
    mutant = g-coeff*v**(2*l)
    assert sp.expand(mutant+(u+sp.Rational(2, l-1)*v**l)**2/2) == 0
    mutant_jac = v*sp.diff(mutant, v)-u*sp.diff(mutant, u)
    assert sp.expand(mutant_jac.subs(u, v**l)) != 0
    rows.append({"m": m, "milnor_number": milnor_number, "local_genus": local_genus})

profiles = [(g, 9-2*g) for g in range(5)]
survivors = [(g, k) for g, k in profiles if g >= 2 and k >= 1]
assert survivors == [(2, 5), (3, 3), (4, 1)]
print(json.dumps({"symbolic_coefficient": "PASS", "controls": rows,
                  "mutated_controls_rejected": 7, "survivors": survivors}, indent=2))
