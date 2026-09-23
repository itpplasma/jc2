#!/usr/bin/env python3
"""Exact algebra for the deepest (4,14) control and radial multi-core.

No numerical roots or complement-group computation is used. The geometric
disk/tube argument is a separate written proof requiring independent review.
"""
import sympy as S

t, u, v, x, y, z, c, a = S.symbols('t u v x y z c a')
p = t**4+t
q = (t**14+S.Rational(7, 2)*t**11+S.Rational(35, 8)*t**8
     +S.Rational(35, 16)*t**5+S.Rational(35, 64)*t*t)

# The literal positive polynomial part in the monic infinity branch.
formal = (z**-14*(1+z**3)**S.Rational(7, 2)
          +S.Rational(35, 128)*z**-2*(1+z**3)**S.Rational(1, 2))
expanded = S.series(formal, z, 0, 4).removeO().expand()
positive = sum(co*z**e for co, e in
               (term.as_coeff_exponent(z) for term in S.Add.make_args(expanded))
               if e < 0)
assert S.expand(positive-q.subs(t, 1/z)) == 0
assert S.degree(p, t) == 4 and S.degree(q, t) == 14

dp, dq = S.diff(p, t), S.diff(q, t)
slope = S.Rational(7, 32)*t*(16*t**9+40*t**6+30*t**3+5)
assert S.expand(dq-slope*dp) == 0
assert S.rem(S.diff(slope, t), dp, t) == -S.Rational(35, 16)
det = S.diff(p, t, 2)*S.diff(q, t, 3)-S.diff(p, t, 3)*S.diff(q, t, 2)
assert S.rem(det, dp, t) == S.Rational(315, 2)*t
assert S.gcd(dp, S.diff(dp, t)) == 1

A = S.div(p-p.subs(t, u), t-u, t)[0]
B = S.div(q-q.subs(t, u), t-u, t)[0]
R = (3584*t**18+21504*t**15+52672*t**12+66112*t**9
     +44504*t**6+16144*t**3+3375)
res = S.resultant(A, B, u)
assert S.expand(res-dp**2*R/2**18) == 0 and res != 0
assert S.gcd(R, S.diff(R, t)) == 1
assert S.gcd(R, dp) == 1
domain = S.QQ.frac_field(t)
common = S.gcd(S.Poly(p.subs(t, u)-p, u, domain=domain),
               S.Poly(q.subs(t, u)-q, u, domain=domain))
assert common.monic().as_expr() == u-t

rem = c*c*t**3/2+(c**3+S.Rational(15, 64))*t*t-c*t/16+3*c*c/8
assert S.expand(S.rem(q, p-c, t)-rem) == 0
assert S.Poly(rem, t).nth(1) == -c/16
assert rem.subs(c, 0) == S.Rational(15, 64)*t*t

def reduce_a(expr):
    return S.rem(S.expand(expr), 4*a**3+1, a)

assert reduce_a((t-a)**2*(t*t+2*a*t+3*a*a)-(p-3*a/4)) == 0
assert S.rem(q, dp, t) == S.Rational(57, 256)*t*t
crit = 72*a*a*t**3+33*t*t-12*a*t-3*a*a
assert reduce_a(256*(rem.subs(c, 3*a/4)-S.Rational(57, 256)*a*a)-crit) == 0
assert reduce_a(72*a**3) == -18
assert 33 != -18

F = S.resultant(p-x, q-y, t)
assert S.degree(F, y) == 4 and S.Poly(F, y).LC() == 1
E = 12845056*z**3+11948032*z*z+3800000*z+421875
disc = S.discriminant(F, y)
assert S.expand(disc+(256*x**3+27)**3*E.subs(z, x**3)**2/2**72) == 0
assert S.discriminant(S.diff(E, z), z) == -14712678907904
assert S.Poly(S.diff(E, z), z).LC() > 0
assert E.subs(z, -S.Rational(27, 256)) == S.Rational(8891505, 64)
assert q.subs(t, -1) == S.Rational(15, 64)
assert q.subs(t, 0) == 0
assert all(j[0] % 3 == 2 for j, co in S.Poly(q, t).terms())

# Deliberate input mutation destroys the singular-critical-point condition.
assert S.rem(S.diff(q+t, t), dp, t) == 1
assert S.gcd(dp, S.diff(q+t, t)) == 1
# A sign mutation destroys the independently computed discriminant identity.
badE = E+1
assert S.expand(disc+(256*x**3+27)**3*badE.subs(z, x**3)**2/2**72) != 0

print('PASS: deepest series; actual normalization; no smooth p-ramification;')
print('three cusps/nine nodes; all-value noncollapse; exact empty-corridor certificate.')
print('PASS: q+t and discriminant-polynomial mutations rejected.')
print('Scope: exact algebra; same-tube local-group generation is the written theorem.')
