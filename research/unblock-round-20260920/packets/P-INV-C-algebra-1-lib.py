"""Shared exact-order helpers for packet P-INV-C-algebra-1.
No floating point, no series truncation: orders are read off exact
rational functions in the chart parameter t (other symbols generic)."""
import sympy as sp

t, T, X = sp.symbols('t T X')
x, y = sp.symbols('x y')


def ordt(expr, par=t):
    """exact t-adic order of a rational function, coefficients generic"""
    e = sp.cancel(sp.together(sp.expand(sp.simplify(expr))))
    if e == 0:
        return sp.oo
    num, den = sp.fraction(e)

    def lo(p):
        pp = sp.Poly(sp.expand(p), par)
        return min(m[0] for m in pp.monoms())
    return lo(num) - lo(den)


def leadco(expr, par=t):
    """leading coefficient (the residue, up to the chosen uniformizer)"""
    o = ordt(expr, par)
    return sp.cancel(sp.limit(sp.cancel(expr / par**o), par, 0))


def ratdeg(f, var=T):
    """degree of a rational map: [C(var):C(f)]"""
    f = sp.cancel(sp.together(f))
    if f.is_number:
        return sp.oo
    n, d = sp.fraction(f)
    return max(sp.Poly(n, var).degree(), sp.Poly(d, var).degree())


def jac(P, Q):
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))


def chart_row(P, Q, fx, fy, unif, resgen, par=t, other=T):
    """All decorations of the divisorial valuation given by the chart
    (x,y) = (fx(t,T), fy(t,T)), t=0 the divisor.
    unif   : local uniformizer of O_{T,h} at the target divisor h
    resgen : generator of the residue field C(h) of that target divisor"""
    sub = {x: fx, y: fy}
    J = jac(P, Q)
    om = sp.expand(sp.diff(fx, par) * sp.diff(fy, other)
                   - sp.diff(fx, other) * sp.diff(fy, par))
    r = {}
    r['v(x)'] = ordt(fx, par)
    r['v(y)'] = ordt(fy, par)
    r['v(P)'] = ordt(P.subs(sub), par)
    r['v(Q)'] = ordt(Q.subs(sub), par)
    r['v(J)'] = ordt(J.subs(sub), par)
    r['v(dx^dy)'] = ordt(om, par)
    r['e'] = ordt(unif.subs(sub), par)
    r['a'] = -min(r['v(x)'], r['v(y)'])
    r['k'] = r['v(dx^dy)'] + 3 * r['a']
    res = leadco(resgen.subs(sub), par)
    r['residue'] = sp.simplify(res)
    r['f'] = ratdeg(sp.simplify(res), other)
    r['lhs'] = r['v(J)'] + r['v(dx^dy)']
    r['rhs_affine'] = r['e'] - 1
    r['rhs_inf'] = -2 * r['e'] - 1
    r['k-3a+v(J)'] = r['k'] - 3 * r['a'] + r['v(J)']
    return r
