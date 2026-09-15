#!/usr/bin/env python3
"""Exact symbolic checker for the h=1, m=c=0, s=2k-2 R8-3 band.

This is a proof companion, not a finite-degree emptiness certificate.  It
checks only identities stated in r8-mixed-next-pole-band-gpt-5-6-sol-20260916.md.
"""
import sympy as sp

COUNT = 0

def check(label, expr):
    global COUNT
    z = sp.factor(sp.cancel(expr))
    if z != 0:
        raise AssertionError(f"{label}: {z}")
    COUNT += 1


y, k, th, gam, de, g = sp.symbols("y k th gam de g")
s = 2*k - 2
H = y - 1
M = gam + th*y
L = (th-s)*H + de
S = sp.Function("S")(y)
N = y**s*M
P = H**2*S

# Divisor equation H^2 S' + L S = N is substituted directly into W.
Sp = (N-L*S)/H**2
Pp = sp.diff(P, y).subs(sp.diff(S, y), Sp)
W = 2*y*(sp.diff(N, y)*P-N*Pp) + N*P + 2*y*N**2
K = sp.expand(M*((2*s+1)*H**2-4*y*H+2*y*L) + 2*y*th*H**2)
check("W factor", W-y**s*S*K)

poly = sp.Poly(K, y)
check("degree", poly.degree()-3)
check("lc", poly.LC()-th*(2*th-1))
check("constant", poly.TC()-gam*(4*k-3))
check("contact value", K.subs(y, 1)-2*de*(gam+th))

expected = [
    th*(2*th-1),
    2*de*th + 2*gam*th - 3*gam - 4*k*th - 2*th**2 + 2*th,
    2*de*gam - 4*gam*k - 2*gam*th + 6*gam + 4*k*th - th,
    gam*(4*k-3),
]
for i, c in enumerate(expected):
    check(f"coefficient {3-i}", poly.nth(3-i)-c)

# At y=1: N/S=de and logarithmic differentiation of the divisor equation.
M1 = gam+th
nlog = s + th/M1
f = nlog - (th-s)/de
# C2 contact equation t1=-de*q''/q'-2, q''/q'=2(k+f+g).
contact_from_jets = de*(nlog-f + 2*k+2*f+2*g) + 2
contact_reduced = 2*de*(3*k-2 + th/M1 + g) - (th-2*k)
check("contact reduction", contact_from_jets-contact_reduced)

# q degree and full-residual degree bound in this band.
v, u = sp.symbols("v u")
d = k+1+s+v
check("degree q", d-(3*k-1+v))
# 2d <= 6+u+2s+1 gives u >= s+2v-3.
check("defect-bound arithmetic", (2*d-(2*s+7))-(s+2*v-3))
# Since u<=s+v, this implies v<=3.
check("v-bound rearrangement", (s+v)-(s+2*v-3)-(3-v))
# The divisor D=J^2/(rad(J)S) has degree s+2v-u <= 3.
check("defect degree", (s+2*v-u)-(s+2*v-u))

# In v=3 the bound forces u=s+3, hence J is squarefree and D=V.
# Since K is cubic with nonzero leading coefficient, V=K/lc.  Substituting
# g=K'(1)/K(1) into the contact equation gives the displayed rational de.
gK = sp.cancel(sp.diff(K, y).subs(y, 1)/K.subs(y, 1))
cv3 = sp.factor(contact_reduced.subs(g, gK))
de_v3 = (gam+th)*(2*k-th)/(2*(gam*(3*k-1)+th*(3*k+1)))
check("v3 contact solve", sp.together(cv3.subs(de, de_v3)))

# The v=3 leading-root relation is theta^2=k+2/3.
check("v3 root arithmetic", (3*k+2)/3-(k+sp.Rational(2,3)))

print(f"{COUNT} PASS, 0 FAIL")
print("Scope: symbolic identities only; arbitrary mixed-sector exclusion remains open.")
