#!/usr/bin/env python3
"""Exact replay of 010; predictions are frozen in that note.
The complete source and zero flux must pass while original polynomial
pole marks fail. This prevents claiming UniversalCollapse from local tests.
"""
import json
import time
import sympy as sp

v,z,t=sp.symbols('v z t')
checks=0


def ok(condition,label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks+=1


def main():
    start=time.perf_counter()
    field=sp.QQ.algebraic_field(sp.sqrt(6))
    p=lambda expression: sp.Poly(expression,v,domain=field)
    for sign in [1,-1]:
        beta=(6+sign*sp.sqrt(6))/18
        e=4*beta/9-sp.Rational(4,81)
        d=sp.Rational(2,9)+4*beta/3
        F={-12:p(v**9),-7:p(v**5),-2:p(beta*v)}
        G={-16:p(v**12),-11:p(sp.Rational(4,3)*v**8),-6:p(d*v**4),-1:p(e)}
        jac={}
        for i,f in F.items():
            for j,g in G.items():
                power=i+j-1
                jac[power]=jac.get(power,p(0))+j*f.diff()*g-i*f*g.diff()
        jac={i:a for i,a in jac.items() if not a.is_zero}
        ok(set(jac)=={-4},'only source row y^-4 in (v,y)')
        ok(jac[-4]==p(-beta*e),'original constant plane Jacobian')
        Ft=sp.expand(sum(a.as_expr().subs(v,z*t**-5)*t**(-4*i) for i,a in F.items()))
        Gt=sp.expand(sum(a.as_expr().subs(v,z*t**-5)*t**(-4*i) for i,a in G.items()))
        h=z**9+z**5+beta*z
        k=z**12+sp.Rational(4,3)*z**8+d*z**4+e
        ok(sp.expand(Ft-h*t**3)==0,'exact full source inverse for F')
        ok(sp.expand(Gt-k*t**4)==0,'exact full source inverse for G')
        ok(sp.expand(Ft*sp.diff(Gt,t)).coeff(t,-1)==0,'zero Laurent flux')
        ok(F[-12].eval(-1)==-1,'uncancelled source pole order 12')
        ok(G[-16].eval(-1)==1,'uncancelled source pole order 16')
        ok(all(i>-12 for i in F if i!=-12) and all(i>-16 for i in G if i!=-16),
           'remaining summands cannot cancel leading source poles')
    print(json.dumps({'status':'PASS','checks':checks,'both_quadratic_roots':True,
                      'universal_H9':'OPEN','elapsed_seconds':round(time.perf_counter()-start,3)},sort_keys=True))


if __name__=='__main__':
    main()
