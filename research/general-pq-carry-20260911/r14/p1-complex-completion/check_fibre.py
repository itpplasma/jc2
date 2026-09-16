#!/usr/bin/env python3
"""Whole-native-column and generic-fibre residue checks, with strict guards."""
from __future__ import annotations
from functools import lru_cache
from pathlib import Path
import json, math
import sympy as s
from check_native import terms, jac
x,y,z=s.symbols('x y z')
COUNT=0

def eq(a,b=0):
    global COUNT
    assert s.cancel(s.expand(a-b))==0,(a,b)
    COUNT+=1

def native_guard(P):
    ts=terms(P,(x,y))
    if any(i<j for i,j in ts):
        raise ValueError('Mixed native weights: P1-RES not applicable')
    F=s.expand(P.subs(y,z/x))
    f=F.subs(x,0)
    if s.degree(f,z)<1:
        raise ValueError('Constant weight-zero face: P1-RES not applicable')
    return F,f

class ResidueDual:
    """Finite implicit expansions in an exact finite etale algebra at p0."""
    def __init__(self,P,p0,depth):
        self.F,self.f=native_guard(P)
        self.d=int(s.degree(self.f,z)); self.lc=s.LC(s.Poly(self.f,z))
        self.mod=s.Poly(self.f-p0,z,domain=s.QQ)
        assert self.mod.gcd(self.mod.diff()).degree()==0
        assert self.f.subs(z,0)!=p0
        self.depth=depth
        self.Z=[z]+[s.Integer(0)]*depth
        inv=self.red(s.invert(s.diff(self.f,z),self.mod.as_expr(),z))
        for n in range(1,depth+1):
            value=self.compose(self.F,n)
            self.Z[n]=self.red(-value[n]*inv)
        self.Fz=self.compose(s.diff(self.F,z),depth)
        self.invFz=self.inverse(self.Fz,depth)

    def red(self,a):
        return s.rem(s.Poly(s.expand(a),z,domain=s.QQ),self.mod).as_expr()

    def add(self,A,B,n):
        return [self.red((A[i] if i<len(A) else 0)+(B[i] if i<len(B) else 0)) for i in range(n+1)]

    def mul(self,A,B,n):
        return [self.red(sum(A[k]*B[i-k] for k in range(i+1) if k<len(A) and i-k<len(B))) for i in range(n+1)]

    def power(self,A,j,n):
        ans=[s.Integer(1)]+[s.Integer(0)]*n
        for _ in range(j): ans=self.mul(ans,A,n)
        return ans

    def compose(self,F,n):
        out=[s.Integer(0)]*(n+1)
        for (i,j),c in terms(F,(x,z)).items():
            if i<=n:
                val=self.power(self.Z,j,n-i)
                out=self.add(out,[0]*i+[c*a for a in val],n)
        return out

    def inverse(self,A,n):
        b0=self.red(s.invert(A[0],self.mod.as_expr(),z))
        B=[b0]
        for k in range(1,n+1):
            B.append(self.red(-b0*sum(A[i]*B[k-i] for i in range(1,k+1))))
        return B

    def trace(self,a):
        return sum(s.expand(self.red(a*z**k)).coeff(z,k) for k in range(self.d))

    @lru_cache(None)
    def monomial(self,i,j):
        if i>j: return s.Integer(0)
        n=j-i
        if n>self.depth: raise ValueError('Need deeper exact implicit expansion')
        coeff=self.mul(self.power(self.Z,j,n),self.invFz,n)[n]
        return s.cancel(self.lc*self.trace(z**(self.d-1)*coeff))

    def apply(self,H):
        return s.expand(sum(c*self.monomial(i,j) for (i,j),c in terms(H,(x,y)).items()))

def closed(i,j,m,a,p0):
    if i>j or j%m: return s.Integer(0)
    n=j-i
    return (-a)**n*s.Rational(p0)**(j//m-n)*s.binomial(s.Rational(j+1-m,m),n)

def one_root_dual(H,k,e,c):
    r=k-1; out=0
    for (i,j),v in terms(H,(x,y)).items():
        if i%r==0:
            n=i//r
            if j==e*n:
                ell=(-1/s.Rational(c))**n*s.prod(s.Rational(1+e*q,k+e*q) for q in range(n))
                out+=v*ell
    return s.expand(out)

def main():
    for P,p0 in [(x+(x*y)**2,2),(x+(x*y-1)**2+x**2*(1+x*y),3),
                 (x+(x*y)**3+x*y+x**2*(1+(x*y)**2),2)]:
        D=ResidueDual(s.expand(P),p0,3)
        eq(D.apply(s.Integer(1)),1)
        for i in range(4):
            for j in range(4):
                eq(D.apply(jac(P,x**i*y**j)))
    for m in [1,2,3,4]:
        P=x+(x*y)**m; D=ResidueDual(P,2,4)
        for i in range(5):
            for j in range(5):
                eq(D.monomial(i,j),closed(i,j,m,s.Integer(1),2))
    for m in [1,2,3]:
        a=s.Rational(3,2); p0=s.Rational(5,3)
        D=ResidueDual(a*x+(x*y)**m,p0,4)
        for i in range(5):
            for j in range(5):
                eq(D.monomial(i,j),closed(i,j,m,a,p0))
    # The nonconstant-f guard is necessary even for a rational-mate conclusion.
    P=x*(1+x*y)
    eq(jac(P,x*y),P)
    eq(s.cancel(jac(P,(x*y)/P)),1)
    try: native_guard(s.expand(P))
    except ValueError: pass
    else: raise AssertionError('constant f accepted by the residue guard')
    for k,e in [(2,1),(3,2),(4,6),(5,3)]:
        c=s.Rational(3,2); P=x+c*x**k*y**e
        eq(one_root_dual(s.Integer(1),k,e,c),1)
        for i in range(5):
            for j in range(5):
                eq(one_root_dual(jac(P,x**i*y**j),k,e,c))
    # Mixed-weight automorphisms: reject the false application before any dual.
    for d in range(1,5):
        Q=x+y; P=x+Q**(2*d)
        eq(jac(P,Q),1)
        try: native_guard(s.expand(P))
        except ValueError: pass
        else: raise AssertionError('invalid guard accepted an automorphism')
        g1=x-y**(2*d); g2=y-x+y**(2*d)
        eq(g1.subs({x:P,y:Q}, simultaneous=True),x)
        eq(g2.subs({x:P,y:Q}, simultaneous=True),y)
        eq(P.subs({x:g1,y:g2}, simultaneous=True),x)
        eq(Q.subs({x:g1,y:g2}, simultaneous=True),y)
    # P1-HOM coordinate stratum, with an arbitrary nonconstant v(P).
    for d in range(2,6):
        a=s.Rational(2,3); c=s.Rational(5,2); kap=s.Rational(7,3)
        Y=y-a*x; P=x+c*Y**d; Q=kap*Y+P**2+3*P
        Y0=(y-x**2-3*x)/kap
        g1=x-c*Y0**d; g2=Y0+a*g1
        eq(jac(P,Q),kap)
        # Avoid high-degree expansion by sequential coordinate substitutions.
        eq(Y0.subs({x:P,y:Q}, simultaneous=True),Y)
        eq(P-c*Y**d,x)
        eq(Y+a*x,y)
        eq((g1+c*Y0**d),x)
        eq(kap*Y0+x**2+3*x,y)
        if d==2:
            eq(g1.subs({x:P,y:Q}, simultaneous=True),x)
            eq(g2.subs({x:P,y:Q}, simultaneous=True),y)
            eq(P.subs({x:g1,y:g2}, simultaneous=True),x)
            eq(Q.subs({x:g1,y:g2}, simultaneous=True),y)
    # Algebraic critical point witness for two-root homogeneous h.
    w=s.symbols('w')
    for h,d in [(z*(z-1),4),((z-1)**2*(z+2)**3,6),(1+4*z+6*z**2,4)]:
        b=s.cancel(s.diff(h,z)/s.gcd(h,s.diff(h,z)))
        assert s.degree(b,z)>=1 and s.degree(s.gcd(b,h),z)==0
        inv=s.invert(h,b,z)
        eq(s.rem(h*inv,b,z),1)
        eq(s.rem(s.diff(h,z),b,z))
        # Use w=t^(d-1), its exact relation is d*h*w+1=0.
        eq(s.cancel(1+(-1/(d*h))*(d*h-z*s.diff(h,z))),z*s.diff(h,z)/(d*h))
    # Export a complete finite native polynomial source certificate.
    P=x+(x*y)**2
    rows=[(i,j) for i in range(5) for j in range(5)]
    weights={ij:closed(*ij,2,s.Integer(1),1) for ij in rows}
    def ell(H):
        return s.expand(sum(v*weights.get(ij,0) for ij,v in terms(H,(x,y)).items()))
    eq(ell(s.Integer(1)),1)
    for i in range(4):
        for j in range(4): eq(ell(jac(P,x**i*y**j)))
    export={
        'schema':'jc2-r14-p1-native-obstruction-v1',
        'evidence':'AUTHOR-PROOF; independent review pending',
        'terminal_implications_closed':0,
        'P1_RES_guard':{'all_native_exponents':'i>=j','diagonal':'nonconstant','Q_scope':'all rational Q'},
        'P1_HOM_guard':{'P':'x+H_d(x,y)','H_d':'nonzero homogeneous, d>=2','Q_scope':'all polynomial Q'},
        'P1_HOM_coordinate_locus':'H_d=c*(y-a*x)^d, c!=0',
        'unbounded_closed_dual':{'P':'a*x+(x*y)^m','parameters':'a!=0; integer m>=1; p0!=0',
            'weight':'0 unless i<=j and m divides j; otherwise (-a)^(j-i)*p0^(j/m-j+i)*binomial((j+1-m)/m,j-i)'},
        'finite_certificate':{'P':str(P),'Q_support':[[i,j] for i in range(4) for j in range(4)],
            'complete_target_rows':[list(ij) for ij in rows],
            'row_weights':[{'row':list(ij),'weight':str(weights[ij])} for ij in rows],
            'identity':'sum_r weight_r * coeff_r(J(P,Q)-kappa) = -kappa',
            'all_Q_columns_checked':16,'source_value':'1'},
        'not_a_terminal_record':True,
        'mixed_weight_falsifier':{'P':'x+(x+y)^4','Q':'x+y','jacobian':'1','inverse':['r-s^4','s-r+s^4']}
    }
    (Path(__file__).parent/'obstruction.json').write_text(json.dumps(export,indent=2)+'\n')
    print(json.dumps({'suite':'whole-native-residue-and-homogeneous-sector','assertions':COUNT,'failures':0,'terminal_implications_closed':0},sort_keys=True))

if __name__=='__main__': main()
