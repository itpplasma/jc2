#!/usr/bin/env python3
"""Exact low-jet oracle for the full R5/T9 residual ideal, d >= 4.
No modular arithmetic and no claim of uniform finite colength.
"""
import json
import sympy as s

def run():
    d, lam, c, t = s.symbols('d lam c t')
    k = 6 - 8*d
    f = k*lam**2 - 3*lam + s.Rational(3, 8)
    domain = s.QQ.frac_field(d)
    def red(p):
        return s.factor(s.rem(p, f, lam, domain=domain))
    g = ((16*d-12)*lam-1)/(4*(3*d-4))
    q = t+c
    A = lam*t*t+g*c*t-c*c/4
    # On q_i=0, weight forces b=mu1=mu0=0; y*d/dy=d*t*d/dt.
    E = s.expand(6*A*A-4*d*t*A*s.diff(A,t)-3*A*q*q+3*c*A*q
                 +s.Rational(3,8)*q**4-s.Rational(3,4)*c*q**3)
    assert red(E.coeff(t,4)) == 0
    assert red(E.coeff(t,3)/c) == 0
    eta = red(E.coeff(t,2)/c**2)
    expected = (6-4*d)*g*g+(2*d-3)*lam+s.Rational(3,4)-3*g
    assert red(eta-expected) == 0
    norm = s.factor(s.resultant(f,eta,lam)/k)
    target = -(d-3)*(27*d**3-64*d**2+48*d-9)/(4*(3*d-4)**2*(4*d-3))
    assert s.cancel(norm-target) == 0
    assert target.subs(d,3) == 0  # Preserve the exceptional degree.
    table = []
    for degree in range(4,31):
        weights = tuple(range(1,degree-1))+(degree,)
        # Only c^2 among all ordinary quadratic monomials can have residual weight.
        quads = [(i,j,weights[i]+weights[j]) for i in range(len(weights))
                 for j in range(i,len(weights)) if weights[i]+weights[j]>=2*degree]
        assert quads == [(degree-2,degree-2,2*degree)]
        assert target.subs(d,degree) != 0
        n = degree-1
        table.append({'d':degree,'cotangent_dimension':n,
                      'ordinary_degree_two_dimension':n*(n+1)//2-1,
                      'quadratic_relation_rank':1})
    return {'status':'AUTHOR PROOF; independent review pending',
            'symbolic_norm':str(target), 'checks':'PASS', 'table':table,
            'scope':'symbolic all d>=4 theorem; finite checks d=4..30 include d=7..10'}

if __name__ == '__main__':
    print(json.dumps(run(),indent=2))
