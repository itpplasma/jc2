#!/usr/bin/env python3
"""Reviewer brute force for source_lift.md (S): enumerate integer classes
x*h0 + y*d_base with pi_*(h0)=e m, pi_*(d_base)=-h_eta+k m, find the least
L>0 such that some class maps to L*h_C, h_C=h_eta-J m, and express it in
(m_M, lambda) with m_M=h0, lambda=d_base-b*h0. No gcd formula is used to search."""
import math, itertools, random
random.seed(20260923)
bad = 0; n = 0
for _ in range(4000):
    e = random.randint(1, 9); b = random.randint(-4, 6)
    M = random.randint(1, 30); N = random.randint(M + 1, 45)
    J = random.randint(1, 60)
    k = e * b + M + N - 1
    found = None
    for L in range(1, 200):
        # class maps to (-y) h_eta + (e x + k y) m ; need -y=L, e x + k y = -L J
        y = -L
        for x in range(-2000, 2001):
            if e * x + k * y == -L * J:
                found = (L, x, y); break
        if found: break
    L, x, y = found
    mM, lam = x + y * b, y          # x h0 + y (lambda + b h0)
    B = M + N - 1 - J; gam = math.gcd(e, B)
    pred = (B // gam, -(e // gam)); n += 1
    if (mM, lam) != pred or L != e // gam:
        bad += 1; print("MISMATCH", e, b, M, N, J, (mM, lam), pred, L)
print(f"lattice cases={n} mismatches={bad}")
