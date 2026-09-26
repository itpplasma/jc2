# Independent plain-Python check (no sympy): compose left-to-right, check product = id,
# orders, transitivity, Riemann-Hurwitz genus, coprime short cycles, ledger.
from math import gcd
def perm(D, cyc):
    p = list(range(D))
    for c in cyc:
        for i,a in enumerate(c): p[a] = c[(i+1)%len(c)]
    return p
def comp(ps, D):
    out = list(range(D))
    for p in ps: out = [p[i] for i in out]
    return out
def cyclens(p):
    seen=set(); L=[]
    for i in range(len(p)):
        if i in seen: continue
        n=0; j=i
        while j not in seen: seen.add(j); j=p[j]; n+=1
        L.append(n)
    return L
def check(r,s,D,x,y,As):
    X,Y=perm(D,x),perm(D,y); A=[perm(D,a) for a in As]
    ident = comp([X,Y]+A,D)==list(range(D))
    ordok = all(l in (1,r) or r%l==0 for l in cyclens(X)) and all(s%l==0 for l in cyclens(Y))
    reach={0}; fr=[0]
    while fr:
        i=fr.pop()
        for g in [X,Y]+A:
            if g[i] not in reach: reach.add(g[i]); fr.append(g[i])
    rh = sum(D-len(cyclens(g)) for g in [X,Y]+A)
    short=[r//l for l in cyclens(X) if l<r]+[s//l for l in cyclens(Y) if l<s]
    cop=all(gcd(a,b)==1 for i,a in enumerate(short) for b in short[i+1:])
    supp=sum(sum(l for l in cyclens(a) if l>1) for a in A)
    nontriv=all(any(l>1 for l in cyclens(a)) for a in A)
    print(f"(r,s)=({r},{s}) D={D} h={len(As)}: product=1 {ident}, orders {ordok}, transitive {len(reach)==D}, "
          f"RH sum={rh} (need {2*D-2}), short orders {short} coprime {cop}, ledger {supp}<= {D-1} {supp<=D-1}, all a_j!=1 {nontriv}")
check(3,4,10,[[0,7,2],[1,8,3],[4,5,6]],[[0,1,6,5],[2,3,8,9],[4,7]],[[[0,4]],[[1,2,9],[3,7,6]]])
check(2,3,12,[[0,8],[1,2],[3,11],[4,9],[5,6],[7,10]],[[0,7,4],[1,11,9],[2,10,8],[3,5,6]],[[[0,9,3,5,11,2]],[[1,4,10]],[[7,8]]])
