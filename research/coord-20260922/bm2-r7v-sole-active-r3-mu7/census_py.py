#!/usr/bin/env python3
"""Independent engine (pure Python, no GAP): r=3 census in S_mu, mu=6,7.
Class level from cycle types; tuple level over ALL triples of 3-cycles (no g1 normalisation),
union-find transitivity, group order by closure (one per simultaneous-conjugacy class via
canonical relabelling is avoided: we close every triple with g1=(0,1,2) and multiply by |class|),
product types, Hurwitz orbits, adjacent-pair types, periods of (s1 s2) on each orbit.
Right action: (p*q)[i] = q[p[i]]; Hurwitz s1:(a,b,c)->(b,b^-1 a b,c), s2 likewise on (b,c)."""
import sys, itertools
from collections import Counter
def mul(p,q): return tuple(q[i] for i in p)
def inv(p):
    r=[0]*len(p)
    for i,j in enumerate(p): r[j]=i
    return tuple(r)
def conj(a,b): return mul(mul(inv(b),a),b)
def cyc(p):
    seen=set(); out=[]
    for i in range(len(p)):
        if i in seen: continue
        l=0; j=i
        while j not in seen: seen.add(j); j=p[j]; l+=1
        out.append(l)
    return sorted(out)
def supp(p): return frozenset(i for i in range(len(p)) if p[i]!=i)
def three_cycles(mu):
    out=[]
    for x,y,z in itertools.combinations(range(mu),3):
        for (u,v,w) in ((x,y,z),(x,z,y)):
            p=list(range(mu)); p[u]=v; p[v]=w; p[w]=u; out.append(tuple(p))
    return out
def transitive(gs,mu):
    seen={0}; fr=[0]
    while fr:
        i=fr.pop()
        for g in gs:
            j=g[i]
            if j not in seen: seen.add(j); fr.append(j)
    return len(seen)==mu
def order(gs):
    e=tuple(range(len(gs[0]))); S={e}; fr=[e]
    while fr:
        nf=[]
        for x in fr:
            for g in gs:
                y=mul(x,g)
                if y not in S: S.add(y); nf.append(y)
        fr=nf
    return len(S)
def partitions_types(mu):
    def parts(n,m):
        if n==0: yield []; return
        for k in range(min(n,m),0,-1):
            for p in parts(n-k,k): yield [k]+p
    return list(parts(mu,mu))
def run(mu):
    print("=== mu=%d ==="%mu)
    for t in partitions_types(mu):
        s=sum(l for l in t if l>1); c=sum(1 for l in t if l>1)
        if s==0: continue
        ind=s-c
        print("type",t,"s=%d c=%d ind=%d MG=%s HS=%s"%(s,c,ind,3*ind>=mu-1,2*s<=mu))
    C=three_cycles(mu)
    T=[(a,b,c) for a in C for b in C for c in C if transitive((a,b,c),mu)]
    print("3-cycle class size",len(C),"; transitive triples (all g1):",len(T))
    g1=C[0]; orders=Counter(order(t) for t in T if t[0]==g1)
    print("group orders (g1 fixed):",dict(orders))
    print("product types:",dict(Counter(tuple(cyc(mul(mul(a,b),c))) for a,b,c in T)))
    Tset=set(T)
    def s1(t): a,b,c=t; return (b,conj(a,b),c)
    def s2(t): a,b,c=t; return (a,c,conj(b,c))
    def B(t): return s2(s1(t))
    left=set(T); orbs=[]
    while left:
        t0=left.pop(); orb={t0}; fr=[t0]
        while fr:
            t=fr.pop()
            for f in (s1,s2):
                u=f(t)
                if u not in orb: orb.add(u); fr.append(u)
        left-=orb; orbs.append(orb)
    def ptype(a,b):
        if a==b: return "equal"
        sa,sb=supp(a),supp(b); k=len(sa|sb)
        if not (sa&sb): return "disjoint"
        return "supp%d"%k
    rows=Counter()
    for orb in orbs:
        prod=tuple(cyc(mul(mul(*list(orb)[0][:2]),list(orb)[0][2])))
        adj=Counter(); per=Counter()
        for t in orb:
            for x,y in ((t[0],t[1]),(t[1],t[2])): adj[ptype(x,y)]+=1
            u=B(t); k=1
            while u!=t: u=B(u); k+=1
            per[k]+=1
        rows[(prod,len(orb),tuple(sorted(adj.items())),tuple(sorted(per.items())))]+=1
    print("Hurwitz orbits:",len(orbs))
    for k,v in sorted(rows.items()): print("  %d orbits x"%v,"prod",k[0],"size",k[1],"adjacent",dict(k[2]),"(s1s2)-periods",dict(k[3]))
for mu in map(int,sys.argv[1:] or ["6","7"]): run(mu)
