# Minimal polynomials of eps over QQ from the msolve rational parametrization eps5.out
# (elim(A) = 0, eps = -P_eps(A)/(c * elim'(A)) on each factor), with 2-adic valuations of eps, 1 - eps.
# usage: sage eps_msolve_parse.sage eps5.out
import sys
s = open(sys.argv[1]).read().strip().rstrip(':')
data = sage_eval(s)
par = data[1]; names = par[3]; lin = par[4]
P = PolynomialRing(QQ, 'A'); A = P.gen()
f = P(par[5][1][0][1]); den = P(par[5][1][1][1]); params = par[5][1][2]
ie = names.index('e')
pe, ce = params[ie]
pe = P(pe[1])
print('linear form', lin, 'elim degree', f.degree(), 'squarefree', f.is_squarefree())
def slopes(g, p):
    pts = [(i, c.valuation(p)) for i, c in enumerate(g.list()) if c != 0]
    hull = []
    for pt in pts:
        while len(hull) >= 2 and (hull[-1][1]-hull[-2][1])*(pt[0]-hull[-2][0]) >= (pt[1]-hull[-2][1])*(hull[-1][0]-hull[-2][0]): hull.pop()
        hull.append(pt)
    return [(-QQ(b[1]-a[1])/(b[0]-a[0]), b[0]-a[0]) for a, b in zip(hull, hull[1:])]
X = PolynomialRing(QQ, 'x'); x = X.gen()
for q, m in f.factor():
    L = NumberField(q, 'a') if q.degree() > 1 else QQ
    a = L.gen() if q.degree() > 1 else -q[0]/q[1]
    ev = -pe(a) / (ce * den(a))
    mp = X(ev.minpoly()) if q.degree() > 1 else x - ev
    mp = mp.change_ring(QQ)
    rts = mp.roots(CC, multiplicities=False)
    tag = 'eps = 0 (degree-1 solution of (A0))' if mp == x else ''
    print('factor deg %d: eps minpoly deg %d %s; v_2(eps) %s; v_2(1-eps) %s; Re eps in [%.4f, %.4f]; max|Im| %.4f; eps=-1/3: %s' % (
        q.degree(), mp.degree(), tag, slopes(mp, 2) if mp != x else '-', slopes(mp(1 - x), 2), min(z.real() for z in rts), max(z.real() for z in rts), max(abs(z.imag()) for z in rts), mp(-1/3) == 0))
