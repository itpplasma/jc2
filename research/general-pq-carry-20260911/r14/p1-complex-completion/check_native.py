#!/usr/bin/env python3
"""Exact regression checks; no finite test is a universal JC2 proof."""
from __future__ import annotations
import json
import sympy as s
x,y,z,t,u=s.symbols('x y z t u')
COUNT=0

def eq(a,b=0):
    global COUNT
    assert s.cancel(s.expand(a-b)) == 0, (a,b)
    COUNT += 1

def terms(expr, variables):
    out={}
    for term in s.Add.make_args(s.expand(expr)):
        powers=term.as_powers_dict()
        key=tuple(int(powers.get(v,0)) for v in variables)
        coeff=s.cancel(term/s.prod(v**e for v,e in zip(variables,key)))
        assert not any(coeff.has(v) for v in variables)
        out[key]=s.expand(out.get(key,0)+coeff)
    return {k:v for k,v in out.items() if v != 0}

def jac(p,q,a=x,b=y):
    return s.expand(s.diff(p,a)*s.diff(q,b)-s.diff(p,b)*s.diff(q,a))

def decode(F,A,R):
    """Coefficient convolution, independent of direct inverse substitution."""
    out={}
    for (a,k),v in terms(F,(z,t)).items():
        for i in range(a+1):
            for (ell,),c in terms((-A)**(a-i),(t,)).items():
                key=(i,k-R*a+ell)
                out[key]=s.expand(out.get(key,0)+s.binomial(a,i)*v*c)
    return s.expand(sum(c*x**i*t**j for (i,j),c in out.items()))

def native_matrix_column(P,i,j):
    out=0
    for (a,b),c in terms(P,(x,y)).items():
        mult=a*j-b*i
        if mult:
            assert a+i>=1 and b+j>=1
            out += mult*c*x**(a+i-1)*y**(b+j-1)
    return s.expand(out)

def op_div(poly,B,gamma):
    poly=s.Poly(poly,z); quo=0
    d=s.degree(B,z); lc=s.LC(s.Poly(B,z))
    while not poly.is_zero and poly.degree()>=d-1:
        ell=poly.degree()-d+1
        c=poly.LC()/(lc*(ell+(1-gamma)*d))
        W=c*z**ell
        quo+=W
        poly=s.Poly(s.expand(poly.as_expr()-(B*s.diff(W,z)+(1-gamma)*s.diff(B,z)*W)),z)
    return s.expand(quo),poly.as_expr()

def main():
    for A,R,H in [(t**7,4,1),(1+t**5+2*t**7,3,2),(1+2*t+t**4,3,1)]:
        for P in [x+y,x**2*y+2*x*y**2+3,x**3+y**3-x*y,x**2*y**3+2*y]:
            F=s.expand(P.subs({x:A+z*t**R,y:t**(-H)}, simultaneous=True))
            eq(decode(F,A,R),P.subs(y,t**(-H)))
            eq(F.subs(z,(x-A)*t**(-R)),decode(F,A,R))
    for d in range(2,9):
        L,R,H=7,4,1
        P,Q=x**d+y,-x
        g1,g2=-y,x-(-y)**d
        eq(jac(P,Q),1)
        eq(g1.subs({x:P,y:Q}, simultaneous=True),x)
        eq(g2.subs({x:P,y:Q}, simultaneous=True),y)
        eq(P.subs({x:g1,y:g2}, simultaneous=True),x)
        eq(Q.subs({x:g1,y:g2}, simultaneous=True),y)
        F=s.expand(P.subs({x:t**L+z*t**R,y:t**(-H)}, simultaneous=True))
        G=-t**L-z*t**R
        eq(jac(F,G,z,t),-H*t**(R-H-1))
        eq(decode(F,t**L,R),x**d+t**(-H))
        eq(sum((-1)**a*s.binomial(d,a) for a in range(d+1)))
        for a in range(d+1):
            row=s.binomial(d,a)*z**a*t**(d*L-a*(L-R))
            eq(decode(row,t**L,R).coeff(x,0),(-1)**a*s.binomial(d,a)*t**(d*L))
    P=x+(y+x**2+x)**2
    for i in range(5):
        for j in range(5):
            eq(native_matrix_column(P,i,j),jac(P,x**i*y**j))
    # Canonical lift must retain the high L_j quotient W_j.
    h=z**2+1; k=z**3+s.Rational(3,2)*z
    alpha,beta,M,S=2,3,6,5
    C=jac(h*t**alpha,k*t**beta,z,t)/t**(S-1)
    eq(C,-3)
    B=s.expand(k**2-h**3)
    I=s.invert(s.diff(B,z),B,z)
    for j in [1,2,4,5,8]:
        gamma=s.Rational(S-j,M)
        for e in [z**5+z+1,2*z**4-3*z**2+7,z**2+1]:
            uj=s.rem(I*e,B,z)
            rj=s.rem(s.diff(B,z)*uj,B,z)
            qj=s.div(e-rj,B,z)[0]
            V0=(qj-s.div(s.diff(B,z)*uj,B,z)[0])/M
            eq(s.diff(B,z)*uj+M*B*V0,e)
            forcing=z**3+2*z
            r0=forcing+s.diff(uj,z)+(S-j)*V0
            W,rem=op_div(r0,B,gamma)
            U=uj-B*W; V=V0+s.diff(B,z)*W/M
            eq(s.diff(B,z)*U+M*B*V,e)
            eq(forcing+s.diff(U,z)+(S-j)*V,rem)
            assert rem==0 or s.degree(rem,z)<s.degree(B,z)-1
            fj=s.diff(h,z)*U+alpha*h*V
            gj=s.diff(k,z)*U+beta*k*V
            linear=beta*k*s.diff(fj,z)-(alpha-j)*s.diff(k,z)*fj+(beta-j)*s.diff(h,z)*gj-alpha*h*s.diff(gj,z)
            eq(linear,C*(s.diff(U,z)+(S-j)*V))
    print(json.dumps({'suite':'native-dictionary-and-cancellation','assertions':COUNT,'failures':0,'terminal_implications_closed':0},sort_keys=True))

if __name__=='__main__': main()
