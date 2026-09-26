#!/usr/bin/env python3
"""Source-side cusp conditions beyond the round-1 enumeration (needed once u>0):
(Z) every K-orbit Q other than the unique source point meets the non-retained sheets in
exactly ONE <m,L_c>-orbit (Theorem A: Z-curves disjoint and unibranch);
(B) sum over those Q of (|Q| - m_{i(Q)}) equals mu-1-sum_i m_i (node points have excess 0)."""
from mv import orbits, mul, pw
def zb_ok(d, n, m, U, V, R, G_P):
    notR = set(range(n)) - R; suppm = {x for x in range(n) if m[x] != x}; U1 = notR - suppm
    Lc = mul(pw(U, d), pw(m, -d*(d+1)))
    exc = 0; src = 0
    for Q in orbits([U, V], range(n)):
        nr = [x for x in Q if x in notR]
        if not nr:
            if len(Q) == 1: src += 1; continue
            return False, 'retained non-source orbit'
        if len(orbits([m, Lc], nr)) != 1: return False, 'Z not unibranch or two Z meet'
        exc += len(Q) - (2 if nr[0] in suppm else 1)
    # Z-curves: G_P-orbits on m-cycles of non-retained sheets
    zc = orbits(G_P, sorted(notR)); summ = sum(2 if O[0] in suppm else 1 for O in zc)
    if src != 1: return False, 'n_c'
    if exc != n - 1 - summ: return False, f'budget exc={exc} need={n-1-summ}'
    return True, 'ok'
