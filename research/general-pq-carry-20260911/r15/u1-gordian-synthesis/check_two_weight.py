#!/usr/bin/env python3
"""Exact algebraic calibration of the unbounded two-weight critical theorem."""
from __future__ import annotations
import hashlib, json, platform
from pathlib import Path
import sympy as s
q,w,r=s.symbols('q w r')
checks=[]
def require(name,expr):
    if s.cancel(s.expand(expr)) != 0:
        raise AssertionError((name,s.factor(expr)))
    checks.append(name)
for n in (2,4,6):
    for d in (1,n,n+1):
        H=(w*(w-1))**((d+n-1)//n)*(w+2)
        K=w*w+w+1
        for k in (1,2,3):
            F=q**(-d)*H+q**k*K
            A=s.expand(q**(d+1)*s.diff(F,q))
            B=s.expand(q**d*s.diff(F,w))
            C=k*K*s.diff(H,w)+d*H*s.diff(K,w)
            require(f'first critical equation n={n} d={d} k={k}',A+d*H-k*q**(d+k)*K)
            require(f'angular eliminant n={n} d={d} k={k}',k*K*B-s.diff(K,w)*A-C)
            require(f'log derivative n={n} d={d} k={k}',
                    s.diff(H**k*K**d,w)-H**(k-1)*K**(d-1)*C)
            # Exact root-count oracle: remove all factors supported at H*K=0.
            Cpoly=s.Poly(C,w,domain=s.QQ)
            HK=s.Poly(H*K,w,domain=s.QQ)
            degree_removed=0
            for factor,mult in s.factor_list(Cpoly)[1]:
                if s.gcd(factor,HK).degree()>0: degree_removed+=factor.degree()*mult
            if Cpoly.degree()-degree_removed < 1:
                raise AssertionError(('no root off H*K',n,d,k))
            checks.append(f'nonempty off-endpoint critical locus n={n} d={d} k={k}')
# Fully algebraic sample without choosing numerical roots: H=T, K=1,
# w=1/2 and q^(d+k)=-d/(4k).
for n in (2,4,6):
    d=n
    for k in range(1,7):
        F=q**(-d)*w*(w-1)+q**k
        critical=s.expand(q**(d+1)*s.diff(F,q)).subs(w,s.Rational(1,2))
        modulus=s.Poly(q**(d+k)+s.Rational(d,4*k),q)
        rem=s.rem(s.Poly(critical,q),modulus).as_expr()
        require(f'exact critical quotient n={n} k={k}',rem)
        require(f'exact angular derivative n={n} k={k}',s.diff(F,w).subs(w,s.Rational(1,2)))
# Critical-free THREE-weight control: a Poisson shear of r.
# Its two Hamiltonian components already generate the unit ideal.
for n in (2,4,6):
    t=q**n; ss=2*w-1
    F=r+ss+t
    bq=-ss-2*t # {F,q}
    bw=n*q**(n-1)*(t-r) # {F,w}
    # At bq=0: w=1/2-t; relation t*r=w(w-1) gives r=t-1/(4t).
    w0=s.Rational(1,2)-t
    r0=t-1/(4*t)
    require(f'critical-free shear relation n={n}',(t*r-w*(w-1)).subs({w:w0,r:r0}))
    require(f'critical-free shear first equation n={n}',bq.subs(w,w0))
    require(f'critical-free shear nonzero second equation n={n}',bw.subs(r,r0)-s.Rational(n,4)/q)
result={'status':'PASS','assertions':len(checks),'python':platform.python_version(),'sympy':s.__version__,
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope':'finite algebraic calibrations; the unbounded proof uses polynomial root multiplicities',
        'checks':checks}
print(json.dumps(result,indent=2))
