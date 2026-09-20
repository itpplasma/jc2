"""S06 trace-residue bridge: shared library.

Two INDEPENDENT computations of Tr(f)(c,d) = sum_{F(p)=(c,d)} f(p):

  ORACLE A (no branches, no curves): the algebra trace of multiplication by f
  on the finite QQ(c,d)-algebra  QQ(c,d)[x,y]/(P-c, Q-d), computed from a
  lex Groebner basis.  For generic (c,d) the algebra is etale of rank mu and
  the algebra trace equals the sum of f over the mu distinct fibre points.

  ORACLE B (the K1 bridge): minus the sum of Res_gamma(f dQ/(Q-d)) over the
  punctures gamma of the compactified normalized fibre P = c, computed from a
  supplied birational parametrization of each fibre component.

They share no code path.  Oracle A never sees a parametrization; Oracle B
never solves the fibre.
"""
from sympy import (symbols, groebner, Poly, cancel, together, simplify, expand,
                   residue, diff, oo, limit, denom, numer, solve, degree, S)

t, s, x, y, c, d = symbols('t s x y c d')


# ---------------------------------------------------------------- oracle A
def std_monomials(G, N=14):
    lms = [tuple(p.LM(order='lex')) for p in G.polys]
    return [(i, j) for i in range(N) for j in range(N)
            if not any(i >= a and j >= b for (a, b) in lms)]


def trace_algebra(P, Q, f):
    """(mu, Tr(f)) from the multiplication matrix on QQ(c,d)[x,y]/(P-c,Q-d)."""
    G = groebner([P - c, Q - d], x, y, order='lex', domain='QQ(c,d)')
    sm = std_monomials(G)
    tr = 0
    for (i, j) in sm:
        nf = G.reduce(expand(f * x**i * y**j))[1]
        tr += Poly(nf, x, y).coeff_monomial(x**i * y**j)
    return len(sm), cancel(together(tr))


# ---------------------------------------------------------------- oracle B
def sub(e, X, Y):
    return cancel(together(S(e).subs({x: X, y: Y}, simultaneous=True)))


def ordt(E, t0):
    """order of vanishing of the rational function E(t) at t0 (t0 may be oo)."""
    E = cancel(together(S(E)))
    if E == 0:
        return oo
    if t0 is oo:
        n, dd = numer(E), denom(E)
        return degree(Poly(dd, t), t) - degree(Poly(n, t), t)
    n, dd = numer(E), denom(E)
    k = 0
    while True:
        q, r = divmod(Poly(n, t), Poly(t - t0, t))
        if r.is_zero:
            n, k = q.as_expr(), k + 1
        else:
            break
    while True:
        q, r = divmod(Poly(dd, t), Poly(t - t0, t))
        if r.is_zero:
            dd, k = q.as_expr(), k - 1
        else:
            break
    return k


def punctures(X, Y):
    """places of P^1_t where the parametrization leaves the affine plane."""
    pts = set()
    for E in (X, Y):
        den = denom(cancel(together(E)))
        if den.has(t):
            for r in solve(Poly(den, t), t):
                pts.add(r)
    at_inf = any(ordt(E, oo) < 0 for E in (X, Y))
    out = sorted(pts, key=str)
    return out + ([oo] if at_inf else [])


def res_place(expr, t0):
    if t0 is oo:
        return simplify(residue(cancel(expr.subs(t, 1/s) * (-1/s**2)), s, 0))
    return simplify(residue(expr, t, t0))


def branch_residues(P, Q, f, X, Y):
    """Per-puncture record for one fibre component with parametrization (X,Y).

    Returns (sum of residues, [record]).  record = dict with the place, the
    Q-limit b (oo for a pole branch), m_gamma = ord_gamma(Q-b), the ramification
    index e_gamma = -ord_gamma(Q) at a pole branch, A_gamma = pole order of f,
    the residue, and the predicted principal-part order floor(A/m).
    """
    assert simplify(sub(P, X, Y) - c) == 0, "parametrization not on the fibre"
    Qt, ft = sub(Q, X, Y), sub(f, X, Y)
    om = cancel(ft * diff(Qt, t) / (Qt - d))
    tot, rows = 0, []
    for t0 in punctures(X, Y):
        r = res_place(om, t0)
        tot += r
        oQ = ordt(Qt, t0)
        A = -ordt(ft, t0)
        if oQ < 0:                              # pole branch
            rec = dict(place=str(t0), kind='pole', b=oo, e=-oQ, m=None, A=A,
                       res=r, ppord=None)
        else:                                   # escaping branch
            b = simplify(limit(Qt, t, t0) if t0 is not oo
                         else limit(Qt.subs(t, 1/s), s, 0))
            m = ordt(cancel(Qt - b), t0)
            rec = dict(place=str(t0), kind='escape', b=b, e=None, m=m, A=A,
                       res=r, ppord=(int(A // m) if A > 0 else 0))
        rows.append(rec)
    return cancel(together(tot)), rows


def trace_bridge(P, Q, f, params):
    tot, rows = 0, []
    for (X, Y) in params:
        v, rr = branch_residues(P, Q, f, X, Y)
        tot += v
        rows += rr
    return cancel(together(-tot)), rows


def pole_order(E, b):
    """order of the pole of the rational function E(c,d) at d = b."""
    E = cancel(together(E))
    return -min(0, ordd(E, b))


def ordd(E, b):
    E = cancel(together(S(E)))
    if E == 0:
        return oo
    n, dd = numer(E), denom(E)
    k = 0
    while True:
        q, r = divmod(Poly(n, d), Poly(d - b, d))
        if r.is_zero:
            n, k = q.as_expr(), k + 1
        else:
            break
    while True:
        q, r = divmod(Poly(dd, d), Poly(d - b, d))
        if r.is_zero:
            dd, k = q.as_expr(), k - 1
        else:
            break
    return k
