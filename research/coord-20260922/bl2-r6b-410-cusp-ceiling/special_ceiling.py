#!/usr/bin/env python3
"""Ceiling under j>=3 (a1=0) and j>=5 (a1=a3=0), case p=t^2+t^3+b t^4."""
import sympy as sp
from h_method import coeff_matrix, t, b
from inf_formulas import formulas, p2,p3,p4, c
A=formulas(5)
def inf_a(qcoef):   # qcoef[k]=coeff of t^k in q, p=t^2+t^3+b t^4
    c10=qcoef[10]
    sub={p2:1,p3:1,p4:b}
    sub.update({c[k]:qcoef[k]/c10 for k in range(1,10)})
    return [sp.factor(sp.together(x.subs(sub))) for x in A]
def q_from_h(hs,K):
    p=sp.Poly(t**2+t**3+b*t**4,t)
    H=sum(hs[k-3]*p**k for k in range(3,K+1))
    return [H.coeff_monomial(t**k) for k in range(11)]
# N=15: 1-dim kernel generically
M=coeff_matrix(15,1); ns=M.nullspace(); assert len(ns)==1
v=[sp.factor(x) for x in ns[0]]
qc=[sp.factor(x) for x in q_from_h(v,7)]
print('N=15: c9 =',qc[9],' c10 =',qc[10])
a=inf_a(qc)
print('N=15: a1(b) numerator factors:',sp.factor(sp.numer(a[1])),' denom:',sp.factor(sp.denom(a[1])))
for r in sp.roots(sp.Poly(sp.numer(a[1]),b)):
    print('   root b=',r,' a3=',sp.simplify(a[3].subs(b,r)),' c10=',sp.simplify(qc[10].subs(b,r)))
