#!/usr/bin/env python3
"""(i) b where the N=15 kernel jumps; (ii) N=13 family under a1=0 and a3=0."""
import sympy as sp, itertools
from h_method import coeff_matrix, t, b
from special_ceiling import inf_a, q_from_h
M=coeff_matrix(15,1)
g=0
for cols in itertools.combinations(range(5),4):
    g=sp.gcd(g,M.extract(list(range(4)),list(cols)).det())
print('N=15 gcd of 4x4 minors:',sp.factor(g))
# N=13: kernel of 2x4 system
M=coeff_matrix(13,1); ns=M.nullspace(); print('N=13 kernel dim',len(ns))
lam,mu=sp.symbols('lam mu')
hs=[sp.together(lam*x+mu*y) for x,y in zip(ns[0],ns[1])]
qc=[sp.factor(x) for x in q_from_h(hs,6)]
a=inf_a(qc)
a1n=sp.factor(sp.numer(sp.together(a[1])))
print('N=13 a1 numerator:',a1n)
sol=sp.solve(a1n,lam,dict=True)
print('lam solution:',sol)
g2=0
for k in range(4):
    pass
qs=[sp.factor(x.subs(sol[0]).subs(mu,1)) for x in qc]
print('c10 on a1=0:',qs[10])
a2=inf_a(qs)
a3n=sp.factor(sp.numer(sp.together(a2[3])))
print('a3 numerator on a1=0:',a3n)
for r in sp.Poly(a3n,b).all_roots() if False else sp.roots(sp.Poly(a3n,b)):
    print('  b=',r)

