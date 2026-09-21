"""Clean-room exact replay of the algebraic part of braid-growth.

This file is intentionally written from the displayed P,Q family rather than
calling or importing the candidate checker.  It is a review oracle, not a
proof of the topological/source applications.
"""
import sympy as S

s, t, d, z, tau = S.symbols("s t d z tau")

P = s**4 - s**6
Q = s**9 - S.Rational(3, 2)*s**7 + S.Rational(3, 8)*s**5 \
    + (S.Rational(19, 64) + d)*s**3 \
    + (-S.Rational(3, 32) - 2*d)*s

Pt = t**4 - t**6
Qt = t**9 - S.Rational(3, 2)*t**7 + S.Rational(3, 8)*t**5 \
     + (S.Rational(19, 64) + d)*t**3 \
     + (-S.Rational(3, 32) - 2*d)*t
A = S.cancel((Pt - P)/(t - s))
D = S.cancel((Qt - Q)/(t - s))

U = 64*z**4 - 96*z**3 + 24*z**2 + (19 + 64*d)*z - 6 - 128*d
V = (2**24*d**4
     + 2**20*d**3*(32*z**3 - 20*z**2 - 16*z - 1)
     + 2**13*d**2*(2048*z**6 - 2560*z**5 - 384*z**4 + 1152*z**3
                   - 8*z**2 - 160*z - 13)
     + 2**8*d*(-768*z**5 + 640*z**4 + 288*z**3 - 252*z**2
               - 48*z + 15)
     + 2304*z**4 - 1536*z**3 - 944*z**2 + 576*z + 225)

def eq(label, lhs, rhs):
    assert S.expand(lhs-rhs) == 0, label
    print("PASS", label)


R = S.resultant(A, D, t)
eq("divided-difference resultant", R,
   (3*s**2 - 2)**2 * U.subs(z, s**2) * V.subs(z, s**2) / 2**30)

eq("U(0)", U.subs(z, 0), -2*(64*d + 3))
eq("V(0)", V.subs(z, 0), (64*d - 5)**2*(64*d + 3)**2)
eq("U(2/3)", U.subs(z, S.Rational(2, 3)),
   -4*(1728*d - 31)/81)
eq("V(2/3)", V.subs(z, S.Rational(2, 3)),
   (64*d - 45)*(1728*d - 31)
   *(110592*d**2 + 3200*d + 99)/729)

L = 262144*d**3 + 9768960*d**2 + 388800*d - 10125
M = 2048*d**2 + 32*d + 1
N = 110592*d**2 + 3200*d + 99
eq("disc U", S.discriminant(U, z),
   -2**12*(1728*d - 31)*L)
eq("disc V", S.discriminant(V, z),
   -2**76*d**2*(64*d - 45)*(64*d - 1)**6*(64*d + 3)**2
   *(1728*d - 31)*M**4*N**4)
eq("res(U,V)", S.resultant(U, V, z),
   2**40*(64*d - 5)*(64*d + 3)**2
   *(1728*d - 31)**3*M**4)

Pi = d*(64*d + 3)*(64*d - 5)*(1728*d - 31)*(64*d - 45) \
     *(64*d - 1)*L*M*N
eq("Pi degree", S.degree(Pi, d), 13)
eq("Pi squarefree gcd", S.gcd(Pi, S.diff(Pi, d)), 1)

# Selected derivative/jet controls and the central wall.
Pp = S.diff(P, s)
Qp = S.diff(Q, s)
eq("P' factor", Pp, -2*s**3*(3*s**2 - 2))
eq("Q' factor", Qp,
   (3*s**2 - 2)*(64*d + 192*s**6 - 96*s**4 - 24*s**2 + 3)/64)
eq("central derivative", Qp.subs(s, 0), -S.Rational(3, 32) - 2*d)

# The endpoint tangent determinant modulo 3s^2-2.
det = S.diff(P, s, 2)*S.diff(Q, s, 3) - S.diff(Q, s, 2)*S.diff(P, s, 3)
rem = S.rem(det, 3*s**2 - 2, s)
eq("endpoint determinant remainder", rem, 3*(64*d - 45))

# Exact infinity expansion from the affine parametrization.
P_tau = S.expand(P.subs(s, 1/tau))
Q_tau = S.expand(Q.subs(s, 1/tau))
x = S.cancel(P_tau/Q_tau)
eta = S.cancel(1/Q_tau)
expr = eta + x**3 + (2*d + S.Rational(15, 32))*x**5
series = S.series(expr, tau, 0, 21).removeO().expand()
eq("infinity t^17 coefficient", series.coeff(tau, 17), -3*d)
eq("infinity t^19 coefficient", series.coeff(tau, 19),
   S.Rational(9, 256) - S.Rational(35, 4)*d)
eq("infinity line contact", S.series(eta, tau, 0, 10).removeO().coeff(tau, 9), 1)

# Positive/negative finite checks at exact rational values, independent of
# the candidate's selected sample list.
for dv in (S.Rational(-1), S.Rational(1, 7), S.Rational(2)):
    assert Pi.subs(d, dv) != 0, ("unexpected envelope root", dv)
    assert S.degree(U.subs(d, dv), z) == 4
    assert S.degree(V.subs(d, dv), z) == 6
    assert S.discriminant(U.subs(d, dv), z) != 0
    assert S.discriminant(V.subs(d, dv), z) != 0
    assert S.resultant(U.subs(d, dv), V.subs(d, dv), z) != 0
print("PASS finite rational samples outside Pi")

# Deliberate mutations: the exact claims must not survive a changed family.
mut_Q = Q + s**3
mut_D = S.cancel(((mut_Q.subs(s, t)) - mut_Q)/(t-s))
mut_R = S.resultant(A, mut_D, t)
assert S.expand(mut_R - R) != 0
print("PASS Q-coefficient mutation changes resultant")

mut_U = U + z
assert S.expand(R - (3*s**2 - 2)**2*mut_U.subs(z, s**2)
                *V.subs(z, s**2)/2**30) != 0
print("PASS U-factor mutation rejected")

print("INDEPENDENT_PROFILE_ORACLE_OK")
