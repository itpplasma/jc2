import sympy as sp
from itertools import combinations

t, s, x, y, beta = sp.symbols('t s x y beta')

def perfect_power_locus(P, Q, tvar=t):
    """Return list of beta-values (rational, exact) for which f=P+beta*Q,
    as a polynomial in tvar, is a pure d-th power c*(t-t0)^d (d=deg f).
    Also checks the beta=inf branch (f=Q alone) and the beta=0 branch (f=P alone).
    Returns list of dicts {beta, t0, a, degree}."""
    results = []
    branches = [('finite', P + beta*Q)]
    d0 = sp.degree(sp.Poly(P, tvar))
    dQ = sp.degree(sp.Poly(Q, tvar))
    for label, f in branches:
        f = sp.expand(f)
        d = sp.degree(sp.Poly(f, tvar))
        if d <= 1:
            continue
        fp = sp.diff(f, tvar)
        fpp = sp.diff(fp, tvar)
        R = sp.expand(d*f*fpp - (d-1)*fp**2)
        polyR = sp.Poly(R, tvar)
        coeffs = polyR.all_coeffs()
        # coeffs are polynomials in beta; need all = 0 simultaneously
        eqs = [sp.together(c) for c in coeffs if c != 0]
        if not eqs:
            # identity holds for all beta symbolically - degenerate, skip (shouldn't happen)
            continue
        sol = sp.solve(eqs, beta, dict=True)
        for so in sol:
            bval = so.get(beta, None)
            if bval is None:
                continue
            if bval.is_real is False and not bval.is_complex:
                continue
            fb = sp.expand(f.subs(beta, bval))
            # find t0: root of derivative (should be unique, multiplicity d-1)
            fbp = sp.diff(fb, tvar)
            roots = sp.roots(sp.Poly(fbp, tvar))
            if len(roots) != 1:
                continue
            t0 = list(roots.keys())[0]
            a = sp.expand(fb.subs(tvar, t0))
            results.append({'beta': bval, 't0': t0, 'a': sp.nsimplify(a), 'deg': d})
    # beta = infinity branch: f = Q alone
    fQ = sp.expand(Q)
    dQ2 = sp.degree(sp.Poly(fQ, tvar))
    if dQ2 >= 2:
        fp = sp.diff(fQ, tvar); fpp = sp.diff(fp, tvar)
        R = sp.expand(dQ2*fQ*fpp - (dQ2-1)*fp**2)
        if sp.expand(R) == 0:
            roots = sp.roots(sp.Poly(fp, tvar))
            if len(roots) == 1:
                t0 = list(roots.keys())[0]
                a = sp.expand(fQ.subs(tvar, t0))
                results.append({'beta': sp.oo, 't0': t0, 'a': a, 'deg': dQ2})
    return results

def implicit_poly(P, Q, tvar=t):
    """Eliminate t from x=P(t), y=Q(t) to get implicit f(x,y)=0 via resultant."""
    fx = sp.expand(P - x)
    fy = sp.expand(Q - y)
    res = sp.resultant(fx, fy, tvar)
    return sp.factor(res)

curves = {
 'A': (t**3 - 3*t, t**2),
 'B': (t**3, t**2 - 2*t),
 'C': (t**3 + t, t**4),
 'D': (t**4 - 2*t**2, t**3 - t),
 'E': (t**3 - t, t**5),
 'F': (t**2 + 1, t**3 + t**2),
}

if __name__ == '__main__':
    import sys
    name = sys.argv[1] if len(sys.argv) > 1 else None
    if name:
        P, Q = curves[name]
        print(name, P, Q)
        print(perfect_power_locus(P, Q))
    else:
        for k, (P, Q) in curves.items():
            print(k, '->', perfect_power_locus(P, Q))
