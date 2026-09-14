#!/usr/bin/env python3
"""Checker for prior-art-chart-endgame-20260914.md.

Predictions (stated before running):
 P1. Abhyankar 1994, Remark (1) after Lemma 3.5: C = x^2 y (y+1)^3, D = x y (y+1)
     satisfy dC ^ dD = C dx ^ dy, i.e. J_{x,y}(C, D) = C, and C is not a monomial in
     any coordinates (it has the irreducible factor y+1 with multiplicity 3 and the
     factor y with multiplicity 1: three distinct prime factors, while a monomial in
     new variables has at most two).  Weight (1,0): C and D are (1,0)-homogeneous.
 P2. Abhyankar 1994, Remark (2): C = x (x y^3 + 1)^2, D = x y (x y^3 + 1) satisfy
     J_{x,y}(C, D) = C; weight (3,-1).
 P3. GGV 2013 Theorem 1 degree arithmetic: for j >= 1, m = 3j+1, n = 2j+1 are coprime,
     deg P = 16 m, deg Q = 16 n, gcd(deg P, deg Q) = 16, and neither divides the other.
 P4. These are literature statements re-verified as identities; nothing here is a
     repository theorem and no status is promoted.
"""
import sympy as S
x, y = S.symbols('x y')
def J(f, g): return S.expand(S.diff(f, x)*S.diff(g, y) - S.diff(f, y)*S.diff(g, x))
ok = True
C = x**2*y*(y+1)**3; D = x*y*(y+1)
r1 = S.simplify(J(C, D) - C) == 0
w1 = all(S.Poly(f, x, y).is_homogeneous for f in [C.subs(y, y), D])  # (1,0)-homogeneity = homogeneous in x alone
w1 = (S.Poly(C, x).degree() == S.Poly(C, x).monoms()[-1][0]) and (S.Poly(D, x).degree() == S.Poly(D, x).monoms()[-1][0])
f1 = len(S.factor_list(C)[1]) == 3
print('P1 Jacobian identity dC^dD = C dx^dy:', r1, '| (1,0)-homogeneous:', w1, '| three prime factors:', f1); ok &= r1 and w1 and f1
C2 = x*(x*y**3+1)**2; D2 = x*y*(x*y**3+1)
r2 = S.simplify(J(C2, D2) - C2) == 0
print('P2 second remark identity:', r2); ok &= r2
rows = []
for j in range(1, 8):
    m, n = 3*j+1, 2*j+1
    good = S.gcd(m, n) == 1 and S.gcd(16*m, 16*n) == 16 and (16*m) % (16*n) and (16*n) % (16*m)
    rows.append((j, m, n, 16*m, 16*n, good)); ok &= bool(good)
print('P3 GGV B=16 degree table (j, m, n, deg P, deg Q):', [r[:5] for r in rows[:4]], 'all ok:', all(r[5] for r in rows))
print('RESULT', 'PASS' if ok else 'FAIL')
