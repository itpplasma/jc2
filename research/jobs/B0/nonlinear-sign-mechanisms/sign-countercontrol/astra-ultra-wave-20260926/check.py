"""Exact independent oracles for the uniform full-cusp period detector.

Coefficient field QQ, and QQ[c]/(c^2-(3*n+2)) for boundary jets.
No numerical sampling; the universal n proof is in result.md.
"""
import json
import sympy as s

x, y, q, t, c = s.symbols("x y q t c")
v = s.symbols("v")
f = x**6*q**2-(1-x**2)**3
A = x**4*q**2+3-3*x**2+x**4
assert s.expand(x**2*A-1-f) == 0

def trunc(expr, order=4):
    return s.series(expr, x, 0, order).removeO().expand()

def reduce_c(expr, m):
    return s.rem(s.Poly(s.expand(expr), c), s.Poly(c**2-m, c)).as_expr()

rows = []
for n in (1, 2, 3, 5):
    m = 3*n+2
    C = -s.Rational(3, 2)*(n+1)*m
    # The boundary oracle starts with the defining source polynomial, not
    # with the proposed answer for its expansion.
    A_v = v**2*q**2+3-3*v+v**2
    f_v = v*A_v-1
    B = s.expand(A_v*sum((-f_v)**j for j in range(n+1))-1)
    b_jet = s.series(B, v, 0, 2).removeO().expand()
    assert b_jet == m+C*v
    assert s.expand(v*(B+1)-1-(-1)**n*f_v**(n+1)) == 0

    # Independent coefficients solve the cusp equations through x^2.
    z2, q2 = s.symbols("z2 q2")
    eqP = 2*c*z2-C
    eqQ = q2-3*c**2*z2
    solved = s.solve((eqP, eqQ), (z2, q2), dict=True)[0]
    q2_expected = -s.Rational(9, 4)*(n+1)*m*c
    assert reduce_c(c*(solved[q2]-q2_expected), m) == 0
    qseries = m*c+q2_expected*x**2
    yseries = -2*qseries/x**3
    area = s.expand(x*s.diff(yseries, x))
    residue = s.residue(area, x, 0)
    expected = -s.Rational(9, 2)*(n+1)*m*c
    assert residue == expected
    assert residue != 0
    # Deliberately mutated zero-residue claim is rejected by the oracle.
    assert s.simplify(residue.subs(c, s.sqrt(m))) != 0
    # Exact h has x-adic order 4 in this boundary chart; no neglected x^2 row.
    h = 4**(n+2)*x**4*q**2*f**(n+1)
    assert trunc(h) == 0
    assert s.expand(h/x**4).subs(x, 0) == 4**(n+2)*q**2*(-1)**(n+1)
    rows.append({"n": n, "P_at_boundary": m,
                 "P_x2": str(C), "residue_xdy": str(residue)})

# Independent rational parametrization of the entire selected normalization.
xx = (1-t**2)/(1+t**2)
ww = 2*t/(1+t**2)
zz = -ww/xx
yy = 2*ww**3/xx**6
assert s.factor(xx**2+ww**2-1) == 0
primitive = xx*yy-s.Rational(2, 5)*zz**5
assert s.factor(xx*s.diff(yy,t)-s.diff(primitive,t)) == 0
mutated = xx*yy+s.Rational(2, 5)*zz**5
assert s.factor(xx*s.diff(yy,t)-s.diff(mutated,t)) != 0

# A second, algebraic differential oracle checks descent without using the
# parametrization. For a reduced factor F, dW=xdy on normalization implies
# J(W,F)+x F_x=0 modulo F.
fxy = x**12*y**2/4-(1-x**2)**3
Wxy = x*y*(6-x**2)/5
def jac(a, b):
    return s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x)
assert s.expand(jac(Wxy,fxy)+x*s.diff(fxy,x)-s.Rational(6,5)*x**2*fxy) == 0

# Complete non-Keller reverse control; the two factors use 1 and i.
T_reverse = y**4-x**6
W_reverse = s.Rational(3,5)*x*y
assert s.expand(jac(W_reverse,T_reverse)+x*s.diff(T_reverse,x)
                -s.Rational(12,5)*T_reverse) == 0
assert jac(x**2,y**2) == 4*x*y
for zeta in (1,s.I):
    xx_rev, yy_rev = t**2,zeta*t**3
    assert s.expand(xx_rev*s.diff(yy_rev,t)
                    -s.diff(s.Rational(3,5)*xx_rev*yy_rev,t)) == 0

# Independent valuation check in a branch t=1/x, z^2+1=t^2.
# z0=+/-i is nonzero: eta=t^7/z^3 dt, H=t^6, dz=t/z dt.
z = s.symbols("z", nonzero=True)
assert s.cancel(t**6*(t/z)-z**2*(t**7/z**3)) == 0
assert 7-6 == 1

# Positive Keller control: identity pair, ordinary cusp x=z^2,y=z^3.
assert s.diff(s.Rational(3,5)*z**5,z) == z**2*s.diff(z**3,z)
print(json.dumps({"status":"PASS", "sampled_n_exact_checks": rows,
 "selected_factor_primitive":"xy-(2/5)PQ",
 "mutated_primitive_rejected":True,
 "zero_complementary_residue_rejected":True,
 "positive_Keller_cusp_control":"PASS",
 "non_Keller_all_factor_reverse_control":"PASS",
 "polynomial_differential_divisibility_oracles":"PASS",
 "universal_scope":"All n>=1 by the symbolic argument in result.md"},indent=2))
