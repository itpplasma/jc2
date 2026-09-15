#!/usr/bin/env python3
"""Definition-based checks for the R7 universal bridge (not a JC2 proof).

Frozen predictions, written before the first run:
P1: direct substitution equals the independently enumerated binomial map;
    its inverse recovers every source coefficient, including zero marks.
P2: x -> x+1 leaves the positive-rho face unchanged, forces bottom
    t^(-h*B) with the pure highest-y coefficient, and breaks the old strip.
P3: the chain-rule multiplier is -h*t^(rho-h-1), including for a genuine
    polynomial automorphism with Jacobian 1 (only the chain-rule test).
P4: same-face GGV-envelope controls have unequal OLD opposite indices,
    zero Jacobian, and equal constant NEW polar coefficients.
P5: recurrence and independent finite binomial powers give identical
    high/low root projections; every claimed homogeneous row vanishes.
P6: in the h=2, gamma=2, chi=1 fixture, raw root modes have character
    (-1)^k; only even raw indices descend. No kernel mode is removed
    merely because m,n are coprime.
P7: the residual moment pairing has every integer row, unit triangular
    normalized matrix, determinant 1, and detects each basis residual.
P8: finite/infinity row-jet transfer has determinant (-1)^(N*(N+1)/2)
    at every xi, with exact reconstruction and an omitted-jet control.
These checks test formulas independently of the notes; the all-integer
proofs are the mathematical arguments, not extrapolations from the tests.
"""
from __future__ import annotations
from functools import reduce
from math import gcd
from time import monotonic
import argparse
import json
from pathlib import Path
import sympy as s

x,y,u,t,z,eps,xi = s.symbols('x y u t z eps xi')
COUNT = 0

def require(condition: bool, label: str) -> None:
    global COUNT
    COUNT += 1
    if not condition:
        raise AssertionError(label)

def equal(a, b, label: str) -> None:
    require(s.cancel(s.expand(a-b)) == 0, label)

def bracket(a,b,v,w):
    return s.expand(s.diff(a,v)*s.diff(b,w)-s.diff(a,w)*s.diff(b,v))

def rows(expr):
    out = {}
    for term in s.Add.make_args(s.expand(expr)):
        k = int(term.as_powers_dict().get(t,0))
        out[k] = out.get(k,s.S.Zero) + term/t**k
    return {k:s.cancel(v) for k,v in out.items() if s.cancel(v)!=0}

def explicit_image(p,rho,h):
    return s.expand(p.subs({x:1+u*t**rho,y:t**(-h)}, simultaneous=True))

def enumerated_image(p,rho,h):
    return s.expand(sum(c*s.binomial(i,k)*u**k*t**(rho*k-h*j)
        for (i,j),c in s.Poly(p,x,y).terms() for k in range(i+1)))

def inverse_image(f,rho,h,A,B):
    rr=rows(f)
    def coeff(k,j):
        return s.expand(rr.get(rho*k-h*j,0)).coeff(u,k)
    return s.expand(sum(sum((-1)**(k-i)*s.binomial(k,i)*coeff(k,j)
                  for k in range(i,A+1))*x**i*y**j
               for i in range(A+1) for j in range(B+1)))

def unit_recurrence(U,q,L):
    U = s.expand(U)
    out=[s.S.One]
    for ell in range(1,L+1):
        out.append(s.cancel(sum((((q+1)*i-ell)*U.coeff(z,i)*out[ell-i])
                                for i in range(1,ell+1))/ell))
    return out

def unit_binomial(U,q,L):
    v=s.expand(U-1)
    power=s.S.One
    acc=s.S.One
    for k in range(1,L+1):
        power=s.Poly(s.expand(power*v),z)
        power=s.Add(*(c*z**i[0] for i,c in power.terms() if i[0]<=L))
        if power == 0:
            break
        acc += s.binomial(q,k)*power
    return [s.cancel(s.expand(acc).coeff(z,j)) for j in range(L+1)]

def projection(f,D,k,end,leading_root):
    rr=rows(f)
    if end=='high':
        S=max(rr); A=rr[S]
        require((S*k)%D==0,'integral high degree')
        degree=S*k//D; cutoff=degree
        U=sum(c/A*z**(S-i) for i,c in rr.items())
        sign=-1
    else:
        ell=min(rr); A=rr[ell]
        require((ell*k)%D==0,'integral low degree')
        degree=ell*k//D; cutoff=-degree-1
        U=sum(c/A*z**(i-ell) for i,c in rr.items())
        sign=1
    q=s.Rational(k,D)
    c1=unit_recurrence(U,q,cutoff)
    c2=unit_binomial(U,q,cutoff)
    for j,(a,b) in enumerate(zip(c1,c2)):
        equal(a,b,f'root formula comparison {end}/{k}/{j}')
    return s.expand(leading_root**k*sum(c*t**(degree+sign*j)
                                      for j,c in enumerate(c1)))

def test_transport():
    A,B=4,7
    p=3*x**A*y**B+sum(((3*i+2*j)%7-3)*x**i*y**j
                       for i in range(A+1) for j in range(B))
    for rho,h in [(4,1),(3,2),(5,3),(7,4)]:
        f=explicit_image(p,rho,h)
        equal(f,enumerated_image(p,rho,h),'two transport oracles')
        equal(inverse_image(f,rho,h,A,B),p,'inverse all coefficients')
        rr=rows(f)
        require(min(rr)==-h*B,'constant polar degree')
        equal(rr[-h*B],3,'constant polar coefficient')
        for k in range(A+1):
            equal(s.expand(rr.get(rho*k-h*B,0)).coeff(u,k),
                  3*s.binomial(A,k),'entire transported highest-y face')
        weight=max(rho*i-h*j for (i,j),c in s.Poly(p,x,y).terms())
        face=sum(c*u**i for (i,j),c in s.Poly(p,x,y).terms()
                 if rho*i-h*j==weight)
        require(max(rr)==weight,'same highest weight')
        equal(rr[weight],face,'same entire starting face')
        det=bracket(1+u*t**rho,t**(-h),u,t)
        equal(det,-h*t**(rho-h-1),'chain-rule multiplier')
        # Genuine Keller control, without claiming the corner hypotheses.
        pp=x+y**2; qq=y+pp**3
        ff=explicit_image(pp,rho,h); gg=explicit_image(qq,rho,h)
        equal(bracket(pp,qq,x,y),1,'source automorphism Jacobian')
        equal(bracket(ff,gg,u,t),det,'nonzero Keller-source image')


def test_corner_controls():
    X=s.symbols('X')
    p0=(X-1)**3
    aux=(-4*X**2+9*X-5)/5
    equal(-aux*p0+3*X*aux*s.diff(p0,X)-4*X*s.diff(aux,X)*p0,p0,
          'GGV auxiliary equation')
    R=x*(x*y**4-1)**3
    E=x*y*aux.subs(X,x*y**4)
    equal(bracket(E,R,x,y),R,'independent auxiliary bracket')
    for K,oldpower in [(R+y**4,0),(R+x*y**8,1)]:
        for m in (1,2,3):
            p=s.expand(K**m)
            old=rows(p.subs({x:u*t**4,y:t**-1},simultaneous=True))
            require(min(old)==-4*m,'old opposite degree')
            equal(old[-4*m],u**(oldpower*m),'old opposite coefficient')
            D=gcd(4*m,oldpower*m)
            require(D==(4*m if oldpower==0 else m),'different old root index')
            f=explicit_image(p,4,1); rr=rows(f)
            require(min(rr)==-12*m,'new constant opposite degree')
            equal(rr[-12*m],1,'new constant opposite coefficient')
            require(max(rr)==4*m,'preserved corner weight')
            equal(rr[4*m],(u*(u-1)**3)**m,'preserved full corner face')
            equal(inverse_image(f,4,1,4*m,12*m),p,'all corner marks return')
            require(all(j-i<=8*m for (i,j),c in s.Poly(p,x,y).terms()),
                    'old strip control')
            shifted=s.Poly(s.expand(p.subs(x,x+1)),x,y)
            require(any(j-i>8*m for (i,j),c in shifted.terms()),
                    'untransported strip is false')
        equal(bracket(K**2,K**3,x,y),0,'control is NOT Keller')
    bare=rows(R.subs({x:u*t**4,y:t**-1},simultaneous=True))
    require(min(bare)>0,'old face does not force negative support')


def test_projections():
    f=(u+1)**2*t**4+(u**2+2)*t**2+(u+2)*t+(3*u+1)+t**-2
    high=[projection(f,2,k,'high',u+1) for k in range(4)]
    low=[projection(f,2,k,'low',s.S.One) for k in range(1,4)]
    for g in high:
        require(all(k<3 for k in rows(bracket(f,g,u,t))),
                'every high homogeneous row')
    for g in low:
        require(all(k>=-3 for k in rows(bracket(f,g,u,t))),
                'every low homogeneous row')
    g=sum((k+1)*v for k,v in enumerate(high))+sum((k+2)*v for k,v in enumerate(low))
    require(all(-3<=k<=2 for k in rows(bracket(f,g,u,t))),
            'no unretained bracket rows')
    U=sum(c/((u+1)**2)*z**(4-i) for i,c in rows(f).items())
    js=list(range(-2,4)); ks=list(range(-3,3))
    entries=[]
    for j in js:
        coeff=unit_binomial(U,-s.Rational(j,4),5)
        entries.append([coeff[k+1-j] if k+1-j>=0 else 0 for k in ks])
    matrix=s.Matrix(entries)
    require(matrix.det()==1,'complete normalized Laurent moment determinant')
    for row in range(6):
        for col in range(row):
            equal(matrix[row,col],0,'moment triangularity')
        equal(matrix[row,row],1,'each residual basis monomial detected')


def test_deck_characters():
    # Synthetic source fixture for the algebraic lemma, not a GGV realization.
    rho,h,r0,s0,e,m=3,2,2,1,2,2
    R=x**r0*y**s0*(x**h*y**rho-1)**e
    f=explicit_image(s.expand(R**m),rho,h)
    equal(f.subs({u:-u,t:-t},simultaneous=True),f,'actual deck invariance')
    for k in range(4):
        q=projection(f,4,k,'high',u*(u**2-1))
        equal(q.subs({u:-u,t:-t},simultaneous=True),(-1)**k*q,
              'high root character')
    for k in range(1,5):
        q=projection(f,28,k,'low',s.S.One)
        equal(q.subs({u:-u,t:-t},simultaneous=True),(-1)**k*q,
              'low root character')
    for rho in range(2,8):
        for h in range(1,rho):
            if gcd(rho,h)!=1: continue
            for r0 in range(1,5):
                for s0 in range(r0):
                    for ei in range(1,4):
                        W=rho*r0-h*s0
                        gamma=reduce(gcd,(W,r0,ei))
                        chi=reduce(gcd,(r0,s0,ei))
                        require(gcd(gamma,s0)==chi,'index gcd identity')
                        require((h*s0)%gamma==0,'integer root character')
                        for k in range(3*gamma+1):
                            raw=((k*h*s0//gamma)%h==0)
                            require(raw==(k%(gamma//chi)==0),
                                    'character selects exactly claimed indices')


def test_shared_endpoint_jets():
    for N in range(9):
        M=s.Matrix([[s.expand(eps**(N-r)*(1-xi*eps)**r).coeff(eps,k)
                     for r in range(N+1)] for k in range(N+1)])
        equal(M.det(),(-1)**(N*(N+1)//2),'all-xi endpoint determinant')
        a=[s.Integer((3*r+N)%7-3) for r in range(N+1)]
        p=sum(c*(u-xi)**r for r,c in enumerate(a))
        expected=s.expand(eps**N*p.subs(u,1/eps))
        direct=sum(c*eps**(N-r)*(1-xi*eps)**r for r,c in enumerate(a))
        equal(expected,direct,'same global row at both endpoints')
        require(list(M*s.Matrix(a))==[s.expand(expected).coeff(eps,k)
                                     for k in range(N+1)],'jet vector reconstruction')
    p=1+(u-1)+(u-1)**5
    q=p+(u-1)**3
    require(all(s.diff(p-q,u,j).subs(u,1)==0 for j in range(3)),
            'insufficient local jets agree')
    require(s.expand(eps**5*(p-q).subs(u,1/eps))!=0,
            'insufficient jets do not fix opposite endpoint')


def check_contract(path):
    import yaml
    doc=yaml.safe_load(Path(path).read_text())
    vocabulary={'PROVED HERE','QUOTED-CHECKED','CONDITIONAL','OPEN','FALSE / COUNTEREXAMPLE'}
    for item in doc['hypotheses']:
        require(item['status'] in vocabulary,'contract status vocabulary')
        require(bool(item['sources']),'contract exact sources')
    require(doc['repository_promotion']=='NONE; AUTHOR PROOF pending independent review',
            'no unreviewed repository promotion')


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--contract',type=Path)
    args=ap.parse_args()
    start=monotonic()
    test_transport(); test_corner_controls(); test_projections()
    test_deck_characters(); test_shared_endpoint_jets()
    if args.contract: check_contract(args.contract)
    print(json.dumps({'status':'PASS','checks':COUNT,
                      'seconds':round(monotonic()-start,3),
                      'scope':'exact regression/oracles; no JC2 or independent-review claim'}))

if __name__=='__main__':
    main()
