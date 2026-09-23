# Independent Python oracle (no GAP): permutations as tuples.
import itertools, sys
def mul(p,q): return tuple(q[p[i]] for i in range(len(p)))  # p then q
def cyc(p):
    n=len(p); seen=[0]*n; L=[]
    for i in range(n):
        if not seen[i]:
            l=0;j=i
            while not seen[j]: seen[j]=1; j=p[j]; l+=1
            L.append(l)
    return sorted(L)
def orbits(gens,n):
    par=list(range(n))
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for g in gens:
        for i in range(n): par[f(i)]=f(g[i])
    return len({f(i) for i in range(n)})
def classes(n):
    d={}
    for p in itertools.permutations(range(n)): d.setdefault(tuple(cyc(p)),[]).append(p)
    return d
def word(ws,a,b,n):
    r=tuple(range(n))
    for c in ws: r=mul(r,a if c=='a' else b)
    return r
# (1) cusp groups: a,b conjugate meridians with relation; transitive; support<=mu/2 ?
for name,(L,R) in [("(2,3)",("aba","bab")),("(2,5)",("ababa","babab"))]:
    for n in range(2,8):
        cl=classes(n); cnt=0; bad=0
        for t,C in cl.items():
            if t==tuple([1]*n): continue
            a=C[0]; s=sum(x for x in t if x>1)
            for b in C:
                if word(L,a,b,n)==word(R,a,b,n) and orbits([a,b],n)==1:
                    cnt+=1
                    if 2*s<=n: bad+=1
        print(name,"mu",n,"transitive (a fixed rep) pairs",cnt,"with s<=mu/2:",bad)
# (2) MG window r=2,3: all classes, transitive tuples, check r*ind>=mu-1 and window 2<=s<=mu/2
for r,M in [(2,7),(3,6)]:
    for n in range(2,M+1):
        cl=classes(n)
        for t,C in cl.items():
            if t==tuple([1]*n): continue
            s=sum(x for x in t if x>1); ind=n-len(t)
            if 2*s>n: 
                if r==3 and n==6: continue   # skip big classes, only need window + sample check
            a=C[0]; tr=0; viol=0
            for rest in itertools.product(C,repeat=r-1):
                if orbits([a,*rest],n)==1:
                    tr+=1
                    if r*ind<n-1: viol+=1
            if viol: print("VIOLATION",r,n,t)
            if tr and 2*s<=n: print("window r",r,"mu",n,"type",t,"transitive tuples",tr)
# (3) closure order of transitive <three 3-cycles> on 6 points
def closure(gens,n):
    e=tuple(range(n)); G={e}; fr=[e]
    while fr:
        nf=[]
        for g in fr:
            for h in gens:
                k=mul(g,h)
                if k not in G: G.add(k); nf.append(k)
        fr=nf
    return G
C=classes(6)[(1,1,1,3)]
a=C[0]; orders=set()
for b in C:
    for c in C:
        if orbits([a,b,c],6)==1: orders.add(len(closure([a,b,c],6)))
print("orders of transitive <three 3-cycles> on 6 points:",orders)
