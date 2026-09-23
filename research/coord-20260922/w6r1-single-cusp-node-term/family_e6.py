#!/usr/bin/env python3
"""Explicit unbounded family: ONE E6 = T(3,4) cusp, e = 2, N in {1,2} nodes, mu = 4s+1.
Local orbit (0-based on a block {0,1,2,3}): U=(0 1 2), V=(0 1 2 3), M = U V^-1 = (0 3),
image S_4, meridian a transposition (r=1, eps=2, delta=0).  Sheet 0 is the common fixed sheet.
L = prod_{j<s} (a_j b_{j+1})(a'_j b'_{j+1}) * (a_s 0)(a'_s b'_1), block j = {a_j,b_j,b'_j,a'_j}.
Every admissibility line is re-checked by check_global (own BFS + sympy)."""
from search_k1 import check_global, assemble, comp, inv, fix
from math import factorial
U4, V4 = (1, 2, 0, 3), (1, 2, 3, 0)
M4 = comp(U4, inv(V4))
assert M4 == (3, 1, 2, 0)
for s in range(1, 7):
    M, U, V = assemble([(M4, U4, V4)]*s); mu = len(M)
    blk = lambda j: [1 + 4*(j-1) + i for i in range(4)]     # local 0,1,2,3 -> a, b, b', a'
    L = list(range(mu))
    def sw(x, y): L[x], L[y] = y, x
    for j in range(1, s):
        a, b, bp, ap = blk(j); a2, b2, bp2, ap2 = blk(j+1); sw(a, b2); sw(ap, bp2)
    a, b, bp, ap = blk(s); sw(a, 0); sw(ap, blk(1)[2])
    L = tuple(L)
    for N in (1, 2):
        res, info = check_global(3, 4, 2, M, U, V, [L]*N)
        print(f"s={s} N={N} mu={mu} d={len(fix(M))} all_ok={all(res.values())} "
              f"H=S_mu:{info['order'] == factorial(mu)} {info}" + ("" if all(res.values()) else f" FAIL {res}"))
