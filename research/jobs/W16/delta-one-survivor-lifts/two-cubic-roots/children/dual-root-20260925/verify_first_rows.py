#!/usr/bin/env python3
"""Exact symbolic check of a two-root ODE and selected first rows."""
import sympy as s

x, eta = s.symbols('s eta')
a, b = s.Integer(2), s.Integer(5)
Delta = b-a
R = (x-a)**3*(x-b)**3
Y = s.Rational(-4,1)*eta/Delta**2*(x-a)*(x-b)*(x-s.Rational(a+b,2))
Z = s.cancel(Y/R)
assert s.cancel(R*s.diff(Y, x) - s.diff(R, x)*Y/2 - eta*R) == 0
assert s.cancel(Z + s.Rational(4,1)*eta*(x-s.Rational(a+b,2))/(Delta**2*(x-a)**2*(x-b)**2)) == 0

# One admissible source-filtered profile with q>=p and w>=p. This is a
# first-row witness only; it does not solve the finite arrays.
d, h, k = 4, 2, 5
p, q = d*h, d*k
L = h*k-h-k
w, D = d*L+2, d*(h+k)-2
assert (p, q, w, D) == (8, 20, 14, 26)
m, ell, n = p//2, q//2, w//2
A0, B0, G0 = R**m, R**ell, R**n
QA, remA = s.div(A0, x**2, x)
A1 = p*QA
B1 = q*R**(ell-m)*QA
G1 = s.cancel(G0*Z + s.Rational(w,p)*(G0/A0)*A1)

# Every displayed expression is a polynomial in the marked source coordinate s.
for f in (A1, B1, G1):
    s.Poly(s.cancel(f), x)
# First power row R_1 and the ODE-defined first correction Z.
assert s.cancel(h*B1/B0-k*A1/A0) == 0
assert s.cancel(G1/G0-s.Rational(w,p)*A1/A0-Z) == 0
# Top two membership rows: U_P,U_Q,U_W have the source-degree caps.
UP = s.expand(x**2*A1-p*A0)
UQ = s.expand(x**2*B1-q*B0)
UW = s.expand(x**2*G1-w*G0)
assert s.expand(UP + p*remA) == 0
assert s.degree(UP, x) <= 3*p-1
assert s.degree(UQ, x) <= 3*q-1
assert s.degree(UW, x) <= 3*w-1
# Marked-coordinate divisibility is built in by the polynomial A1,B1,G1.
assert s.expand(x**2*A1-UP-p*A0) == 0
assert s.expand(x**2*B1-UQ-q*B0) == 0
assert s.expand(x**2*G1-UW-w*G0) == 0
print('PASS: shared two-root ODE; R_1; marked top-two P/Q/W rows; a,b retained')
print(f'profile d={d},h={h},k={k}, p={p},q={q},w={w},D={D}')
print('No higher R/J/H rows are tested.')
