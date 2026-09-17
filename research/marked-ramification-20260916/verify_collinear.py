#!/usr/bin/env python3
"""Exact calibrations for the collinear marked-fibre arguments, not a search."""
import hashlib
import json
from pathlib import Path
import sympy as s

w, x, y, b, c = s.symbols('w x y b c', real=True)
checks = 0

def ck(condition):
    global checks
    assert bool(condition)
    checks += 1

# Identity used in the extremal-height proof, with distinct formal points.
inv = s.expand_complex(1 / ((x+s.I*y)-(b+s.I*c)))
ck(s.simplify(s.im(inv)+(y-c)/((x-b)**2+(y-c)**2)) == 0)

# Logarithmic derivative formula, repeated real roots retained.
for roots in [(-2, 1), (-3, 0, 2), (-2, -2, 1, 3), (-1, -1, 2, 2, 4)]:
    Q = s.prod(w-r for r in roots)
    log = sum(1/(w-r) for r in roots)
    ck(s.cancel(s.diff(Q,w)/Q-log) == 0)
    ck(s.cancel(s.diff(log,w)+sum(1/(w-r)**2 for r in roots)) == 0)

# Single critical-point family, exact leaf factor and symbolic circle radius.
for N in range(2, 17):
    D = 2*w**N-1
    R = s.diff(D,w)
    L = s.cancel((D**2-1)/(R*w))
    ck(s.degree(R,w) == N-1)
    ck(s.degree(s.Poly(R,w).sqf_part()) == 1)
    ck(s.degree(L,w) == N)
    ck(s.rem(s.Poly(L,w), s.Poly(w**N-1,w)).is_zero)
    ck(s.gcd(L,s.diff(L,w)) == 1)
    ck(s.gcd(R,L) == 1)
    ck(N == 2+(N-2))

# Noncollinear three-leaf countercontrol; all calculations over exact radicals.
D = 2*w**3*(4-3*w)-1
R = s.diff(D,w)
rad = s.Poly(R,w).sqf_part().as_expr()
L = s.factor(s.cancel((D**2-1)/(R*rad)))
leaves = [s.Rational(4,3),(-1+s.I*s.sqrt(2))/3,(-1-s.I*s.sqrt(2))/3]
for a in leaves:
    ck(s.simplify((D**2-1).subs(w,a)) == 0)
    ck(s.simplify(R.subs(w,a)) != 0)
    ck(s.simplify(L.subs(w,a)) == 0)
ck(s.simplify(s.im((leaves[2]-leaves[0])/(leaves[1]-leaves[0]))) != 0)
ck(s.degree(L,w) == 3)
ck(s.degree(R,w)-s.degree(rad,w) == 1)

# The actual producer has a collinear, square-free marked triple.
T = w*(w*w+s.Rational(4,9))
marked = [s.Integer(0),2*s.I/3,-2*s.I/3]
for a in marked:
    ck(s.simplify(T.subs(w,a)) == 0)
    ck(s.simplify(s.diff(T,w).subs(w,a)) != 0)
ck(s.simplify(s.im((marked[2]-marked[0])/(marked[1]-marked[0]))) == 0)
ck(s.gcd(T,s.diff(T,w)) == 1)

# Circle-line intersection: restriction has degree two and cannot vanish identically.
u, a, d, radius = s.symbols('u a d radius', real=True)
circle_line = s.expand((u-a)**2+d**2-radius**2)
ck(s.degree(circle_line,u) == 2)
ck(s.Poly(circle_line,u).LC() == 1)

print(json.dumps({'status':'PASS','assertions':checks,'sympy':s.__version__,
  'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
  'scope':'exact calibrations; unbounded arguments are written in note 02'},indent=2))
