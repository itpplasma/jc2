"""Exact arithmetic oracles; does not verify source admission or topology."""
from fractions import Fraction as F
from math import gcd
import json

rows=[]
for j in (11,15,17,19):
    vals={0}
    for n in range(200):
        if n in vals:
            vals.update(n+d for d in (6,10,30+j))
    gaps=[n for n in range(150) if n not in vals]
    assert len(gaps)==(45+j)//2 and max(gaps)==44+j
    assert all(n in vals for n in range(45+j,150))
    rows.append(dict(j=j,delta=len(gaps),finite_delta=36-len(gaps),
                     e_max=min(6,36-len(gaps))))

# Enumerate companion records by rational covering Euler characteristic.
def companion_records(mu):
    out=[]
    for D in range(1,mu+1):
        for n in range(1,D+1):
            if D%n: continue
            for r in range(D//n):
                L=D-r*n
                chi=-F(3*D,10*n)+r
                for a2 in (0,1):
                    for a5 in (0,1):
                        if chi!=1-F(a2,2)-F(4*a5,5): continue
                        # Every ordinary embedded cover needs both full-cycle roots.
                        if r==0 and (not any((2*z)%D==1%D for z in range(D))
                                     or not any((5*z)%D==1%D for z in range(D))):
                            continue
                        out.append((L,D,n,r,a2,a5))
    return out
assert (3,5,1,2,1,0) in companion_records(12)  # positive retained-leaf record
assert (7,7,7,0,1,1) in companion_records(12)  # positive ordinary record
assert not any(z[1]==10 and z[3]==0 for z in companion_records(12))

def assemblies(records,t,L,D):
    if t==0: return int(L==D==0)
    return sum(assemblies(records,t-1,L-z[0],D-z[1]) for z in records
               if z[0]<=L and z[1]<=D)

cases=[]
for row in rows:
    j=row['j']
    for e in range(5,row['e_max']+1):
        B=2*(20-j)-(8+19-j)
        G=gcd(e,B); N=e//G; A=B//G
        surviving=0; shapes=[]
        for k in range(G+1):
            degree=e+k*N
            for b in range(3):
                for t in range(1,5):
                    for v in range(4):
                        # Raw cover Euler, then restore k regular disks.
                        if 1-2*b-t-F(v,2)!=-F(degree,2*N)+k: continue
                        # H1 of embedded source piece: zero genus and disjoint cone primes.
                        cones=[2]*v+([abs(A)] if abs(A)>1 else [])
                        if b or any(gcd(x,y)>1 for i,x in enumerate(cones)
                                    for y in cones[i+1:]): continue
                        shapes.append((k,t,v))
                        surviving+=assemblies(companion_records(2*e),t,degree,2*e)
        assert surviving==0
        cases.append(dict(j=j,e=e,B=B,G=G,N=N,A=A,shapes=shapes,assemblies=surviving))
assert len(cases)==5

# Actual torus permutation by repeated translation; independent of gcd order formula.
translations=0
for j in (11,15,17,19):
    a=20-j; d=(21-j)//2; h=(1-j)//2
    assert 2*d-a==1 and j*d+h*a==10 and j+2*h==1
    for N in range(1,7):
        for ell in range(1,13):
            for beta in range(N):
                def norm(x,y):
                    quotient,x=divmod(x,ell)
                    return x,(y-quotient*beta)%N
                x=y=0; order=0
                while True:
                    x,y=norm(x+j,y+h); order+=1
                    if (x,y)==(0,0): break
                    assert order<=N*ell
                g=gcd(ell,j)
                predicted=(ell//g)*N//gcd(N,h*(ell//g)-(j//g)*beta)
                assert predicted==order
                translations+=1
# A deliberately wrong splice coefficient is observable in the literal torus quotient.
assert (11%4,(-5)%3)!=(11%4,(-4)%3)
print(json.dumps(dict(status='PASS',semigroup_rows=rows,source_cases=cases,
                      torus_translations=translations,
                      scope='Exact arithmetic only; topology and source premises are written proof inputs'),indent=2))
