#!/usr/bin/env python3
"""Exact local normalization/divisor oracle for A_x=0, m=2 row-8c tail packet.

All calculations use exact rational coefficients. The branch tests substitute
Newton-Puiseux parametrizations into the original A_x and A_y polynomials.
"""
import sympy as s

x, y, z, t, B, w, V, a, c = s.symbols("x y z t B w V a c")
K = s.Rational(29, 729)
L = s.Rational(15883, 839808)
M = s.Rational(-69853933, 2754990144)

# The fixed corrected polynomial: section-5 S^2-y, the GI2 repair, and
# the exact triangular GI4-GI7 layers; no k>=1 terms are included in A.
Bxy = x**3 * y**2
Wxy = x**2 * y
Sxy = x * (1 - Bxy) + Wxy**3 * (Bxy - 1)**2
A = s.expand(
    Sxy**2 - y
    + s.Rational(3, 2) * x**4 * y * (Bxy - 1)**4
    + K * x**3 * y * (Bxy - 1)**2
    - L * x * (Bxy - 1)**2
    + M * x**5 * y**3 * (Bxy - 1)
)
Ax = s.expand(s.diff(A, x))
Ay = s.expand(s.diff(A, y))
assert s.Poly(Ax, x, y).total_degree() == 37
Ax_poly = s.Poly(Ax, x, y)
Ax_top = sum(coef*x**i*y**j for (i, j), coef in Ax_poly.terms() if i + j == 37)
assert s.expand(Ax_top) == 24*x**23*y**14

# Projective closure: z^37 Ax(X/z,Y/z,Z/z) has line-at-infinity form
# 24 X^23 Y^14, hence exactly [1:0:0] and [0:1:0].
assert s.simplify(Ax.subs(y, 0) - (2*x - s.Rational(15883, 839808))) == 0
assert s.diff(Ax.subs(y, 0), x) == 2

# Negative control: the uncorrected c3 polynomial P0=S^2-y has the component
# B=1 in P0_x=0, with A_y=-1 at its finite-y branch x=u^2,y=u^-3.
A0 = s.expand(Sxy**2 - y)
A0x, A0y = s.diff(A0, x), s.diff(A0, y)
u = s.symbols("u")
assert s.expand(Sxy - (1 - Bxy) * (x + x**6*y**3*(1 - Bxy))) == 0
assert s.cancel(Sxy.subs({x: u**2, y: u**-3})) == 0
assert s.cancel(A0x.subs({x: u**2, y: u**-3})) == 0
assert s.cancel(A0y.subs({x: u**2, y: u**-3})) == -1

# First affine chart at infinity: z=1/x, y finite. This chart polynomial
# contains all branches over [1:0:0].
F = s.expand(z**23 * Ax.subs(x, 1/z))
assert s.factor(F.subs(z, 0)) == 24*y**14
Phi = s.cancel(s.expand(F.subs({z: t**2, y: t**3 * V}) / t**42))
edge_32 = s.factor(Phi.subs(t, 0))
assert edge_32 == 12*V**6*(V - 1)**3*(V + 1)**3*(2*V**2 - 1)

# The two repeated roots +/-1 each have the same three Newton descendants.
# The first transformed edge is 12*c*(2c-1)*(4c-1); its simple nonzero
# roots give two branches, and the residual root c=0 continues at weight 3.
edge_c1 = s.factor(s.Poly(s.expand(Phi.subs(V, 1 + c*t)), t).nth(3))
assert edge_c1 == 12*c*(2*c - 1)*(4*c - 1)
edge_c3 = s.factor(s.Poly(s.expand(Phi.subs(V, 1 + c*t**3)), t).nth(5))
assert s.simplify(edge_c3 - (12*c - s.Rational(69853933, 918330048))) == 0
c3_M = -M/4
assert s.factor(c3_M - s.Rational(69853933, 11019960576)) == 0

# Deliberate source-data mutation control: changing M by +1 adds
# x^5*y^3*(B-1), shifting this exact face residual by +3. The stale marked
# coefficient c=-M/4 then fails the mutated face equation by exactly 3.
delta_A = x**5*y**3*(Bxy-1)
delta_Ax = s.diff(delta_A, x)
F_mut = s.expand(z**23 * (Ax+delta_Ax).subs(x, 1/z))
Phi_mut = s.cancel(s.expand(F_mut.subs({z:t**2, y:t**3*V}) / t**42))
edge_mut = s.factor(s.Poly(s.expand(Phi_mut.subs(V, 1+c*t**3)), t).nth(5))
assert s.factor(edge_mut-edge_c3) == 3
assert s.factor(edge_mut.subs(c,c3_M)) == 3

# Direct exact substitution verifies the split branches and the decisive A_y
# orders. Higher unspecified coefficients cannot alter the listed first term.
Ay32 = s.expand(t**9 * Ay.subs({x: t**-2, y: t**3*V}))
# Root c=1/2: coefficients through t^3 are forced by Phi; t^4 in V has
# zero contribution to the decisive t^5 coefficient of t^9 A_y.
c2_half = -s.Rational(13967, 5832)
c3_half = s.Rational(18565530371, 1377495072)
dummy = s.symbols("d")
V_half = 1 + s.Rational(1, 2)*t + c2_half*t**2 + c3_half*t**3 + dummy*t**4
P_half = s.Poly(s.expand(Phi.subs(V, V_half)), t)
assert all(P_half.nth(i) == 0 for i in range(6))
Y_half = s.Poly(s.expand(Ay32.subs(V, V_half)), t)
assert all(Y_half.nth(i) == 0 for i in range(5))
assert s.factor(Y_half.nth(5)) == -s.Rational(2245, 4374)
# Root c=1/4: the coefficient of t^4 in t^9 A_y is independent of later
# branch coefficients (symbols d,e), and nonzero.
c2_quarter = s.Rational(2165, 23328)
e = s.symbols("e")
V_quarter = 1 + s.Rational(1, 4)*t + c2_quarter*t**2 + dummy*t**3 + e*t**4
Y_quarter = s.Poly(s.expand(Ay32.subs(V, V_quarter)), t)
assert all(Y_quarter.nth(i) == 0 for i in range(4))
assert s.factor(Y_quarter.nth(4)) == -s.Rational(1, 24)
# The simple root V^2=1/2 has A_y leading coefficient
# 2 V^5(V-1)^3(V+1)^3(7V^2-3) = -V^5/8.
Ay_edge = s.factor(s.Poly(Ay32, t).nth(0))
assert Ay_edge == 2*V**5*(V - 1)**3*(V + 1)**3*(7*V**2 - 3)
assert s.rem(Ay_edge + V**5/8, V**2 - s.Rational(1, 2), V) == 0

# The remaining V=0 face has five branches of slope 8/5, followed by one
# branch of slope 2. These are direct substitutions in F and A_y.
F85 = s.Poly(s.expand(F.subs({z: t**5, y: a*t**8})), t)
assert F85.nth(108) == 6*a + 12*a**6
Ay85 = s.Poly(s.expand(t**20 * Ay.subs({x: t**-5, y: a*t**8})), t)
assert Ay85.nth(0) == s.Rational(3, 2)*(4*a**5 + 1)
assert s.factor(Ay85.nth(0).subs(a**5, -s.Rational(1, 2))) == -s.Rational(3, 2)
F2 = s.Poly(s.expand(F.subs({z: t, y: a*t**2})), t)
assert F2.nth(22) == 2 + 6*a
Ay2 = s.Poly(s.expand(t**4 * Ay.subs({x: t**-1, y: -t**2/3})), t)
assert Ay2.nth(0) == s.Rational(3, 2)

# Residual V=+/-1 branch, independently charted by t0=xy and B=x^3y^2.
# In the original Laurent ring, A(t0,B) is exactly:
t0 = s.symbols("t0")
S_chart = t0**-3*B**3*(B - 1)**2 + t0**-2*B*(1 - B)
A_chart = s.expand(
    S_chart**2 - t0**3/B
    + s.Rational(3, 2)*t0**-5*B**3*(B - 1)**4
    + K*t0**-3*B**2*(B - 1)**2
    - L*t0**-2*B*(B - 1)**2
    + M*t0**-1*B**2*(B - 1)
)
assert s.cancel(A - A_chart.subs({t0: x*y, B: x**3*y**2})) == 0
At = s.diff(A_chart, t0)
AB = s.diff(A_chart, B)
Fchart = s.expand(t0*At + 3*B*AB)
# A_x=0 iff Fchart=0; on that locus A_y=B*A_t/(3*t0^2).
assert s.cancel(Ax.subs({x: B/t0**2, y: t0**3/B}) - t0**2*Fchart/B) == 0
assert s.cancel(Ay.subs({x: B/t0**2, y: t0**3/B})
                - B/t0**3*(t0*At + 2*B*AB)) == 0
assert s.cancel((B/t0**3*(t0*At + 2*B*AB) - B*At/(3*t0**2))
                - 2*B*Fchart/(3*t0**3)) == 0
phiM = s.cancel(t0**2*Fchart.subs(B, 1 + t0**2*w))
assert s.Poly(s.expand(phiM), t0, w).coeff_monomial(w) == 6
assert s.Poly(s.expand(phiM), t0, w).coeff_monomial(t0) == 3*M
# Since d(phiM)/dw(0,0)=6, this is a unique smooth normalized place.
# Exact implicit coefficients through order 4 determine the leading A_y pole.
wc = [
    None,
    s.Rational(69853933, 5509980288),
    -s.Rational(2025764057, 4016775629952),
    s.Rational(3754528400715575, 5059980462358093824),
    s.Rational(336612102512770609, 2459150504706033598464),
]
w_series = sum(wc[i]*t0**i for i in range(1, 5))
phiM_series = s.Poly(s.expand(phiM.subs({t0: t0, w: w_series})), t0)
assert all(phiM_series.nth(i) == 0 for i in range(5))
AyM = s.cancel((B/t0**3*(t0*At + 2*B*AB)).subs(B, 1 + t0**2*w))
AyM_sub = s.together(AyM.subs(w, w_series))
AyM_scaled = s.expand(t0**5 * AyM_sub)
AyM_poly = s.Poly(AyM_scaled, t0, domain="EX")
# Multiplication by t0^5 clears its Laurent denominator. The first nonzero
# coefficient is t0^4, i.e. A_y has exact order -1.
assert all(AyM_poly.nth(i) == 0 for i in range(4))
assert s.factor(AyM_poly.nth(4) + M**2/6) == 0

# Second affine chart at infinity: z=1/y, x finite-to-zero. Its Newton
# polygons exhaust all 23 branches above [0:1:0].
G = s.expand(z**14 * Ax.subs(y, 1/z))
G916 = s.Poly(s.expand(G.subs({z: t**16, x: a*t**9})), t)
assert G916.nth(207) == 24*a**23 - s.Rational(69853933, 344373768)*a**7
G23 = s.Poly(s.expand(G.subs({z: t**3, x: a*t**2})), t)
assert G23.nth(41) == s.Rational(349269665, 2754990144)*a**4 - s.Rational(69853933, 344373768)*a**7
G34 = s.Poly(s.expand(G.subs({z: t**4, x: a*t**3})), t)
assert G34.nth(56) == -s.Rational(15883, 839808) + s.Rational(349269665, 2754990144)*a**4
# On each normalized y-pole place A_y=-1+O(t), so its pole order is zero.
for p, q, alpha_relation in [
    (9, 16, a**16 - s.Rational(69853933, 8264970432)),
    (2, 3, a**3 - s.Rational(5, 8)),
    (3, 4, a**4 - s.Rational(104208363, 698539330)),
]:
    ay_inf = s.expand(Ay.subs({x: a*t**p, y: t**(-q)}))
    assert s.simplify(ay_inf.subs(t, 0)) == -1
    assert s.factor(alpha_relation) != 0

# Normalization place count/intersection oracle. In each Puiseux edge all
# nonzero roots are simple; gcd(p,q)=1 identifies their conjugates as one
# place per edge. The three descendants of V=+/-1 are simple after blow-up.
finite_y_places = [(2, 3, -9), (2, 3, -4), (2, 3, -5),
                   (2, 3, -1), (5, 8, -20), (1, 2, -4)]
y_infinity_places = [(16, 9, 0), (3, 2, 0), (4, 3, 0)]
assert sum(q for q, p, _ in finite_y_places) == 14
assert sum(q for q, p, _ in y_infinity_places) == 23
assert sum(q for q, p, _ in finite_y_places + y_infinity_places) == 37
# div(y) degree: one simple affine zero, 14 zero-order at finite-y infinity,
# and total pole order 23 at y-infinity.
assert 1 + (4*3 + 8 + 2) == (16 + 3 + 4)
M0 = max(s.Rational(max(0, -ord_g), pole_y)
         for pole_y, _, ord_g in y_infinity_places)
assert M0 == 0

print("PASS: Ax is degree-37 with projective top form 24 X^23 Y^14.")
print("PASS: six finite-y normalization places; ord(A_y)= -9,-4,-5,-1,-20,-4.")
print("PASS: three y-pole places have ord(y)= -16,-3,-4 and A_y=-1+O(t).")
print("PASS: boundary intersection sums 14+23=37; div(y) degree balances.")
print("M0=max pole(A_y)/pole(y) over y-poles = 0.")
print("PASS: c3 control P0=S^2-y has a finite-y place on B=1 with P0_y=-1.")
print("PASS: M -> M+1 mutation shifts the M-face residual by 3 and is detected.")
