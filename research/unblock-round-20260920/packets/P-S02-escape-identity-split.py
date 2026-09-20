#!/usr/bin/env python3
"""Local split of the fibre defect at q=(c,b):

    mu - n_q = [ mu - dim_C C[x,y]/(P-c, Q-b) ]  +  [ dim_C ... - n_q ]
                = escape_q                        + affine ramification defect_q

(the first bracket is sum_{y in E over q} d_y when the fibre {P=c} is smooth).
All three numbers are computed independently of the parametrisations used in
P-S02-escape-identity-fib.py.

Also runs the CUSP control C8 = tau o F_2 (no contracted curve), where the
nonproper set is the cuspidal cubic {b^2=a^3}.
"""
import sympy as sp

x, y = sp.symbols('x y')


def _gb(P, Q, av, bv):
    return sp.groebner([sp.expand(P - av), sp.expand(Q - bv)], x, y,
                       order='grevlex')


def _std_monomials(G):
    """standard monomials of the quotient; None if not zero-dimensional."""
    if list(G.exprs) == [sp.Integer(1)]:
        return []                      # unit ideal: quotient is 0
    if not G.is_zero_dimensional:
        return None
    lt = [sp.Poly(g, x, y).monoms(order='grevlex')[0] for g in G.exprs]
    dx = min([u for (u, v) in lt if v == 0], default=None)
    dy = min([v for (u, v) in lt if u == 0], default=None)
    if dx is None or dy is None:
        return None
    out = []
    for i in range(dx + 1):
        for j in range(dy + 1):
            if not any(i >= u and j >= v for (u, v) in lt):
                out.append((i, j))
    return out


def quotdim(P, Q, av, bv):
    m = _std_monomials(_gb(P, Q, av, bv))
    return None if m is None else len(m)


def npts(P, Q, av, bv):
    """#distinct solutions, via the minimal polynomial of a separating linear
    form acting on C[x,y]/I (independent of solve_poly_system)."""
    G = _gb(P, Q, av, bv)
    mons = _std_monomials(G)
    if mons is None:
        return None
    if not mons:
        return 0
    lam = x + sp.Rational(13, 5)*y
    idx = {m: k for k, m in enumerate(mons)}
    M = sp.zeros(len(mons), len(mons))
    for m, k in idx.items():
        r = sp.expand(lam * x**m[0] * y**m[1])
        _, rem = sp.reduced(r, list(G.exprs), x, y, order='grevlex')
        pr = sp.Poly(rem, x, y)
        for mm, co in zip(pr.monoms(), pr.coeffs()):
            M[idx[mm], k] += co
    lamv = sp.symbols('lamv')
    cp = sp.expand(M.charpoly(lamv).as_expr())
    sf = sp.sqf_part(sp.Poly(cp, lamv, extension=True))
    return sf.degree()


def split(name, P, Q, mu, c, bs, smooth_note=""):
    print("=" * 72)
    print(name, " c =", c, " mu =", mu, smooth_note)
    tE = tR = 0
    for bv in bs:
        D = quotdim(P, Q, c, bv)
        n = npts(P, Q, c, bv)
        if D is None or n is None:
            print("   q=(%s,%s): NOT zero-dimensional (contracted component)"
                  % (c, bv))
            continue
        e, r = mu - D, D - n
        tE += e; tR += r
        print("   q=(%s,%s): n_q=%d  dim C[x,y]/(P-c,Q-b)=%d"
              "  escape=%d  affine-ram-defect=%d" % (c, bv, n, D, e, r))
    print("   TOTAL over listed q:  E(c)=%d   R(c)=%d" % (tE, tR))
    return tE, tR


if __name__ == "__main__":
    split("C1 (x,y^2)", x, y**2, 2, 1, [0])
    split("C4 (x,y^3+xy)", x, y**3 + x*y, 3, 1,
          [sp.sqrt(sp.Rational(-4, 27)), -sp.sqrt(sp.Rational(-4, 27))])
    split("C5 (x,xy^2+y)", x, x*y**2 + y, 2, 1, [sp.Rational(-1, 4)])
    split("C6 (y^2(1+x^2),xy)", y**2*(1 + x**2), x*y, 2, 1, [1, -1])
    P7, Q7 = x + x**2*y**2, x + x**3*y**3
    split("C7 (x+x^2y^2, x+x^3y^3), generic line", P7, Q7, 3, 1,
          [1, -1, sp.Rational(23, 27)])

    # ---------------- C8: cusp control without contracted curves -------------
    v = x*y**2 + y                      # F_2 = (x, v)
    P8 = sp.expand(x + v**2)            # tau(u,w) = (u + w^2, u + w^3)
    Q8 = sp.expand(x + v**3)
    print()
    print("C8  F = tau o F_2,  tau(u,w)=(u+w^2, u+w^3),  F_2=(x, xy^2+y)")
    print("    P =", P8)
    print("    Q =", Q8)
    mu8 = npts(P8, Q8, sp.Rational(5, 2), sp.Rational(7, 3))
    print("    mu =", mu8)
    # the nonproper set is the cusp {b^2=a^3}; take a generic cusp point v=2
    split("C8 generic line c=4: both cusp points q=(4,+-8)", P8, Q8, 6, 4,
          [8, -8])
    split("C8 the CUSP POINT itself, q=(0,0)", P8, Q8, 6, 0, [0])
