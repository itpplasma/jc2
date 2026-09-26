#!/usr/bin/env python3
"""Symbolic a_1,a_3 (and a_5) of p=p4 t^4+p3 t^3+p2 t^2 against w=q^(1/10),
q=t^10+c9 t^9+...; independent of infinity_j.py's numeric inversion order."""
import sympy as sp
z,v=sp.symbols('z v')
p2,p3,p4=sp.symbols('p2 p3 p4')
c=sp.symbols('c0:10')
def formulas(n=6):
    Q=1+sum(c[10-k]*z**k for k in range(1,n+1))
    r=sp.series(Q**sp.Rational(1,10),z,0,n+1).removeO()       # w=r/z, v=1/w=z/r
    zz=v
    for _ in range(n+1):
        zz=sp.expand(sp.series(v*r.subs(z,zz),v,0,n+2).removeO())
    P=p4+p3*z+p2*z**2                                           # p*z^4
    Pv=sp.series(P.subs(z,zz)*(v/zz)**4,v,0,n+1).removeO()
    Pv=sp.expand(Pv)
    return [sp.factor(Pv.coeff(v,i)) for i in range(n+1)]
if __name__=='__main__':
    A=formulas(5)
    for i,x in enumerate(A): print('a%d ='%i, x)
