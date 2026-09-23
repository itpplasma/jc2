# Pairs (a,b) of 3-cycles in S_4 with <a,b> transitive and sigma^n (a,b) = (a,b),
# sigma(a,b) = (a b a^-1, a) (right-to-left composition). Report cycle type of a*b
# (the loop of a generic line around the A_(n-1) cusp) for odd n.
from itertools import permutations
P=range(4)
def m(p,q): return tuple(p[q[i]] for i in P)
def inv(p):
    r=[0]*4
    for i in P: r[p[i]]=i
    return tuple(r)
def cyc(p):
    s=set();o=[]
    for i in P:
        if i in s: continue
        j=i;l=0
        while j not in s: s.add(j);j=p[j];l+=1
        o.append(l)
    return tuple(sorted(o))
three=[p for p in permutations(P) if cyc(p)==(1,3)]
def trans(a,b):
    o={0};ch=True
    while ch:
        ch=False
        for g in (a,b):
            for i in list(o):
                if g[i] not in o: o.add(g[i]);ch=True
    return len(o)==4
for n in (3,5,7,9,15):
    types={};cnt=0
    for a in three:
        for b in three:
            if not trans(a,b): continue
            x,y=a,b
            for _ in range(n): x,y=m(m(x,y),inv(x)),x
            if (x,y)==(a,b):
                cnt+=1
                t=cyc(m(a,b)); types[t]=types.get(t,0)+1
    print("n=",n,"fixed transitive pairs:",cnt,"cycle types of ab:",types)
