# Statement (U2) for K^2 - K - r = kappa U (rU - r)' at kappa = omega, a primitive cube root of unity:
# a 2-adic unit whose residue is not in F_2.  For such kappa the char-2 reduction
# K^2 + K + r = kbar U (U_e - 1) has polynomial solutions (e.g. U = 1 + r^2, K = 1 + r + omega^2 r^2 at
# kappa = omega), so Theorem A of all-n-algebraic fails; for kappa = 1 mod 2 (all rational units) it holds.
# Same method as alpha_u2.sage, with omega adjoined as a variable w, w^2 + w + 1 = 0.
import sys, os, subprocess, time
d = int(sys.argv[1]); NPREC = int(os.environ.get('NPREC', '800'))
def newton(vals):
    pts = [(j, v) for j, v in enumerate(vals) if v != Infinity]
    hull = []
    for pt in pts:
        while len(hull) >= 2 and (hull[-1][1]-hull[-2][1])*(pt[0]-hull[-2][0]) >= (pt[1]-hull[-2][1])*(hull[-1][0]-hull[-2][0]): hull.pop()
        hull.append(pt)
    return [(-QQ(b[1]-a[1])/(b[0]-a[0]), b[0]-a[0]) for a, b in zip(hull, hull[1:])]
# char-2 example
F4 = GF(4, 'w'); w4 = F4.gen(); T = PolynomialRing(F4, 'r'); rr = T.gen()
U4 = 1 + rr**2; K4 = 1 + rr + w4**2*rr**2
print('char 2 check, kappa = w in F_4: K^2+K+r - w U (rU-r)\' =', K4**2 + K4 + rr - w4*U4*(rr*U4 - rr).derivative())
t0 = time.time()
names = ['u%d' % j for j in range(1, d+1)] + ['k%d' % j for j in range(1, d+1)] + ['t', 'w']
R = PolynomialRing(QQ, names); g = R.gens(); wv = g[-1]
S = PolynomialRing(R, 'r'); r = S.gen()
U = 1 + sum(g[j-1]*r**j for j in range(1, d+1)); K = 1 + sum(g[d+j-1]*r**j for j in range(1, d+1))
E = (K**2 - K - r) - wv*U*(r*U - r).derivative()
eqs = [E[m] for m in range(1, 2*d+1)] + [g[2*d]*g[d-1] - 1, wv**2 + wv + 1]
fn = 'omega_tmp_d%d.ms' % d; out = fn[:-3] + '.out'
open(fn, 'w').write(','.join(names) + '\n0\n' + ',\n'.join(str(e).replace(' ', '') for e in eqs) + '\n')
subprocess.run(['msolve', '-P', '1', '-t', '8', '-f', fn, '-o', out], check=True, capture_output=True)
par = sage_eval(open(out).read().strip().rstrip(':'))[1]
vnames = par[3]; P = PolynomialRing(QQ, 'x')
wq = P(par[5][1][0][1]); wp = P(par[5][1][1][1]); prm = par[5][1][2]
fac = pari.factorpadic(pari(wq), 2, NPREC)
rows = {}; worst = [Infinity]; vw = [None]; vw1 = [None]
for i in range(len(fac[0])):
    phi = fac[0][i]; m = int(pari.poldegree(phi)); X = pari.Mod(pari('x'), phi)
    ev = lambda poly: pari.subst(pari(poly), 'x', X)
    wpX = ev(wp); coord = {}
    for nm, (v, c) in zip(vnames, prm): coord[nm] = -ev(P(v[1])) / (pari(c) * wpX)
    if len(prm) < len(vnames): coord[vnames[len(prm)]] = X
    def val(h):
        if pari.lift(h) == 0: return Infinity
        n = pari.norm(h); return Infinity if n == 0 else QQ(pari.valuation(n, 2))/m
    vu = [QQ(0)] + [val(coord['u%d' % j]) for j in range(1, d+1)]
    uu = [pari(1)] + [coord['u%d' % j] for j in range(1, d+1)]; kk = [pari(1)] + [coord['k%d' % j] for j in range(1, d+1)]
    ww = [pari(0)] + [(j+1)*uu[j] for j in range(1, d+1)]
    conv = lambda a, b, n: sum((a[i]*b[n-i] for i in range(max(0, n-d), min(d, n)+1)), pari(0))
    res = [conv(kk, kk, n) - (kk[n] if n <= d else 0) - (1 if n == 1 else 0) - coord['w']*conv(uu, ww, n) for n in range(1, 2*d+1)]
    scale = min(min(val(y) for y in uu[1:]), min(val(y) for y in kk[1:]), 0)
    worst[0] = min(worst[0], min(val(x) for x in res) - 2*scale); vw[0] = val(coord['w']); vw1[0] = val(coord['w'] - 1)
    key = (str(vu[1]), str([(str(a), b) for a, b in newton(vu)]))
    rows[key] = rows.get(key, 0) + m
print('kappa = omega, d=%d: %d solutions (both conjugates omega, omega^2 counted)' % (d, wq.degree()))
for (v1, zs), n in sorted(rows.items()):
    print("   %3d solutions: v(U'(0)) = %s, zeros of U (v(r), mult) = %s" % (n, v1, zs))
print('   v_2(kappa) = %s, v_2(kappa - 1) = %s; 2-adic residual of the equation, all orbits: v(E_m) - 2 min(0, v(u_j), v(k_j)) >= %s  (%.1fs)' % (vw[0], vw1[0], worst[0], time.time()-t0))
os.remove(fn); os.remove(out)
