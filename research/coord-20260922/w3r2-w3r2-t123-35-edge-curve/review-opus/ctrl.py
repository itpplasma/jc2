# Positive control for the Fox-calculus oracle: fold-cusp W=(z^3+wz,w), G=B_3=<a,b|aba=bab>, degree-3 action.
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import invariant_factors
a=(1,0,2); b=(0,2,1); n=3; gens=[a,b]; rel=[(0,1),(1,1),(0,1),(1,-1),(0,-1),(1,-1)]  # aba B A B
inv=lambda p:tuple(sorted(range(n),key=lambda i:p[i]))
E=[(g,i) for g in range(2) for i in range(n)]; eid={e:k for k,e in enumerate(E)}
def H1(extra):
    rows=[]
    for s in range(n):
        v=[0]*len(E); c=s
        for g,e in rel:
            if e==1: v[eid[(g,c)]]+=1; c=gens[g][c]
            else: c=inv(gens[g])[c]; v[eid[(g,c)]]-=1
        assert c==s; rows.append(v)
    rows+=extra
    # full chain complex: H1 = ker d1 / im d2 ; d1 rank n-1 (connected)
    f=[abs(x) for x in invariant_factors(Matrix(rows),domain=ZZ)]
    r=len([x for x in f if x]); return len(E)-(n-1)-r,[x for x in f if x>1]
def loop(g,i,k):  # lift of gens[g]^k starting at sheet i
    v=[0]*len(E); c=i
    for _ in range(k): v[eid[(g,c)]]+=1; c=gens[g][c]
    assert c==i; return v
print("H1(H)", H1([]))
print("kill fixed-sheet meridian only (T1 at R=Fix)", H1([loop(0,2,1)]))
print("kill fixed sheet + sigma^2 on 2-cycle (true C^2 filling)", H1([loop(0,2,1),loop(0,0,2)]))
