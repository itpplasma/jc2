#!/usr/bin/env python3
"""Exact scoped checks for R26 note 17: deflated leading jet."""

import sympy as S
from functools import lru_cache
from collections import Counter

@lru_cache(None)
def parts(n, m=1):
    if n == 0:
        return ((),)
    return tuple((i,) + rest for i in range(m, n + 1) for rest in parts(n - i, i))


def gbinom(p, k):
    out = S.Integer(1)
    for j in range(k):
        out *= p - j
    return out / S.factorial(k)


def coeff_power(ad, power, n):
    out = 0
    for pt in parts(n):
        cnt = Counter(pt)
        k = len(pt)
        term = gbinom(power, k) * S.factorial(k)
        for i, mult in cnt.items():
            term *= ad[i]**mult / S.factorial(mult)
        out += term
    return S.expand(out)


r, h, u, T3, P11, P10, lp, lq, w, eta = S.symbols(
    "r h u T3 P11 P10 lambda_P lambda_Q w eta", nonzero=True
)
chi = w*h/(3*lp)

# p3 congruence modulo r.
P12 = (h**3 + r*T3)/(27*lp**2)
p3 = w**3 * P12
p3quot = S.cancel((p3 - lp*chi**3)/r)
assert not S.denom(p3quot).has(r)
assert S.simplify(p3 - lp*chi**3 - r*p3quot) == 0

# q5 common-power coefficient modulo r; a4,a5 are kept generic.
a1 = h/(lp*r)
a2 = (h**2 + r*u)/(3*lp**2*r**2)
a3 = (h**3 + r*T3)/(27*lp**3*r**3)
a4 = P11/(lp*r**3)
a5 = P10/(lp*w*r**3)
raw5 = S.cancel(
    r**5 * coeff_power({1:a1, 2:a2, 3:a3, 4:a4, 5:a5}, S.Rational(5,3), 5)
)
target5 = h**5/(3**5*lp**5)
qcommon_quot = S.cancel((raw5 - target5)/r)
assert not S.denom(qcommon_quot).has(r)
# After the literal w^5 factor, no 1/w remains.
assert not S.denom(S.cancel(w**5*qcommon_quot)).has(w)

# The depth-five resonance is divisible by r.
q5_resonance = -eta*lq*w**4*r**4/3
assert S.simplify(q5_resonance/r).is_polynomial(r, w)

# Hence q5-lambda_Q*chi^5 is divisible by r after restoring literal factors.
q5 = lq*w**5*raw5 + q5_resonance
q5quot = S.cancel((q5 - lq*chi**5)/r)
assert not S.denom(q5quot).has(r)
assert not S.denom(S.cancel(q5quot)).has(w)

# Shifted ratio identity.
t = S.symbols("t")
pb = S.Function("pbar")(t, w)
qb = S.Function("qbar")(t, w)
Fb = (
    -12*pb*S.diff(qb,w)
    +20*S.diff(pb,w)*qb
    +t*(S.diff(pb,t)*S.diff(qb,w)-S.diff(pb,w)*S.diff(qb,t))
)
Lb = 3*S.log(qb)-5*S.log(pb)
Fratio = pb*qb*(
    -4*S.diff(Lb,w)
    +t*S.Rational(1,3)*(
        S.diff(S.log(pb),t)*S.diff(Lb,w)
        -S.diff(S.log(pb),w)*S.diff(Lb,t)
    )
)
assert S.simplify(Fb-Fratio) == 0

# Endpoint principal operator divergence form.
chiF = S.Function("chi")(w)
ell = S.Function("ell")(w)
D28 = 4*chiF*S.diff(ell,w)+28*S.diff(chiF,w)*ell
divform = 4*chiF**(-6)*S.diff(chiF**7*ell,w)
assert S.simplify(D28-divform) == 0

print("PASS: p3 common-power congruence modulo r")
print("PASS: q5 common-power congruence modulo r")
print("PASS: shifted ratio identity")
print("PASS: D28 divergence form")
