"""Exact checks for report.md Section 2.3.

Three polynomials printed in
  E. Artal Bartolo, P. Cassou-Nogues, I. Luengo Velasco,
  "Exemples de polynomes dont toutes les fibres sont lisses et irreductibles",
  Cours de l'institut Fourier S24 (1993) 11-23,
  http://www.numdam.org/item/CIF_1993__S24__11_0/
are checked against the support conditions of
research/counterexample-target-20260910/interior-collapse.md, Section 1,
and against nowhere-vanishing gradient.

The polynomials are cited mathematical objects. Every line of verification here
is written for this repository; the source verifies mu = 0 by a different route
(Eisenbud-Neumann splice diagrams plus Suzuki's formula).

Run:  python3 check_witnesses.py
"""

import math
import sympy as sp

x, y = sp.symbols("x y")


def swap_xy(expr):
    t = sp.Symbol("__t")
    return sp.expand(expr.subs({x: t, y: x}).subs({t: y}))


def check(name, f, printed_page):
    f = sp.expand(f)
    d = sp.total_degree(f)
    P = sp.Poly(f, x, y)
    top = sum(
        c * x ** m[0] * y ** m[1]
        for m, c in zip(P.monoms(), P.coeffs())
        if sum(m) == d
    )

    # nowhere-vanishing gradient <=> (f_x, f_y) is the unit ideal
    fx, fy = sp.expand(sp.diff(f, x)), sp.expand(sp.diff(f, y))
    gb = sp.groebner([fx, fy], x, y, order="lex")
    unit_ideal = list(gb.exprs) == [sp.Integer(1)]

    # orient so that deg_x <= deg_y, matching 0 < alpha < beta
    g = swap_xy(f) if sp.degree(f, x) > sp.degree(f, y) else f
    Q = sp.Poly(g, x, y)
    ms = Q.monoms()
    dx = max(m[0] for m in ms)
    dy = max(m[1] for m in ms)
    pw = math.gcd(dx, dy)
    alpha, beta = dx // pw, dy // pw

    top_row = sp.expand(
        sum(c * x ** m[0] for m, c in zip(Q.monoms(), Q.coeffs()) if m[1] == dy)
    )
    right_col = sp.expand(
        sum(c * y ** m[1] for m, c in zip(Q.monoms(), Q.coeffs()) if m[0] == dx)
    )
    strip = max(m[1] - m[0] for m in ms)

    results = {
        "degree": d,
        "top form": sp.factor(top),
        "(alpha,beta,p)": (alpha, beta, pw),
        "0<alpha<beta": 0 < alpha < beta,
        "gcd(alpha,beta)=1": math.gcd(alpha, beta) == 1,
        "support in rectangle": all(m[0] <= dx and m[1] <= dy for m in ms),
        "corner coefficient 1": Q.coeff_monomial(x ** dx * y ** dy) == 1,
        "pure top row = x^(alpha p)": top_row == x ** dx,
        "pure right column = y^(beta p)": right_col == y ** dy,
        "signed strip j-i <= (beta-alpha)p": strip <= (beta - alpha) * pw,
        "grad nowhere zero (unit ideal)": unit_ideal,
    }
    print("=" * 72)
    print(name, " -- printed p.", printed_page)
    for k, v in results.items():
        print("   %-34s %s" % (k, v))
    booleans = [v for k, v in results.items() if isinstance(v, bool)]
    print("   ALL CONDITIONS PASS:", all(booleans))
    return all(booleans)


# --------------------------------------------------------------------------
# Section 2.6 checks: convenience, Newton degeneracy of outer faces, and
# Oka Corollary (6.2) applied to interior-collapse.md Section 5.
# --------------------------------------------------------------------------


def outer_faces(P):
    """Faces of conv({0} u supp(P)) that do not contain the origin."""
    pts = set(P.monoms()) | {(0, 0)}
    hull = sp.convex_hull(*[sp.Point(*q) for q in pts])
    verts = [tuple(map(int, (v.x, v.y))) for v in hull.vertices]
    faces = []
    for k in range(len(verts)):
        a, b = verts[k], verts[(k + 1) % len(verts)]
        if a != (0, 0) and b != (0, 0):
            faces.append((a, b))
    return verts, faces


def face_polynomial(P, a, b):
    terms = []
    for m, c in zip(P.monoms(), P.coeffs()):
        cross = (b[0] - a[0]) * (m[1] - a[1]) - (b[1] - a[1]) * (m[0] - a[0])
        if cross != 0:
            continue
        dot = (m[0] - a[0]) * (b[0] - a[0]) + (m[1] - a[1]) * (b[1] - a[1])
        norm = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
        if 0 <= dot <= norm:
            terms.append(c * x ** m[0] * y ** m[1])
    return sp.expand(sum(terms))


def newton_degeneracy(name, f):
    """Convenience plus face-by-face Newton degeneracy (Nemethi-Zaharia sense)."""
    f = sp.expand(f)
    if sp.degree(f, x) > sp.degree(f, y):
        f = swap_xy(f)
    P = sp.Poly(f, x, y)
    convenient_x = any(m[0] > 0 and m[1] == 0 for m in P.monoms())
    convenient_y = any(m[1] > 0 and m[0] == 0 for m in P.monoms())
    print("=" * 72)
    print(name)
    print("   convenient:", convenient_x and convenient_y)
    z = sp.Symbol("__z")
    for a, b in outer_faces(P)[1]:
        fd = face_polynomial(P, a, b)
        gb = sp.groebner(
            [sp.expand(sp.diff(fd, x)), sp.expand(sp.diff(fd, y)), z * x * y - 1],
            x, y, z, order="lex",
        )
        degenerate = list(gb.exprs) != [sp.Integer(1)]
        print("   face %s -> %s : %s   degenerate: %s"
              % (a, b, sp.factor(fd), degenerate))


def in_newton_polygon(support, q):
    hull = sp.convex_hull(*[sp.Point(*t) for t in set(support) | {(0, 0)}])
    P = sp.Point(*q)
    if hasattr(hull, "vertices") and any(P == v for v in hull.vertices):
        return True
    if hasattr(hull, "sides") and any(side.contains(P) for side in hull.sides):
        return True
    return bool(hull.encloses_point(P))


def oka_corollary_62(name, support):
    """Oka, Kodai Math. J. 6 (1983), Corollary (6.2), printed p. 430:
    N(f) and N(g) must contain (1,0) and (0,1)."""
    ok10 = in_newton_polygon(support, (1, 0))
    ok01 = in_newton_polygon(support, (0, 1))
    print("   %-52s (1,0):%-6s (0,1):%-6s passes:%s"
          % (name, ok10, ok01, ok10 and ok01))
    return ok10 and ok01


def section_26():
    gg = 1 + x * y
    briancon = (
        x ** 2 * gg ** 4 + 3 * x * gg ** 3
        + (3 - sp.Rational(8, 3) * x) * gg ** 2 - 4 * gg + y
    )
    s1 = x * y + 1
    p1 = x * s1 + 1
    u1 = s1 ** 2 + y
    deg10 = p1 ** 2 * u1 - sp.Rational(7, 9) * p1 * s1 + sp.Rational(1, 9) * s1
    s2 = x ** 2 * y + 1
    p2 = x ** 2 * s2 + 1
    u2 = s2 ** 2 + y
    deg16 = p2 ** 2 * u2 - sp.Rational(7, 9) * u2 * x ** 2 + s2 / 9

    newton_degeneracy("Briancon deg 10", briancon)
    newton_degeneracy("ACL deg 10", deg10)
    newton_degeneracy("ACL deg 16", deg16)
    newton_degeneracy("Broughton x - x^2 y (NOT convenient)", x - x ** 2 * y)
    newton_degeneracy("repo branch A shape x^2 y^4 + x (NOT convenient)",
                      x ** 2 * y ** 4 + x)

    print("=" * 72)
    print("Oka Corollary (6.2) against interior-collapse.md Section 5:")
    oka_corollary_62("branch A:  x^2 y^4 + a x + b",
                     [(2, 4), (1, 0), (0, 0)])
    oka_corollary_62("branch B:  x^2y^4 + c13 xy^3 + c12 xy^2 + c02 y^2 + c01 y + c00",
                     [(2, 4), (1, 3), (1, 2), (0, 2), (0, 1), (0, 0)])
    oka_corollary_62("Briancon (swapped)",
                     sp.Poly(swap_xy(briancon), x, y).monoms())

    print("=" * 72)
    print("Resultants are NOT forced to be constant by a nonvanishing gradient:")
    b = swap_xy(briancon)
    bx, by = sp.expand(sp.diff(b, x)), sp.expand(sp.diff(b, y))
    print("   Res_y(P_x,P_y) =", sp.factor(sp.resultant(sp.Poly(bx, y), sp.Poly(by, y))))
    print("   Res_x(P_x,P_y) =", sp.factor(sp.resultant(sp.Poly(bx, x), sp.Poly(by, x))))
    print("   yet (P_x,P_y) =", sp.groebner([bx, by], x, y, order="lex").exprs)


def main():
    ok = []

    # Briancon's example, printed p. 11.
    gg = 1 + x * y
    briancon = (
        x ** 2 * gg ** 4
        + 3 * x * gg ** 3
        + (3 - sp.Rational(8, 3) * x) * gg ** 2
        - 4 * gg
        + y
    )
    ok.append(check("Briancon 1985 (deg 10)", briancon, 11))

    # Degree-10 family member, printed p. 16, part a), at a = -7/9, b = 1/9.
    s1 = x * y + 1
    p1 = x * s1 + 1
    u1 = s1 ** 2 + y
    deg10 = p1 ** 2 * u1 - sp.Rational(7, 9) * p1 * s1 + sp.Rational(1, 9) * s1
    ok.append(check("ACL family, degree 10", deg10, 16))

    # Degree-16 example with no dead branch, printed p. 21.
    s2 = x ** 2 * y + 1
    p2 = x ** 2 * s2 + 1
    u2 = s2 ** 2 + y
    deg16 = p2 ** 2 * u2 - sp.Rational(7, 9) * u2 * x ** 2 + s2 / 9
    ok.append(check("ACL, degree 16, no dead branch", deg16, 21))

    print("=" * 72)
    print("all three witnesses pass:", all(ok))
    print()
    section_26()


if __name__ == "__main__":
    main()
