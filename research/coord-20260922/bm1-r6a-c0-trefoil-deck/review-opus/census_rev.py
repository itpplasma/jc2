# Reviewer census via the other presentation B_3 = <X,Y | X^2 = Y^3> (X=x0x1x0, Y=x0x1),
# pure python: #conjugacy classes of transitive actions of degree n = (1/n!) sum |centralizer|.
from itertools import permutations
from math import factorial
def mul(a,b): return tuple(a[b[i]] for i in range(len(a)))  # a after b
def transitive(gens,n):
    seen={0}; st=[0]
    while st:
        i=st.pop()
        for g in gens:
            j=g[i]
            if j not in seen: seen.add(j); st.append(j)
    return len(seen)==n
def inv(a):
    r=[0]*len(a)
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
res=[]
for n in range(1,7):
    P=list(permutations(range(n))); sq={}
    for X in P: sq.setdefault(mul(X,X),[]).append(X)
    tot=0; fixed=0
    for Y in P:
        Y3=mul(Y,mul(Y,Y))
        for X in sq.get(Y3,[]):
            if not transitive((X,Y),n): continue
            x0=mul(inv(Y),X); x1=mul(inv(X),mul(Y,Y))
            assert mul(x1,mul(x0,x1))==mul(x0,mul(x1,x0))
            if n>=2 and any(x0[i]==i and x1[i]==i for i in range(n)): fixed+=1
            c=0
            for j in range(n):  # centralizer element sending 0->j, built by BFS
                g=[None]*n; g[0]=j; st=[0]; ok=True
                while st and ok:
                    i=st.pop()
                    for h in (X,Y):
                        a,b=h[i],h[g[i]]
                        if g[a] is None: g[a]=b; st.append(a)
                        elif g[a]!=b: ok=False; break
                if ok and len(set(g))==n: c+=1
            tot+=c
    res.append(tot//factorial(n)); print("n=%d classes=%d (exact division: %s), pairs with common fixed pt: %d"%(n,tot//factorial(n),tot%factorial(n)==0,fixed))
print("classes 1..6:",res)
