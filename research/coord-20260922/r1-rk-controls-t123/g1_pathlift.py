# Method 2 (numerical, independent of the model f): lift loops in a random line
# L subset C^2 around each point of L cap S_G through G1 itself (Newton on G1(x,y)=target),
# seeds found by random-start Newton on G1. Usage: timeout 120 python3 g1_pathlift.py [word]
import cmath, random, sys, itertools
import numpy as np
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
word = sys.argv[1] if len(sys.argv) > 1 else "G1"
def tau(k):
    return lambda a, b: (a**k, b/(k*a**(k-1)))
shear = lambda a, b: (a + b*b, b)
WORDS = {"G1": [tau(2), shear, tau(2)], "G2": [tau(2), shear, tau(3)]}  # list = composition order, applied right-to-left; G2 NOT yet run
def G(x, y):
    a, b = x, y
    for m in reversed(WORDS[word]):
        a, b = m(a, b)
    return np.array([a, b])
def jac(x, y, h=1e-7):
    f0 = G(x, y)
    return np.column_stack([(G(x+h, y)-f0)/h, (G(x, y+h)-f0)/h])
def newton(z, target, it=30):
    for _ in range(it):
        r = G(*z) - target
        if abs(r).max() < 1e-12: return z, True
        try: z = z - np.linalg.solve(jac(*z), r)
        except Exception: return z, False
        if not np.all(np.isfinite(z)): return z, False
    return z, abs(G(*z)-target).max() < 1e-9
def seeds(target, want):
    sols = []
    for _ in range(20000):
        sc = 10**random.uniform(-1.5, 1)
        z0 = np.array([complex(random.gauss(0, sc), random.gauss(0, sc)) for _ in range(2)])
        z, ok = newton(z0, target, 60)
        if ok and all(abs(z - w).max() > 1e-6 for w in sols):
            sols.append(z)
        if len(sols) == want: break
    return sols
def track(sols, path):
    cur = [z.copy() for z in sols]
    for k in range(1, len(path)):
        a, b = path[k-1], path[k]
        n = 1
        while True:
            ok = True; nxt = cur
            for j in range(1, n+1):
                tgt = a + (b-a)*j/n
                new = []
                for z in nxt:
                    z2, good = newton(z, tgt, 12)
                    if not good or abs(z2-z).max() > 0.2*min(1, abs(z).max()+1e-3): ok = False; break
                    new.append(z2)
                if not ok: break
                nxt = new
            if ok and min(abs(p-q).max() for p, q in itertools.combinations(nxt, 2)) > 1e-6: cur = nxt; break
            n *= 2
            if n > 4096: raise RuntimeError("step control failed")
    return cur
def perm(start, end):
    return tuple(min(range(len(start)), key=lambda i: abs(start[i]-e).max()) for e in end)
def cyc(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen: continue
        l, j = 0, i
        while j not in seen: seen.add(j); j = p[j]; l += 1
        out.append(l)
    return sorted(out, reverse=True)
def closure(gens):
    idp = tuple(range(len(gens[0]))); G_ = {idp}; frontier = [idp]
    while frontier:
        nf = []
        for g in frontier:
            for h in gens:
                c = tuple(h[g[i]] for i in range(len(g)))
                if c not in G_: G_.add(c); nf.append(c)
        frontier = nf
    return G_
if __name__ == "__main__":
    mu = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    a0, a1, b0, b1 = [complex(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(4)]
    line = lambda l: np.array([a0 + a1*l, b0 + b1*l])
    # points of L cap S_G are found numerically as the lambda where #fibre drops: we use the
    # known candidate equation only to LOCATE loop centres; permutations come from G alone.

    sfun = sys.argv[4] if len(sys.argv) > 4 else "s*(16*s*t**4-1)"
    import sympy as sp
    L_, s_, t_ = sp.symbols('l s t')
    expr = sp.expand(sp.sympify(sfun).subs({s_: a0 + a1*L_, t_: b0 + b1*L_}))
    roots = [complex(r) for r in sp.Poly(expr, L_).nroots(n=30)]
    base = complex(0.05, 0.03)
    st = seeds(line(base), mu)
    if len(st) != mu: sys.exit("seeding found %d of %d preimages; no result" % (len(st), mu))
    print(word, "seeds:", len(st), "residual", max(abs(G(*z)-line(base)).max() for z in st))
    perms = []
    for r in roots:
        d = min(abs(r - q) for q in roots if q != r) if len(roots) > 1 else 1
        rad = min(0.3*d, 0.05)
        u = (r - base)/abs(r - base)
        pts = [base, r - rad*u] + [r - rad*u*cmath.exp(2j*cmath.pi*k/64) for k in range(1, 65)] + [base]
        end = track(st, [line(p) for p in pts])
        p = perm(st, end); perms.append(p)
        print("root %.4f%+.4fi  s=%.3g  perm %s cycle type %s" % (r.real, r.imag, abs(line(r)[0]), p, cyc(p)))
    Gp = closure(perms)
    print("monodromy group order:", len(Gp), " transitive:", len({g[0] for g in Gp}) == mu)
