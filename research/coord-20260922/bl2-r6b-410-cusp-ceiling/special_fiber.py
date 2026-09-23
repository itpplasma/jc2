#!/usr/bin/env python3
"""At b=-3/20 (a=1): ranks for N=17..25 and the extremal q."""
import sympy as sp
from h_method import coeff_matrix, t, b
b0=sp.Rational(-3,20)
for N in (17,19,21,23,25):
    A=coeff_matrix(N,1).subs(b,b0)
    print('N',N,'unknowns',A.shape[1],'rank',A.rank(),'nullity',A.shape[1]-A.rank())
N=19
A=coeff_matrix(N,1).subs(b,b0)
ns=A.nullspace()
print('nullspace dim at N=19',len(ns))
N=17
A=coeff_matrix(N,1).subs(b,b0)
v=A.nullspace()[0]; v=v/ v[0]
p=t**2+t**3+b0*t**4
H=sum(v[i]*p**(i+3) for i in range(len(v)))
Hp=sp.Poly(sp.expand(H),t)
q=sum(Hp.coeff_monomial(t**m)*t**m for m in range(1,11))
print('h3..h8 =',list(v))
print('q =',sp.expand(q))
print('ord(q-H(p)) =',min(m[0] for m,c in sp.Poly(sp.expand(q-H),t).terms()))
