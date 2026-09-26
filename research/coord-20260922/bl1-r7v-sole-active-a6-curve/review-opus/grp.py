# Opus reviewer oracle (group level). Own code: permutations as dicts-free tuples, composition
# (p.q)(i)=p[q[i]] (apply q first) -- opposite to the author's oracle.py convention.
import itertools
N=6; R=range(N); ID=tuple(R)
def m(p,q): return tuple(p[q[i]] for i in R)
def iv(p):
    r=[0]*N
    for i in R: r[p[i]]=i
    return tuple(r)
def c3(a,b,c):
    p=list(R); p[a]=b; p[b]=c; p[c]=a; return tuple(p)
C3=sorted({c3(*t) for t in itertools.permutations(R,3)})
def sup(p): return frozenset(i for i in R if p[i]!=i)
def orbits(gs):
    par=list(R)
    def f(i):
        while par[i]!=i: i=par[i]
        return i
    for g in gs:
        for i in R: par[f(i)]=f(g[i])
    return len({f(i) for i in R})
def ctype(p):
    seen=set(); out=[]
    for i in R:
        if i in seen: continue
        j=i; n=0
        while j not in seen: seen.add(j); j=p[j]; n+=1
        out.append(n)
    return tuple(sorted(out))
def order(p):
    from math import lcm
    o=1
    for l in ctype(p): o=lcm(o,l)
    return o
def s(T,i,e):   # Hurwitz: sigma_i^{+1}: (a,b)->(a b a^-1, a); sigma_i^{-1}: (a,b)->(b, b^-1 a b)
    T=list(T); a,b=T[i],T[i+1]
    if e>0: T[i],T[i+1]=m(m(a,b),iv(a)),a
    else: T[i],T[i+1]=b,m(m(iv(b),a),b)
    return tuple(T)
if __name__=="__main__":
    trip=[T for T in itertools.product(C3,repeat=3) if orbits(T)==1]
    print("transitive 3-cycle triples:",len(trip))
    # local sigma^n periods of 3-cycle pairs by support size
    per={}
    for a in C3:
        for b in C3:
            u=len(sup(a)|sup(b)); P=(a,b); k=0
            while True:
                P=s(P,0,1); k+=1
                if P==(a,b): break
            per.setdefault(u,set()).add(k)
    print("sigma-periods of pairs by |supp u supp|:",{u:sorted(v) for u,v in per.items()})
    # product types, adjacency filters, infinity test via centralizer argument and via direct braid
    from collections import Counter
    typ=Counter(); disj=Counter(); cusp=Counter()
    def fixedA2(a,b):
        P=(a,b)
        for _ in range(3): P=s(P,0,1)
        return P==(a,b)
    for T in trip:
        pr=ctype(m(m(T[0],T[1]),T[2])); typ[pr]+=1
        if any(not (sup(T[i])&sup(T[i+1])) for i in (0,1)): disj[pr]+=1
        if any(len(sup(T[i])|sup(T[i+1]))==4 and fixedA2(T[i],T[i+1]) for i in (0,1)): cusp[pr]+=1
    print("types",dict(typ)); print("adj disjoint",dict(disj)); print("adj A2 supp4",dict(cusp))
    for d in range(1,21):
        fx=Counter()
        for T in trip:
            U=T
            for _ in range(d): U=s(s(U,0,1),1,1)
            if U==T: fx[ctype(m(m(T[0],T[1]),T[2]))]+=1
        print("d=%d fixed by (s1s2)^d:"%d,dict(fx))
