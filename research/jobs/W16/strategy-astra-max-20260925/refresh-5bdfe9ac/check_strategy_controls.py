"""Exact strategy discriminators; no full-array existence/exclusion claims."""

import json
import sympy as sp

X, Y, u, c, kappa = sp.symbols("X Y u c kappa")
B = X**2 * Y**2 - X
records = []
for d, R, H in (
    (6, 3, X**3 * Y**6 + Y**5),
    (9, 6, B**3 * Y**3 + Y**8),
):
    P, Q = sp.expand(H**2 - kappa * B), sp.expand(H**3 + Y)
    p, q = 2 * d, 3 * d
    pp, qq = sp.Poly(P, Y), sp.Poly(Q, Y)
    a, A, C = (pp.nth(p - i) for i in range(3))
    b, B1, D = (qq.nth(q - i) for i in range(3))
    U, W, T = A / a, C / a, D / b
    lam = sp.Rational(R) / X
    r2 = sp.cancel(
        d * sp.diff(W, X) + 2 * lam * W
        - sp.Rational(2, 3) * (d * sp.diff(T, X) + 2 * lam * T)
        + sp.Rational(1, 2) * (d * U * sp.diff(U, X) + lam * U**2)
    )
    jac = sp.Poly(sp.expand(sp.diff(P, X) * sp.diff(Q, Y)
                           - sp.diff(P, Y) * sp.diff(Q, X)), Y)
    assert a == X**(2 * R) and b == X**(3 * R)
    assert A != 0 and sp.cancel(B1 / b - sp.Rational(3, 2) * U) == 0
    assert r2 == 0 and jac.nth(p + q - 3) == 0
    assert jac.nth(0) == kappa and jac.nth(2) == -2 * kappa * X
    for F in (P, Q):
        # Actual Laurent chart substitution is independent of the weight test.
        image = sp.expand(F.subs({X: u**-2, Y: u**3 * c - u},
                                simultaneous=True))
        sp.Poly(image, u, c)
    records.append({"d": d, "R": R, "U": str(sp.cancel(U)),
                    "R2": 0, "J_Y0": str(jac.nth(0)),
                    "J_Y2": str(jac.nth(2)), "degree_Y_J": jac.degree(),
                    "chart_membership": True})

# Conditional quintic endpoint lead: full R0..R17 implies these zero terms.
z = sp.symbols("z")
aa, ff = sp.symbols("a0:13"), sp.symbols("f0:21")
az = sum(aa[i] * z**i for i in range(13))
fz = sum(ff[i] * z**i for i in range(21))
row = sp.expand(3 * az * sp.diff(fz, z) - 2 * sp.diff(az, z) * fz).coeff(z, 19)
row = sp.expand(row.subs({ff[i]: 0 for i in range(9, 18)}))
assert row == 60 * aa[0] * ff[20] + 55 * aa[1] * ff[19] + 50 * aa[2] * ff[18]
f0 = sp.symbols("f0", nonzero=True)
a1, a2, g0, g1 = sp.symbols("a1 a2 g0 g1")
f1 = sp.Rational(2, 3) * a1 * f0
f2 = (sp.Rational(2, 3) * a2 - a1**2 / 9) * f0
f18 = -g0 / (3 * f0**2)
f19 = -(g1 + 6 * f0 * f1 * f18) / (3 * f0**2)
f20 = -(55 * a1 * f19 + 50 * a2 * f18) / 60
g2 = -3*f0**2*f20 - 6*f0*f1*f19 - (6*f0*f2 + 3*f1**2)*f18
predicted = sp.Rational(5, 12)*a1*g1 + a2*g0/2 - a1**2*g0/3
assert sp.cancel(g2 - predicted) == 0
x, eta, gamma, J, L = sp.symbols("x eta gamma J L")
rho = x**5 * (x - 3)
gate = {a1: 12*J/rho**2, a2: 36*J**2/rho**4 + L/rho**3,
        g0: rho**3, g1: 6*rho*J + rho**3*eta*(2*x + 3)/(27*x**4)}
G2 = L/2 + 5*eta*x*(x - 3)*(2*x + 3)*J/27 + gamma*rho**2
assert sp.cancel(G2 - predicted.subs(gate, simultaneous=True) - gamma*rho**2) == 0

# Cubic limitation: the free-G2 endpoint condition alone adds no J2 cut.
A2 = sp.Function("A2")(x)
G2 = sp.Rational(2, 3) * x**-6 * A2
E2 = (6*sp.diff(x**18, x)*G2 - 12*x**18*sp.diff(G2, x)
      + 8*sp.diff(A2, x)*x**12 - 10*A2*sp.diff(x**12, x))
assert sp.expand(E2) == 0
print(json.dumps({"q2_controls": records,
                  "quintic_conditional_endpoint": "gamma*rho^2",
                  "cubic_free_G2_J2_residual": 0}, indent=2))
