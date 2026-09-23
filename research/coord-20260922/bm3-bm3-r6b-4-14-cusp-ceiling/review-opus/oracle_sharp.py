#!/usr/bin/env python3
"""Sharpness of N=23 (reviewer): exact kernel over Q(sqrt(-62)) of the
rows t^15..t^22 system at the roots of 336b^2+152b+29, c14 on it, and the
level row t^13 (j=1 check) from oracle_deck's deck-at-infinity rows."""
import sympy as sp
exec(open('oracle_deck.py').read().split("if __name__")[0])
w = sp.sqrt(-62)
for bb in [(-19 + 2*w)/84, (-19 - 2*w)/84]:
    assert sp.expand(336*bb**2 + 152*bb + 29) == 0
    M, c = system(1, 23)
    Mb = M.subs(b, bb).applyfunc(sp.expand)
    K = Mb.nullspace(simplify=True)
    print('b =', bb, ' kernel dim', len(K))
    h = K[0]
    c14 = sp.expand((c.subs(b, bb)*h)[0]); print('  c14 numeric =', sp.N(c14, 20), ' has b:', c14.has(b))
    M25, _ = system(1, 25)
    extra = sp.simplify((M25.subs(b, bb)[8:10, :8]*h))
    print('  rows t^23,t^24 on kernel numeric:', [sp.N(x, 20) for x in extra])
    L1 = sp.Matrix([LEV[1][:8]]).subs(b, bb)
    print('  level row t^13 (A_1) on kernel numeric:', sp.N((L1*h)[0], 20))
