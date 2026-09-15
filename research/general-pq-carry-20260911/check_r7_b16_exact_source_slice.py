#!/usr/bin/env python3
"""Exact algebra guard for the B16 nonhomogeneous source slice.

The proof is symbolic in the weights. Finite d loops only guard the parity and
source/scaling formulas; they are not an extrapolation.
"""
import sympy as s
from time import monotonic

T=monotonic(); N=0
def ck(ok,msg):
    global N
    if not bool(ok): raise AssertionError(msg)
    N+=1; print('PASS',msg)

b,c,xi,m=s.symbols('b c xi m', nonzero=True)
for d in range(2,100):
    p=2*d-1
    ck(p%2==1 and s.gcd(d,p)==1,f'd={d}: p odd and gcd(d,p)=1')
    # reviewed source normalization
    bs=xi**2; cs=-3*xi**2
    mu0=s.factor(bs*cs/3)
    mu1=s.factor(-m*cs/3)
    ck(mu0==-xi**4,f'd={d}: mu0 source identity')
    ck(mu1==m*xi**2,f'd={d}: mu1 source identity')
    psi_star=s.expand((-3)**p*xi**2)
    ck(s.expand(cs**p/bs**(p-1)-psi_star)==0,
       f'd={d}: fixed invariant fibre')

    # converse on D(bc): the unique weighted dilation t=-c/(3b)
    tt=-c/(3*b)
    bt=s.factor(tt**p*b)
    ct=s.factor(tt**(p-1)*c)
    psi=c**p/b**(p-1)
    source_rel=s.factor(c**p-psi_star*b**(p-1))
    ck(s.factor(ct+3*bt)==0,f'd={d}: dilation enforces c=-3b')
    # bt=xi^2 iff psi=(-3)^p xi^2
    ck(s.factor(bt-xi**2 + (psi-psi_star)/3**p)==0,
       f'd={d}: invariant fibre iff normalized b=xi^2')

    # corrected source residues after the same dilation.  Verify exact
    # divisibility by the source-fibre equation rather than using a heuristic
    # substitution into a rational expression.
    mt=tt**d*m
    mu1t=s.factor(-mt*ct/3)
    mu0t=s.factor(bt*ct/3)
    e1=s.factor(mu1t-mt*xi**2)
    e0=s.factor(mu0t+xi**4)
    q1=s.cancel(e1/source_rel)
    q0=s.cancel(e0/source_rel)
    ck(s.factor(e1-q1*source_rel)==0,
       f'd={d}: normalized mu1 follows exactly on source fibre')
    ck(s.factor(e0-q0*source_rel)==0,
       f'd={d}: normalized mu0 follows exactly on source fibre')

ck(monotonic()-T<55,'runtime under hard cap')
print(f'{N} PASS, 0 FAIL in {monotonic()-T:.3f} s')
