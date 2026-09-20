#!/usr/bin/env python3
"""S09: infinity asymmetry of P-lines vs Q-lines against a plane curve.

For a plane curve h (given either by a polynomial parametrization xi->(a,b)
or by an implicit equation) we compute, by two INDEPENDENT methods:

  M1 (parametric)  : I_q(h, L) = sum over places of h at q of ord_t(L o place).
  M2 (implicit)    : I_O(h, L) = ord_W of G(line(W)) in an affine chart,
                     with G the dehomogenised implicit equation.

and we verify Bezout: deg(h) * 1 = (affine intersections) + (intersections at
infinity), separately for the pencils {u=c} (P-lines, base point [0:1:0]) and
{v=d} (Q-lines, base point [1:0:0]).
"""
import sympy as sp

xi, u, v, w, U, W, t = sp.symbols('xi u v w U W t')

def implicit(a, b):
    """Implicit equation of the image of xi -> (a(xi), b(xi)), squarefree."""
    R = sp.resultant(sp.Poly(a - u, xi), sp.Poly(b - v, xi))
    R = sp.Poly(R, u, v)
    # squarefree part in (u,v)
    sf = sp.prod([f for f, _ in sp.factor_list(R.as_expr())[1]])
    return sp.expand(sf)

def homog(F):
    F = sp.Poly(F, u, v)
    d = F.total_degree()
    H = sum(c * u**m[0] * v**m[1] * w**(d - m[0] - m[1])
            for m, c in zip(F.monoms(), F.coeffs()))
    return sp.expand(H), d

def pts_at_infinity(F):
    H, d = homog(F)
    lead = sp.expand(H.subs(w, 0))
    fs = sp.factor_list(sp.Poly(lead, u, v).as_expr())[1]
    out = []
    for f, e in fs:
        p = sp.Poly(f, u, v)
        if p.total_degree() == 0:
            continue
        # factor is linear alpha*u + beta*v ; the point is [-beta:alpha:0]
        al = p.coeff_monomial(u); be = p.coeff_monomial(v)
        out.append(((-be, al), e))
    return out, d

def ord_series(expr, var, maxn=80):
    """order of vanishing of a rational/algebraic expr in var at 0."""
    e = sp.simplify(sp.together(expr))
    n, dd = sp.fraction(e)
    def o(p):
        p = sp.expand(p)
        if p == 0:
            return sp.oo
        return sp.Poly(p, var).monoms()[-1][0] if p.free_symbols & {var} else 0
    return o(n) - o(dd)

def parametric_data(a, b, name):
    a = sp.expand(a); b = sp.expand(b)
    da = sp.degree(a, xi); db = sp.degree(b, xi)
    F = implicit(a, b)
    degF = sp.Poly(F, u, v).total_degree()
    inf, _ = pts_at_infinity(F)
    print(f"--- {name}:  a={a}   b={b}")
    print(f"    deg a = {da}, deg b = {db}; implicit deg = {degF}; "
          f"proper param = {degF == max(da, db)}")
    print(f"    points at infinity [u:v:0] (with leading-form multiplicity): {inf}")
    # affine intersections with P-line u=c and Q-line v=d, generic c,d
    c0, d0 = sp.Rational(7, 3), sp.Rational(-5, 2)
    def counts(f):
        # total multiplicity over C = degree; distinct roots = deg - deg gcd(f,f')
        P0 = sp.Poly(f, xi)
        g = sp.gcd(P0, P0.diff(xi))
        return P0.degree(), P0.degree() - sp.Poly(g, xi).degree()
    aff_P, dist_P = counts(a - c0)
    aff_Q, dist_Q = counts(b - d0)
    print(f"    affine int. with P-line u={c0}: {aff_P} with multiplicity, "
          f"{dist_P} distinct (= deg a: {aff_P == da})")
    print(f"    affine int. with Q-line v={d0}: {aff_Q} with multiplicity, "
          f"{dist_Q} distinct (= deg b: {aff_Q == db})")
    # place at infinity via t = 1/xi, chart v=1 : U=u/v, W=1/v
    if db > da and db > 0:
        Uf = sp.cancel(a.subs(xi, 1/t) / b.subs(xi, 1/t))
        Wf = sp.cancel(1 / b.subs(xi, 1/t))
        oU = ord_series(Uf, t); oW = ord_series(Wf, t)
        print(f"    place at [0:1:0]: ord_t(U)={oU}, ord_t(W)={oW}  "
              f"-> mult={min(oU,oW)}, I(L_inf)={oW}")
        for cc in [0, 1, sp.Rational(7,3)]:
            oL = ord_series(sp.cancel(Uf - cc*Wf), t)
            print(f"      M1  I_[0:1:0](h, u={cc}w) = {oL}   "
                  f"(deg b - deg a = {db-da}: {oL == db-da})")
        # M2: implicit, chart v=1
        G = sp.expand(homog(F)[0].subs(v, 1).subs({u: U, w: W}))
        for cc in [0, 1, sp.Rational(7,3)]:
            g = sp.expand(G.subs({U: cc*W}))
            oL = sp.Poly(g, W).monoms()[-1][0] if g != 0 else sp.oo
            print(f"      M2  I_[0:1:0](h, u={cc}w) = {oL}")
        gI = sp.expand(G.subs({W: 0}))
        oI = sp.Poly(gI, U).monoms()[-1][0] if gI != 0 else sp.oo
        print(f"      M2  I_[0:1:0](h, L_inf) = {oI}  (= deg b: {oI == db})")
        print(f"    BEZOUT P-pencil: affine {aff_P} + infinity {db-da} = {aff_P+db-da}"
              f"  vs deg {degF}: {aff_P+db-da == degF}")
        print(f"    BEZOUT Q-pencil: affine {aff_Q} + infinity 0 = {aff_Q}"
              f"  vs deg {degF}: {aff_Q == degF}")
    print()

tests = [
    (xi**2, xi**3, "C1 Chau (r,s)=(2,3), m'=1, cusp"),
    (xi**2 + xi, xi**3 + 2*xi**2 - xi + 5, "C2 Chau (2,3), m'=1, generic"),
    (xi**2 - 3, xi**5 + xi**2 + 1, "C3 Chau (2,5), m'=1"),
    (xi**3 + xi, xi**4 - 2, "C4 Chau (3,4), m'=1"),
    (xi**4 + xi, xi**6 + xi**3 + 1, "C5 Chau (2,3), m'=2"),
    (xi, xi**3, "M1 MUTATION graph (1,3) (forbidden for A_f by DERIVED-NOGRAPH)"),
    (xi**3 + xi, xi**2, "M2 MUTATION swapped (3,2): point at infinity is [1:0:0]"),
    (xi**4, xi**6, "M3 MUTATION improper param (4,6) of the (2,3) cusp"),
]
for a, b, nm in tests:
    parametric_data(a, b, nm)

print("--- M4 MUTATION: implicit curve u*v - 1 (two points at infinity) ---")
F = u*v - 1
inf, dF = pts_at_infinity(F)
print(f"    deg = {dF}, points at infinity = {inf}")
G = sp.expand(homog(F)[0].subs(v, 1).subs({u: U, w: W}))
print(f"    chart v=1: G(U,W) = {G}")
for cc in [0, 1, sp.Rational(7,3)]:
    g = sp.expand(G.subs({U: cc*W}))
    oL = sp.Poly(g, W).monoms()[-1][0] if g != 0 else sp.oo
    print(f"    I_[0:1:0](h, u={cc}w) = {oL}")
print("    affine intersections with u=c (c!=0): 1 ; with v=d (d!=0): 1")
print("    -> Bezout 2 = 1 affine + 1 at [0:1:0] for BOTH pencils:")
print("       the asymmetry disappears when the curve has two points at infinity.")
