#!/usr/bin/env python3
"""Exact symbolic checks for the R26 F2 toric/first-resonance crosswalk.

Scope: algebra displayed in 01-f2-toric-recurrence-crosswalk.md only.
This does not prove the published Family-F2 reduction, the actual-pair support
attachment, the external (72,108) exclusion, or JC2.
"""
import sympy as S

checks = []


def check(name, cond):
    ok = bool(cond)
    checks.append((name, ok))
    if not ok:
        raise AssertionError(name)


# Exact coordinate determinant for x=w*t^-5, y=t.
t, w = S.symbols("t w", nonzero=True)
x = w * t**-5
y = t
Jcoord = S.det(S.Matrix([[S.diff(x, t), S.diff(x, w)],
                         [S.diff(y, t), S.diff(y, w)]]))
check("toric coordinate determinant", S.simplify(Jcoord + t**-5) == 0)

# Universal common-power binomial coefficients PH^5=QH^3.
T = S.symbols("T")
a = S.symbols("a1:6")
b = S.symbols("b1:6")
PH = 1 + sum(a[i-1] * T**i for i in range(1, 6))
QH = 1 + sum(b[i-1] * T**i for i in range(1, 6))
subs_b = {}
for n in range(1, 5):
    coeff = S.expand((PH**5 - QH**3).subs(subs_b)).coeff(T, n)
    subs_b[b[n-1]] = S.factor(S.solve(S.Eq(coeff, 0), b[n-1])[0])

expected = [
    5*a[0]/3,
    5*(a[0]**2 + 3*a[1])/9,
    -5*(a[0]**3 - 18*a[0]*a[1] - 27*a[2])/81,
    5*(a[0]**4 - 9*a[0]**2*a[1] + 54*a[0]*a[2]
       + 27*a[1]**2 + 81*a[3])/243,
]
for i in range(4):
    check(f"binomial coefficient b{i+1}",
          S.expand(subs_b[b[i]] - expected[i]) == 0)

# Literal Q bands after p0=lamP*R^3, q0=lamQ*R^5.
lamP, lamQ, R = S.symbols("lamP lamQ R", nonzero=True)
P14, P13, P12, P11, P10 = S.symbols("P14 P13 P12 P11 P10")
sub_a4 = {
    a[0]: P14/(lamP*R**3),
    a[1]: P13/(lamP*R**3),
    a[2]: P12/(lamP*R**3),
    a[3]: P11/(lamP*R**3),
}
Q24 = S.factor(lamQ*R**5*subs_b[b[0]].subs(sub_a4))
Q23 = S.factor(lamQ*R**5*subs_b[b[1]].subs(sub_a4))
Q22 = S.factor(lamQ*R**5*subs_b[b[2]].subs(sub_a4))
Q21 = S.factor(lamQ*R**5*subs_b[b[3]].subs(sub_a4))

expected_Q24 = S.Rational(5,3)*lamQ*R**2*P14/lamP
expected_Q23 = 5*lamQ*(3*lamP*R**3*P13 + P14**2)/(9*R*lamP**2)
expected_Q22 = 5*lamQ*(
    27*lamP**2*R**6*P12 + 18*lamP*R**3*P13*P14 - P14**3
)/(81*lamP**3*R**4)
expected_Q21 = 5*lamQ*(
    81*lamP**3*R**9*P11
    + 54*lamP**2*R**6*P12*P14
    + 27*lamP**2*R**6*P13**2
    - 9*lamP*R**3*P13*P14**2
    + P14**4
)/(243*lamP**4*R**7)

check("literal Q24 formula", S.factor(Q24-expected_Q24) == 0)
check("literal Q23 formula", S.factor(Q23-expected_Q23) == 0)
check("literal Q22 formula", S.factor(Q22-expected_Q22) == 0)
check("literal Q21 formula", S.factor(Q21-expected_Q21) == 0)

# The visible common-power denominators are exactly R^1,R^4,R^7.
check("K2 denominator exponent", S.denom(S.together(Q23)).as_powers_dict().get(R, 0) == 1)
check("K3 denominator exponent", S.denom(S.together(Q22)).as_powers_dict().get(R, 0) == 4)
check("K4 denominator exponent", S.denom(S.together(Q21)).as_powers_dict().get(R, 0) == 7)

# Linear homogeneous row operator when a depth-d residual h is added to q.
d = S.symbols("d")
Rp, h, hp = S.symbols("Rp h hp")
p0 = lamP*R**3
p0p = 3*lamP*R**2*Rp
row_change = -15*p0*hp + (25-d)*p0p*h
operator = -3*lamP*R**2*(5*R*hp - (25-d)*Rp*h)
check("homogeneous row operator", S.expand(row_change-operator) == 0)

# Rational uniqueness through depth four and first resonance at depth five.
exponents = [S.Rational(25-i, 5) for i in range(1, 6)]
check("depths 1-4 exponents",
      exponents[:4] == [S.Rational(24,5), S.Rational(23,5),
                        S.Rational(22,5), S.Rational(21,5)])
check("depths 1-4 numerator coprime to five",
      all(S.gcd(e.p, e.q) == 1 and e.q == 5 for e in exponents[:4]))
check("degree four cannot have all root multiplicities divisible by five", 4 < 5)
check("depth 5 resonance exponent", exponents[4] == 4)

# Correct depth-five support shift and first-resonance shear.
tau1 = S.symbols("tau1")
rhs_tau = tau1*lamQ/(lamP**2*w*R)
coeff5 = S.expand((PH**5-QH**3).subs(subs_b)).coeff(T, 5)
b5 = S.solve(S.Eq(coeff5, rhs_tau), b[4])[0]
sub_a5 = dict(sub_a4)
sub_a5[a[4]] = P10/(lamP*w*R**3)
Q20 = S.factor(lamQ*w*R**5*b5.subs(sub_a5))
Q20zero = S.factor(Q20.subs(tau1, 0))
check("depth-five P10 coefficient",
      S.factor(S.diff(Q20zero, P10) - S.Rational(5,3)*lamQ*R**2/lamP) == 0)
expected_shear = -tau1*lamQ**2*R**4/(3*lamP**2)
check("corrected depth-five shear is polynomial",
      S.factor(Q20-Q20zero-expected_shear) == 0)
check("corrected shear has no w denominator",
      not S.denom(S.together(Q20-Q20zero)).has(w))

# Native support points at the first support shift.
p10_points = [(2+k, 5*k) for k in range(12)]
q20_points = [(4+k, 5*k) for k in range(20)]
check("P10 depth-five support", p10_points[0] == (2,0) and p10_points[-1] == (13,55))
check("Q20 depth-five support", q20_points[0] == (4,0) and q20_points[-1] == (23,95))

print(f"R26_F2_CROSSWALK_PASS {sum(ok for _, ok in checks)}/{len(checks)}")
for name, ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
