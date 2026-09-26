#!/usr/bin/env python3
"""Exact behavioral oracles for the control; no actual Keller-source claim."""
import json
from pathlib import Path

import sympy as sp

x, y, u, c, z, v = sp.symbols("x y u c z v")
checks = {}


def zero(name, expression):
    residual = sp.factor(sp.cancel(expression))
    checks[name] = {"pass": residual == 0, "residual": str(residual)}


def truth(name, value, detail):
    checks[name] = {"pass": bool(value), "detail": detail}


def jac(p, q):
    return sp.diff(p, x) * sp.diff(q, y) - sp.diff(p, y) * sp.diff(q, x)


B = 4*y**2 + 1/(4*y**2)
f = 16*y**4 - 4*x*y**2 + 1
P = y**2
Q = (B-x)/(2*y)
H = -x*y/2 + sp.Rational(2, 3)*y**3 + sp.Rational(3, 8)/y
swap = {x: 2*B-x, y: -y}
pull = lambda expression: expression.subs(swap, simultaneous=True)

zero("rational_source_J_is_one", jac(P, Q)-1)
zero("source_primitive_dx", P*sp.diff(Q, x)-sp.diff(H, x))
zero("source_primitive_dy", P*sp.diff(Q, y)-x-sp.diff(H, y))
zero("involution_order_two_x", pull(2*B-x)-x)
zero("involution_order_two_y", pull(-y)-y)
zero("involution_preserves_P", pull(P)-P)
zero("involution_preserves_Q", pull(Q)-Q)
zero("full_primitive", pull(H)-H-(sp.Rational(8, 3)*y**3-1/(2*y)))
zero("full_incidence_form", sp.diff(pull(H)-H, y)-(x+(2*B-x)))
zero("radial_origin_incidence", x*(-y)-y*(2*B-x)+2*y*B)

# Exhaust the two factors of equal-P, with 2y a unit on the source.
Qsecond = Q.subs({x: z, y: v}, simultaneous=True)
zero("equal_P_factorization", P-v**2-(y-v)*(y+v))
zero("diagonal_branch", (Qsecond-Q).subs(v, y)-(x-z)/(2*y))
zero("offdiagonal_branch", (Qsecond-Q).subs(v, -y)-(x+z-2*B)/(2*y))

curve_c = u**2+u**-2
A = sp.Rational(2, 3)*u**3+2/u
zero("curve_primitive", sp.diff(A, u)-u*sp.diff(curve_c, u))
zero("curve_anti_invariance", A.subs(u, -u)+A)
relation = u**4-c*u**2+1
zero("curve_ring", relation.subs(c, curve_c))
zero("unit_inverse", sp.rem(u*(c*u-u**3)-1, relation, u))
companion = sp.Matrix.hstack(*[
    sp.Matrix([sp.Poly(sp.rem(u**(j+1), relation, u), u).nth(i)
               for i in range(4)]) for j in range(4)
])
zero("separation_norm", companion.det()-1)
zero("fibre_plus_two", relation.subs(c, 2)-(u**2-1)**2)
zero("fibre_minus_two", relation.subs(c, -2)-(u**2+1)**2)
zero("critical_divisor", sp.diff(curve_c, u)*u**3/2-(u**4-1))
for name, differential in [
    ("zero", u*sp.diff(curve_c, u)),
    ("infinity", (u*sp.diff(curve_c, u)).subs(u, 1/v)*(-1/v**2)),
]:
    parameter = u if name == "zero" else v
    zero("curve_residue_at_"+name, sp.residue(differential, parameter, 0))

Qpoly = y*f
zero("polynomial_control_J", jac(P, Qpoly)-8*y**4)
zero("polynomial_control_immersion_at_zero", sp.diff(Qpoly, y).subs(y, 0)-1)
zero("polynomial_control_collision", (Qpoly-Qpoly.subs(y, -y))/(2*y)-f)
zero("restricted_polynomial_primitive", (H-(x*y-sp.Rational(16, 3)*y**3)).subs(x, B))
V0 = 2*x**2*y-8*x*y**3-2*y
zero("deformed_source_normal_constraint", sp.div(8*y**3*V0-1, f, x, y)[1])

r0 = 4*x*y-16*y**3
zero("completion_unit", y*r0-(1-f))
for N in [1, 2, 4]:
    QN = sp.expand(f*r0**3/8 * sum(sp.binomial(j+2, 2)*f**j for j in range(N)))
    JN = sp.expand(jac(P, QN))
    zero(f"jet_{N}_global_divisibility", sp.div(JN-1, f**N, x, y)[1])
    zero(f"jet_{N}_retains_curve", sp.div(QN, f, x, y)[1])
    zero(f"jet_{N}_fails_on_omitted_line", JN.subs(y, 0))

# Deliberate mutation: J remains one, but the source closed form is not exact.
Qmut = Q+y**-2
zero("mutation_preserves_J", jac(P, Qmut)-1)
mut_residue = sp.residue(P*sp.diff(Qmut, y)-x, y, 0)
truth("mutation_rejects_source_exactness", mut_residue == -2,
      f"Nonzero residue {mut_residue}; derivatives of Laurent functions have residue zero.")

report = {
    "status": "PASS" if all(item["pass"] for item in checks.values()) else "FAIL",
    "scope": "Exact controls and identities, not a polynomial A2 Keller source or independent review.",
    "field": "Q; rational-function identities and polynomial division in variable order x,y",
    "localization": "Control inverts y; curve inverts u; no endpoint omitted from residue checks.",
    "checks": checks,
}
Path(__file__).with_name("evidence.json").write_text(json.dumps(report, indent=2)+"\n")
print(json.dumps({"status": report["status"], "checks": len(checks),
                  "failed": [name for name, item in checks.items() if not item["pass"]]}))
raise SystemExit(0 if report["status"] == "PASS" else 1)
