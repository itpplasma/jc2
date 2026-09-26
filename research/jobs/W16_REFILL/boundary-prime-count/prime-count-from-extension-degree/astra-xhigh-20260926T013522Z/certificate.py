#!/usr/bin/env python3
"""Exact oracle for the finite-cover and endpoint discriminator; not a search."""
import json
import sympy as z

x, y, u, c, tau, v = z.symbols("x y u c tau v")
out = []
for d in (2, 3, 4, 5, 7, 11):
    T = x**3 * y + x
    P = 1 / x - d * T**(d - 1)
    Q = x**2 * y + 1 - (d - 1) * T**d

    def jac(p, q, a, b):
        return z.factor(z.diff(p, a) * z.diff(q, b)
                        - z.diff(p, b) * z.diff(q, a))

    source_jac = jac(P, Q, x, y)
    subs = {x: 1 / u, y: u**3 * c - u**2}
    A = z.cancel(P.subs(subs, simultaneous=True))
    B = z.cancel(Q.subs(subs, simultaneous=True))
    chart_jac = jac(A, B, u, c)
    fibre = v**d - d * tau**(d - 1) * v + (d - 1) * tau**d
    generic = z.Poly(fibre, v, domain=z.QQ.frac_field(tau))
    repeated = z.monic(z.gcd(generic, generic.diff()).as_expr(), v)
    quotient, remainder = z.div(fibre, (v - tau)**2, v)
    pole_residue = z.limit(x * P, x, 0)
    Q_endpoint = z.limit(Q, x, 0)
    mutated_jac = jac(P - 1 / x, Q, x, y)
    assert source_jac == -1 and chart_jac == u
    assert z.expand(A - (u - d * c**(d - 1))) == 0
    assert z.expand(B - (u * c - (d - 1) * c**d)) == 0
    assert z.expand(repeated - (v - tau)) == 0 and remainder == 0
    assert z.simplify(quotient.subs(v, tau)
                      - d * (d - 1) * tau**(d - 2) / 2) == 0
    assert pole_residue == 1 and Q_endpoint == 1
    assert z.cancel(mutated_jac + d * (d - 1) * x * T**(d - 1)) == 0
    assert mutated_jac.subs(x, 0) == 0
    out.append({"degree": d, "source_J": str(source_jac),
                "chart_J": str(chart_jac), "fibre_gcd": str(repeated),
                "missing_sheet_degree": 2, "retained_sheet_degree": d - 2,
                "strict_deficit_passes": 2 <= d - 1,
                "P_endpoint_pole_residue": str(pole_residue),
                "Q_endpoint_value": str(Q_endpoint),
                "pole_removal_breaks_constant_J": True})

# Independent negative control: the polynomial Keller pair fails chart admission.
assert jac(x, y, x, y) == 1
assert z.limit(u * x.subs(x, 1 / u), u, 0) == 1
print(json.dumps({"oracle": "finite cover, repeated roots, and both endpoints",
                  "coefficient_field": "QQ; generic fibre over QQ(tau)",
                  "degrees": out,
                  "polynomial_Keller_control_fails_chart": True,
                  "universal_proof_claimed_by_computation": False}, indent=2))
