"""Exact coefficient certificate for the finite branch-series cases.

The text proof derives the completeness bounds. This SymPy script only checks
its bounded Lagrange-inversion coefficient systems and listed parametrizations.
"""
import sympy as s

b, z = s.symbols("b z")

def tau_coefficient(n, coeffs, a=1):
    # If tau=t*(1+t+b*t^2)^(1/4), Lagrange inversion gives
    # [tau^n] y(t(tau)) = 1/n [t^(n-1)] y'(t)(1+t+b*t^2)^(-n/4).
    expansion = s.series((1 + a*z + b*z**2)**(-s.Rational(n, 4)), z, 0,
                         max(1, n-5)).removeO()
    return s.factor(sum(s.Rational(k, n) * ck * expansion.coeff(z, n-k)
                        for k, ck in coeffs.items()))

c7, c8, c9 = s.symbols("c7 c8 c9")
coeffs = {6: s.Integer(1), 7: c7, 8: c8, 9: c9}
assert s.factor(tau_coefficient(7, coeffs) - c7 + s.Rational(3, 2)) == 0
eqs = [tau_coefficient(n, coeffs) for n in (7, 9, 11)]
A, rhs = s.linear_eq_to_matrix(eqs, (c7, c8, c9))
assert s.simplify(A.det() + (6*b+5)/2) == 0
assert A.subs(b, -s.Rational(5,6)).rank() == 2
assert A.subs(b, -s.Rational(5,6)).row_join(
    -rhs.subs(b, -s.Rational(5,6))).rank() == 3
solution = s.solve(eqs,
                   (c7, c8, c9), dict=True)[0]
assert s.factor(solution[c8] - 3*(144*b**2+232*b+37)/(64*(6*b+5))
                 ) == 0
assert s.factor(solution[c9] - (180*b-19)/(32*(6*b+5))) == 0
solved = {k: s.factor(v.subs(solution)) for k, v in coeffs.items()}
assert s.factor(tau_coefficient(13, solved) -
                51*(4*b-1)**2*(18*b+5)/(1024*(6*b+5))) == 0
assert s.factor(tau_coefficient(15, solved) +
                1311*(4*b-1)**2*(144*b**2-62*b-31)/(32768*(6*b+5))) == 0
assert s.factor(tau_coefficient(15, solved).subs(b, -s.Rational(5,18)) -
                s.Rational(157757,1105920)) == 0

# For beta1=10, y=t^8+2*t^9 and z=y-x^2.
# Its first non-four-divisible coefficient at 11 is (6b+5)/2;
# at b=-5/6 the coefficient at 13 equals 85/24.
# Direct Lagrange expansion of z is checked from its exact polynomial.
t = s.symbols("t")
x = t**4 + t**5 + b*t**6
y = t**8 + 2*t**9
z_poly = s.expand(y - x**2)
assert [s.expand(z_poly).coeff(t,k) for k in range(8,13)] == [0, 0, -1-2*b, -2*b, -b**2]
# Lagrange inversion with derivative of z(t), encoded by its coefficients.
z_coeffs = {k: s.expand(z_poly).coeff(t, k) for k in range(10, 13)}
assert s.factor(tau_coefficient(11, z_coeffs) - (6*b+5)/2) == 0
assert s.factor(tau_coefficient(13, z_coeffs).subs(b, -s.Rational(5,6))-
                s.Rational(85,24)) == 0

# Explicit primitive degree-(9,6) representatives for all seven types.
examples = [
    (t**4+t**6, t**6+t**7+t**9),
    (t**4+t**6, t**6+t**9),
    (t**4+t**5+t**6, t**6+s.Rational(3,2)*t**7-s.Rational(49,16)*t**9),
    (t**4+t**5+t**6, t**6+s.Rational(3,2)*t**7+s.Rational(1239,704)*t**8+s.Rational(161,352)*t**9),
    (t**4+t**5-s.Rational(5,18)*t**6, t**6+s.Rational(3,2)*t**7-s.Rational(147,640)*t**8-s.Rational(207,320)*t**9),
    (t**4+t**5+t**6, t**8+2*t**9),
    (t**4+t**5-s.Rational(5,6)*t**6, t**8+2*t**9),
]
for xpoly, ypoly in examples:
    assert s.degree(xpoly, t) == 6 and s.degree(ypoly, t) == 9
    assert min(s.Poly(xpoly, t).as_dict().keys())[0] == 4
    assert min(s.Poly(ypoly, t).as_dict().keys())[0] in (6, 8)
    # Any nontrivial common right-composition degree divides gcd(6,9)=3.
    # If x=P(h), deg h=3, deg P=2, ord_0(x)=4 forces h-h(0)
    # to start at t^2 and P to have a double root, so x is a scalar
    # multiple of (A*t^2+B*t^3)^2 and x5^2=4*x4*x6.
    x4, x5, x6 = [s.expand(xpoly).coeff(t, k) for k in (4, 5, 6)]
    assert x5**2 != 4*x4*x6

# Exact Puiseux-drop checks for the displayed representatives.
assert tau_coefficient(7, {6:1, 7:1}, a=0).subs(b,1) == 1
assert tau_coefficient(7, {6:1, 9:1}, a=0).subs(b,1) == 0
assert tau_coefficient(9, {6:1, 9:1}, a=0).subs(b,1) == 1
for c8,c9 in [(0,-s.Rational(49,16)),
               (s.Rational(1239,704),s.Rational(161,352)),
               (-s.Rational(147,640),-s.Rational(207,320))]:
    cs={6:1,7:s.Rational(3,2),8:c8,9:c9}
    assert [s.factor(tau_coefficient(n,cs).subs(b,1 if c8 != -s.Rational(147,640) else -s.Rational(5,18)))
            for n in (7,9)] == [0,0]
# For these three use the relevant b explicitly for the later coefficient.
assert tau_coefficient(11,{6:1,7:s.Rational(3,2),9:-s.Rational(49,16)}).subs(b,1) != 0
assert tau_coefficient(13,{6:1,7:s.Rational(3,2),8:s.Rational(1239,704),9:s.Rational(161,352)}).subs(b,1) != 0
assert s.simplify(tau_coefficient(15,{6:1,7:s.Rational(3,2),8:-s.Rational(147,640),9:-s.Rational(207,320)}).subs(b,-s.Rational(5,18))-s.Rational(157757,1105920)) == 0
assert tau_coefficient(11,{8:1,9:2}).subs(b,1) != 0
assert s.simplify(tau_coefficient(11,{8:1,9:2}).subs(b,-s.Rational(5,6))) == 0
assert s.simplify(tau_coefficient(13,{8:1,9:2}).subs(b,-s.Rational(5,6))-s.Rational(85,24)) == 0

if __name__ == "__main__":
    print("beta1=6: c7=3/2; unique cancellation solution for n=7,9,11;")
    print("         n13=51(4b-1)^2(18b+5)/(1024(6b+5))")
    print("         b=-5/18 gives n15=157757/1105920")
    print("beta1=10: n11=(6b+5)/2; b=-5/6 gives n13=85/24")
    print("coefficient matrix determinant = -(6b+5)/2; singular case ranks 2<3")
    print("seven exact degree-(9,6), globally degree-one parametrizations: verified")
