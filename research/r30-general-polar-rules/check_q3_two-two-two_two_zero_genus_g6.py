#!/usr/bin/env python3
"""Exact bounded checks for the q=3 [2,2,2] two-zero bridge.

The script checks packet corner/genus data, the shared-fiber delta table, the
two-simple pivot, and the two bounded contact controls in the companion note.
It is not a checker for arbitrary h,k or full [2,2,2] closure.
"""
from __future__ import annotations

import sympy as sp


# Literal packet and compactified corner.
s, u, x, V, K = sp.symbols("s u x V K")
a0, a1, a2, a3, a4, a5 = sp.symbols("a0 a1 a2 a3 a4 a5")
b0, b1, b2 = sp.symbols("b0 b1 b2")
c0, c1, c2, d0 = sp.symbols("c0 c1 c2 d0")
A = u**6 + a5*u**5 + a4*u**4 + a3*u**3 + a2*u**2 + a1*u + a0
B = b0 + b1*u + b2*u**2
C = c0 + c1*u + c2*u**2 - 2*a4*u**3 - 2*a5*u**4 - 2*u**5
D = d0 - b2*u
E = u**4 + a5*u**3 + a4*u**2 - (c2+a3)*u - (c1+a2)
Psi = sp.expand(A + s*B + s**2*C + s**3*D + s**4*E)
P = sp.expand(x**4*A + x**3*B + x**2*C + x*D + E)
lam = b1 + d0
assert sp.expand(x**4*Psi.subs(s, 1/x) - P) == 0
fiber = Psi - K*s**4
assert sp.Poly(fiber, s).degree() == 4
assert sp.Poly(fiber, u).degree() == 6
assert sp.Poly(fiber, u).coeff_monomial(u**6) == 1
assert sp.Poly(E-K, u).LC() == 1

corner = sp.Poly(sp.expand(V**6*(P.subs(u, 1/V)-K)), x, V).as_expr()
assert sp.expand(corner.subs(V, x**2) - x**12 * (
    -K + lam*x + (a1+c0)*x**2 + b0*x**3 + a0*x**4
)) == 0
assert min(monomial[0] for monomial, _ in sp.Poly(
    sp.expand(sp.diff(corner, V).subs(V, x**2)), x
).terms()) == 8
assert sp.diff(corner, V, 2).subs({x: 0, V: 0}) == 2
assert (4-1)*(6-1) == 15
for order in (12, 13):
    semigroup = {2*i + order*j for i in range(order+1) for j in range(3)}
    assert len([n for n in range(order) if n not in semigroup]) == order//2


# Position-honest two-simple pivot and horizontal-component pivots.
aa, hh, kk, bb = sp.symbols("aa hh kk bb")
assert hh != 0 and kk != 0 and hh - kk != 0 and bb != 0
t = sp.symbols("t")
Q0, Q1, Q2, DD0 = sp.symbols("Q0 Q1 Q2 DD0")
roots = [aa, aa+hh, aa+kk]
W = sp.expand(sp.prod(u-root for root in roots))
Apos = sp.expand(W**2)
Apos_poly = sp.Poly(Apos, u)
a5p = Apos_poly.coeff_monomial(u**5)
a4p = Apos_poly.coeff_monomial(u**4)
tail_C = sp.expand(-2*a4p*u**3 - 2*a5p*u**4 - 2*u**5)
Ccentered = sp.expand(Q0 + Q1*t + Q2*t**2 + tail_C.subs(u, aa+t))
Btwo = sp.expand(bb*(u-aa)*(u-aa-hh))
wa = sp.factor(sp.diff(W, u).subs(u, aa))
za = sp.factor(sp.diff(W, u, 2).subs(u, aa)/2)
qa = sp.factor(sp.diff(Btwo, u).subs(u, aa))
wc = sp.factor(sp.diff(W, u).subs(u, aa+hh))
zc = sp.factor(sp.diff(W, u, 2).subs(u, aa+hh)/2)
qc = sp.factor(sp.diff(Btwo, u).subs(u, aa+hh))
J2a = sp.expand(Ccentered.subs(t, 0) - qa**2/(4*wa**2))
J2c = sp.expand(Ccentered.subs(t, hh) - qc**2/(4*wc**2))
J3a = sp.expand(DD0 - bb*aa
    - qa*sp.diff(Ccentered, t).subs(t, 0)/(2*wa**2)
    + bb*qa**2/(4*wa**4) - za*qa**3/(4*wa**5))
J3c = sp.expand(DD0 - bb*(aa+hh)
    - qc*sp.diff(Ccentered, t).subs(t, hh)/(2*wc**2)
    + bb*qc**2/(4*wc**4) - zc*qc**3/(4*wc**5))
pivot, _ = sp.linear_eq_to_matrix([J2a, J2c, J3a, J3c], [Q0, Q1, Q2, DD0])
assert sp.factor(pivot.det()
    + bb*hh**2*(hh-2*kk)/(2*kk**2*(hh-kk)**2)) == 0
assert sp.factor(sp.diff(Btwo, u).subs(u, aa)) == -bb*hh
assert sp.factor(sp.diff(Btwo, u).subs(u, aa+hh)) == bb*hh
assert sp.factor(Btwo.subs(u, aa+kk) - bb*kk*(kk-hh)) == 0


# Formal local critical graph through g6.
CONTACT_ORDER = 6

def add_series(left, right):
    return [left[i] + right[i] for i in range(CONTACT_ORDER+1)]

def mul_series(left, right):
    out = [sp.S.Zero] * (CONTACT_ORDER+1)
    for i, left_value in enumerate(left):
        if left_value == 0:
            continue
        for j, right_value in enumerate(right[:CONTACT_ORDER+1-i]):
            if right_value != 0:
                out[i+j] += left_value*right_value
    return out

def eval_poly(coefficients, argument):
    out = [sp.S.Zero] * (CONTACT_ORDER+1)
    for coefficient in reversed(coefficients):
        out = add_series([coefficient] + [sp.S.Zero]*CONTACT_ORDER,
                         mul_series(out, argument))
    return out

def derivative(coefficients):
    return [index*coefficients[index] for index in range(1, len(coefficients))]

def local_contacts(Wpoly, Bpoly, Cpoly, Dpoly, Epoly, root, substitutions):
    """Return g1,...,g6 from the exact local Hensel recursion."""
    def local_coefficients(poly, degree):
        return [sp.factor(sp.diff(poly, u, index).subs(
            {u: root, **substitutions}) / sp.factorial(index))
                for index in range(degree+1)]

    wroot = sp.factor(sp.diff(Wpoly, u).subs(u, root))
    zroot = sp.factor(sp.diff(Wpoly, u, 2).subs(u, root)/2)
    A_local = [0, 0, wroot**2, 2*wroot*zroot,
               zroot**2 + 2*wroot, 2*zroot, 1]
    B_local = local_coefficients(Bpoly, 2)
    C_local = local_coefficients(Cpoly, 5)
    D_local = local_coefficients(Dpoly, 1)
    E_local = local_coefficients(Epoly, 4)
    f_parts = [(derivative(A_local), 0), (derivative(B_local), 1),
               (derivative(C_local), 2), (derivative(D_local), 3),
               (derivative(E_local), 4)]
    g_parts = [(A_local, 0, 4), (B_local, 1, 3),
               (C_local, 2, 2), (D_local, 3, 1)]
    branch = [sp.S.Zero] * (CONTACT_ORDER+1)
    known = {}

    def evaluate(parts):
        result = [sp.S.Zero] * (CONTACT_ORDER+1)
        for coefficients, shift in parts:
            values = eval_poly(coefficients, branch)
            for index in range(shift, CONTACT_ORDER+1):
                result[index] += values[index-shift]
        return [sp.expand(value.subs(known)) for value in result]

    for order in range(1, 6):
        coefficient = sp.Symbol(f"hensel_t_{order}")
        branch[order] = coefficient
        residual = evaluate(f_parts)[order]
        linear = sp.expand(residual).coeff(coefficient)
        constant = sp.expand(residual).subs(coefficient, 0)
        known[coefficient] = sp.cancel(-constant/linear)

    g_series = [sp.S.Zero] * (CONTACT_ORDER+1)
    for coefficients, shift, multiplier in g_parts:
        values = eval_poly(coefficients, branch)
        for index in range(shift, CONTACT_ORDER+1):
            g_series[index] += multiplier*values[index-shift]
    return [sp.factor(sp.cancel(value.subs(known)))
            for value in g_series[1:]]


# Generic-pivot control slice h=1, k=2.
a = sp.symbols("a")
b = sp.symbols("b", nonzero=True)
roots_g = [a, a+1, a+2]
Wg = sp.expand(sp.prod(u-root for root in roots_g))
Ag = sp.expand(Wg**2)
Ag_poly = sp.Poly(Ag, u)
g_a5 = Ag_poly.coeff_monomial(u**5)
g_a4 = Ag_poly.coeff_monomial(u**4)
g_a3 = Ag_poly.coeff_monomial(u**3)
g_a2 = Ag_poly.coeff_monomial(u**2)
C0g, C1g, C2g, d0g = sp.symbols("C0g C1g C2g d0g")
Cg = sp.expand(C0g + C1g*u + C2g*u**2 - 2*g_a4*u**3
               - 2*g_a5*u**4 - 2*u**5)
Bg = sp.expand(b*(u-a)*(u-a-1))
Dg = d0g - b*u
Eg = sp.expand(u**4 + g_a5*u**3 + g_a4*u**2
               - (C2g+g_a3)*u - (C1g+g_a2))

def packet_J(Wpoly, Bpoly, Cpoly, Dpoly, root):
    wroot = sp.factor(sp.diff(Wpoly, u).subs(u, root))
    zroot = sp.factor(sp.diff(Wpoly, u, 2).subs(u, root)/2)
    qroot = sp.factor(sp.diff(Bpoly, u).subs(u, root))
    j2 = sp.factor(Cpoly.subs(u, root) - qroot**2/(4*wroot**2))
    j3 = sp.factor(Dpoly.subs(u, root)
        - qroot*sp.diff(Cpoly, u).subs(u, root)/(2*wroot**2)
        + b*qroot**2/(4*wroot**4) - zroot*qroot**3/(4*wroot**5))
    return j2, j3

lower_g = [packet_J(Wg, Bg, Cg, Dg, root) for root in roots_g[:2]]
solution_g = sp.solve(
    [equation for pair in lower_g for equation in pair],
    [C0g, C1g, C2g, d0g], dict=True, simplify=False)[0]
expected_g = {
    C0g: (288*a**5 + 1376*a**4 + 2368*a**3 + 18*a**2*b**2
          + 1664*a**2 + 9*a*b**2 + 384*a + 3*b**2)/48,
    C1g: -(1152*a**4 + 4480*a**3 + 5856*a**2 + 36*a*b**2
           + 2816*a + 9*b**2 + 384)/48,
    C2g: (912*a**3 + 2704*a**2 + 2368*a + 9*b**2 + 576)/24,
    d0g: b*(32*a**2 + 224*a + 3*b**2 + 96)/96,
}
for symbol, expected in expected_g.items():
    assert sp.factor(solution_g[symbol] - expected) == 0
lambda_g = sp.factor((-b*(2*a + 1) + d0g).subs(solution_g))
assert sp.factor(lambda_g - b*(32*a**2 + 32*a + 3*b**2)/96) == 0

contacts_a = local_contacts(Wg, Bg, Cg, Dg, Eg, a, solution_g)
contacts_c = local_contacts(Wg, Bg, Cg, Dg, Eg, a+1, solution_g)
assert contacts_a[0] == 0 and contacts_c[0] == 0
assert contacts_a[1] == 0 and contacts_a[2] == 0 and contacts_a[3] == 0
assert contacts_c[1] == 0 and contacts_c[2] == 0 and contacts_c[3] == 0

T = sp.symbols("T")
N1 = 81*T**2 + (576*a**2 + 1152*a + 1344)*T + 4096*a*(a+1)**2
N2 = (-567*T**2 + (-576*a**2 + 576*a - 480)*T
      + 1024*a**2*(a+1)*(a+2))
assert sp.factor(contacts_a[4] - b*N1.subs(T, b**2)/49152) == 0
assert sp.factor(contacts_c[4] - b*N2.subs(T, b**2)/3072) == 0

Hsix = (69*a**6 + 573*a**5 - 966*a**4 - 4992*a**3
        - 5254*a**2 - 1008*a + 620)
assert sp.factor(sp.resultant(N1, N2, T)
                 + 2293235712*a*(a+1)*Hsix) == 0
Dstar = 108*a**2 + 270*a + 279
Nstar = 32*a*(a+1)*(a**2 + 30*a + 28)
Tstar = -Nstar/Dstar
for numerator in (N1, N2):
    reduced = sp.together(numerator.subs(T, Tstar))
    reduced_numerator, _ = sp.fraction(reduced)
    assert sp.rem(reduced_numerator, Hsix, a) == 0
assert sp.gcd(Hsix, a*(a+1)) == 1
assert sp.gcd(Hsix, Dstar) == 1
assert sp.gcd(Hsix, Nstar) == 1
lambda_star_numerator = sp.factor(32*a*(a+1)*Dstar - 3*Nstar)
assert lambda_star_numerator == 480*a*(a+1)*(7*a**2 + 12*a + 13)
assert sp.gcd(Hsix, lambda_star_numerator) == 1
assert sp.gcd(Hsix, sp.diff(Hsix, a)) == 1

Q6a = (65536*a**6 + 393216*a**5 + 4608*a**4*T + 786432*a**4
       + 9216*a**3*T + 655360*a**3 - 5184*a**2*T**2
       + 46080*a**2*T + 196608*a**2 - 10368*a*T**2
       - 729*T**3 - 10800*T**2 - 41472*T)
Q6c = (32768*a**6 + 196608*a**5 - 64512*a**4*T + 294912*a**4
       - 281088*a**3*T + 131072*a**3 + 80352*a**2*T**2
       - 105984*a**2*T - 107568*a*T**2 - 55296*a*T
       + 86751*T**3 + 56592*T**2)
assert sp.factor(contacts_a[5] + Q6a.subs(T, b**2)/442368) == 0
assert sp.factor(contacts_c[5] - Q6c.subs(T, b**2)/110592) == 0
groebner_g6 = sp.groebner([N1, N2, Q6a], T, a, order="lex")
assert [sp.factor(poly.as_expr()) for poly in groebner_g6.polys] == [T, a*(a+1)]


# Midpoint h=2, k=1: compatibility, g5 resultants, and g6 values.
am = sp.symbols("am")
bm = sp.symbols("bm", nonzero=True)
M0, M1, M2, md0 = sp.symbols("M0 M1 M2 md0")
Wm = sp.expand((u-am)*(u-am-2)*(u-am-1))
Am = sp.expand(Wm**2)
Am_poly = sp.Poly(Am, u)
m_a5 = Am_poly.coeff_monomial(u**5)
m_a4 = Am_poly.coeff_monomial(u**4)
m_a3 = Am_poly.coeff_monomial(u**3)
m_a2 = Am_poly.coeff_monomial(u**2)
Cm = sp.expand(M0 + M1*u + M2*u**2 - 2*m_a4*u**3
               - 2*m_a5*u**4 - 2*u**5)
Bm = sp.expand(bm*(u-am)*(u-am-2))
Dm = md0 - bm*u
Em = sp.expand(u**4 + m_a5*u**3 + m_a4*u**2
               - (M2+m_a3)*u - (M1+m_a2))

def midpoint_J(root):
    wr = sp.factor(sp.diff(Wm, u).subs(u, root))
    zr = sp.factor(sp.diff(Wm, u, 2).subs(u, root)/2)
    qr = sp.factor(sp.diff(Bm, u).subs(u, root))
    return (
        sp.factor(Cm.subs(u, root) - qr**2/(4*wr**2)),
        sp.factor(Dm.subs(u, root)
            - qr*sp.diff(Cm, u).subs(u, root)/(2*wr**2)
            + bm*qr**2/(4*wr**4) - zr*qr**3/(4*wr**5)),
    )

mid_eqs = [value for root in (am, am+2) for value in midpoint_J(root)]
mid_matrix, mid_rhs = sp.linear_eq_to_matrix(mid_eqs, [M0, M1, M2, md0])
mid_aug = mid_matrix.row_join(mid_rhs)
expected_minors = [
    4*am**2*bm*(am+2)**2,
    8*am*bm*(am+1)*(am+2),
    4*am*bm*(am+2),
    -2*am*bm**2*(am+2),
    0,
]
for omitted, expected in enumerate(expected_minors):
    kept = [column for column in range(5) if column != omitted]
    assert sp.factor(mid_aug[:, kept].det() - expected) == 0

def midpoint_solution(position):
    equations = [equation.subs(am, position) for equation in mid_eqs]
    return sp.solve(equations, [M0, M1, M2], dict=True, simplify=False)[0]

solution_mid_0_free = midpoint_solution(0)
solution_mid_m2_free = midpoint_solution(-2)

Wm0, Bm0, Cm0, Dm0, Em0 = [
    expression.subs(am, 0) for expression in (Wm, Bm, Cm, Dm, Em)
]
Wmm2, Bmm2, Cmm2, Dmm2, Emm2 = [
    expression.subs(am, -2) for expression in (Wm, Bm, Cm, Dm, Em)
]
contacts_mid_0_free = [
    local_contacts(Wm0, Bm0, Cm0, Dm0, Em0, root,
                   solution_mid_0_free)
    for root in (0, 2)
]
contacts_mid_m2_free = [
    local_contacts(Wmm2, Bmm2, Cmm2, Dmm2, Emm2, root,
                   solution_mid_m2_free)
    for root in (-2, 0)
]
contacts_mid_0 = [[sp.factor(value.subs(md0, 4*bm)) for value in pair]
                  for pair in contacts_mid_0_free]
contacts_mid_m2 = [[sp.factor(value.subs(md0, -4*bm)) for value in pair]
                   for pair in contacts_mid_m2_free]
for pair in contacts_mid_0 + contacts_mid_m2:
    assert pair[0] == 0 and pair[1] == 0 and pair[2] == 0 and pair[3] == 0

Tmid, tmid = sp.symbols("Tmid tmid")
M0g = 3*Tmid**2 + (-34+24*tmid)*Tmid + 64-128*tmid + 48*tmid**2
M2g = 3*Tmid**2 + (-46+24*tmid)*Tmid + 192-192*tmid + 48*tmid**2
assert sp.factor(contacts_mid_0_free[0][4]
    - bm*M0g.subs({Tmid: bm**2, tmid: md0/bm})/32) == 0
assert sp.factor(contacts_mid_0_free[1][4]
    - bm*M2g.subs({Tmid: bm**2, tmid: md0/bm})/32) == 0
assert sp.factor(sp.resultant(M0g, M2g, tmid)
    - 12288*Tmid*(3*Tmid+32)) == 0
assert sp.factor(sp.resultant(M0g, M2g, Tmid)
    - 2304*(tmid-4)*(tmid-2)) == 0

Mminus = (3*Tmid**2 + (46+24*tmid)*Tmid + 192+192*tmid
          + 48*tmid**2)
Mzero_minus = (3*Tmid**2 + (34+24*tmid)*Tmid + 64+128*tmid
               + 48*tmid**2)
assert sp.factor(contacts_mid_m2_free[0][4]
    - bm*Mminus.subs({Tmid: bm**2, tmid: md0/bm})/32) == 0
assert sp.factor(contacts_mid_m2_free[1][4]
    - bm*Mzero_minus.subs({Tmid: bm**2, tmid: md0/bm})/32) == 0
assert sp.factor(sp.resultant(Mminus, Mzero_minus, tmid)
    - 12288*Tmid*(3*Tmid-32)) == 0
assert sp.factor(sp.resultant(Mminus, Mzero_minus, Tmid)
    - 2304*(tmid+2)*(tmid+4)) == 0

g6_mid_0_expected = (20*Tmid**3 + 435*Tmid**2 + 2560*Tmid + 2048)/64
g6_mid_m2_expected = (20*Tmid**3 - 349*Tmid**2 + 1632*Tmid - 1024)/64
assert sp.factor(contacts_mid_0[0][5]
    - g6_mid_0_expected.subs(Tmid, bm**2)) == 0
assert sp.factor(contacts_mid_m2[0][5]
    - g6_mid_m2_expected.subs(Tmid, bm**2)) == 0
assert sp.factor(g6_mid_0_expected.subs(Tmid, -sp.Rational(32, 3))
    + sp.Rational(16, 27)) == 0
assert sp.factor(g6_mid_m2_expected.subs(Tmid, sp.Rational(32, 3))
    - sp.Rational(400, 27)) == 0

# The bridge's only possible lower contacts and its numerical contradiction.
bridge_rows = {
    low: (23-low, (1 if low in (2, 3) else 2), (23-low)//2)
    for low in (2, 3, 5)
}
assert bridge_rows == {2: (21, 1, 10), 3: (20, 1, 10), 5: (18, 2, 9)}
assert all(low_delta + high_delta > 10
           for _, low_delta, high_delta in bridge_rows.values())

print("PASS R30 q3 [2,2,2] two-zero bridge and bounded g6 controls")
print("shared fiber: I_a+I_(a+h)=23 and lower 2/3/5 gives delta 1/1/2")
print("generic control (h,k)=(1,2): legal g5 sextic, but g6 Groebner filter")
print("midpoint (h,k)=(2,1): compatibility a=0 or -2; legal g5, nonzero g6")
print("scope: free-position generic control and midpoint slices only; full two-zero closure open")
