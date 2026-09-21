#!/usr/bin/env python3
"""Exact algebra for the fixed-projection weighted-forest control.

This checks polynomial/series identities and a negative control.
It does not calculate a complement group or certify the topology lemma.
"""
import sympy as S

t, u, z, c = S.symbols('t u z c')
p = t**6 + t**4
q = (t**9 + S.Rational(3, 2)*t**7 + S.Rational(3, 8)*t**5
     - S.Rational(19, 64)*t**3 - S.Rational(3, 32)*t)

# Independent binomial expansion in the actual inverse parameter.
formal = (z**-9*(1+z*z)**S.Rational(3, 2)
          - S.Rational(15, 64)*z**-3*(1+z*z)**S.Rational(1, 2))
series = S.series(formal, z, 0, 5).removeO().expand()
positive_t_part = sum(co*z**e for co, e in
                      ((term.as_coeff_exponent(z)) for term in S.Add.make_args(series))
                      if e < 0)
assert S.expand(positive_t_part - q.subs(t, 1/z)) == 0
assert S.expand(series-q.subs(t, 1/z)) == S.Rational(9, 512)*z-z**3/128

dp, dq = S.diff(p, t), S.diff(q, t)
assert S.expand(dp-2*t**3*(3*t*t+2)) == 0
assert S.expand(dq-S.Rational(3, 64)*(2*t-1)*(2*t+1)*(3*t*t+2)
                *(16*t**4+12*t*t+1)) == 0
assert dq.subs(t, 0) == -S.Rational(3, 32)
assert S.Poly(S.gcd(dp, dq), t).monic().as_expr() == t*t+S.Rational(2, 3)
assert S.rem(S.diff(p, t, 2), 3*t*t+2, t) == S.Rational(16, 3)
cuspdet = S.diff(p, t, 2)*S.diff(q, t, 3)-S.diff(p, t, 3)*S.diff(q, t, 2)
assert S.rem(cuspdet, 3*t*t+2, t) == -135

A = S.div(p-p.subs(t, u), t-u, t)[0]
B = S.div(q-q.subs(t, u), t-u, t)[0]
U = 64*t**8+96*t**6+24*t**4-19*t*t-6
V = 2304*t**8+1536*t**6-944*t**4-576*t*t+225
resultant = S.resultant(A, B, u)
assert S.expand(resultant-(3*t*t+2)**2*U*V/2**30) == 0
assert resultant != 0
field = S.QQ.frac_field(t)
actual_gcd = S.gcd(S.Poly(p.subs(t, u)-p, u, domain=field),
                   S.Poly(q.subs(t, u)-q, u, domain=field))
assert actual_gcd.monic().as_expr() == u-t

remainder = -t**5/8+(c-S.Rational(19, 64))*t**3+(c/2-S.Rational(3, 32))*t
assert S.expand(S.rem(q, p-c, t)-remainder) == 0
assert S.Poly(remainder, t).LC() == -S.Rational(1, 8)
assert q.subs(t, 0) == 0
assert S.rem(q, t*t+1, t) == 5*t/64
assert S.rem(p, 3*t*t+2, t) == S.Rational(4, 27)
assert S.rem(q, 3*t*t+2, t) == 31*t/1296

# Negative control: the two simple critical points become smooth.
mutated_dq = S.diff(q+t, t)
assert S.rem(mutated_dq, 3*t*t+2, t) == 1
assert S.gcd(dp, mutated_dq) == 1
assert S.rem(dq, 3*t*t+2, t) == 0
assert S.Poly(p, t).degree() == 6 and S.Poly(q, t).degree() == 9

print('PASS: exact deepest series, normalization, critical-point ledger,')
print('cusp determinant and all-value noncollapse; simple-tangency mutation rejected.')
print('Scope: algebra only; no topology computation or universal source producer.')
