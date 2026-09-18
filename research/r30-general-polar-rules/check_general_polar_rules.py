#!/usr/bin/env python3
"""Exact scoped checks for R30 general polar rules. Not a JC2 proof."""
from __future__ import annotations
import sympy as S

s,v,z,x,y,X=S.symbols('s v z x y X')

def val(poly,var):
    p=S.Poly(S.expand(poly),var)
    return None if p.is_zero else min(m[0] for m,c in p.terms() if c)

def hensel(poly,t,u,root,n):
    slope=S.diff(poly,u).subs({t:0,u:root})
    assert poly.subs({t:0,u:root})==0 and slope!=0
    out=root
    for k in range(1,n+1):
        out += S.cancel(-S.expand(poly.subs(u,out)).coeff(t,k)/slope)*t**k
    return S.expand(out)

def fourfold(a,d,e,b,C0,C1,C2,D0):
    A=v**4*(v**2+d*v+e); B=b*v**2
    C=(C0+C1*v+C2*v**2+(-2*a*a+2*a*d-2*e)*v**3
       +(2*a-2*d)*v**4-2*v**5)
    D=D0-b*v
    E=((-C1+a*C2+a**4-a*a*e)+(-C2-2*a**3+a*a*d)*v
       +(3*a*a-2*a*d+e)*v**2+(-2*a+d)*v**3+v**4)
    return S.expand(A+s*B+s**2*C+s**3*D+s**4*E)

def audit_witness(args,expected):
    psi=fourfold(*args); F=S.diff(psi,v); G=S.expand(4*psi-s*S.diff(psi,s))
    assert val(S.resultant(F,G,v),s)==expected
    # Missing-chart replay: s=v^2 z and v=s z.
    f1=S.cancel(F.subs(s,v*v*z)/v**3); h1=hensel(f1,v,z,S.Integer(-2),5)
    g1=S.series(G.subs(s,v*v*h1),v,0,7).removeO().expand()
    f2=S.cancel(F.subs(v,s*z)/s**2); h2=hensel(f2,s,z,S.Integer(0),5)
    g2=S.series(G.subs(v,s*h2),s,0,7).removeO().expand()
    pieces=(val(g1,v),val(g2,s)); assert sum(pieces)==expected
    return pieces

assert audit_witness((0,0,1,1,0,0,0,1),7)==(4,3)
assert audit_witness((1,0,1,1,0,0,0,0),9)==(4,5)

# First-band rules across many M,h values.
count=0
for M in (2,3,4,6):
    for h in (2,3,4,5,6):
        psi=v**h+s*(1+v+2*v**2)+s**2*(2+3*v+v**2)
        if M>=3: psi += s**3*(1+v)
        assert val(S.resultant(S.diff(psi,v),S.expand(M*psi-s*S.diff(psi,s)),v),s)==h-1
        count+=1
        if h>=3:
            psi=v**h+s*(v+2*v**2)+s**2*(2+3*v+v**2)
            if M>=3: psi += s**3*(1+v)
            assert val(S.resultant(S.diff(psi,v),S.expand(M*psi-s*S.diff(psi,s)),v),s)==h
            count+=1

# Complete affine deformation spaces for the current all-r test family.
def deformation_basis(r):
    mon=[(i,j) for i in range(2*r+1) for j in range(3*r+1)]
    cols=[]; keys=set()
    for i,j in mon:
        terms={}
        for h in range(max(0,(1-i+2*j)//4+1)):
            exponent=i-2*j+4*h; coeff=S.binomial(i-j,h)
            if exponent<=1 and coeff:
                terms[exponent,h]=coeff; keys.add((exponent,h))
        cols.append(terms)
    keys=sorted(keys)
    mat=S.Matrix([[col.get(key,0) for col in cols] for key in keys])
    return [S.expand(sum(c*x**i*y**j for c,(i,j) in zip(vec,mon))) for vec in mat.nullspace()]

def primary_polar(P,D):
    pp=S.Poly(P,x,y)
    phi=S.expand(sum(c*X**i*s**(D-i-j) for (i,j),c in pp.terms()))
    F=S.diff(phi,X); G=S.expand(D*phi-s*S.diff(phi,s)-X*S.diff(phi,X))
    return val(S.resultant(F,G,X),s)

samples=[]
for r in (2,3,4):
    basis=deformation_basis(r)
    assert len(basis)=={2:12,3:27,4:48}[r]
    base=(y**2*(x*x*y-1))**r+x
    tests=(0,1) if r<4 else (0,)
    for test in tests:
        P=S.expand(base+sum((((i+2*test)%5)-2)*b for i,b in enumerate(basis)))
        got=primary_polar(P,5*r); expected=10*r*r-6*r-1
        assert got==expected; samples.append((r,got))

# Sparse toric seeds: exact primary/opposite resultants and critical count identity.
seed_cases=[(1,1,2,2),(2,1,2,2),(2,1,2,3),(2,1,3,2),(2,2,2,2),(3,1,2,2),(2,9,10,2)]
seed_results=[]
for a,b,k,r in seed_cases:
    M=a*r; N=(k+b)*r; D=M+N; K=a*k*r+b
    phi=(X**a-s**(a+b))**r+X*s**(D-1)
    F=S.diff(phi,X); G=S.expand(D*phi-s*S.diff(phi,s)-X*S.diff(phi,X))
    primary=val(S.resultant(F,G,X),s)
    assert primary==M*(D-k-1)-b
    psi=(y**(k+b)-s**a*y**k)**r+s**(M-1)
    opp=val(S.resultant(S.diff(psi,y),S.expand(M*psi-s*S.diff(psi,s)),y),s)
    assert opp==(M-1)*(N-1)
    assert (D-1)**2-primary-N*(N-1)-opp==K
    seed_results.append((a,b,k,r,primary,K))
assert seed_results[-1]==(2,9,10,2,115,49)

# Euler resonance identity itself.
t=S.symbols('t'); euler_checks=0
for M in (2,3,4,7):
    for n in (1,2,3):
        phi=sum(S.Integer(k+1)*t**k for k in range(1,M*n+5))
        actual=S.expand(M*phi-t*S.diff(phi,t)/n)
        assert actual.coeff(t,M*n)==0
        euler_checks+=1

print('PASS R30 general polar rules')
print('audit witnesses: 7=4+3, 9=4+5')
print('first-band checks:',count)
print('full-family primary samples:',samples)
print('toric seeds:',seed_results)
print('Euler checks:',euler_checks)
