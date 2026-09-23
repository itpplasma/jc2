"""Exact check: Y={xz=y(y-1)} smooth, Y minus L1={x=0,y=1} is A^2.

Oracle 1 (symbolic): phi:(a,t)->(a, a t, t(a t-1)) lands in Y, psi∘phi=id,
and phi∘psi=id on Y minus L1 as rational identities reduced modulo the
equation, with psi=(x, y/x) on x!=0 and psi=(x, z/(y-1)) on y!=1; the two
charts agree on Y (cross-multiplied difference lies in the ideal).
Oracle 2 (independent, exact rational points): random rational points of
Y minus L1, including x=0 points on L0, are mapped by psi and back.
"""
import random
from fractions import Fraction as Fr
import sympy as sp

x, y, z, a, t = sp.symbols('x y z a t')
F = x*z - y*(y - 1)
# smoothness: F and its gradient have no common zero
G = sp.groebner([F, sp.diff(F, x), sp.diff(F, y), sp.diff(F, z)], x, y, z)
print('singular locus ideal == (1):', list(G.exprs) == [1])
phi = (a, a*t, t*(a*t - 1))
print('phi lands in Y:', sp.expand(F.subs({x: phi[0], y: phi[1], z: phi[2]})) == 0)
# chart agreement: y/x == z/(y-1) on Y  <=> y(y-1)-xz in ideal
print('charts agree on Y:', sp.expand(y*(y-1) - x*z + F) == 0)
# psi∘phi = id (use chart y/x generically; chart z/(y-1) at a=0)
print('psi.phi = id (chart1):', sp.simplify(phi[1]/phi[0] - t) == 0)
print('psi.phi = id (chart2):', sp.simplify(phi[2]/(phi[1]-1) - t) == 0)
# phi∘psi = id modulo F: need x t = y and t(x t - 1) = z with t=z/(y-1)
e1 = sp.together(x*z/(y-1) - y)          # x t - y
e2 = sp.together((z/(y-1))*(x*z/(y-1) - 1) - z)
r1 = sp.reduced(sp.numer(e1), [F], z, y, x)[1]
r2 = sp.reduced(sp.expand(sp.numer(e2)), [F], z, y, x)[1]
print('phi.psi = id mod F:', sp.expand(r1) == 0, sp.expand(r2) == 0)
# Oracle 2: exact rational points
random.seed(7)
ok = True
for _ in range(200):
    X = Fr(random.randint(-9, 9), random.randint(1, 9))
    Yv = Fr(random.randint(-9, 9), random.randint(1, 9))
    if X == 0:
        if Yv == 1:
            continue
        Yv = Fr(0)          # on Y with x=0 forces y in {0,1}; L1 removed
        Z = Fr(random.randint(-9, 9), random.randint(1, 9))
    else:
        Z = Yv*(Yv-1)/X
    T = Yv/X if X != 0 else Z/(Yv-1)
    back = (X, X*T, T*(X*T-1))
    ok &= back == (X, Yv, Z)
print('rational point round trip (200):', ok)
# Euler characteristic bookkeeping: chi(Y)=chi(A^2)+chi(L1)=2; x-fibre over 0
print('x=0 fibre components:', sp.factor(F.subs(x, 0)))
