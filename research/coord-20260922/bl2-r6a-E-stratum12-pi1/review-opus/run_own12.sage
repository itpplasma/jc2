# Reviewer oracle: own numerical braid monodromy (bm_own.py, copied unchanged from bb5 review) on the
# PARAMETRISATION fibre {q(t): p(t)=x} (never uses F or sirocco), then GAP on the relators.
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
    try: idx = libgap.Index(G, libgap.Subgroup(G, [gg[0]]))
    except Exception: idx = 'enum-overflow'
    s3 = len(libgap.GQuotients(G, libgap.SymmetricGroup(3)))
    print("relators", len(rels), " abelian inv", libgap.AbelianInvariants(G), " [G:<g1>]", idx,
          " #epi S3", s3, " simplified gens", len(libgap.GeneratorsOfGroup(H)), " rels", libgap.RelatorsOfFpGroup(H))
if arg in ("cusp", "node", "cusp3"):
    co = {"cusp": lambda x: [1,0,-x**3], "node": lambda x: [1,0,-x**2], "cusp3": lambda x: [1,0,0,-x**2]}[arg]
    n, rels, st = monodromy(lambda x: list(np.roots(co(x))), 0.3-2.0j, [0j], 0.5)
    print(arg, st); group(n, rels)
else:
    s0, m0 = [QQ(v) for v in arg.split(",")]; k0 = 6*s0*(s0^2+m0)
    Rt.<T> = QQ[]
    p = T^4 + (2*m0-2*s0^2)*T^2 + 4*s0*m0*T
    q = T^6 + (4*s0*m0-2*s0^3+k0/3)*T^3 + (3*s0^2*m0-3*m0^2-s0*k0/2)*T^2 + m0*k0*T
    # critical x-values: images of critical points of the map t->x plus node x-values from D;
    # take D radical from the reviewer's own symbolic D (sym_id12.sage), independent of author's F
    D = load("D_id12.sobj"); Rx.<x> = QQ[]
    Dx = Rx([c.subs(s=s0, m=m0) for c in D.list()]).radical()
    P = [complex(r) for r, mm in Dx.roots(ComplexField(200))]
    print("s,m,k", s0, m0, k0, " #disc points", len(P))
    pc = [float(c) for c in reversed(p.list())]; qf = lambda tt: complex(q(tt)) if False else sum(float(c)*tt**i for i,c in enumerate(q.list()))
    def fib(xx):
        c = list(pc); c[-1] = c[-1] - xx
        return [qf(r) for r in np.roots(c)]
    md = min(abs(a-b) for a in P for b in P if a != b); r = md/10
    import random; random.seed(int(11))
    sc = float(max(abs(z) for z in P)) + 5
    cands = [complex(random.uniform(-sc,sc), random.uniform(-sc,sc)) for _ in range(int(4000))]
    cands.sort(key=lambda z: -min(abs(z-pp) for pp in P))
    for xb in cands:
        try: check_paths(xb, P, r); break
        except AssertionError: continue
    else: raise SystemExit("no basepoint")
    print("xb", xb, " min dist %.3g r %.3g" % (md, r))
    n, rels, st = monodromy(fib, xb, P, r)
    print("strands", n, st, " t=%.1f" % (time.time()-t0)); group(n, rels)
print("t=%.1f" % (time.time()-t0))
