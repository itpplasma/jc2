# Local cusp monodromy at z_w (A_2 cusp, trefoil group <a,b|aba=bab>) acting on the
# 4-point Z-orbit O: enumerate pairs of 3-cycles (a,b) in S_4 with aba=bab generating a
# transitive group; report the image, classes up to simultaneous S_4-conjugation, and the
# cycle type of the transverse-line loop ab (RF Step 4 re-check). Pure python, exact.
from itertools import permutations
P=list(permutations(range(4)))
def mul(p,q): return tuple(p[q[i]] for i in range(4))   # p after q
def cyc(p):
    seen=set(); t=[]
    for i in range(4):
        if i in seen: continue
        j=i; n=0
        while j not in seen: seen.add(j); j=p[j]; n+=1
        t.append(n)
    return tuple(sorted(t))
def gen(gs):
    G={tuple(range(4))}; fr=list(G)
    while fr:
        nf=[]
        for g in fr:
            for s in gs:
                h=mul(s,g)
                if h not in G: G.add(h); nf.append(h)
        fr=nf
    return G
def inv(p):
    r=[0]*4
    for i,x in enumerate(p): r[x]=i
    return tuple(r)
three=[p for p in P if cyc(p)==(1,3)]
sols=[]
for a in three:
    for b in three:
        if mul(mul(a,b),a)!=mul(mul(b,a),b): continue
        G=gen([a,b])
        orb={g[0] for g in G}
        if len(orb)<4: continue
        sols.append((a,b,len(G),cyc(mul(a,b))))
classes=set()
for a,b,n,c in sols:
    classes.add(min((tuple(mul(mul(g,a),inv(g))),tuple(mul(mul(g,b),inv(g)))) for g in P))
print("transitive 3-cycle braid pairs:",len(sols))
print("group orders:",sorted({s[2] for s in sols}),"ab cycle types:",sorted({s[3] for s in sols}))
print("classes up to S4 conjugation:",len(classes))
