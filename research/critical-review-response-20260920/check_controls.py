#!/usr/bin/env python3
"""Exact bounded replays for the review response; not a universal JC2 verifier."""
from __future__ import annotations
import json
import platform
import sympy as s


def run() -> dict:
    x, y, U, V, a = s.symbols('x y U V a', nonzero=True)
    mu, mi, beta, sp, nsum, k = s.symbols('mu mi beta sp nsum k')
    M, B, dsum = s.symbols('M B dsum')
    chi_S = k - B + sp
    chi_preimage = mu*(k-B) + M + nsum
    difference = s.expand(1-chi_preimage-mu*(1-chi_S))
    assert s.expand(difference - (mu*sp-nsum-(mu-1)-M)) == 0
    results = []
    for m in range(2, 10):
        q = x*y**m + a*y
        jac = s.diff(q,y)
        assert s.expand(jac - (m*x*y**(m-1)+a)) == 0
        assert jac != 1
        DUy = -y**m/jac
        assert s.cancel(s.diff(q,x) + DUy*s.diff(q,y)) == 0
        C = s.zeros(m)
        for j in range(m-1):
            C[j+1,j] = 1
        C[0,m-1] = V/U
        C[1,m-1] = -a/U
        powers = [s.cancel(s.trace(C**j)) for j in range(1,m+1)]
        for j in range(1,m-1):
            assert powers[j-1] == 0
        assert s.cancel(powers[m-2] + (m-1)*a/U) == 0
        assert m == 1 + 0 + (m-1)
        results.append({'m':m, 'trace_y_powers':[str(z) for z in powers],
                        'first_detecting_exponent':m-1,
                        'generic_fibre':{'degree':m,'chi':1,'escape':0,
                                         'affine_ramification':m-1}})
    for j in range(12):
        assert s.diff(1/U,U,j) == (-1)**j*s.factorial(j)/U**(j+1)
    pure = []
    for m in range(2,8):
        C=s.zeros(m)
        for j in range(m-1):
            C[j+1,j]=1
        C[0,m-1]=1/U
        assert all(s.trace(C**j)==0 for j in range(1,m))
        assert s.trace(C**m)==m/U
        pure.append(m)
    decoder=[]
    for n in range(2,8):
        u=x**n
        q=x*(1+u*y)
        r=s.expand(sum(s.binomial(n,j)*x**(n*(j-1))*y**j for j in range(1,n+1)))
        J=lambda f,g:s.expand(s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x))
        assert s.expand(q**n-u-u**2*r)==0
        assert s.expand(J(u,q)-n*u**2)==0
        assert s.expand(J(u,r)-n*n*q**(n-1))==0
        assert s.expand(J(q,r)-n*(1+2*u*r))==0
        decoder.append(n)
    return {'kind':'EXACT-COMPUTATION-SCOPED','python':platform.python_version(),
            'sympy':s.__version__, 'E1_symbolic_elimination':'PASS',
            'Fma':results,'pole_derivatives_0_to_11':'PASS',
            'pure_pole_lower_trace_controls':pure,'D0_decoder_n':decoder,
            'independent_review':False,'JC2_conclusion':False}


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
