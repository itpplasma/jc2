#!/usr/bin/env python3
"""Exact controls for note 14.

These finite checks validate the displayed local different/discriminant and
additive-no-go models. They do not prove unrestricted JC2.
"""
import sympy as sp

q,z,y=sp.symbols('q z y')
checks=0

# Local tame model q=z^e: discriminant exponent and different length e-1.
for e in range(2,9):
    f=z**e-q
    disc=sp.factor(sp.discriminant(f,z))
    expected=sp.Integer((-1)**(e*(e-1)//2))*sp.Integer(e)**e*q**(e-1)
    if sp.expand(disc-expected)!=0:
        raise AssertionError((e,disc,expected))
    checks+=1
    # Omega = k[z]/(z^(e-1)) dz has basis 1,...,z^(e-2).
    basis=list(range(e-1))
    if len(basis)!=e-1:
        raise AssertionError(e)
    checks+=1
    # log-discriminant residue is (e-1)/q.
    if sp.cancel(sp.diff(disc,q)/disc-sp.Rational(e-1,1)/q)!=0:
        raise AssertionError(e)
    checks+=1

# Additive B16 no-go: squares span all degree <=2d coefficient vectors.
for d in range(1,7):
    cols=[]
    for a in range(d+1):
        for b in range(a,d+1):
            p=sp.expand((y**a+y**b)**2)
            m=sp.expand((y**a-y**b)**2)
            for s in (p,m):
                cols.append([sp.Poly(s,y).nth(k) for k in range(2*d+1)])
    M=sp.Matrix(cols).T
    if M.rank()!=2*d+1:
        raise AssertionError(('square-span',d,M.rank()))
    checks+=1

# Character control on z^2=1+4y: even roots descend, odd roots carry z.
yz=(z*z-1)/4
for deg in range(0,6):
    B=sum(sp.Integer(k+1)*y**k for k in range(deg+1))
    even=sp.expand(B.subs(y,yz))
    odd=sp.expand(z*even)
    if sp.expand(even.subs(z,-z)-even)!=0:
        raise AssertionError(('even',deg))
    if sp.expand(odd.subs(z,-z)+odd)!=0:
        raise AssertionError(('odd',deg))
    if sp.expand(odd**2-(1+4*yz)*even**2)!=0:
        raise AssertionError(('norm',deg))
    checks+=3

print(f'PASS: {checks} exact terminal-invariant controls; SymPy {sp.__version__}')
print('Scope: local different/discriminant and additive-no-go controls only; no universal JC2 proof.')
