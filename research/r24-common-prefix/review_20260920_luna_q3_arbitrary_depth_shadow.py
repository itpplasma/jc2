"""Independent Luna audit of the q=3 arbitrary-depth shadow control.

This deliberately rebuilds the displayed Q_N formula and differentiates the
literal bivariate polynomials.  It does not import the packet checker or use a
numeric root: the critical-point claim is checked symbolically on its entire
parametrized curve.
"""
import sympy as sp

x, y, X = sp.symbols("x y X", nonzero=True)
z = x**2 * y
H = y**2 * (z - 1)


def coefficient(j):
    return (-1) ** j * sp.binomial(3 * j + 1, j)


def raw_term(j, r, lam, P):
    M = 4 * j + 2
    value = sp.Integer(0)
    for ell in range(M + 1):
        value += (
            (-1) ** ell
            * sp.binomial(M, ell)
            * P ** (M - ell)
            * H ** (j + r * ell + 1)
            / sp.Integer(j + r * ell + 1)
        )
    return sp.expand(coefficient(j) * value / lam ** (M + 1))


def jacobian(f, g):
    return sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x)


checks = 0
for r, lam, depths in ((2, sp.Integer(2), (0, 1, 2, 3)),
                       (3, sp.Integer(5), (0, 1))):
    P = sp.expand(H ** r + lam * x)
    for N in depths:
        Q = sp.expand(sum(raw_term(j, r, lam, P) for j in range(N + 1)))
        actual = sp.expand(jacobian(P, Q))
        zz, w = sp.symbols("zz w")
        face = zz ** 2 * (zz - 1)
        predicted = sp.diff(face, zz) * sum(
            coefficient(j) * face ** j for j in range(N + 1)
        )
        assert sp.expand(actual - predicted.subs(zz, z)) == 0
        defect = sp.series(predicted.subs(zz, 1 + w) - 1, w, 0, N + 2).removeO()
        assert sp.expand(defect).coeff(w, N + 1) == -coefficient(N + 1)
        checks += 2

for r, lam in ((2, sp.Integer(3)), (3, sp.Integer(5))):
    P = sp.expand(H ** r + lam * x)
    y_curve = sp.Rational(2, 3) / X ** 2
    py_curve = sp.factor(sp.diff(P, y).subs({x: X, y: y_curve}))
    px_curve = sp.factor(sp.diff(P, x).subs({x: X, y: y_curve}))
    expected_px = lam - 4 * r * sp.Rational(-4, 27) ** r / X ** (4 * r + 1)
    assert py_curve == 0
    assert sp.factor(px_curve - expected_px) == 0
    checks += 2

print(f"PASS_LUNA_INDEPENDENT_Q3_SHADOW {checks} exact checks")
