# Independent reviewer oracle (pure Python, no sympy/Sage). Different code path:
# outer covering lattices enumerated in the (m0,l0) basis as all index-L sublattices
# of Z^2 (HNF rows (a,b),(0,d)), orders computed by membership tests; records,
# cone/homology rules and filters rebuilt from scratch.
import cmath, itertools, math, sys
m, r, s = 2, 2, 5
def cable(a):
    beta = a - m*s*(r-1)
    cinf = m*(r-1)*(s-1) + (m-1)*(a-1)
    # 2g(J) from Alexander degree: Delta_T(r,s)(t^m)*Delta_T(m,a)(t)
    deg = m*(r-1)*(s-1) + (m-1)*(a-1)
    B = m*a - cinf
    hC = (a, m); h0 = (r*s, 1)
    det = h0[0]*hC[1] - h0[1]*hC[0]
    return beta, cinf, deg, B, hC, h0, det
def sublattices(L):
    for a in range(1, L+1):
        if L % a: continue
        d = L//a
        for b in range(d):
            yield (a, b, d)
def order(v, lat):
    a, b, d = lat
    n = 1
    while True:
        x, y = n*v[0], n*v[1]
        if x % a == 0 and (y - (x//a)*b) % d == 0:
            return n
        n += 1
def records(q):
    out = []
    for E in (10, 5, 2, -3):
        if (3*q + E) % 7 == 0 and 3*q + E >= 0:
            out.append(((3*q + E)//7, E))
    return out
def edges(L, N, hC, h0):
    res = set()
    for lat in sublattices(L):
        if order(hC, lat) != N: continue
        n = order(h0, lat); q = L//n
        assert L % n == 0
        for (rr, E) in records(q):
            res.add((q, rr, E, n, L, n*(q+rr)))
    return res
def ordinary_ok(D, use_O):
    if math.gcd(D, 10) != 1: return False
    if use_O and D % 10 not in (1, 9): return False
    return True
def partitions(total, parts):
    if parts == 1:
        yield (total,); return
    for x in range(1, total - parts + 2):
        for rest in partitions(total - x, parts - 1):
            if x <= rest[0]: yield (x,) + rest
def stars(e, a, use_lattice, use_O):
    beta, cinf, deg, B, hC, h0, det = cable(a)
    G = math.gcd(e, B); N = e//G; A = B//G
    vmax = 0 if (A > 1 and A % 2 == 0) else 1
    found = []
    for k in range(G+1):
        for v in range(vmax+1):
            rem = G - k - v   # b=0; 2(t-1) = rem
            if rem < 0 or rem % 2: continue
            t = rem//2 + 1
            for ells in partitions(G + k, t):
                opts = []
                for ell in ells:
                    L = N*ell
                    if use_lattice:
                        opts.append(sorted(edges(L, N, hC, h0)))
                    else:  # count-only: any q | L
                        o = []
                        for n in range(1, L+1):
                            if L % n: continue
                            q = L//n
                            for (rr, E) in records(q): o.append((q, rr, E, n, L, n*(q+rr)))
                        opts.append(o)
                for combo in itertools.product(*opts):
                    if sum(c[5] for c in combo) != 2*e: continue
                    if all(ordinary_ok(c[5], use_O) for c in combo if c[1] == 0):
                        found.append((k, t, v, combo))
    return (G, N, A), found
def branched_H1(D):
    z = [cmath.exp(2j*math.pi*k/D) for k in range(1, D)]
    p = 1
    for w in z: p *= (w**4 - w**3 + w**2 - w + 1)
    return round(abs(p))
if __name__ == "__main__":
    for a in (15, 17, 19):
        beta, cinf, deg, B, hC, h0, det = cable(a)
        print(f"a={a} beta={beta} c_inf={cinf} 2g(J)={deg} B={B} hC={hC} det(h0,hC)={det}")
    a = 19
    for e in range(2, 10):
        g, f0 = stars(e, a, False, False)
        _, f1 = stars(e, a, True, False)
        _, f2 = stars(e, a, True, True)
        print(f"e={e} GNA={g} reviewed-only={len(f0)} +H1lattice={len(f1)} +O'={len(f2)}")
        for x in f1: print("   survivor(H1, pre-O'):", x)
    bad = [e for e in range(2, 61) if math.gcd(e, 12) <= 2 and stars(e, a, False, False)[1]]
    print("gcd(e,12)<=2, e<=60, reviewed-only survivors at:", bad)
    for D in (3, 7, 9, 11, 13, 17, 19, 21):
        sol = [b for b in range(-5, 6) if abs(D - 10*b) == 1]
        print(f"D={D} |H1 Sigma_D|={branched_H1(D)} meridian slope (1,b) with Delta(.,h0')=1: {sol}")
