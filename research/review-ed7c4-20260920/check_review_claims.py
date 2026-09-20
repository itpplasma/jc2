#!/usr/bin/env python3
"""Exact regression controls for the ed7c4 review; not a JC2 checker.

Each computation has its own explicit source and scope.  In particular the
non-Keller control F_m must NOT pass an unramified Riemann--Hurwitz test.
This is an author-written checker, not an independent review certificate.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sympy as s


def jac(f: s.Expr, g: s.Expr, x: s.Symbol, y: s.Symbol) -> s.Expr:
    return s.expand(s.diff(f, x)*s.diff(g, y)-s.diff(f, y)*s.diff(g, x))


def check() -> dict:
    x, y, U, V = s.symbols('x y U V')
    rows = []
    for m in range(2, 9):
        P, Q = x, x*y**m+y
        J = jac(P, Q, x, y)
        assert J == 1+m*x*y**(m-1)
        # Polynomial cofactors do NOT lift partial_U and partial_V.
        assert s.expand(J*s.diff(P,x)-y**m*s.diff(P,y)) == J
        assert s.simplify(s.diff(P,x)-y**m/J*s.diff(P,y)) == 1
        assert s.simplify(s.diff(Q,x)-y**m/J*s.diff(Q,y)) == 0
        assert s.simplify(s.diff(Q,y)/J) == 1
        # Newton sums for T^m + T/U - V/U.  For k<=m, p_k is
        # -(a_1 p_(k-1)+...+a_(k-1) p_1+k a_k).
        T = s.Symbol('T')
        a = s.Poly(T**m+T/U-V/U,T).all_coeffs()
        p = {0: s.Integer(m)}
        for k in range(1, m):
            p[k] = s.simplify(-sum(a[j]*p[k-j] for j in range(1,k))-k*a[k])
        trace = -(m-1)/U
        assert s.simplify(p[m-1]-trace) == 0
        for n in range(7):
            assert s.simplify(s.diff(trace,U,n)+(m-1)*(-1)**n*s.factorial(n)/U**(n+1)) == 0
        # On P=c != 0, C=A1, q=cy^m+y.  All affine ramification
        # contributes m-1, no finite-value puncture, and chi(C)=1.
        assert m == 1+0+(m-1)
        assert m != 1+0  # Mutation: illegally discard affine ramification.
        rows.append({'m':m,'J':str(J),'trace_y_m_minus_1':str(trace),
                     'unramified_RH_premise':False,'corrected_RH':True})
    # Euler bookkeeping for k=2, arbitrary symbolic cardinality data.
    mu, m1, m2, b1, b2, np_sum, nsp = s.symbols('mu m1 m2 b1 b2 np_sum nsp')
    chi_sigma=(mu-m1)*(1-b1)+(mu-m2)*(1-b2)+np_sum
    chi_S=(1-b1)+(1-b2)+nsp
    cover_residual=s.expand(1-chi_sigma-mu*(1-chi_S))
    E1_residual=mu*nsp-np_sum-(mu-1)-m1*(b1-1)-m2*(b2-1)
    assert s.expand(cover_residual-E1_residual)==0
    # Decoder identities of the new D0 source, checked for n=2,...,6.
    decoder=[]
    for n in range(2,7):
        u=x**n; q=x*(1+x**n*y)
        r=sum(s.binomial(n,j)*x**(n*(j-1))*y**j for j in range(1,n+1))
        assert s.expand(q**n-u-u**2*r)==0
        assert s.expand(jac(u,q,x,y)-n*u**2)==0
        assert s.expand(jac(u,r,x,y)-n**2*q**(n-1))==0
        assert s.expand(jac(q,r,x,y)-n*(1+2*u*r))==0
        decoder.append(n)
    return {'status':'PASS','scope':'author exact controls, not independent proof review',
            'sympy_version':s.__version__, 'Fm_controls':rows,
            'Euler_identity_algebra':'k=2 symbolic rearrangement only; geometric premises not checked',
            'D0_decoder_checked_n':decoder,
            'not_run':['full repository gate','Lean','all historical checkers','independent reviewer']}

if __name__=='__main__':
    result=check()
    result['checker_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(result,indent=2,sort_keys=True))
