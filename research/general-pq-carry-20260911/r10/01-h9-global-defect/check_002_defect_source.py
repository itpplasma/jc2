#!/usr/bin/env python3
"""Exact regressions for 002; no finite-to-universal inference.

Predictions frozen before first execution:
- both contact identities and the defect degree/coefficient formulas hold;
- the isodefect operator agrees with independent two-variable differentiation;
- canonical division is exact with remainder degree below I-1;
- general source/defect rows reconstruct uniquely, including zero/negative modes;
- both quadratic contact roots give obstruction -C*z at drop 5;
- nonzero source changes in T_r's image are accepted;
- a source-preserving deformation with changed defect is NOT excluded;
- a nonreduced coefficient specialization preserves the polynomial identities.

Run: python3 check_002_defect_source.py (SymPy; exact characteristic zero).
No network, floats, large Groebner calculation, or external repository import.
Repair: use mul_ground for algebraic scalars; ordinary scalar multiplication
can promote QQ<sqrt(6)> polynomials to EX and make equal polynomials compare
unequal. The first failed identity had exact residual zero. Tests unchanged.
"""
from __future__ import annotations

import json
import time
from dataclasses import dataclass

import sympy as sp

z, t, eps = sp.symbols('z t eps')
checks = 0


def require(condition: bool, label: str) -> None:
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1


def jac(f, g, x=z, y=t):
    return sp.diff(f, x)*sp.diff(g, y)-sp.diff(f, y)*sp.diff(g, x)


@dataclass
class Contact:
    m: int
    n: int
    E: int
    D: int
    h: sp.Poly
    k: sp.Poly

    def __post_init__(self):
        self.domain = self.h.domain
        self.L = self.m*self.n-self.m-self.n
        self.M = self.m*self.n*self.D
        self.S = (self.m+self.n)*self.D
        self.I = self.L*self.E+1
        self.lam = self.k.LC()**self.m/self.h.LC()**self.n
        self.B = self.k**self.m-(self.h**self.n).mul_ground(self.lam)
        source = self.D*(self.n*self.h.diff()*self.k-self.m*self.h*self.k.diff())
        require(source.degree() == 0 and not source.is_zero, 'unit contact source')
        self.C = source.LC()

    def p(self, expression):
        return sp.Poly(expression, z, domain=self.domain)

    def defect(self, f, g):
        return self.m*self.k**(self.m-1)*g-(self.h**(self.n-1)*f).mul_ground(self.lam*self.n)

    def source(self, r, f, g):
        return (self.n*self.D*self.k*f.diff()
                -(self.m*self.D-r)*self.k.diff()*f
                +(self.n*self.D-r)*self.h.diff()*g
                -self.m*self.D*self.h*g.diff())

    def op(self, r, q):
        return self.M*self.B*q.diff()+(self.L*self.D+r)*self.B.diff()*q

    def divide(self, r, s):
        if r < 1:
            raise ValueError('The theorem requires a strictly positive drop')
        q, rem = self.p(0), s
        while not rem.is_zero and rem.degree() >= self.I-1:
            j = rem.degree()-(self.I-1)
            factor = self.B.LC()*(self.M*j+(self.L*self.D+r)*self.I)
            term = self.p(rem.LC()/factor*z**j)
            q += term
            rem -= self.op(r, term)
        return q, rem

    def power_bezout(self):
        a = self.k.diff().mul_ground(-self.m*self.D/self.C)
        b = self.h.diff().mul_ground(self.n*self.D/self.C)
        require(a*self.h+b*self.k == self.p(1), 'base Bezout')
        N = self.m+self.n-3
        ah, ak = self.p(0), self.p(0)
        for j in range(N+1):
            base = sp.binomial(N,j)*a**j*b**(N-j)
            if j >= self.n-1:
                ah += base*self.h**(j-self.n+1)*self.k**(N-j)
            else:
                ak += base*self.h**j*self.k**(N-j-self.m+1)
        require(ah*self.h**(self.n-1)+ak*self.k**(self.m-1) == self.p(1),
                'power Bezout')
        return ah, ak

    def solve_row(self, r, d, s, bezout):
        ah, ak = bezout
        f0 = (ah*d).mul_ground(-1/(self.lam*self.n))
        g0 = (ak*d).mul_ground(sp.Rational(1,self.m))
        require(self.defect(f0,g0) == d, 'particular defect row')
        q, rem = self.divide(r, s-self.source(r,f0,g0))
        f = f0+self.m*self.k**(self.m-1)*q
        g = g0+(self.h**(self.n-1)*q).mul_ground(self.lam*self.n)
        return f,g,rem


def audit(c: Contact, full: bool):
    p = c.p
    require(c.B.degree() == c.I, 'defect degree')
    expected = c.C*c.k.LC()**(c.m-1)/(c.D*c.h.LC()*((c.m+c.n)*c.E-1))
    require(c.domain.convert(c.B.LC()-expected) == c.domain.zero, 'defect leading coefficient')
    require(c.n*c.h.diff()*c.B-c.h*c.B.diff() == (c.k**(c.m-1)).mul_ground(c.C/c.D),
            'first binomial differential identity')
    require(c.m*c.k.diff()*c.B-c.k*c.B.diff() == (c.h**(c.n-1)).mul_ground(c.lam*c.C/c.D),
            'second binomial differential identity')
    require(sp.gcd(c.B,c.B.diff()).degree() == 0, 'squarefree terminal defect')
    bezout = c.power_bezout()
    for r in [1,5,c.S,c.S+2]:
        for expression in [0,1,z,z**2+2*z+3]:
            q = p(expression)
            f = c.m*c.k**(c.m-1)*q
            g = (c.h**(c.n-1)*q).mul_ground(c.lam*c.n)
            require(c.defect(f,g).is_zero, 'kernel parametrization')
            require(c.source(r,f,g) == c.op(r,q), 'source operator identity')
            quotient,rem = c.divide(r,c.op(r,q))
            require(quotient == q and rem.is_zero, 'exact source image accepted')
            if not q.is_zero:
                require(c.op(r,q).degree() == q.degree()+c.I-1, 'leading degree')
        for s in [p(0),p(1+z),p(z**(c.I+2)+2*z**c.I-7)]:
            q,rem = c.divide(r,s)
            require(s == c.op(r,q)+rem, 'division reconstruction')
            require(rem.is_zero or rem.degree() < c.I-1, 'remainder degree')
        if full:
            for f,g in [(p(0),p(0)),(p(1+z),p(2-z**2))]:
                recovered_f,recovered_g,rem = c.solve_row(r,c.defect(f,g),c.source(r,f,g),bezout)
                require(rem.is_zero and recovered_f == f and recovered_g == g,
                        'general row recovered uniquely')
    # Direct two-variable differentiation is an independent source-row oracle.
    r = c.S+2
    f,g = z+2,z**2-1
    direct = (jac(f*t**(c.m*c.D-r),c.k.as_expr()*t**(c.n*c.D))
              +jac(c.h.as_expr()*t**(c.m*c.D),g*t**(c.n*c.D-r)))
    require(p(sp.expand(direct*t**(-(c.S-r-1)))) == c.source(r,p(f),p(g)),
            'two-variable oracle with negative modes')


def nonreduced_control():
    def red(expression):
        return sp.Poly(sp.expand(expression),eps,domain=sp.QQ[z]).rem(sp.Poly(eps**2,eps,domain=sp.QQ[z])).as_expr()
    h=red((z+eps)**2+1)
    k=red((z+eps)**3+sp.Rational(3,2)*(z+eps))
    B=red(k**2-h**3)
    C=red(3*sp.diff(h,z)*k-2*h*sp.diff(k,z))
    require(C == -3, 'dual-number contact source')
    require(red(B+sp.Rational(3,4)*(z+eps)**2+1) == 0, 'dual-number defect')
    r=7
    q=1+eps*z
    f=red(2*k*q)
    g=red(3*h**2*q)
    src=3*k*sp.diff(f,z)-(2-r)*sp.diff(k,z)*f+(3-r)*sp.diff(h,z)*g-2*h*sp.diff(g,z)
    op=6*B*sp.diff(q,z)+(1+r)*sp.diff(B,z)*q
    require(red(src-op) == 0, 'dual-number isodefect source operator')
    require(red(2*k*g-3*h**2*f) == 0, 'dual-number kernel')


def main():
    start=time.perf_counter()
    rational=Contact(2,3,1,1,sp.Poly(z**2+1,z,domain=sp.QQ),
                     sp.Poly(z**3+sp.Rational(3,2)*z,z,domain=sp.QQ))
    audit(rational,True)
    scaled=Contact(2,3,1,2,3*rational.h,5*rational.k)
    audit(scaled,False)
    field=sp.QQ.algebraic_field(sp.sqrt(6))
    for sign in [1,-1]:
        beta=(6+sign*sp.sqrt(6))/18
        e=4*beta/9-sp.Rational(4,81)
        h=sp.Poly(z**9+z**5+beta*z,z,domain=field)
        k=sp.Poly(z**12+sp.Rational(4,3)*z**8
                  +(sp.Rational(2,9)+4*beta/3)*z**4+e,z,domain=field)
        c=Contact(3,4,3,1,h,k)
        audit(c,False)
        require(field.convert(54*beta**2-36*beta+5) == field.zero, 'quadratic root')
        require(field.convert(c.C-4*beta*e) == field.zero, 'quadratic source')
        q,rem=c.divide(5,c.p(-c.C*z))
        require(q.is_zero and rem == c.p(-c.C*z) and not rem.is_zero,
                'fixed-defect source repair obstructed on this root')
        require(c.I-1 == 15, 'fifteen-dimensional remainder space')
    nonreduced_control()
    # A genuine source-preserving deformation changes its complete defect.
    rvar,T,lam=sp.symbols('rvar T lam')
    F=rvar**3+T+lam*rvar
    G=rvar**4+sp.Rational(4,3)*rvar*T+sp.Rational(2,3)*lam*rvar**2
    require(sp.expand(jac(F,G,rvar,T)+sp.Rational(4,3)*T) == 0,
            'changed-defect source-preserving deformation retained')
    require(sp.expand(G**3-F**4-((G.subs(lam,0))**3-(F.subs(lam,0))**4)) != 0,
            'deformation is not isodefect')
    print(json.dumps({'status':'PASS','checks':checks,'exact_arithmetic':True,
                      'both_quadratic_roots':True,'universal_H9':'OPEN',
                      'elapsed_seconds':round(time.perf_counter()-start,3)},sort_keys=True))


if __name__ == '__main__':
    main()
