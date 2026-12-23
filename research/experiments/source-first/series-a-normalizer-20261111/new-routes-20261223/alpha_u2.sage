# Statement (U2) in the family  alpha (K^2 - K - r) = 2 U (rU - r)',  alpha = 2/kappa  ((III) is alpha = 3).
# For each rational alpha and degree d: all solutions of exact degree d (msolve rational parametrization
# over QQ, reconstructed without a final proof), pari factorpadic of the eliminant (one factor = one
# Gal(Qbar_2/Q_2)-orbit), valuations of u_j through norms in Q_2[x]/(phi), Newton polygon of U.
# Prints per orbit: size, v_2(U'(0)), zeros of U as (v_2(r), multiplicity); and the 2-adic residual of the
# equation on all orbits (+Infinity = zero to the working precision NPREC; a control with alpha replaced
# by alpha (1 + 2^20) in the residual gives 22).  (U2) holds iff every first zero has multiplicity 1.
# usage: NPREC=1500 sage alpha_u2.sage d alpha [alpha ...]
import sys, os, subprocess, time
d = int(sys.argv[1]); alphas = [QQ(sage_eval(a)) for a in sys.argv[2:]]
NPREC = int(os.environ.get("NPREC", "400"))
def newton(vals):
    pts = [(j, v) for j, v in enumerate(vals) if v != Infinity]
    hull = []
    for pt in pts:
        while len(hull) >= 2 and (hull[-1][1]-hull[-2][1])*(pt[0]-hull[-2][0]) >= (pt[1]-hull[-2][1])*(hull[-1][0]-hull[-2][0]): hull.pop()
        hull.append(pt)
    return [(-QQ(b[1]-a[1])/(b[0]-a[0]), b[0]-a[0]) for a, b in zip(hull, hull[1:])]
for al in alphas:
    t0 = time.time()
    names = ['u%d' % j for j in range(1, d+1)] + ['k%d' % j for j in range(1, d+1)] + ['t']
    R = PolynomialRing(QQ, names); g = R.gens()
    S = PolynomialRing(R, 'r'); r = S.gen()
    U = 1 + sum(g[j-1]*r**j for j in range(1, d+1)); K = 1 + sum(g[d+j-1]*r**j for j in range(1, d+1))
    E = al*(K**2 - K - r) - 2*U*(r*U - r).derivative()
    eqs = [E[m]*E[m].denominator() for m in range(1, 2*d+1)] + [g[-1]*g[d-1] - 1]
    fn = 'alpha_tmp_d%d.ms' % d; out = fn[:-3] + '.out'
    open(fn, 'w').write(','.join(names) + '\n0\n' + ',\n'.join(str(e).replace(' ', '') for e in eqs) + '\n')
    subprocess.run(['msolve', '-P', '1', '-t', '8', '-f', fn, '-o', out], check=True, capture_output=True)
    par = sage_eval(open(out).read().strip().rstrip(':'))[1]
    vnames = par[3]; P = PolynomialRing(QQ, 'x'); x = P.gen()
    w = P(par[5][1][0][1]); wp = P(par[5][1][1][1]); prm = par[5][1][2]
    fac = pari.factorpadic(pari(w), 2, NPREC)
    rows = {}; worst = [Infinity]
    for i in range(len(fac[0])):
        phi = fac[0][i]; m = int(pari.poldegree(phi)); X = pari.Mod(pari('x'), phi)
        ev = lambda poly: pari.subst(pari(poly), 'x', X)
        wpX = ev(wp); coord = {}
        for nm, (v, c) in zip(vnames, prm):
            coord[nm] = -ev(P(v[1])) / (pari(c) * wpX)
        if len(prm) < len(vnames):    # last variable is the parametrizing one
            coord[vnames[len(prm)]] = X
        def val(h):
            if pari.lift(h) == 0: return Infinity
            n = pari.norm(h)
            return Infinity if n == 0 else QQ(pari.valuation(n, 2))/m
        vu = [QQ(0)] + [val(coord['u%d' % j]) for j in range(1, d+1)]
        # 2-adic residual of the equation: E_m = alpha([K^2]_m - k_m - [m=1]) - 2[U W]_m, W = (rU - r)'
        uu = [pari(1)] + [coord['u%d' % j] for j in range(1, d+1)]; kk = [pari(1)] + [coord['k%d' % j] for j in range(1, d+1)]
        ww = [pari(0)] + [(j+1)*uu[j] for j in range(1, d+1)]
        conv = lambda a, b, n: sum((a[i]*b[n-i] for i in range(max(0, n-d), min(d, n)+1)), pari(0))
        res = [al*(conv(kk, kk, n) - (kk[n] if n <= d else 0) - (1 if n == 1 else 0)) - 2*conv(uu, ww, n) for n in range(1, 2*d+1)]
        scale = min(min(val(y) for y in uu[1:]), min(val(y) for y in kk[1:]), 0)
        worst[0] = min(worst[0], min(val(x) for x in res) - 2*scale)
        key = (str(vu[1]), str([(str(a), b) for a, b in newton(vu)]))
        rows[key] = rows.get(key, 0) + m
    print('alpha=%s (v_2(alpha)=%d) d=%d: %d solutions' % (al, al.valuation(2), d, w.degree()))
    for (v1, zs), n in sorted(rows.items()):
        print('   %3d solutions: v(U\'(0)) = %s, zeros of U (v(r), mult) = %s' % (n, v1, zs))
    print('   2-adic residual of the equation, all orbits: v(E_m) - 2 min(0, v(u_j), v(k_j)) >= %s  (%.1fs)' % (worst[0], time.time()-t0)); sys.stdout.flush()
    os.remove(fn); os.remove(out)
