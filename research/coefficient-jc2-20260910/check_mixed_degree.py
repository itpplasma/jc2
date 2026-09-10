#!/usr/bin/env python3
"""Exact controls for the transferred direct-JC2 mixed-degree argument.

No finite test proves the all-degree statements or the imported Wronskian
input. This script checks polynomial identities and explicitly scoped models.
"""
from __future__ import annotations
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import gcd
from pathlib import Path
import hashlib
import json
import sympy as s

COUNTS = Counter()
x, y = s.symbols('x y')

def zero(expr, group):
    residual = s.cancel(s.expand(expr))
    if residual != 0:
        raise AssertionError(f'{group}: {residual}')
    COUNTS[group] += 1

def truth(value, group):
    if not value:
        raise AssertionError(group)
    COUNTS[group] += 1

def pb(A, B):
    return s.diff(A, x)*s.diff(B, y)-s.diff(A, y)*s.diff(B, x)

def homogeneous(expr, degree):
    return s.Add(*(c*x**i*y**j for (i,j),c in s.Poly(s.expand(expr),x,y).terms() if i+j==degree))

def pluecker_controls():
    for d in range(2,5):
        ij=list(combinations(range(d+1),2))
        zz=s.symbols(' '.join(f'z{i}_{j}' for i,j in ij))
        z=dict(zip(ij,zz))
        L=[sum((j-i)*z[i,j] for i,j in ij if i+j==k) for k in range(1,2*d)]
        relations=[z[i,j]*z[k,l]-z[i,k]*z[j,l]+z[i,l]*z[j,k] for i,j,k,l in combinations(range(d+1),4)]
        gb=s.groebner(L+relations,*zz,domain=s.QQ)
        for inds in combinations_with_replacement(range(len(zz)),d-1):
            mon=s.prod(zz[i] for i in inds)
            zero(gb.reduce(mon)[1],'small_pluecker_power_identity')
        a=s.symbols(f'a0:{d+1}');b=s.symbols(f'b0:{d+1}')
        A=sum(a[i]*x**i*y**(d-i) for i in range(d+1))
        B=sum(b[i]*x**i*y**(d-i) for i in range(d+1))
        bracket=s.Poly(pb(A,B),x,y)
        sub={z[i,j]:a[i]*b[j]-a[j]*b[i] for i,j in ij}
        for k in range(1,2*d):
            zero(bracket.coeff_monomial(x**(k-1)*y**(2*d-k-1))+d*L[k-1].subs(sub),'wronskian_sign')

def unequal_power_controls():
    for m,n in [(2,3),(3,4),(4,6),(3,5),(5,3)]:
        g=gcd(m,n);r=n//g;t=m//g
        A=sum((i+1)*x**i*y**(m-i) for i in range(m+1))
        B=sum((-1)**j*(j+2)*x**j*y**(n-j) for j in range(n+1))
        zero(pb(A**r,B**t)-r*t*A**(r-1)*B**(t-1)*pb(A,B),'unequal_chain_rule')
        truth(m*r==n*t,'common_degree')


def translation_and_top_only_controls():
    a,b=s.symbols('a b')
    P=x+y*y;Q=y+P*P
    F=s.Matrix([P,Q]);J=F.jacobian([x,y]);base={x:a,y:b}
    K=(J.subs(base).inv()*(F.subs({x:x+a,y:y+b},simultaneous=True)-F.subs(base))).applyfunc(s.expand)
    top=s.Matrix([homogeneous(P,4),homogeneous(Q,4)])
    for e in s.Matrix([homogeneous(k,4) for k in K])-J.subs(base).inv()*top:
        zero(e,'translated_highest_layer')
    A,B,C,D,ai,aj,bi,bj=s.symbols('A B C D ai aj bi bj')
    zero((A*ai+B*bi)*(C*aj+D*bj)-(A*aj+B*bj)*(C*ai+D*bi)-(A*D-B*C)*(ai*bj-aj*bi),'minor_covariance')
    zero(pb(homogeneous(P,2),homogeneous(Q,2))+4*x*y,'lower_layers_not_zero_wronskian')
    # These maps satisfy the tested top equations, NOT the Keller condition.
    t=s.symbols('t')
    for d in range(4,9):
        q=t+t*t+t**d
        G=t
        for k in range(2,d+1):
            coeff=s.Poly(s.series(q.subs(t,G),t,0,k+1).removeO(),t).coeff_monomial(t**k)
            G-=coeff*t**k
        residual=s.Poly(s.series(q.subs(t,G),t,0,d+2).removeO()-t,t).coeff_monomial(t**(d+1))
        expected=-((-1)**d*s.catalan(d)+d+2)
        zero(residual-expected,'top_only_residual_formula')
        truth(residual!=0,'top_only_residual_nonzero')
        zero(pb(y**(d-1),y**d),'top_only_highest_bracket')
        truth(s.diff(q,t)!=1,'top_only_not_Keller')


def mixed_layer_controls():
    h,u,v,hx,hy,ux,uy,vx,vy,a,b=s.symbols('h u v hx hy ux uy vx vy a b',nonzero=True)
    def dx(f):return s.diff(f,h)*hx+s.diff(f,u)*ux+s.diff(f,v)*vx
    def dy(f):return s.diff(f,h)*hy+s.diff(f,u)*uy+s.diff(f,v)*vy
    def bracket(f,g):return dx(f)*dy(g)-dy(f)*dx(g)
    for p,q in [(3,2),(4,3),(5,2),(5,3),(5,4),(7,3)]:
        P0=a*h**p;Q0=b*h**q
        P1=a*s.Rational(p,q)/b*h**(p-q)*u
        P2=a*s.Rational(p,q)/b*h**(p-q)*v+a*s.Rational(p*(p-q),2*q*q)/b**2*h**(p-2*q)*u*u
        zero(bracket(P0,u)+bracket(P1,Q0),'first_mixed_layer')
        zero(bracket(P0,v)+bracket(P1,u)+bracket(P2,Q0),'second_mixed_layer')
    H=x*y*(x+y);u0=H*(x*x+y*y);v0=x**4+x*y**3+y**4
    P0=H**3;P1=s.Rational(3,2)*H*u0
    P2=s.cancel(s.Rational(3,2)*H*v0+s.Rational(3,8)*u0*u0/H)
    truth(P2.is_polynomial(x,y),'polynomial_two_layer_fixture')
    for j in range(3):
        zero(homogeneous(pb(P0+P1+P2,H*H+u0+v0),13-j),'full_top_three_coefficients')
    bad=x**5+y**5
    truth(s.rem(bad**2,H,x)!=0,'squarefree_pole_obstruction')


def rational_slice_and_true_inverse_controls():
    # Rational exact Jacobian pairs: these are NOT polynomial A2 inputs.
    for a,b,q in [(2,1,2),(3,1,3),(1,4,2),(4,3,2)]:
        H=x**a*y**b
        R=s.Rational(1,q*(b-a))*x**(1-a*q)*y**(1-b*q)
        zero(pb(R,H**q)-1,'monomial_rational_slice')
        zero(pb(H**(q+1)+R,H**q)-1,'rational_full_Jacobian')
        truth(not R.is_polynomial(x,y),'rational_scope_has_poles')
    # An ACTUAL polynomial automorphism still has a negative-degree rational
    # residual in the fractional-root normal form.
    P=x+y*y;Q=y+P*P
    r,t=s.symbols('r t')
    gy=t-r*r;gx=r-gy*gy
    zero(P.subs({x:gx,y:gy},simultaneous=True)-r,'inverse_right')
    zero(Q.subs({x:gx,y:gy},simultaneous=True)-t,'inverse_right')
    zero(gx.subs({r:P,t:Q},simultaneous=True)-x,'inverse_left')
    zero(gy.subs({r:P,t:Q},simultaneous=True)-y,'inverse_left')
    z=s.symbols('z')
    V=2*x/y**2*z+x*x/y**4*z*z+z**3/y**3
    root_half=y*y/z**2*sum(s.binomial(s.Rational(1,2),j)*V**j for j in range(6))
    root_minus_quarter=z/y*sum(s.binomial(s.Rational(-1,4),j)*V**j for j in range(4))
    remainder=x/z+y*y/z**2-root_half+s.Rational(1,2)*root_minus_quarter
    pol=s.series(remainder,z,0,3).removeO().expand()
    zero(pol-x*z*z/(4*y**3),'fractional_root_automorphism_residual')
    zero(pb(x/(4*y**3),y**4)-1,'fractional_root_rational_slice')
    truth(not (x/(4*y**3)).is_polynomial(x,y),'invertible_fixture_still_has_rational_slice')

if __name__=='__main__':
    pluecker_controls()
    unequal_power_controls()
    translation_and_top_only_controls()
    mixed_layer_controls()
    rational_slice_and_true_inverse_controls()
    print(json.dumps({'status':'PASS','assertions':sum(COUNTS.values()),'groups':dict(COUNTS),'sympy_version':s.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'scope':'Finite exact identities and explicit controls; no all-degree certificate, no imported theorem certification, no Lean build'},indent=2))
