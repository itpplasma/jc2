"""Independent re-derivation of R28 packet 05's order formula
ord_tau eta_P = R_E/h - 1, on TWO instances not used in the note or its
checker (note only checks P=x+x^2y^2). Method: direct leading-order Puiseux
substitution and differentiation of Phi termwise, NOT algebraic massage of
the note's own boxed formula (that massage is independently re-derived
symbolically at the end, from a different starting identity: the constant
K=Delta_j*i+Delta_i*j on the edge line)."""
import sympy as sp
from math import gcd

s, Y, tau, c, p = sp.symbols('s Y tau c p')


def edge_R(D, i0, j0, i1, j1):
    di, dj = i1 - i0, j0 - j1
    h = gcd(di, dj)
    R = (D - 2 - i0) * dj - (j0 - 1) * di
    return di, dj, h, R


# --- Instance 1: P = x*y^3 + x^2, D=4. Nonresonant edge (0,3)-(2,0). ---
D1 = 4
Phi1 = s**2 + Y**3 - p * s**4  # s^D P(1/s,Y/s)-p*s^D, P=x^2+x*y^3
di, dj, h, R = edge_R(D1, 0, 3, 2, 0)
print(f"[1] Delta_i={di} Delta_j={dj} h={h} R_E={R} predicted ord={sp.Rational(R, h)-1}")
# branch s=tau^(dj/h)=tau^3, Y=c*tau^(di/h)=c*tau^2 (+ h.o.t. irrelevant at leading order)
edge_poly = sp.Poly(sp.expand((1 + c**3)), c)  # coeff of s^2 is 1, of Y^3 is c^3
roots = sp.solve(1 + c**3, c)
c0 = roots[0]
assert sp.diff(1 + c**3, c).subs(c, c0) != 0, "simple root check"
PhiY1 = sp.diff(Phi1, Y)  # 3Y^2
s_sub, Y_sub = tau**3, c0 * tau**2
PhiY1_lead = sp.series(PhiY1.subs({s: s_sub, Y: Y_sub}), tau, 0, 6).removeO()
ord_PhiY1 = sp.Poly(PhiY1_lead, tau).monoms()[-1][0] if PhiY1_lead != 0 else None
ds_num_order = (D1 - 3) * 3 + (3 - 1)  # order of s^(D-3)*ds/dtau = tau^{(D-3)*3+3-1}
ord_eta1 = ds_num_order - ord_PhiY1
print(f"[1] direct series: ord(Phi_Y)={ord_PhiY1}, ord(eta_P)={ord_eta1}")
assert ord_eta1 == sp.Rational(R, h) - 1

# --- Instance 2: P = x*y^3 + x*y, D=4. Resonant edge (0,3)-(2,1), h=2. ---
D2 = 4
Phi2 = Y**3 + Y * s**2 - p * s**4
di, dj, h, R = edge_R(D2, 0, 3, 2, 1)
print(f"[2] Delta_i={di} Delta_j={dj} h={h} R_E={R} predicted ord={sp.Rational(R, h)-1}")
edge_eq = c**3 + c  # from Y^3 ~ c^3 tau^3, Y*s^2 ~ c tau^3 on s=tau, Y=c*tau
roots2 = [r for r in sp.solve(edge_eq, c) if r != 0]
c1 = roots2[0]
assert sp.simplify(sp.diff(edge_eq, c).subs(c, c1)) != 0, "simple root check"
PhiY2 = sp.diff(Phi2, Y)  # 3Y^2+s^2
s_sub2, Y_sub2 = tau, c1 * tau
PhiY2_lead = sp.series(PhiY2.subs({s: s_sub2, Y: Y_sub2}), tau, 0, 6).removeO()
ord_PhiY2 = sp.Poly(sp.expand(PhiY2_lead), tau).monoms()[-1][0]
ds_num_order2 = (D2 - 3) * 1 + (1 - 1)
ord_eta2 = ds_num_order2 - ord_PhiY2
res_eta2 = sp.nsimplify(PhiY2_lead.coeff(tau, ord_PhiY2))
print(f"[2] direct series: ord(Phi_Y)={ord_PhiY2}, ord(eta_P)={ord_eta2}, "
      f"eta leading coeff (residue up to sign/1) nonzero: {res_eta2 != 0}")
assert ord_eta2 == sp.Rational(R, h) - 1 == -1
assert res_eta2 != 0

# --- Independent symbolic re-derivation of ord(Phi_Y) via the constant-K
# edge-line argument, NOT via the note's raw_order_numerator algebra. ---
D, i0, j0, di_s, dj_s, h_s = sp.symbols('D i0 j0 Delta_i Delta_j h', positive=True)
i1_s = i0 + di_s
j1_s = j0 - dj_s
K0 = dj_s * i0 + di_s * j0
K1 = dj_s * i1_s + di_s * j1_s
assert sp.simplify(K0 - K1) == 0, "edge line invariance K constant on both endpoints"
# order of a Y-derivative term j*c*s^i*Y^(j-1) on s=tau^(Delta_j/h), Y~c*tau^(Delta_i/h)
# is [i*Delta_j+(j-1)*Delta_i]/h = [K-Delta_i]/h, same for i=i0,j=j0 and i=i1,j=j1.
ord_at_0 = (i0 * dj_s + (j0 - 1) * di_s) / h_s
ord_at_1 = (i1_s * dj_s + (j1_s - 1) * di_s) / h_s
assert sp.simplify(ord_at_0 - ord_at_1) == 0
ord_eta_formula = (D - 2) * dj_s / h_s - 1 - ord_at_0
R_E_formula = (D - 2 - i0) * dj_s - (j0 - 1) * di_s
assert sp.simplify(ord_eta_formula - (R_E_formula / h_s - 1)) == 0

print("PASS: two fresh instances (not in the note/checker) match ord_tau eta_P = R_E/h-1 "
      "by direct leading-order series substitution; the general formula is independently "
      "re-derived from the edge-line invariant K=Delta_j*i+Delta_i*j (constant on both "
      "edge endpoints), a different starting point than the note's own algebraic "
      "simplification of raw_order_numerator.")
