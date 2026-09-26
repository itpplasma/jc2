#!/usr/bin/env python3
"""Infinity coefficients a_i: p = sum_i a_i w^(4-i), w=q^(1/10) (q monic deg 10),
as in r6-c25-a17-e5/extension.md s.6. j = first odd i with a_i != 0."""
import sympy as sp
t,z,w=sp.symbols('t z w')
def infinity_coeffs(p,q,nmax=7):
    q=sp.Poly(q,t); c10=q.LC(); q=sp.Poly(q.as_expr()/c10,t)
    n=nmax+2
    # w/t = (q/t^10)^(1/10) as series in z=1/t
    Q=sp.expand(q.as_expr().subs(t,1/z)*z**10)
    r=sp.series(Q**sp.Rational(1,10),z,0,n).removeO()     # w = r/z
    # invert: z as series in v=1/w : v = z/r(z)
    v=sp.Symbol('v')
    zz=v
    for _ in range(n):
        zz=sp.expand(sp.series(v*r.subs(z,zz),v,0,n+1).removeO())
    P=sp.expand(sp.Poly(p,t).as_expr().subs(t,1/z)*z**4)   # p*z^4
    Pv=sp.series(P.subs(z,zz)*(1/(zz/v))**4,v,0,n).removeO() # p/w^4 in v=1/w
    return [sp.nsimplify(sp.expand(Pv).coeff(v,i)) for i in range(nmax+1)]
if __name__=='__main__':
    # calibration on the published j=1 family p=t^4+4t, q=t^10+t^9+t^3+2t
    print('calib SI-crossed-corridor', infinity_coeffs(t**4+4*t,t**10+t**9+t**3+2*t,5))
    b0=sp.Rational(-3,20); p=t**2+t**3+b0*t**4
    q=-sp.Rational(1656,3125)*t**10-sp.Rational(1,125)*t**9+sp.Rational(2523,1000)*t**8+3*t**7+t**6
    for al,be in [(0,0),(1,0),(0,1),(2,-3)]:
        print('extremal (2,17), q+al p+be p^2:',(al,be),infinity_coeffs(p,q+al*p+be*p**2,5))
