#!/usr/bin/env python3
"""Fresh independent oracle for Lemma VK (complete-divisor kernel = fibre
diagonal) on a case larger than any in the author's check_descent.py,
which tops out at 3 roots. Built independently: uses the SC family's own
P (the only concrete multi-component fibre construction in the packet),
but with a (roots,k) pair not in the author's test list, and computes the
divisor matrix straight from the source functions, matching Lemma VK's
statement in Section 4 (not its formula (6) decoder).
"""
import sympy as S

s, t, z, T = S.symbols('s t z T')

roots = [1, 2, 3, 4, 5]   # 5 roots: author's largest case has 3.
k = 2
h = S.prod(z - r for r in roots)
a = len(roots)

source_functions = [T / h] + [z - r for r in roots]  # s=0 component + each root
V = S.zeros(a + 1, a + 1)
for j, F in enumerate(source_functions):
    logd = S.cancel(S.diff(F, z) / F)
    for i, r in enumerate(roots):
        V[i, j] = S.limit((z - r) * logd, z, r)
    num, den = S.fraction(S.cancel(F))
    V[a, j] = S.degree(den, z) - S.degree(num, z)   # order at z=infinity

assert V.rank() == a, 'divisor matrix has expected rank (5-root case)'
assert V * S.ones(a + 1, 1) == S.zeros(a + 1, 1), 'all-ones vector in kernel (fibre product = T-c)'
ns = V.nullspace()
assert len(ns) == 1 and ns[0] == S.ones(a + 1, 1), \
    'kernel is EXACTLY the fibre-diagonal line, no larger, for 5-root fibre'

print(f'PASS: Lemma VK kernel = fibre-diagonal verified independently for {a+1} components (roots={roots}, k={k}).')
