#!/usr/bin/env python3
"""Exact calibrations for the author conic/source-unit argument.

These are behavioral controls, not a certificate of the geometric proof.
Run with the project's SymPy Python. All calculations are over QQ.
"""
import sympy as sp

u, xi, eta, v, z, aa, bb, alpha, beta, gamma = sp.symbols(
    "u xi eta v z aa bb alpha beta gamma"
)
checks = 0


def equal(label, lhs, rhs):
    global checks
    assert sp.cancel(lhs - rhs) == 0, label
    checks += 1


# The actual coordinate change used in the homogeneous conic equation.
quad = aa * bb + beta * aa * z + gamma * bb * z + alpha * z**2
equal(
    "global product completion",
    (aa + gamma * z) * (bb + beta * z)
    - (beta * gamma - alpha) * z**2,
    quad,
)

# Smooth charts: compare omega0=du^dxi/xi and -du^deta/eta.
# With eta=h/xi, the coefficient of du^dxi in the second expression is 1/xi.
for h in (sp.Integer(1), u, u * (u - 1), u**2):
    equal("xi/eta chart gluing", -sp.diff(h / xi, xi) / (h / xi), 1 / xi)
    hp = sp.diff(h, u)
    if hp != 0:
        # Near xi=eta=0 and hp!=0: du=(eta dxi+xi deta)/hp.
        equal("crossing chart volume", -xi / (hp * xi), -1 / hp)

    # Independently derive finite-map trace/discriminant from the quadratic
    # algebra with xi^2-v*xi+h=0, on the basis (1,xi).
    mult_xi = sp.Matrix([[0, -h], [1, v]])
    ident = sp.eye(2)
    mult_eta = v * ident - mult_xi
    assert sp.simplify(mult_xi * mult_eta - h * ident) == sp.zeros(2)
    checks += 1
    trace_pairing = sp.Matrix(
        [[2, sp.trace(mult_xi)], [sp.trace(mult_xi), sp.trace(mult_xi**2)]]
    )
    equal("finite quadratic trace discriminant", trace_pairing.det(), v**2 - 4 * h)
    equal("norm of the removed derivative", (mult_xi - mult_eta).det(), 4 * h - v**2)

    # v=xi+eta on the xi chart: direct differentiation recovers D(v).
    fibre_v = xi + h / xi
    equal("volume ratio from actual mate", xi * sp.diff(fibre_v, xi), xi - h / xi)

# The nonplane mutation has a nonconstant unit after deleting critical points.
t = sp.symbols("t")
v_mut = t + 1 / t
equal("retained nonplane Jacobian factor", t * sp.diff(v_mut, t), t - 1 / t)
equal("inverse of its nonconstant unit", (t - 1 / t) * t / (t**2 - 1), 1)
assert sp.diff(t - 1 / t, t) != 0
checks += 1

# Cohomology dimensions of the two-component fibre come from the node
# evaluation map: two independent component constants must agree.
for degrees in ((1, 1), (2, 1), (2, 2)):
    d0, d1 = degrees
    evaluation = sp.zeros(1, d0 + d1 + 2)
    evaluation[0, 0] = 1
    evaluation[0, d0 + 1] = -1
    h0 = evaluation.cols - evaluation.rank()
    assert h0 == d0 + d1 + 1
    checks += 1
    if degrees == (2, 1):
        assert h0 == 4  # Three marked ends do not give the conic system.
        checks += 1

print(f"PASS: {checks} exact conic, volume, finite-map and mutation calibrations")
