"""Clean-room exact replay of the W16 (8,12) control.

This file deliberately does not import the packet checker.  It reconstructs
the two affine charts, the finite target equations, and the normalized chart
from the displayed source polynomials, then checks the face and boundary
claims by exact SymPy identities.
"""

import json
import sympy as sp


def eq(lhs, rhs=0):
    assert sp.expand(lhs - rhs) == 0, sp.expand(lhs - rhs)


def polynomial(expr, vars_):
    """Return an expanded polynomial after cancelling Laurent denominators."""
    out = sp.cancel(expr)
    assert sp.denom(out) == 1, out
    return sp.Poly(sp.expand(out), *vars_)


def weight(term, u, z):
    powers = term.as_powers_dict()
    return sp.Rational(powers.get(u, 0)) - sp.Rational(powers.get(z, 0))


def lowest(expr, u, z):
    terms = sp.expand(expr).as_ordered_terms()
    values = [weight(term, u, z) for term in terms]
    w = min(values)
    return w, sp.expand(sum(term for term, val in zip(terms, values) if val == w))


def main():
    s, t, h, j, g = sp.symbols("s t h j g")
    v, U, W = sp.symbols("v U W")

    # The two claimed smooth chart presentations of the affine surface.
    rels = (h**2 - t*j, t*g - h*(j + 1), h*g - j*(j + 1))
    chart_one = {h: s*t, j: s**2*t, g: s**3*t + s}
    for rel in rels:
        eq(rel.subs(chart_one))

    chart_two = {
        j: v*g - 1,
        h: v*(v*g - 1),
        t: v**2*(v*g - 1),
    }
    for rel in rels:
        eq(rel.subs(chart_two))

    # On the overlap, v=h/j=1/s; the recovered coordinates agree.
    overlap = {v: 1/s, g: chart_one[g]}
    expected_overlap = {"j": s**2*t, "h": s*t, "t": t}
    for name, expr in (("j", chart_two[j]), ("h", chart_two[h]),
                       ("t", chart_two[t])):
        eq(expr.subs(overlap), expected_overlap[name])

    # The target functions and the finite integral equations.
    U_src = g**2 + t
    W_src = -g**3
    eq(g**6 - W_src**2)
    eq(t, U_src - g**2)
    # The cubic equation for j follows on both charts (hence in the domain).
    for substitutions in (chart_one, chart_two):
        eq((j*(j + 1)**2 - t*g**2).subs(substitutions))
    # The target coordinates are algebraically independent on the source open.
    gs = 3*s**2*t + 1
    gt = s**3
    U_s = 2*(s**3*t + s)*gs
    U_t = 2*(s**3*t + s)*gt + 1
    W_s = -3*(s**3*t + s)**2*gs
    W_t = -3*(s**3*t + s)**2*gt
    target_jac = sp.factor(U_s*W_t - U_t*W_s)
    eq(target_jac, 3*(s**3*t + s)**2*(3*s**2*t + 1))
    assert target_jac != 0

    # Boundary cusp and its generic order.
    cusp_pullback = sp.expand(W_src**2 - U_src**3)
    eq(cusp_pullback, -t*(3*g**4 + 3*g**2*t + t**2))
    assert sp.Poly(chart_two[t], v).as_dict().get((2,), None) == -1

    # Same-source normalized chart: x=u^-1, y=Y, with c the boundary
    # coordinate.  All cancellation is checked before polynomial conversion.
    u, c, z = sp.symbols("u c z")
    Y = u**3*c - u**2
    X = u**-1
    G = (X - Y)**3*Y + X - Y
    A = G**2 + Y
    B = -G**3
    Gpoly, Apoly, Bpoly = (polynomial(expr, (c, u)) for expr in (G, A, B))
    assert Gpoly.degree(c) == 4
    assert Apoly.degree(c) == 8
    assert Bpoly.degree(c) == 12
    assert sp.expand(sp.Poly(Gpoly.as_expr(), c).LC()) == -u**12
    assert sp.expand(sp.Poly(Apoly.as_expr(), c).LC()) == u**24
    assert sp.expand(sp.Poly(Bpoly.as_expr(), c).LC()) == u**36

    # Chain-rule Jacobian, including the nonmonomial factor.
    Jcu = sp.det(sp.Matrix([[sp.diff(A, c), sp.diff(A, u)],
                            [sp.diff(B, c), sp.diff(B, u)]]))
    J_expected = 3*u*G**2*(3*(X - Y)**2*Y + 1)
    eq(sp.cancel(Jcu), sp.cancel(J_expected))
    boundary_j = sp.expand(polynomial(sp.cancel(Jcu/u), (c, u)).as_expr())
    assert sp.expand(boundary_j.subs(u, 0)) == -6*c**2
    assert sp.Poly(boundary_j, c).degree() > 0

    # Boundary map and the claimed sharp degrees.
    assert sp.expand(Gpoly.as_expr().subs(u, 0)) == c
    assert sp.expand(Apoly.as_expr().subs(u, 0)) == c**2
    assert sp.expand(Bpoly.as_expr().subs(u, 0)) == -c**3

    # Rebuild the Laurent face independently, using z=u^3 c.
    T = u**2
    Gbar = (u**-1 - (z - T))**3*(z - T) + u**-1 - (z - T)
    Abar = Gbar**2 + (z - T)
    Bbar = -Gbar**3
    H = z*(z - u**-1)**3
    wa, Fa = lowest(Abar, u, z)
    wb, Fb = lowest(Bbar, u, z)
    assert wa == -8 and wb == -12
    eq(Fa, H**2)
    eq(Fb, H**3)
    assert sp.Poly(H, z).degree() == 4
    assert sp.expand(H.subs(z, 0)) == 0
    assert sp.expand(H.subs(z, u**-1)).as_numer_denom()[0] == 0

    Hchart = sp.cancel(H.subs(z, u**3*c))
    eq(Hchart, c*(u**4*c - 1)**3)
    assert sp.Poly(sp.diff(Hchart, c), c).degree() > 0

    # Boundary bounds and the nonlinear-gap range.
    assert sp.Poly(Apoly.as_expr().subs(u, 0), c).degree() == 2
    assert sp.Poly(Bpoly.as_expr().subs(u, 0), c).degree() == 3
    Aplus = sp.expand(Abar - H**2)
    Bplus = sp.expand(Bbar - H**3)
    w_ap, _ = lowest(Aplus, u, z)
    w_bp, _ = lowest(Bplus, u, z)
    assert w_ap + 8 == 3
    assert w_bp + 12 == 3
    assert 3 + 3 <= (8 + 12 - 1) - 1

    # Full approximate-root shortcut is false: A-G^2=Y has c-degree one,
    # while a nonconstant polynomial in G has c-degree divisible by four.
    assert sp.Poly(sp.expand(A - G**2), c).degree() == 1
    assert sp.Poly(Gpoly, c).degree() == 4

    print(json.dumps({
        "status": "PASS-EXACT-CONTROL",
        "sympy": sp.__version__,
        "charts": "two relation charts checked",
        "target_jacobian_nonzero": True,
        "finite_cusp_pullback": True,
        "degrees": [8, 12],
        "leading_coefficients": ["u^24", "u^36"],
        "boundary_degrees": [2, 3],
        "face": "H^2,H^3 with H=z(z-u^-1)^3",
        "relative_gaps": [3, 3],
    }, sort_keys=True))


if __name__ == "__main__":
    main()
