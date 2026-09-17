#!/usr/bin/env python3
"""Exact finite regressions of the symbolic proofs, not universal CAS proofs.
Requires Python 3 and SymPy. No files or network needed; run this script directly.
"""
from __future__ import annotations
import json
from functools import lru_cache
import sympy as sp
x, y = sp.symbols('x y')
checks = 0

def equal(a,b,label):
    global checks
    assert sp.expand(a-b)==0, label
    checks += 1

def jac(f,g):
    return sp.expand(sp.diff(f,x)*sp.diff(g,y)-sp.diff(f,y)*sp.diff(g,x))

def sparse_jac(f,g):
    """Independent coefficient convolution, with no symbolic differentiation."""
    out={}
    for (a,b),c in sp.Poly(f,x,y).terms():
        for (d,e),h in sp.Poly(g,x,y).terms():
            w=a*e-b*d
            if w:
                key=(a+d-1,b+e-1)
                out[key]=out.get(key,0)+w*c*h
    return sp.expand(sum(c*x**a*y**b for (a,b),c in out.items()))

def digits(f,D):
    """Repeated Euclidean division in QQ[x][y], without fraction-field division."""
    d=sp.Poly(D,y,domain=sp.QQ[x])
    if d.LC()!=1 or d.degree()<1:
        raise ValueError('D must be monic of positive y-degree')
    p=sp.Poly(f,y,domain=sp.QQ[x]); out=[]
    while not p.is_zero:
        p,rem=p.div(d); out.append(rem.as_expr())
    return out

def pi(f,D,k):
    if k<0: return sp.S.Zero
    seq=digits(f,D)
    return seq[k] if k<len(seq) else sp.S.Zero

def assemble(seq,D):
    return sp.expand(sum(v*D**i for i,v in enumerate(seq)))

def formula_channels(A,E,D):
    """Every product-rule source is reduced fully before its shift is applied."""
    out={}
    def add(f,shift):
        if f==0: return
        assert shift>=0
        for h,v in enumerate(digits(sp.expand(f),D)):
            out[h+shift]=sp.expand(out.get(h+shift,0)+v)
    for i,a in enumerate(A):
        for j,e in enumerate(E):
            if a==0 or e==0: continue
            add(jac(a,e),i+j)
            if i+j: add(j*e*jac(a,D)+i*a*jac(D,e),i+j-1)
    return [out.get(k,sp.S.Zero) for k in range(max(out,default=-1)+1)]

@lru_cache(maxsize=None)
def faber(P,m):
    """Polynomial part of P^(m/N); exact truncated coefficient convolution."""
    P=sp.Poly(P,y,domain=sp.QQ[x]); N=P.degree()
    if N<1 or P.LC()!=1 or m<0:
        raise ValueError('P must be monic, m nonnegative')
    B={N-i:c for (i,),c in P.terms() if i!=N and N-i<=m}
    power={0:sp.S.One}; result={0:sp.S.One}
    for ell in range(1,m+1):
        nxt={}
        for i,a in power.items():
            for j,b in B.items():
                if i+j<=m: nxt[i+j]=nxt.get(i+j,0)+a*b
        power={i:sp.expand(a) for i,a in nxt.items() if a!=0}
        if not power: break
        coeff=sp.binomial(sp.Rational(m,N),ell)
        for i,a in power.items(): result[i]=sp.expand(result.get(i,0)+coeff*a)
    return sp.expand(sum(a*y**(m-i) for i,a in result.items()))

def faber_coordinates(P,Q):
    rem=sp.Poly(Q,y,domain=sp.QQ[x]); cs={}
    while not rem.is_zero:
        m,c=rem.degree(),rem.LC(); cs[m]=c
        rem=sp.Poly(rem.as_expr()-c*faber(P,m),y,domain=sp.QQ[x])
    return cs

def canonical_tests():
    fixtures=[]
    for n,r,s in [(2,2,3),(3,2,3),(3,3,4),(4,2,5),(3,3,5)]:
        D=y**n+x*y**(n-1)+x**2+y+1
        A=[(i+1)*x**2*y**(n-1)+x*y**(i%n)+i+1 for i in range(r-1)]+[0,1]
        E=[(j+1)*x*y**(n-1)+(x**2+1)*y**(j%n)+j for j in range(s)]+[sp.Rational(2,3)]
        P,Q=assemble(A,D),assemble(E,D); J=jac(P,Q)
        equal(J,sparse_jac(P,Q),'independent native Jacobian')
        direct=digits(J,D); formula=formula_channels(A,E,D)
        equal(J,assemble(formula,D),'all-index reconstruction')
        for k in range(max(len(direct),len(formula))+1):
            equal(pi(J,D,k),formula[k] if k<len(formula) else 0,'all-index digit')
        equal(faber(P,n),D,'actual approximate root')
        equal(pi(J,D,r+s-1),r*pi(jac(D,E[s-1]),D,1),'uppermost channel')
        e,f,a,beta=E[s-1],E[s-2],A[r-2],E[s]
        nxt=(r*pi(jac(D,e),D,0)+r*pi(jac(D,f),D,1)
             +beta*s*pi(jac(a,D),D,1)+pi(jac(a,e),D,1)
             +pi((s-1)*e*jac(a,D)+(r-2)*a*jac(D,e),D,2))
        equal(pi(J,D,r+s-2),nxt,'next complete channel')
        assert len(direct)<=r+s
        fixtures.append({'n':n,'r':r,'s':s,'highest_actual':len(direct)-1})
    D=y*y+x; P,Q=D**2+x*y,D**3-3*y*D**2
    equal(faber(sp.expand(P),2),D,'main actual approximate root')
    equal(jac(D,-3*y),-3,'main noncentralizing control')
    equal(pi(jac(P,Q),D,3),0,'main carry cancellation')
    assert len(digits(jac(P,Q),D))-1==2
    for r,s in [(2,3),(3,5)]:
        D=y**3+x*y+1; A=[x]+[0]*(r-1)+[1]; E=[y]+[0]*(s-1)+[1]
        equal(assemble(formula_channels(A,E,D),D),jac(assemble(A,D),assemble(E,D)),'zero strata')
    # Newly integrated main inserted an extra E in the product rule.
    D=y**4; A=[0,y**3,0,1]; E=[0,0,0,x*y**3,1]
    P,Q=assemble(A,D),assemble(E,D); J=jac(P,Q)
    equal(faber(P,4),D,'rank-three degree-four actual root')
    equal(pi(J,D,6),-12*y**2,'unrestricted top channel')
    equal(pi(J,D,6),3*pi(jac(D,E[3]),D,1),'no rank-three contamination')
    wrong_extra=A[1]*(E[3]-1)*jac(D,E[3])*D**3
    equal(pi(wrong_extra,D,6),-4*x,'spurious third carry identified')
    equal(J,sparse_jac(P,Q),'rank-three independent oracle')
    return fixtures

def classification_tests():
    for n in [2,3,4,5]:
        D=sp.expand(y**n+x*y**(n-1)+x**2+y+1)
        psi=[faber(D,k) for k in range(n)]
        b=[x**2+1]+[sp.Integer(k+1) for k in range(1,n)]
        E=sp.expand(sum(a*f for a,f in zip(b,psi)))
        equal(pi(jac(D,E),D,1),0,'complete top-classifier solutions')
        coords=faber_coordinates(D,E)
        for k in range(n): equal(coords.get(k,0),b[k],'unique D-Faber coordinates')
        for k in range(1,n):
            assert pi(jac(D,E+x*psi[k]),D,1)!=0,'nonconstant coefficient escaped top equation'
        equal(jac(y**n+x,y),1,'primitive coordinate noncentralizer')
        equal(pi(jac(y**n+x,y),y**n+x,1),0,'quotient zero is not centralizing')

def equivalence_tests():
    for n,r,s in [(2,2,3),(3,2,3),(2,3,4)]:
        D=sp.expand(y**n+x*y+x+1)
        P=sp.expand(D**r+(x*y+x+1)*D**(r-2))
        E=sp.expand(sum((x**(k+1)+k)*faber(D,k) for k in range(n)))
        Q=sp.expand(D**s+E*D**(s-1)+(x+y)*D**(s-2))
        cs=faber_coordinates(P,Q); bs=faber_coordinates(D,E)
        for k in range(n): equal(cs.get((s-1)*n+k,0),bs.get(k,0),'independent high-block Faber transport')
        Jf=sp.expand(sum(c*jac(P,faber(P,m))-sp.diff(c,x)*sp.diff(P,y)*faber(P,m) for m,c in cs.items()))
        equal(Jf,jac(P,Q),'full independent Faber Jacobian')
        for h in [r+s-1,r+s-2]:
            equal(pi(Jf,D,h),pi(jac(P,Q),D,h),'Faber/canonical top and next agreement')
    P=sp.expand((y**3+x*y+1)**2+x*y+x)
    Q=sp.expand(sum((m+1)*faber(P,m) for m in range(10)))
    assert sp.degree(jac(P,Q),y)<=sp.degree(P,y)-2
    equal(jac(P,Q),sparse_jac(P,Q),'scalar Faber remainder native oracle')

def main():
    fixtures=canonical_tests(); classification_tests(); equivalence_tests()
    report={'status':'EXACT-COMPUTATION','counted_equalities':checks,'canonical_fixtures':fixtures,
            'scope':'finite regression of symbolic all-index proofs; not a Keller existence/exclusion census'}
    print(json.dumps(report,indent=2)); return report

if __name__=='__main__': main()
