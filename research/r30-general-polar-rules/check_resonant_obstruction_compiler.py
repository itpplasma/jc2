#!/usr/bin/env python3
"""Exact resonant terminal obstruction compiler; no external CAS oracle.

Author-checker, not independent review.  Polynomial certificates establish
rho = normal_form(rho)(f0) + J(f0, primitive).  Formal/native applications
also need the hypotheses and proof in resonant-terminal-compiler-20260919.md.
"""
from __future__ import annotations
from functools import lru_cache
import json
import sympy as sp

t, v, z = sp.symbols('t v z')

def jac(f, g):
    return sp.expand(sp.diff(f, t)*sp.diff(g, v)-sp.diff(f, v)*sp.diff(g, t))

@lru_cache(None)
def monomial_certificate(b: int, r: int, i: int, j: int):
    """Return (normal form in z,t,v, exact polynomial primitive)."""
    if min(b, r) < 1 or min(i, j) < 0:
        raise ValueError('positive exponents and nonnegative monomial indices required')
    f0 = t**b + v**r
    if i == b-1:
        return sp.Integer(0), v**(j+1)/sp.Integer(b*(j+1))
    if j == r-1:
        return sp.Integer(0), -t**(i+1)/sp.Integer(r*(i+1))
    if i >= b:
        I, J = i-b, j
        den = r*(I+1)+b*(J+1)
        c = sp.Rational(r*(I+1), den)
        nf, q = monomial_certificate(b, r, I, J)
        witness = t**(I+1)*v**(J+1)/sp.Integer(den)
        return sp.expand(c*z*nf), sp.expand(c*f0*q+witness)
    if j >= r:
        I, J = i, j-r
        den = r*(I+1)+b*(J+1)
        c = sp.Rational(b*(J+1), den)
        nf, q = monomial_certificate(b, r, I, J)
        witness = t**(I+1)*v**(J+1)/sp.Integer(den)
        return sp.expand(c*z*nf), sp.expand(c*f0*q-witness)
    return t**i*v**j, sp.Integer(0)

def reduce_exact(g, b: int, r: int):
    nf, q = sp.Integer(0), sp.Integer(0)
    for (i,j), c in sp.Poly(sp.expand(g), t, v).terms():
        a, x = monomial_certificate(b,r,i,j)
        nf += c*a
        q += c*x
    return sp.expand(nf), sp.expand(q)

def closed_normal_form(i: int, j: int, b: int, r: int):
    I, A = i % b, i // b
    J, B = j % r, j // r
    if I == b-1 or J == r-1:
        return sp.Integer(0)
    alpha, beta = sp.Rational(I+1,b), sp.Rational(J+1,r)
    c = sp.rf(alpha,A)*sp.rf(beta,B)/sp.rf(alpha+beta,A+B)
    return c*z**(A+B)*t**I*v**J

def leading_primitive(b: int, r: int, q: int):
    if q < 1:
        raise ValueError('q must be positive')
    c, out = sp.Rational(1,b), sp.Integer(0)
    for j in range(q):
        if j:
            c *= sp.Rational(r*(q-j), r*j+1)
        out += c*t**(b*(q-1-j))*v**(r*j+1)
    return sp.expand(out)

def weight_part(f, degree: int, b: int, r: int):
    return sp.Add(*(c*t**i*v**j for (i,j),c in sp.Poly(sp.expand(f),t,v).terms()
                    if r*i+b*j == degree))

def formal_compile(B, rhs, b: int, r: int, extra: int):
    """Exact recursive solve through a finite weighted bound; never claims infinity."""
    if b < 1 or r < 2 or extra < 0:
        raise ValueError('invalid terminal parameters')
    f0=t**b+v**r
    tail=sp.expand(B-f0)
    if tail and any(r*i+b*j <= b*r for (i,j),c in sp.Poly(tail,t,v).terms()):
        raise ValueError('tail is not strictly above principal weight')
    rhs=sp.expand(rhs)
    if not rhs:
        return sp.Integer(0), None
    w0=min(r*i+b*j for (i,j),c in sp.Poly(rhs,t,v).terms())
    shift=b*r-b-r
    Q=sp.Integer(0)
    for target in range(w0,w0+extra+1):
        residual=weight_part(rhs-jac(B,Q),target,b,r)
        nf, correction=reduce_exact(residual,b,r)
        if nf:
            return Q, {'weight':target, 'class':str(nf)}
        assert sp.expand(jac(f0,correction)-residual)==0
        if correction:
            assert all(r*i+b*j == target-shift
                       for (i,j),c in sp.Poly(correction,t,v).terms())
        Q=sp.expand(Q+correction)
    residual=sp.expand(rhs-jac(B,Q))
    assert all(r*i+b*j>w0+extra for (i,j),c in sp.Poly(residual,t,v).terms() if c)
    return Q,None

def main():
    counts={}
    count=0
    for b in range(1,6):
        for r in range(2,6):
            f0=t**b+v**r
            for i in range(9):
                for j in range(8):
                    nf,q=monomial_certificate(b,r,i,j)
                    assert sp.expand(t**i*v**j-nf.subs(z,f0)-jac(f0,q))==0
                    assert sp.expand(nf-closed_normal_form(i,j,b,r))==0
                    count+=1
    counts['monomial_certificates']=count
    count=0
    for b in range(2,5):
        for r in range(2,5):
            f0=t**b+v**r
            for i in range(8):
                for j in range(8):
                    assert reduce_exact(jac(f0,t**i*v**j),b,r)[0]==0
                    count+=1
    counts['image_annihilation_controls']=count
    count=0
    for b in range(2,5):
        for r in range(2,5):
            for q in range(1,5):
                Q=leading_primitive(b,r,q)
                assert jac(t**b+v**r,Q)==t**(b*q-1)
                for A,Bexp in [(b+1,0),(b+2,1),(2*b,2),(1,r-1)]:
                    F=t**A*v**Bexp
                    actual=reduce_exact(jac(F,Q),b,r)[0]
                    predicted=(sp.Rational(A,b)+q-1)*closed_normal_form(
                        A+b*(q-1)-1,Bexp,b,r)
                    assert sp.expand(actual-predicted)==0
                    count+=1
    counts['resonant_first_correction_controls']=count
    for b,r,q in [(2,3,1),(3,2,2),(3,4,3),(2,2,4)]:
        h=b*q-1
        for B in [t**b+(v+t**(b+1))**r,
                  t**b+v**r+(t**b+v**r)**2]:
            _,failure=formal_compile(B,t**h,b,r,extra=12)
            assert failure is None
        _,failure=formal_compile(t**b+v**r+t**(b+1),t**h,b,r,extra=r)
        assert failure and failure['weight']==r*h+r
    counts['deformed_positive_controls']=8
    counts['resonant_negative_controls']=4
    # Original-ring canonical source at weight sum 21, with a free native term.
    x,y,c=sp.symbols('x y c')
    H=y**10*(x**2*y**9-1)
    P=H**2+x+c*x**2*y**4
    chartP=sp.expand(P.subs({x:t**9,y:t**-2+t**18*v/9},simultaneous=True))
    low=sp.Add(*(coeff*t**i*v**j for (i,j),coeff in sp.Poly(chartP,t,v).terms()
                 if 2*i+9*j<=20))
    assert sp.expand(low-v**2-t**9-c*t**10)==0
    assert sp.expand(sp.det(sp.Matrix([[sp.diff(t**9,t),0],
                 [sp.diff(t**-2+t**18*v/9,t),t**18/9]]))-t**26)==0
    Q=leading_primitive(9,2,3)
    obstruction=reduce_exact(jac(c*t**10,Q),9,2)[0]
    assert obstruction==sp.Rational(42560,134937)*c*z**3
    # First extra weighted row is incompatible for every nonzero c and mate scalar.
    _,failure=formal_compile(v**2+t**9+c*t**10,t**26,9,2,extra=2)
    assert failure and failure['weight']==54
    counts['native_weight21_symbolic_control']=1
    print(json.dumps({'status':'PASS exact regressions', 'counts':counts,
        'weight21_obstruction':str(obstruction),
        'scope':'author proof and finite exact controls; no independent review, no JC2 theorem'},indent=2))

if __name__=='__main__':
    main()
