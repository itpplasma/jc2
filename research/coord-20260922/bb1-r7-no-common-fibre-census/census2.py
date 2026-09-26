import sympy as sp

t, beta = sp.symbols('t beta')

def ramified_locus(P, Q):
    """P,Q polynomials in t with deg(P) > deg(Q) >= 3 (no leading-term
    cancellation for any finite beta). Returns the exact set of (beta,t0,a)
    for which f=P+beta*Q (or Q alone, beta=oo) is a pure power c*(t-t0)^d."""
    dP = sp.degree(sp.Poly(P, t)); dQ = sp.degree(sp.Poly(Q, t))
    assert dP > dQ >= 3
    out = []
    # finite branch, degree dP for all beta
    f = sp.expand(P + beta*Q); d = dP
    fp = sp.diff(f, t); fpp = sp.diff(fp, t)
    R = sp.expand(d*f*fpp - (d-1)*fp**2)
    coeffs = [sp.expand(c) for c in sp.Poly(R, t).all_coeffs() if sp.expand(c) != 0]
    G = sp.groebner(coeffs, beta, order='lex')
    unit = (len(G.polys) == 1 and G.polys[0].degree() == 0)
    if not unit:
        sol = sp.solve(coeffs, beta, dict=True)
        for so in sol:
            bval = so[beta]
            fb = sp.expand(f.subs(beta, bval))
            fbp = sp.diff(fb, t)
            roots = sp.roots(sp.Poly(fbp, t))
            if len(roots) == 1:
                t0 = list(roots.keys())[0]
                out.append({'beta': bval, 't0': t0, 'a': sp.expand(fb.subs(t, t0)), 'deg': d})
    # beta = infinity branch: Q alone, degree dQ
    fQ = Q
    d2 = dQ
    fp = sp.diff(fQ, t); fpp = sp.diff(fp, t)
    R2 = sp.expand(d2*fQ*fpp - (d2-1)*fp**2)
    if sp.expand(R2) == 0:
        roots = sp.roots(sp.Poly(sp.diff(fQ, t), t))
        if len(roots) == 1:
            t0 = list(roots.keys())[0]
            out.append({'beta': sp.oo, 't0': t0, 'a': sp.expand(fQ.subs(t, t0)), 'deg': d2})
    return out, unit

curves = {
 'A': (t**4 - 2*t**2 + t, t**3 - t),          # dP=4, dQ=3
 'B': (t**5 - t, t**3 - 2*t),                 # dP=5, dQ=3
 'C': (t**5 - t, t**4 + t),                   # dP=5, dQ=4
 'D': (t**6 - t, t**3 + t),                   # dP=6, dQ=3  (previous 'D' shifted)
 'E': (t**6 + t, t**4 - t),                   # dP=6, dQ=4
 'F': (t**6 + t, t**5 - t),                   # dP=6, dQ=5
 'G': (t**4 + t**2, t**3 - t),                # dP=4, dQ=3, second sample
}

if __name__ == '__main__':
    for k, (P, Q) in curves.items():
        out, unit = ramified_locus(P, Q)
        print(k, 'unit_ideal(no finite beta)=', unit, 'branches found:', out)
