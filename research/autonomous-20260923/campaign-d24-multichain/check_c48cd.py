#!/usr/bin/env python3
"""Exact rational replay of the C48c/d Thm 2.20 and E1-filter arithmetic."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd, lcm

ROOT = Path(__file__).resolve().parents[3]
TABLE = ROOT / "research/coord-20260922/bm2-r8c-b2-d10-corner-transfer/alg-sec6-pp26-29.txt"
lines = [" ".join(line.split()) for line in TABLE.read_text().splitlines()]

# These are the exact section 6 rows for C48c and C48d, p. 28.
expected = {
    "C48c": "(12,36) (21/4,9) (19/4,8) (2,3) 144",
    "C48d": "(12,36) (21/4,9) (12/4,5) (2,3) 144",
}
for name, row in expected.items():
    assert sum(row in line for line in lines) == 1, (name, row)

A0 = (F(12), F(36))
A1 = (F(21,4), F(9))
m, n, d, g, G = 2, 3, 24, 12, 48
dx, dy = A0[0] - A1[0], A0[1] - A1[1]
assert (dx, dy) == (F(27,4), F(27))
# Primitive normal to A0-A1.
rho, sigma = 4, -1
assert rho*dx + sigma*dy == 0 and gcd(rho, -sigma) == 1

# Theorem 2.20(7) would keep l_1=1 and requires m A1 to be integral.
mA1 = (m*A1[0], m*A1[1])
assert mA1 == (F(21,2), F(18)) and not all(x.denominator == 1 for x in mA1)
# Thus the corner is II.b; (8) gives l_1=lcm(rho,l_0)=4, l_0=1.
l0, l1 = 1, lcm(rho, 1)
assert (l0, l1) == (1, 4)
# Theorem 2.20(8), formula (2.5):
# A1=(k0/(m*l0),0)+(m_lambda/m)*(-sigma/rho,1).
# The y-coordinate gives m_lambda=18 and the x-coordinate k0=6.
m_lambda = m*A1[1]
k0 = m*l0*(A1[0] - (m_lambda/m)*(-F(sigma, rho)))
assert (m_lambda, k0) == (F(18), F(6))
t = max(i for i, ell in enumerate((l0, l1)) if ell == 1)
assert t == 0

# Thm 2.20(13) makes A0' the original last lower corner. The valid edge has
# tangent (1,4), so A0'=(12-k,36-4k); v_(1,-1)(A0')>0 and A0'>=0.
k_lower = 8  # strict -24+3k>0 means k>8
k_upper = 9  # 36-4k>=0 means k<=9
assert k_lower < k_upper and k_upper == 9
k = k_upper
A0p = (A0[0] - k, A0[1] - 4*k)
assert A0p == (F(3), F(0))
assert A0p[0] - A0p[1] == 3 > 0

# Theorem 2.20(8) also determines the full actual P lower face. In table
# coordinates (U,V), the scaled endpoints are (24,72) and (6,0). With
# z=U^(1/4)V, its face is U^6 p(z), p in C[z^4], deg(p)=72. A nonzero root
# lambda of multiplicity 18 therefore exhausts r(T)=p(z), T=z^4 (deg r=18).
# Hence the face is a scalar multiple of U^6(UV^4-alpha)^18.
P_top_table, P_end_table = (m*A0[0],m*A0[1]), (m*A0p[0],m*A0p[1])
assert (P_top_table, P_end_table) == ((F(24),F(72)),(F(6),F(0)))
assert P_top_table[1] == 4*(P_top_table[0]-P_end_table[0])
assert P_top_table[1] == 4*18 and m_lambda == 18

# Table frame is (u,V=f+lambda); the lower-filter frame swaps to (X,Y)=(V,u).
# P and Q scale the common normalized corners by m=2 and n=3 respectively.
def swapped_scaled(point, scale):
    return (scale*point[1], scale*point[0])

Pstart, Pend = swapped_scaled(A0, m), swapped_scaled(A0p, m)
Qstart, Qend = swapped_scaled(A0, n), swapped_scaled(A0p, n)
eta = (-1, 4)
dot = lambda v, p: v[0]*p[0] + v[1]*p[1]
assert (Pstart, Pend) == ((F(72),F(24)),(F(0),F(6)))
assert (Qstart, Qend) == ((F(108),F(36)),(F(0),F(9)))
assert dot(eta,Pstart) == dot(eta,Pend) == 24
assert dot(eta,Qstart) == dot(eta,Qend) == 36
assert Pstart[0]-Pstart[1] > Pend[0]-Pend[1]
assert Qstart[0]-Qstart[1] > Qend[0]-Qend[1]

# The row has actual common-chart degrees (d,3d/2)=(24,36),
# ordinary degrees (2G,3G)=(96,144), so all lower-filter starters align.
assert (d, 3*d//2, 2*G, 3*G) == (24,36,96,144)
assert Pstart == (6*g,2*g) and Qstart == (9*g,3*g)

# Reviewed lower-edge denominator filter: for eta=(-a,b), b>3a,
# tau=(b-a)/(b-3a) must be an integer divisible by g.
a, b = 1, 4
assert b > 3*a
tau = F(b-a, b-3*a)
assert tau == 3 and tau.denominator == 1 and tau.numerator % g != 0

fmt = lambda p: "(" + ",".join(str(x) for x in p) + ")"
print("C48c/d printed rows: each occurs once in the pinned [ALG] p.28 extraction")
print(f"first corner: rho,sigma=({rho},{sigma}); II.b; l0,l1=({l0},{l1}); t={t}")
print(f"Thm 2.20(8): m_lambda={m_lambda}, k0={k0}; P lower face ~ U^6(UV^4-alpha)^18")
print(f"original last lower corner A0'={fmt(A0p)}; P endpoints={fmt(P_top_table)}->{fmt(P_end_table)}")
print(f"table (u,f+lambda) -> filter (X,Y)=(f+lambda,u); eta={eta}")
print(f"P: {fmt(Pstart)} -> {fmt(Pend)}; Q: {fmt(Qstart)} -> {fmt(Qend)}; g={g}")
print(f"lower-edge filter tau={tau}, but {g} does not divide {tau.numerator}: contradiction")
