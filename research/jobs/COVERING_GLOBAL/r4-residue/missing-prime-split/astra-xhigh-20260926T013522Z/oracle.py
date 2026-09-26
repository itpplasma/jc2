#!/usr/bin/env python3
"""Exact bounded oracle for the C3 hostile control; not a Keller proof."""
import json
import sympy as sp

u, v, w = sp.symbols("u v w")


def jac(a, b):
    return sp.expand(sp.diff(a, u)*sp.diff(b, v)
                     - sp.diff(a, v)*sp.diff(b, u))


def zero_fiber_length(a, b):
    gb = sp.groebner([a, b], u, v, order="lex", domain=sp.QQ)
    leading = [p.LM(order=gb.order).exponents for p in gb.polys]
    u_bound = min(i for i, j in leading if j == 0)
    v_bound = min(j for i, j in leading if i == 0)
    return sum(not any(i >= a and j >= b for a, b in leading)
               for i in range(u_bound) for j in range(v_bound))


rows = []
for m in (2, 3, 5):
    ell = 2*m-1
    r = u*u - sp.Rational(2, m-1)*u*v**ell - v**(2*ell)/ell
    s = u*v
    h = {u: -u, v: -v}
    expected_j = 2*(u+v**ell)**2
    assert sp.expand(jac(r, s)-expected_j) == 0
    assert sp.expand(r.xreplace(h)-r) == 0
    assert sp.expand(s.xreplace(h)-s) == 0
    r_on_e = sp.expand(r.subs(u, -v**ell))
    coefficient = sp.Rational(2*m*m, (m-1)*(2*m-1))
    assert r_on_e == coefficient*v**(4*m-2)
    assert sp.expand(s.subs(u, -v**ell)) == -v**(2*m)
    length = zero_fiber_length(r, s)
    assert length == 4*m
    # The etale open is exactly w != 0, via u = w-v**ell.
    assert sp.expand((u+v**ell).subs(u, w-v**ell)) == w
    assert sp.expand(expected_j.subs(u, w-v**ell)) == 2*w*w
    # Negative mutation destroys both the deck involution and squared Jacobian.
    mutated_r = r+v
    assert sp.expand(mutated_r.xreplace(h)-mutated_r) == -2*v
    assert sp.expand(jac(mutated_r, s)-expected_j) == -v
    rows.append({"m": m, "zero_fiber_length": length,
                 "jacobian_squared": True, "deck_involution": True,
                 "mutation_rejected": True})

assert jac(u, v) == 1
assert zero_fiber_length(u, v) == 1
print(json.dumps({"field": "QQ", "variable_order": ["u", "v"],
                  "groebner_order": "lex", "denominators": "m-1, 2*m-1",
                  "scope": "finite control identities, not universal proof",
                  "identity_keller_control": "pass", "controls": rows}, indent=2))
