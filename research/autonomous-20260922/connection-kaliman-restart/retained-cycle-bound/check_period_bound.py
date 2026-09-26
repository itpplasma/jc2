#!/usr/bin/env python3
"""Exact author checks. Not a general Keller denominator-bound oracle."""
from __future__ import annotations
import json
import sympy as s

x, y, z, t = s.symbols('x y z t')
checks = 0

def same(a: s.Expr, b: s.Expr = s.S.Zero) -> None:
    global checks
    assert s.cancel(a-b) == 0, (a,b)
    checks += 1

def different(a: s.Expr, b: s.Expr) -> None:
    global checks
    assert s.cancel(a-b) != 0, (a,b)
    checks += 1

def jac(a: s.Expr, b: s.Expr) -> s.Expr:
    return s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x)

def valuation(f: s.Expr) -> int:
    f = s.cancel(f)
    assert f != 0
    num, den = s.fraction(f)
    def order(p: s.Expr) -> int:
        return min(m[0] for m, c in s.Poly(p,z).terms() if c != 0)
    return order(num)-order(den)

# Compact-orbit control: original rational operators, not an assumed quotient.
u = y**2-x**3
a = 1/y
E = lambda f: s.diff(f,y)/(2*y)
D = lambda f: s.diff(f,x)+3*x**2*s.diff(f,y)/(2*y)
f = -x/(3*y)
same(E(u),1); same(D(u)); same(D(x),1); same(E(x))
same(u*E(a)+a/6,D(f))
different(u*E(a)+a/5,D(f))
for n in range(7):
    an, fn = a, f
    for _ in range(n):
        an, fn = s.cancel(E(an)), s.cancel(E(fn))
    same(u*E(an)+(n+s.Rational(1,6))*an,D(fn))
# Pullback to the actual special normalization and its exact primitive.
pull = {x:t**2,y:t**3}
same((a*s.diff(t**2,t)).subs(pull), 2/t**2)
same(s.diff(-2/t,t),2/t**2)
same(s.residue(2/t**2,t,0))
for n in range(12):
    different(s.Integer(n)+s.Rational(1,6),s.S.Zero)

# Actual plane automorphism: signs, horizontal flow, and period derivative.
u0, v0 = x+y**3, y
E0 = lambda f: jac(-v0,f)
D0 = lambda f: jac(u0,f)
same(jac(u0,v0),1); same(E0(u0),1); same(E0(v0)); same(D0(v0),1)
for p in [x,y,x*y,x**2*y+y**4]:
    same(E0(D0(p)),D0(E0(p)))
    same(s.diff(p.subs(x,x+z),z),E0(p).subs(x,x+z))

# Period determinant may vanish at zero: uniform bound is still finite.
Q = s.Matrix([[1,z],[1+z,z+z**3]])
m = valuation(Q.det())
assert m >= 1
for k in range(8):
    h = s.Matrix([z**k+1,z**(k+2)+2])
    q = Q.inv()*h
    for entry in Q*q-h:
        same(entry)
    for entry in q:
        if s.cancel(entry) != 0:
            assert valuation(entry) >= -m
            checks += 1
# Dropping holomorphic-right-side hypothesis genuinely loses the bound.
bad = s.simplify(Q.inv()*s.Matrix([z**(-m-3),0]))
assert min(valuation(e) for e in bad if e != 0) < -m
checks += 1
# Invisible mode: one observed direction cannot bound the other.
P = s.Matrix([[1,0],[z,0]])
for n in range(1,8):
    q = s.Matrix([0,z**(-n)])
    for entry in P*q:
        same(entry)
    assert valuation(q[1]) == -n
    checks += 1

print(json.dumps({'status':'PASS','assertions':checks,
                  'period_determinant_order':m,
                  'scope':'exact author controls; universal detection not proved'},indent=2))
