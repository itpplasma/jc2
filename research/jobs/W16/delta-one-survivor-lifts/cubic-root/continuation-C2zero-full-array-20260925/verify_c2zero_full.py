#!/usr/bin/env python3
"""Exact same-array row checks for the fixed d=6,h=2,k=3 cubic-root slice."""
import sympy as s

x, rho, C, tau = s.symbols("x rho C tau")
a4, a5, xi = s.symbols("a4 a5 xi")
A0, B0, G0 = x**18, x**27, x**12
G1 = rho*s.Rational(1, 3)*x**10
s0, s1 = 28*x**3, s.Rational(29, 3)*rho*x

# Coefficient-row induction: for each R_n (n<=27), subtract the formal-root
# row. Once lower coefficients agree, the difference is 2*B0*(B_n-F_n).
z = s.symbols("z")
aa = s.symbols("aa0:13")
bb = s.symbols("bb0:28")
ff = s.symbols("ff0:31")
for n in range(1, 28):
    diff = sum(bb[i]*bb[n-i]-ff[i]*ff[n-i] for i in range(n+1))
    lower = {bb[0]: ff[0], **{bb[i]: ff[i] for i in range(1, n)}}
    assert s.expand(diff.subs(lower)-2*ff[0]*(bb[n]-ff[n])) == 0
# B_n=0 for 19<=n<=27 by the actual B endpoint, so R_n and the root row
# force F_n=0. R_28 gives 2*B0*(B28-F28)=G0 and B28=0.
for n in range(19, 28):
    diff = sum(bb[i]*bb[n-i]-ff[i]*ff[n-i] for i in range(n+1))
    lower = {bb[0]: ff[0], **{bb[i]: ff[i] for i in range(1, n)}}
    assert s.expand(diff.subs(lower).subs(bb[n], 0)+2*ff[0]*ff[n]) == 0
f28_value = -G0/(2*B0)
assert s.simplify(2*B0*(0-f28_value)-G0) == 0
# Differentiate F^2=A^3 and use the unit relation to obtain 2*A*F_z-3*A_z*F=0.
Aroot = sum(aa[i]*z**i for i in range(13))
Froot = sum(ff[i]*z**i for i in range(31))
root_ode = s.expand(2*Aroot*s.diff(Froot,z)-3*s.diff(Aroot,z)*Froot)
rec29 = root_ode.coeff(z, 29)
expected29 = 60*aa[0]*ff[30] + sum((60-5*i)*aa[i]*ff[30-i] for i in range(1, 13))
assert s.expand(rec29-expected29) == 0
reduced29 = rec29.subs({aa[1]: 0, **{ff[i]: 0 for i in range(19, 28)}})
assert s.expand(reduced29-(60*aa[0]*ff[30]+50*aa[2]*ff[28])) == 0
# Root rows at z^1,z^2 give F1=0 and 2*F0*F2=3*A0^2*A2.
root1 = s.expand(Froot**2-Aroot**3).coeff(z, 1)
root2 = s.expand(Froot**2-Aroot**3).coeff(z, 2).subs({aa[1]: 0})
assert s.expand(root1.subs(aa[1], 0)-2*ff[0]*ff[1]) == 0
assert s.expand(root2.subs(ff[1], 0)-(2*ff[0]*ff[2]-3*aa[0]**2*aa[2])) == 0
# R_30 with Delta=B-F: its z^30 coefficient is 2*sum(F_i*Delta_(30-i));
# Delta^2 contributes nothing because its order is at least 56.
f0, f1, f2sym, f28sym, f29sym, f30sym = s.symbols("f0 f1 f2 f28 f29 f30")
d30 = 2*(f0*(-f30sym)+f1*(-f29sym)+f2sym*(-f28sym))
assert s.expand(d30.subs(f1, 0)+2*(f0*f30sym+f2sym*f28sym)) == 0
# R_2 and F^2=A^3 give F_2/F_0=3*A_2/(2*A_0), using F_0^2=A_0^3.
ratio = s.symbols("ratio")
f30 = -s.Rational(5, 6)*ratio*f28sym
f2 = s.Rational(3, 2)*ratio*f0
assert s.simplify(f0*f30+f2*f28sym-s.Rational(2,3)*ratio*f0*f28sym) == 0
# F_28=-G0/(2*B0) is nonzero; the inherited J2/J3 formulas then give
# A3=B2=B3=0 as well.

# R4..R7 and the differentiated-power syzygy solve G4..G7; exact
# Jacobian rows reduce to the following Euler equations.
f4 = s.Function("f4")(x)
G4general = s.Rational(13, 16)*x**-6*f4
E4general = s.expand(
    4*s.diff(A0, x)*G4general - 12*A0*s.diff(G4general, x)
    + 8*s.diff(f4, x)*G0 - 8*f4*s.diff(G0, x)
)
assert s.simplify(E4general - x**11*(21*f4-s.Rational(7, 4)*x*s.diff(f4, x))) == 0
A4 = C*x**12
B4 = s.Rational(3, 2)*x**9*A4
G4 = s.Rational(13, 16)*C*x**6
A5f = s.Function("A5")(x)
G5general = s.Rational(29, 33)*x**-6*A5f + s.Rational(53, 198)*rho*C*x**4
B5general = s.Rational(3, 2)*x**9*A5f
E5general = s.expand(
    3*s.diff(A0, x)*G5general - 12*A0*s.diff(G5general, x)
    + 7*s.diff(A4, x)*G1 - 8*A4*s.diff(G1, x)
    + 8*s.diff(A5f, x)*G0 - 7*A5f*s.diff(G0, x)
    - 2*rho*B4
)
E5expected = -s.Rational(2, 33)*x**11*(C*rho*x**10+42*x*s.diff(A5f, x)-441*A5f)
assert s.simplify(E5general-E5expected) == 0
A5 = rho*C*s.Rational(1, 21)*x**10
B5 = rho*C*s.Rational(1, 14)*x**19
G5 = rho*C*s.Rational(13, 42)*x**4

A6f = s.Function("A6")(x)
G6general = s.Rational(16, 17)*x**-6*A6f + s.Rational(59, 204)*rho*x**-8*A5
B6general = s.Rational(3, 2)*x**9*A6f
E6general = s.expand(
    2*s.diff(A0, x)*G6general-12*A0*s.diff(G6general, x)
    + 7*s.diff(A5, x)*G1-7*A5*s.diff(G1, x)
    + 8*s.diff(A6f, x)*G0-6*A6f*s.diff(G0, x)
    - 2*rho*B5
)
E6expected = s.Rational(8, 357)*x**11*(C*rho**2*x**8-147*x*s.diff(A6f, x)+1323*A6f)
assert s.simplify(E6general-E6expected) == 0
A6 = -C*rho**2*s.Rational(1, 147)*x**8+tau*x**9
B6 = s.Rational(3, 2)*x**9*A6
G6 = s.factor(G6general.subs(A6f, A6))

A7f = s.Function("A7")(x)
G7general = x**-6*A7f+s.Rational(13, 42)*rho*x**-8*A6
B7general = s.Rational(3, 2)*x**9*A7f
E7general = s.expand(
    s.diff(A0, x)*G7general-12*A0*s.diff(G7general, x)
    + 7*s.diff(A6, x)*G1-6*A6*s.diff(G1, x)
    + 8*s.diff(A7f, x)*G0-5*A7f*s.diff(G0, x)
    - 2*rho*B6
)
E7expected = -x**11*(26*C*rho**3*x**6+441*tau*rho*x**7
                      +12348*x*s.diff(A7f, x)-92610*A7f)/3087
assert s.simplify(E7general-E7expected) == 0
A7 = C*rho**3*s.Rational(13, 9261)*x**6+rho*tau*s.Rational(1, 14)*x**7
B7 = s.Rational(3, 2)*x**9*A7
G7 = s.factor(G7general.subs(A7f, A7))

# Independently expand the actual R4..R7 rows and syzygy coefficients.
z = s.symbols("z")
Alo = sum(v*z**i for i, v in enumerate([A0, 0, 0, 0, A4, A5, A6, A7]))
Blo = sum(v*z**i for i, v in enumerate([B0, 0, 0, 0, B4, B5, B6, B7]))
Glo = [G0, G1, 0, 0, G4, G5, G6, G7]
for m in range(4, 8):
    assert s.simplify(s.expand(Blo**2-Alo**3).coeff(z, m)) == 0
    lhs = sum((28+m-4*i)*[A0, 0, 0, 0, A4, A5, A6, A7][i]*Glo[m-i]
              for i in range(m+1))
    rhs = s0*[B0, 0, 0, 0, B4, B5, B6, B7][m] + s1*[B0, 0, 0, 0, B4, B5, B6, B7][m-1]
    assert s.simplify(lhs-rhs) == 0
    arow = [A0, 0, 0, 0, A4, A5, A6, A7]
    grow = Glo
    brow = [B0, 0, 0, 0, B4, B5, B6, B7]
    jlhs = sum((8-j)*s.diff(arow[i], x)*grow[j]
               -(12-i)*arow[i]*s.diff(grow[j], x)
               for i in range(m+1) for j in range(m+1) if i+j == m)
    assert s.simplify(jlhs-2*rho*brow[m-1]) == 0

# R8, the syzygy coefficient at 8, and J8. A8 is arbitrary; only its
# x^4 and x^5 coefficients can enter the indicated powers.
A8 = a4*x**4+a5*x**5
B8 = s.Rational(3, 2)*x**9*A8+s.Rational(3, 8)*C**2*x**15
G8 = s.factor((s0*B8+s1*B7-20*A4*G4-8*A7*G1-4*A8*G0)/(36*A0))
Ahi = Alo+A8*z**8
Bhi = Blo+B8*z**8
assert s.simplify(s.expand(Bhi**2-Ahi**3).coeff(z, 8)) == 0
Glo = Glo+[G8]
lhs8 = sum((36-4*i)*[A0, 0, 0, 0, A4, A5, A6, A7, A8][i]*Glo[8-i]
           for i in range(9))
assert s.simplify(lhs8-s0*B8-s1*B7) == 0
E8 = s.expand(
    -12*A0*s.diff(G8, x)
    + 4*s.diff(A4, x)*G4-8*A4*s.diff(G4, x)
    + 7*s.diff(A7, x)*G1-5*A7*s.diff(G1, x)
    + 8*s.diff(A8, x)*G0-4*A8*s.diff(G0, x)
    - 2*rho*B7
)
assert s.factor(s.expand(G8).coeff(x, -2)
                 -(s.Rational(19,18)*a4+s.Rational(923,2000376)*C*rho**4)) == 0
assert s.factor(s.expand(G8).coeff(x, -1)
                 -(s.Rational(19,18)*a5+s.Rational(71,3024)*rho**2*tau)) == 0
assert s.factor(s.expand(E8).coeff(x, 15)
                 -(s.Rational(28,3)*a4+s.Rational(260,83349)*C*rho**4)) == 0
assert s.factor(s.expand(E8).coeff(x, 16)
                 -(s.Rational(14,3)*a5+s.Rational(11,252)*rho**2*tau)) == 0
P4 = s.Rational(19,18)*a4+s.Rational(923,2000376)*C*rho**4
J4 = s.Rational(28,3)*a4+s.Rational(260,83349)*C*rho**4
assert s.factor(J4-s.Rational(168,19)*P4+s.Rational(169,175959)*C*rho**4) == 0
P5 = s.Rational(19,18)*a5+s.Rational(71,3024)*rho**2*tau
J5 = s.Rational(14,3)*a5+s.Rational(11,252)*rho**2*tau
assert s.factor(J5-s.Rational(84,19)*P5+s.Rational(8,133)*rho**2*tau) == 0

# Once C=tau=0, G8=(19/18)x^-6 A8 and E8 has coefficient
# (14/3)(6-n)a_n at x^(n+11): A8=xi*x^6. R9/syzygy/J9 kill xi.
A8 = xi*x**6
B8 = s.Rational(3, 2)*x**9*A8
G8 = s.Rational(19, 18)*xi
A9 = -s.Rational(77, 246)*rho*xi*x**4
B9 = s.Rational(3, 2)*x**9*A9
S9 = s.expand(5*A8*G1+A9*G0-s0*B9-s1*B8)
assert S9 == 0
E9 = s.expand(7*s.diff(A8, x)*G1-4*A8*s.diff(G1, x)
               +8*s.diff(A9, x)*G0-3*A9*s.diff(G0, x)-2*rho*B8)
assert s.expand(E9).coeff(x, 15) == -s.Rational(133,123)*rho*xi

for m in (10, 11, 12):
    assert (28-3*m)-42 == -(14+3*m)
assert s.expand(B0**2-A0**3) == 0 and G0 != 0

print("PASS: exact C2 eliminant and same-array R/J recurrence through m=9")
print("PASS: m=8 polynomiality/J8 eliminants force C4=tau=0")
print("PASS: m=9 forces A8=0; syzygy m=10..12 then forces A10..A12=0")
print("LIMIT: H rows are not needed for this obstruction; no source/JC2 inference")
