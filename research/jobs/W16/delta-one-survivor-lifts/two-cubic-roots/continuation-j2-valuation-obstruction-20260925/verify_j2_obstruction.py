#!/usr/bin/env python3
"""Exact local-order checks for the fixed two-root J2 obstruction."""
import sympy as s

x, y, eta = s.symbols('s y eta')
R = (x - 2)**3 * (x - 5)**3
p, w, h = 8, 14, 2
kappa = -4 * eta
A0, B0, G0 = R**4, R**10, R**7
QA = s.div(A0, x**2, x)[0]
A1, B1 = 8 * QA, 20 * R**6 * QA
Z = -4 * eta * (x - s.Rational(7, 2)) / (9 * (x - 2)**2 * (x - 5)**2)
G1 = s.cancel(G0 * Z + s.Rational(w, p) * R**3 * A1)
E1 = s.cancel((w - 1) * s.diff(A0, x) * G1 - p * A0 * s.diff(G1, x)
              + w * s.diff(A1, x) * G0 - (p - 1) * A1 * s.diff(G0, x))
assert s.cancel(E1 / (h * B0) - kappa) == 0

cross = (w - 1) * s.diff(A1, x) * G1 - (p - 1) * A1 * s.diff(G1, x)
for root, qa_value in ((2, 3950000000000), (5, 1640000000000)):
    assert QA.subs(x, root) == qa_value
    local = s.series(cross.subs(x, root + y), y, 0, 10).removeO().expand()
    assert all(local.coeff(y, j) == 0 for j in range(8))
    assert s.factor(local.coeff(y, 8)) != 0
    assert s.series(B1.subs(x, root + y), y, 0, 19).removeO().expand().coeff(y, 18) != 0
print('PASS: exact J1 kappa=-4 eta; cross term has order 8 at both roots')
print('LIMIT: local obstruction concerns only the stated fixed first jet')
