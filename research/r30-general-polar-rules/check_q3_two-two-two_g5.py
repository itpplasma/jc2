#!/usr/bin/env python3
"""Exact g5 checks for two nonzero-B0 strata of q=3 [2,2,2].

The generic local g5 formula is checked first.  The packet-specific tests then
cover a double zero symbolically and the two-simple-zero pattern at the exact
position slice (a,c,d)=(0,1,2).  The latter is deliberately reported as a
finite position slice, not as a position-uniform exclusion.
"""
from __future__ import annotations

import sympy as sp


# ---------------------------------------------------------------------------
# Smooth local g5 after the two lower nonresonant contacts are imposed.
# ---------------------------------------------------------------------------
x, s = sp.symbols("x s")
w, z = sp.symbols("w z", nonzero=True)
q, r = sp.symbols("q r")
c0, c1, c2, c3, c4, c5 = sp.symbols("c0 c1 c2 c3 c4 c5")
d0, d1 = sp.symbols("d0 d1")
e0, e1, e2, e3, e4 = sp.symbols("e0 e1 e2 e3 e4")

N = 5


def add_series(left, right):
    return [left[i] + right[i] for i in range(N + 1)]


def mul_series(left, right):
    out = [sp.S.Zero] * (N + 1)
    for i in range(N + 1):
        for j in range(N + 1 - i):
            out[i + j] += left[i] * right[j]
    return out


def eval_poly(coefficients, argument):
    out = [sp.S.Zero] * (N + 1)
    for coefficient in reversed(coefficients):
        out = add_series([coefficient] + [sp.S.Zero] * N, mul_series(out, argument))
    return out


def derivative(coefficients):
    return [index * coefficients[index] for index in range(1, len(coefficients))]


W_local = sp.expand(w * x + z * x**2 + x**3)
A_local = [0, 0, w**2, 2 * w * z, z**2 + 2 * w, 2 * z, 1]
B_local = [0, q, r]
C_local = [c0, c1, c2, c3, c4, c5]
D_local = [d0, d1]
E_local = [e0, e1, e2, e3, e4]

Psi_local = sp.expand(
    W_local**2
    + s * (q * x + r * x**2)
    + s**2 * sum(C_local[index] * x**index for index in range(len(C_local)))
    + s**3 * (d0 + d1 * x)
    + s**4 * sum(E_local[index] * x**index for index in range(len(E_local)))
)
F_local = sp.diff(Psi_local, x)
G_local = sp.expand(4 * Psi_local - s * sp.diff(Psi_local, s))

branch = [sp.Integer(0)] * (N + 1)
f_parts = [
    (derivative(A_local), 0),
    (derivative(B_local), 1),
    (derivative(C_local), 2),
    (derivative(D_local), 3),
    (derivative(E_local), 4),
]
for order in range(1, 5):
    current = branch[:]
    residual = [sp.S.Zero] * (N + 1)
    for coefficients, shift in f_parts:
        values = eval_poly(coefficients, current)
        for index in range(shift, N + 1):
            residual[index] += values[index - shift]
    branch[order] = sp.factor(-residual[order] / (2 * w**2))

g_parts = [(A_local, 0, 4), (B_local, 1, 3), (C_local, 2, 2), (D_local, 3, 1)]
g_series = [sp.S.Zero] * (N + 1)
for coefficients, shift, multiplier in g_parts:
    values = eval_poly(coefficients, branch)
    for index in range(shift, N + 1):
        g_series[index] += multiplier * values[index - shift]

J2 = c0 - q**2 / (4 * w**2)
J3 = d0 - q * c1 / (2 * w**2) + r * q**2 / (4 * w**4) - z * q**3 / (4 * w**5)
g5_formula = sp.factor(
    (
        12 * c1**2 * q * w**6 * z
        - 4 * c1**2 * r * w**7
        - 8 * c1 * c2 * q * w**7
        + 8 * c1 * d1 * w**9
        - 8 * c1 * q**3 * w**4
        + 32 * c1 * q**3 * w**3 * z**2
        - 36 * c1 * q**2 * r * w**4 * z
        + 8 * c1 * q * r**2 * w**5
        - 12 * c2 * q**3 * w**4 * z
        + 8 * c2 * q**2 * r * w**5
        + 2 * c3 * q**3 * w**5
        + 12 * d1 * q**2 * w**6 * z
        - 8 * d1 * q * r * w**7
        + 8 * e1 * q * w**9
        - 11 * q**5 * w * z
        + 21 * q**5 * z**3
        + 8 * q**4 * r * w**2
        - 41 * q**4 * r * w * z**2
        + 24 * q**3 * r**2 * w**2 * z
        - 4 * q**2 * r**3 * w**3
    )
    / (16 * w**11)
)
assert sp.factor(g_series[2] - 2 * J2) == 0
assert sp.factor(g_series[3] - J3) == 0
assert sp.factor(g_series[4]) == 0
assert sp.factor(g_series[5].subs({c0: q**2 / (4 * w**2), d0: q * c1 / (2 * w**2) - r * q**2 / (4 * w**4) + z * q**3 / (4 * w**5)}) - g5_formula) == 0

# Double B0 zero: q=0, J2=J3=0, and the packet has d1=-r.
double_g5 = sp.factor(g5_formula.subs({q: 0, d1: -r}))
assert sp.factor(double_g5 + r * c1 * (c1 + 2 * w**2) / (4 * w**4)) == 0


# ---------------------------------------------------------------------------
# Position-honest symbolic pivot determinant for two simple B0 roots.
# ---------------------------------------------------------------------------
u, t = sp.symbols("u t")
aa, hh, kk, bb = sp.symbols("aa hh kk bb")
Q0, Q1, Q2, DD0 = sp.symbols("Q0 Q1 Q2 DD0")
roots = [aa, aa + hh, aa + kk]
W = sp.expand(sp.prod(u - root for root in roots))
A = sp.expand(W**2)
A_poly = sp.Poly(A, u)
a5 = A_poly.coeff_monomial(u**5)
a4 = A_poly.coeff_monomial(u**4)
a3 = A_poly.coeff_monomial(u**3)
a2 = A_poly.coeff_monomial(u**2)
tail_C = sp.expand(-2 * a4 * u**3 - 2 * a5 * u**4 - 2 * u**5)
C_centered = sp.expand(Q0 + Q1 * t + Q2 * t**2 + tail_C.subs(u, aa + t))
B_two = sp.expand(bb * (u - aa) * (u - aa - hh))

wa, za, qa = hh * kk, -(hh + kk), -bb * hh
wc, zc, qc = hh * (hh - kk), 2 * hh - kk, bb * hh
J2a = sp.expand(C_centered.subs(t, 0) - qa**2 / (4 * wa**2))
J2c = sp.expand(C_centered.subs(t, hh) - qc**2 / (4 * wc**2))
J3a = sp.expand(
    DD0 - bb * aa - qa * sp.diff(C_centered, t).subs(t, 0) / (2 * wa**2)
    + bb * qa**2 / (4 * wa**4)
    - za * qa**3 / (4 * wa**5)
)
J3c = sp.expand(
    DD0 - bb * (aa + hh) - qc * sp.diff(C_centered, t).subs(t, hh) / (2 * wc**2)
    + bb * qc**2 / (4 * wc**4)
    - zc * qc**3 / (4 * wc**5)
)
pivot_matrix, _ = sp.linear_eq_to_matrix([J2a, J2c, J3a, J3c], [Q0, Q1, Q2, DD0])
assert sp.factor(
    pivot_matrix.det() + bb * hh**2 * (hh - 2 * kk) / (2 * kk**2 * (hh - kk) ** 2)
) == 0


# ---------------------------------------------------------------------------
# Two-simple-zero exact position slice: (a,c,d)=(0,1,2).
# ---------------------------------------------------------------------------
b = sp.symbols("b", nonzero=True)
C0f, C1f, C2f, d0f = sp.symbols("C0f C1f C2f d0f")
W0 = sp.expand(u * (u - 1) * (u - 2))
A0 = sp.expand(W0**2)
A0_poly = sp.Poly(A0, u)
A05 = A0_poly.coeff_monomial(u**5)
A04 = A0_poly.coeff_monomial(u**4)
A03 = A0_poly.coeff_monomial(u**3)
A02 = A0_poly.coeff_monomial(u**2)
B0 = sp.expand(b * u * (u - 1))
C0g = sp.expand(C0f + C1f * u + C2f * u**2 - 2 * A04 * u**3 - 2 * A05 * u**4 - 2 * u**5)
D0g = sp.expand(d0f - b * u)
E0g = sp.expand(u**4 + A05 * u**3 + A04 * u**2 - (C2f + A03) * u - (C1f + A02))


def packet_data(root):
    w_root = sp.factor(sp.diff(W0, u).subs(u, root))
    z_root = sp.factor(sp.diff(W0, u, 2).subs(u, root) / 2)
    q_root = sp.factor(sp.diff(B0, u).subs(u, root))
    j2 = sp.factor(C0g.subs(u, root) - q_root**2 / (4 * w_root**2))
    j3 = sp.factor(
        D0g.subs(u, root)
        - q_root * sp.diff(C0g, u).subs(u, root) / (2 * w_root**2)
        + b * q_root**2 / (4 * w_root**4)
        - z_root * q_root**3 / (4 * w_root**5)
    )
    return w_root, z_root, q_root, j2, j3


data0 = packet_data(0)
data1 = packet_data(1)
slice_solution = sp.solve(
    [data0[3], data1[3], data0[4], data1[4]],
    [C0f, C1f, C2f, d0f],
    dict=True,
    simplify=False,
)[0]
expected_slice_solution = {
    C0f: b**2 / 16,
    C1f: -(3 * b**2 + 128) / 16,
    C2f: 3 * (b**2 + 64) / 8,
    d0f: b * (b**2 + 32) / 32,
}
for name, expected in expected_slice_solution.items():
    assert sp.factor(slice_solution[name] - expected) == 0
packet_lambda = sp.factor((-b + d0f).subs(slice_solution))
assert sp.factor(packet_lambda - b**3 / 32) == 0


def g5_packet(root):
    w_root, z_root, q_root, _, _ = packet_data(root)
    substitutions = {
        w: w_root,
        z: z_root,
        q: q_root,
        r: b,
        c1: sp.diff(C0g, u).subs(u, root).subs(slice_solution),
        c2: sp.diff(C0g, u, 2).subs(u, root).subs(slice_solution) / 2,
        c3: sp.diff(C0g, u, 3).subs(u, root).subs(slice_solution) / 6,
        d1: -b,
        e1: sp.diff(E0g, u).subs(u, root).subs(slice_solution),
    }
    return sp.factor(sp.cancel(g5_formula.subs(substitutions)))


g5_at_0 = g5_packet(0)
g5_at_1 = g5_packet(1)
assert sp.factor(g5_at_0 - b**3 * (27 * b**2 + 448) / 16384) == 0
assert sp.factor(g5_at_1 + b**3 * (189 * b**2 + 160) / 1024) == 0
T = sp.symbols("T")
assert sp.gcd(27 * T + 448, 189 * T + 160) == 1

print("PASS R30 q3 [2,2,2] g5 strata")
print("double B0 zero: g5=-r*C1*(C1+2*w^2)/(4*w^4)")
print("two-simple pivot determinant: -b*h^2*(h-2*k)/(2*k^2*(h-k)^2)")
print("slice (a,c,d)=(0,1,2): g5=(b^3*(27*b^2+448)/16384, -b^3*(189*b^2+160)/1024)")
print("scope: g5 only; generic two-simple positions and all later contacts remain open")
