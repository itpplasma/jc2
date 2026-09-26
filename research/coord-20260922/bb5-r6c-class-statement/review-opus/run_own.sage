# Usage: sage run_own.sage <a3 or test name>. Group from bm_own.py relators via GAP.
import sys, time, numpy as np
exec(open("bm_own.py").read())
t0 = time.time(); arg = sys.argv[1]
def group(n, rels):
    Fg = libgap.FreeGroup(n); g = libgap.GeneratorsOfGroup(Fg)
    def word(w):
        e = Fg.One()
        for c in w: e = e*(g[c-1] if c > 0 else g[-c-1]**-1)
        return e
    G = Fg/[word(w) for w in rels]; gg = libgap.GeneratorsOfGroup(G)
    H = libgap.SimplifiedFpGroup(G)
    try: idx = libgap.Index(G, libgap.Subgroup(G, [gg[0]]))   # Todd-Coxeter, separate from Tietze
    except Exception: idx = 'enum-overflow (infinite index?)'
    s3 = len(libgap.GQuotients(G, libgap.SymmetricGroup(3)))
    print("relators", len(rels), " abelian inv", libgap.AbelianInvariants(G),
          " [G:<g1>]", idx, " #epi to S3", s3, " simplified gens", len(libgap.GeneratorsOfGroup(H)),
          " relators", libgap.RelatorsOfFpGroup(H))
if arg in ("cusp", "node", "conic", "cusp3"):
    co = {"cusp": lambda x: [1,0,-x**3], "node": lambda x: [1,0,-x**2],
          "conic": lambda x: [1,0,-x], "cusp3": lambda x: [1,0,0,-x**2]}[arg]
    fib = lambda x: list(np.roots(co(x)))
    n, rels, st = monodromy(fib, 0.3-2.0j, [0j], 0.5)
    print(arg, st); group(n, rels)
else:
    av = QQ(arg)
    R.<a,x> = QQ[]; f10 = load("f10.sobj").subs(a=av).polynomial(x)
    Dx = ((x+3)*(x^2-3*x+9)*f10).radical()
    P = [complex(r) for r, m in Dx.univariate_polynomial().roots(ComplexField(200))]
    assert len(set(round(p.real,9)+1j*round(p.imag,9) for p in P)) == len(P), "repeated roots"
    Q = lambda T: (T**14+14*T**11+70*T**8+140*T**5+70*T**2) + float(-3*av/10)*(T**10+10*T**7+30*T**4+20*T) \
        + float(av)*(T**6+6*T**3+6) + float(70-6*av)*T**2
    fib = lambda x: [Q(t) for t in np.roots([1,0,0,4,-x])]
    md = min(abs(p-q) for p in P for q in P if p != q); r = md/10
    import random; random.seed(int(7))
    cands = [complex(*[random.uniform(float(-8),float(8)) for _ in range(int(2))]) for _ in range(int(4000))]
    cands.sort(key=lambda z: -min(abs(z-p) for p in P))
    for xb in cands:
        try: check_paths(xb, P, r); break
        except AssertionError: continue
    else: raise SystemExit("no basepoint")
    print("xb", xb)
    print("|P| max %.3g" % max(abs(p) for p in P)); print("a3", av, " points", len(P), " min dist %.3g r %.3g" % (md, r))
    n, rels, st = monodromy(fib, xb, P, r)
    print("strands", n, st, " t=%.1f" % (time.time()-t0)); group(n, rels)
print("t=%.1f" % (time.time()-t0))
