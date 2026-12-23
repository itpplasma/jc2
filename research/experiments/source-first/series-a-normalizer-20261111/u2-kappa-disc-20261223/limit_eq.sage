# The kappa -> 0 limit of the family  K^2 - K - r = kappa U (rU - r)'  outside the innermost zero of U:
#     (L)  K^2 - K - r = mu r V (r^2 V)',   V(0) = K(0) = 1,   deg V = d - 1,   deg K = d,
# with unknowns mu, v_1..v_(d-1), k_1..k_d (the coefficient of r forces k_1 = 1). No saturation variable:
# degree counting gives deg V = deg K - 1, so the system also has the solutions of every lower degree
# (padded with zeros, mu != 0 since K^2 - K - r = 0 has no polynomial solution); only orbits with
# k_d != 0 are reported.
# All solutions over Qbar by msolve (rational parametrization, reconstructed without a final proof), pari
# factorpadic of the eliminant, valuations by norms in Q_2[x]/(phi). Prints per Gal(Qbar_2/Q_2)-orbit:
# size, v_2(mu), zeros of V as (v_2(r), multiplicity), and the 2-adic residual of the equations.
# usage: NPREC=600 sage limit_eq.sage d [d ...]
import sys, os, subprocess, time
NPREC = int(os.environ.get("NPREC", "600"))
def newton(vals):
    pts = [(j, v) for j, v in enumerate(vals) if v != Infinity]
    hull = []
    for pt in pts:
        while len(hull) >= 2 and (hull[-1][1]-hull[-2][1])*(pt[0]-hull[-2][0]) >= (pt[1]-hull[-2][1])*(hull[-1][0]-hull[-2][0]): hull.pop()
        hull.append(pt)
    return [(-QQ(b[1]-a[1])/(b[0]-a[0]), b[0]-a[0]) for a, b in zip(hull, hull[1:])]
for d in [int(a) for a in sys.argv[1:]]:
    t0 = time.time()
    names = ['v%d' % j for j in range(1, d)] + ['k%d' % j for j in range(1, d+1)] + ['mu']
    R = PolynomialRing(QQ, names); g = R.gens()
    S = PolynomialRing(R, 'r'); r = S.gen()
    V = 1 + sum(g[j-1]*r**j for j in range(1, d)); K = 1 + sum(g[d-1+j-1]*r**j for j in range(1, d+1))
    mu = g[-1]
    E = K**2 - K - r - mu*r*V*(r**2*V).derivative()
    eqs = [E[m] for m in range(1, 2*d+1)]
    fn = 'limit_tmp_d%d.ms' % d; out = fn[:-3] + '.out'
    open(fn, 'w').write(','.join(names) + '\n0\n' + ',\n'.join(str(e).replace(' ', '') for e in eqs) + '\n')
    subprocess.run(['msolve', '-P', '1', '-t', '8', '-f', fn, '-o', out], check=True, capture_output=True)
    par = sage_eval(open(out).read().strip().rstrip(':'))[1]
    vnames = par[3]; P = PolynomialRing(QQ, 'x'); x = P.gen()
    w = P(par[5][1][0][1]); wp = P(par[5][1][1][1]); prm = par[5][1][2]
    W = (w*lcm([c.denominator() for c in w.list()])).change_ring(ZZ)
    fac = pari.factorpadic(pari(W), 2, NPREC)
    print('d = %d: eliminant degree %d (all degrees <= d), squarefree %s' % (d, w.degree(), gcd(w, w.derivative()).degree() == 0))
    rows = {}
    for i in range(len(fac[0])):
        phi = fac[0][i]; m = int(pari.poldegree(phi)); X = pari.Mod(pari('x'), phi)
        ev = lambda poly: pari.subst(pari(poly), 'x', X)
        wpX = ev(wp); coord = {}
        for nm, (v, c) in zip(vnames, prm):
            coord[nm] = -ev(P(v[1])) / (pari(c) * wpX)
        if len(prm) < len(vnames):
            coord[vnames[len(prm)]] = X
        def val(h):
            if pari.lift(h) == 0: return Infinity
            n = pari.norm(h)
            return Infinity if n == 0 else QQ(pari.valuation(n, 2))/m
        vv = [QQ(0)] + [val(coord['v%d' % j]) for j in range(1, d)]
        vk = [QQ(0)] + [val(coord['k%d' % j]) for j in range(1, d+1)]
        # residual: substitute into E
        sub = {R.gen(j): coord[nm] for j, nm in enumerate(names) if nm in coord}
        res = Infinity
        for e in eqs:
            val_e = sum((pari(c) * prod(coord[names[i]]**ex for i, ex in enumerate(mon.exponents()[0]) if ex) for c, mon in zip(e.coefficients(), e.monomials())), pari(0))
            res = min(res, val(val_e))
        if val(coord['k%d' % d]) == Infinity: continue
        key = (str(val(coord['mu'])), str([(str(a), b) for a, b in newton(vv)]), str([(str(a), b) for a, b in newton(vk)]))
        rows.setdefault(key, [0, Infinity]); rows[key][0] += m; rows[key][1] = min(rows[key][1], res)
    print('   exact degree d: %d solutions' % sum(n for n, _ in rows.values()))
    for (vm, zv, zk), (n, res) in sorted(rows.items()):
        print('   %3d solutions: v(mu) = %s, zeros of V (v(r), mult) = %s, zeros of K = %s, residual valuation >= %s' % (n, vm, zv, zk, res))
    print('   (%.1fs)' % (time.time() - t0)); sys.stdout.flush()
    os.remove(fn); os.remove(out)
