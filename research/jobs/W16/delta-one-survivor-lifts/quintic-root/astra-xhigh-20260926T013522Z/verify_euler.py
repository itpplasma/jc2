#!/usr/bin/env python3
"""Exact algebra oracles for the AUTHOR-LEVEL quintic Euler-field proof.

Field: Q(A,H,K,b0,b1,b2,b3,e)(x,t), with A*b0 != 0 only when
performing equilibrium elimination. All divisions are explicit. No degree
sampling, source-existence assertion, or finite-prefix universalization.
"""
import sympy as S

x,t,A,H,K,b0,b1,b2,b3,e = S.symbols('x t A H K b0 b1 b2 b3 e')
b = b0+b1*x+b2*x**2+b3*x**3
a = A*x**5
U = a*t+b
Z = -S.diff(a,x)*t**2/2+(H-S.diff(b,x))*t+e
R = S.expand(e*A*x**6+x*b*S.diff(b,x)-H*x*b-S.Rational(5,2)*b**2)
Jv = S.Matrix([U,Z]).jacobian([x,t])
assert S.expand(S.trace(Jv)-H) == 0
assert S.cancel(Z.subs(t,-b/a)-R/(A*x**6)) == 0
# This raw matrix calculation checks the determinant sign independently
# of the implicit-curve argument used in the proof.
assert S.cancel(Jv.det().subs(t,-b/a)+S.diff(R,x)/x-6*R/x**2) == 0
r = [S.expand(R).coeff(x,j) for j in range(7)]
assert r[0] == -S.Rational(5,2)*b0**2
assert r[5] == 0

constant = {
    b1:-H/4,
    b2:5*H**2/(96*b0),
    b3:-5*H**3/(384*b0**2),
}
for j in (1,2,3):
    assert S.factor(r[j].subs(constant, simultaneous=True)) == 0
assert S.factor(r[4].subs(constant, simultaneous=True)) == 155*H**4/(18432*b0**2)

B2 = (5*H**2+16*K)/(96*b0)
quadratic = {b1:-H/4,b2:B2,b3:-H*B2/(4*b0)}
assert S.factor(r[1].subs(quadratic, simultaneous=True)) == 0
assert S.factor(r[2].subs(quadratic, simultaneous=True)+K/2) == 0
assert S.factor(r[3].subs(quadratic, simultaneous=True)) == 0
assert S.factor(r[4].subs(quadratic, simultaneous=True)) == (
    (5*H**2+16*K)*(31*H**2-16*K)/(18432*b0**2)
)

B2 = -b1*(3*b1+2*H)/(6*b0)
linear = {b2:B2,b3:-(2*b1+H)*B2/(2*b0)}
for j in (2,3):
    assert S.factor(r[j].subs(linear, simultaneous=True)) == 0
assert S.factor(r[4].subs(linear, simultaneous=True)) == (
    -b1*(2*H+3*b1)*(6*H**2+20*H*b1+15*b1**2)/(72*b0**2)
)
assert S.factor(r[1]**2/r[0]) == -S.Rational(2,5)*(H+4*b1)**2
roots = S.solve(15*b1**2+20*H*b1+6*H**2,b1)
assert {S.simplify(v/H) for v in roots} == {
    (-10-S.sqrt(10))/15, (-10+S.sqrt(10))/15
}
print('PASS: universal coefficient elimination and raw equilibrium determinant')

# Positive algebra fixture: complex eigenvalues, deliberately outside h,k>0.
# Trace 4, determinant 31 corresponds to 2 +/- 3*sqrt(3)*i.
positive = {A:1,H:4,K:31,b0:1,b1:-1,b2:6,b3:-6,e:-18}
rpos = S.expand(R.subs(positive))
assert rpos == -S.Rational(31,2)*x**2-S.Rational(5,2)
assert S.diff(rpos,x)+31*x == 0
# Negative fixture: its sole equilibrium has determinant -10, not 6.
negative = {A:1,H:5,K:6,b0:1,b1:0,b2:0,b3:0,e:0}
rneg = S.expand(R.subs(negative))
root = S.solve(rneg,x)[0]
assert -S.diff(rneg,x).subs(x,root)/root == -10
mutant = Z+S.diff(a,x)*t**2/6
assert S.expand(S.diff(U,x)+S.diff(mutant,t)-H) != 0
print('PASS: outside-scope spectral positive, negative, and derivative mutation controls')

# Source-level positive oracle: construct U,Z directly from an automorphism.
h,k = S.symbols('h k')
P,Q = x,t+x**2
jac = S.det(S.Matrix([P,Q]).jacobian([x,t]))
assert jac == 1
Uraw = (h*P*S.diff(Q,t)-k*Q*S.diff(P,t))/jac
Zraw = (k*Q*S.diff(P,x)-h*P*S.diff(Q,x))/jac
assert S.expand(Uraw*S.diff(P,x)+Zraw*S.diff(P,t)-h*P) == 0
assert S.expand(Uraw*S.diff(Q,x)+Zraw*S.diff(Q,t)-k*Q) == 0
assert S.expand(S.diff(Uraw,x)+S.diff(Zraw,t)-h-k) == 0
assert S.Matrix([Uraw,Zraw]).jacobian([x,t]).subs({x:0,t:0}) == S.diag(h,k)
print('PASS: raw pullback, divergence, and equilibrium spectrum on a polynomial automorphism')

# Capsule E-row-only hostile control, d=6,h=2,k=3,kappa=1.
z = S.symbols('z')
p,q,w,D = 12,18,8,28
AA,BB,GG = x**30,x**45,x**20+S.Rational(1,9)*x**16*z
EE = S.diff(AA,x)*(w*GG-z*S.diff(GG,z))-(p*AA-z*S.diff(AA,z))*S.diff(GG,x)
assert S.expand(EE-2*z*BB) == 0
assert S.expand(BB**2-AA**3-z**D*GG) != 0
PP,QQ = x**30*t**12,x**45*t**18
assert S.expand(2*PP*S.diff(QQ,t)-3*QQ*S.diff(PP,t)) == 0
print('PASS: hostile control satisfies every E row but fails full power/Wronskian input')

# Complete power/membership zero-J control. It is outside the live d>=6
# range and checks only that a zero-J family never enters the inverse step.
s,u,c = S.symbols('s u c')
X = s**5*t**2+s**3*t  # s^2*t*(s^3*t+s), literally in I
P0,Q0 = X**2+1,X**3+S.Rational(3,2)*X
assert S.expand(Q0**2-P0**3+S.Rational(3,4)*X**2+1) == 0
assert S.expand(S.det(S.Matrix([P0,Q0]).jacobian([s,t]))) == 0
for F in (P0,Q0):
    pulled = S.expand(F.subs({s:1/u,t:u**3*c-u**2}, simultaneous=True))
    assert S.Poly(pulled,u,c) is not None
print('PASS: zero-J full power/membership control is excluded at the inverse-Jacobian step')
print('ALL EXACT ORACLES PASS; independent mathematical review remains required')
