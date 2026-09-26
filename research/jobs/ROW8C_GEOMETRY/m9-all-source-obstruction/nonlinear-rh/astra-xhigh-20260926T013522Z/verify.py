#!/usr/bin/env python3
"""Exact named oracle: Liouville/end-coefficient separation, over Q and Q(i).
The universal arguments are in result.md; this checks their explicit controls.
"""
import sympy as s

x, y, z, t = s.symbols('x y z t')
h = x*y - 1

def jac(p, q):
    return s.expand(s.diff(p, x)*s.diff(q, y)-s.diff(p, y)*s.diff(q, x))

def cubic(p, q):
    return s.expand(q*q-p*(p+1)**2)

def on_h(p):
    return s.cancel(p.subs(y, 1/x))

def edges(p):
    coeff = {}
    for (a, b), c in s.Poly(p, x, y).terms():
        k = a-b
        coeff[k] = coeff.get(k, 0) + c*t**(-2*a+3*b)
    coeff = {k:s.factor(v) for k,v in coeff.items() if s.expand(v) != 0}
    lo, hi = min(coeff), max(coeff)
    return lo, coeff[lo], hi, coeff[hi]

phi = s.Rational(3,5)*z**5 + s.Rational(1,3)*z**3
assert s.expand(s.diff(phi,z)-z**2*s.diff(z**3+z,z)) == 0
assert s.simplify(phi.subs(z,s.I)-phi.subs(z,-s.I)) == 8*s.I/15
assert s.diff(phi+s.Rational(1,7)*z,z) != s.diff(phi,z)
print('PASS: cubic primitive, both node values, and coefficient mutation')

# Positive actual Keller controls, including a non-unit constant Jacobian.
assert jac(x,y) == 1 and jac(2*x,y) == 2
assert s.simplify(2*(z**2/2)*s.diff(z**3+z,z)-s.diff(phi,z)) == 0
assert edges(cubic(x,y)) == (-2,t**6,3,-t**-6)
print('PASS: actual J=1 and J=2 controls; full-pullback monomial endpoints')

# Negative extension control, still satisfying the exact J=1 restriction on h.
p = x**2-y*h
q = x**3+x-s.Rational(3,2)*h
err = 6*x**2-s.Rational(3,2)*y+2
assert s.expand(jac(p,q)-1-h*err) == 0
assert on_h(p) == x*x and on_h(q) == x**3+x
full = cubic(p,q)
k, rem = s.div(full,h,x,y)
assert rem == 0 and s.cancel(on_h(k)-x-1/x) == 0
assert s.simplify(on_h(k)-(x*x+1)/x) == 0  # K dz=(z^2+1) eta, eta=dz/z.
lo, a, hi, b = edges(full)
assert (lo,hi) == (-3,3)
assert s.expand(a-t**9*(t-1)**3) == 0
assert s.expand(b-3*(t-1)**2/t**6) == 0
assert s.residue(-1/z,z,0) == -1
assert s.residue((-1/z).subs(z,1/t)*(-1/t**2),t,0) == 1
print('PASS: hyperbola restrictions, full cofactor identity, both failed endpoints, residues -1,+1')

# First nontrivial induction step; the proof covers all finite N separately.
p2 = s.expand(p+h**2*err*y/2)
q2 = s.expand(q+h**2*3*err/4)
_, rem2 = s.div(jac(p2,q2)-1,h**2,x,y)
assert rem2 == 0 and on_h(p2) == x*x and on_h(q2) == x**3+x
assert on_h(jac(p,q+h)-1) != 0
print('PASS: N=1 to N=2 lift; a mutated correction fails the J oracle')

# Existing hostile model C: x=c/t^2, y=t^3/c; no scalar residue obstruction.
c = s.symbols('c', nonzero=True)
assert s.simplify(c/t**2*s.diff(t**3/c,t)) == 3
print('PASS: existing (-2,3) model has x dy=3 dt and survives the new condition')
print('Scope: exact control identities only; universal statements use the written proofs.')
