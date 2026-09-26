# bl1 census: W=(t^3-3t, q(t)) with q' divisible by x'=3(t^2-1) (cusps at both critical places).
# Unsimplified affine ZvK (generators = 3 fibre meridians of x), then brute force over
# all transitive triples of 3-cycles in S_6: count reps pi_1 -> S_6 with meridians -> 3-cycles.
import itertools, sys
from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y> = QQ[]
S.<t,X,Y> = QQ[]
def implicit(p,q):
    r = (X-p).resultant(Y-q, t)
    return R(r.subs(X=x,Y=y)).factor()[0][0]
pts = range(int(6))
cyc3 = []
for a,b,c in itertools.permutations(pts,int(3)):
    if a == min(a,b,c):
        p = list(pts); p[a]=b; p[b]=c; p[c]=a; cyc3.append(tuple(p))
def mul(p,q):   # apply p then q
    return tuple(q[p[i]] for i in pts)
def inv(p):
    r=[int(0)]*int(6)
    for i in pts: r[p[i]]=i
    return tuple(r)
ident = tuple(pts)
def transitive(gs):
    seen={0}; st=[0]
    while st:
        i=st.pop()
        for g in gs:
            j=g[i]
            if j not in seen: seen.add(j); st.append(j)
    return len(seen)==int(6)
def word(w, T):
    r = ident
    for l in w:
        g = T[abs(l)-1]
        r = mul(r, g if l>0 else inv(g))
    return r
def reps(G):
    rels = [r.Tietze() for r in G.relations()]
    out = []
    for T in itertools.product(cyc3, repeat=int(3)):
        if all(word(w,T)==ident for w in rels) and transitive(T):
            out.append(T)
    return out
def run(name, p, q):
    f = implicit(p,q)
    assert f.degree(y) == 3
    G = fundamental_group(f, simplified=False, puiseux=False, projective=False)
    Gs = G.simplified()
    rs = reps(G) if G.ngens()==3 else None
    print(name, "q=", q, "ngens", G.ngens(), "ab", Gs.abelian_invariants(), "simp_ngens", Gs.ngens(),
          "#transitive 3-cycle reps", (len(rs) if rs is not None else "n/a"))
    sys.stdout.flush()
    return rs
for a in sys.argv[1:]:
    run("W", t^3-3*t, S(a))
