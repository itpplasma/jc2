#!/usr/bin/env python3
"""Reviewer oracle (different code path from check_linking.py / check_cover_h1.py).
(1) Enumerate ALL index-9 sublattices of H_1(T)=Z^2 (Hermite normal form), keep those containing
    M=F(mu~_V)=(2,-3) as a primitive element, containing 3h_1 (o_1=3), with |M.(3h_1)|/9 = 4
    (cone 4 leaf); report ord(h_2) in each survivor.
(2) (1,9) arithmetic: pairings with h~_2=9h_2, and solvability of the retained two-solid-torus system.
(3) Core-cycle obstruction: in S_9, can h be a 9-cycle with c^3 = h^(-beta), gcd(beta,3)=1?
    (fibre degree 9 on a degree-9 piece over the cable space P_2 with core cone 3)."""
from itertools import permutations
from math import gcd
def pair(a, b): return -a[0]*b[1] + a[1]*b[0]          # l_y.l_x = 1 convention
def member(L, v):                                      # L = HNF basis ((a,b),(0,d)) rows
    (a, b), (_, d) = L
    if v[0] % a: return False
    t = v[0]//a; return (v[1] - t*b) % d == 0
def order(L, v): return next(t for t in range(1, 100) if member(L, (t*v[0], t*v[1])))
h1, h2, M = (2, 3), (3, 2), (2, -3)
surv = []
for a in (1, 3, 9):
    d = 9//a
    for b in range(d):
        L = ((a, b), (0, d))
        if not member(L, M): continue
        if any(member(L, (M[0]//p, M[1]//p)) for p in (2, 3, 5, 7) if M[0] % p == 0 and M[1] % p == 0): continue
        if order(L, h1) != 3: continue
        if abs(pair(M, (3*h1[0], 3*h1[1]))) != 9*4: continue
        # primitivity of M inside L: M/k not in L for k>1
        if any(M[0] % k == 0 and M[1] % k == 0 and member(L, (M[0]//k, M[1]//k)) for k in range(2, 10)): continue
        surv.append((L, order(L, h2), all(((y - 3*x) % 9 == 0) == member(L, (x, y)) for x in range(9) for y in range(9))))
print('(1) index-9 lattices compatible with the leaf:', surv)
H2 = (27, 18)
print('(2) mu~_V.h~_2 =', pair(M, H2), '/9 =', pair(M, H2)//9, '; h~_1.h~_2 =', pair((6, 9), H2)//9)
sol = [(x, y) for x in range(-300, 301) for y in range(-300, 301)
       if abs(-2*x + 3*y) == 3 and abs(-3*x - 2*y) == 9]
print('    retained system -2x+3y=+-3, -3x-2y=+-9 integer solutions:', sol)
# (3) h fixed 9-cycle; search c in S_9 with c^3 = h^-beta
h = tuple((i+1) % 9 for i in range(9))
def pw(p, n):
    r = tuple(range(9))
    for _ in range(n): r = tuple(p[r[i]] for i in range(9))
    return r
found = {}
for beta in (1, 2, 4, 5, 7, 8):
    target = pw(h, (-beta) % 9)
    found[beta] = sum(1 for c in permutations(range(9)) if tuple(c[c[c[i]]] for i in range(9)) == target)
print('(3) #c in S_9 with c^3 = h^-beta (h a 9-cycle):', found)
# control of (3): fibre degree 3 in degree 9 (the actual leaf on side 1) is realisable
h3 = tuple((i//3)*3 + ((i % 3)+1) % 3 for i in range(9))
print('    control: h = three 3-cycles, #c with c^3 = h^-2:',
      sum(1 for c in permutations(range(9)) if tuple(c[c[c[i]]] for i in range(9)) == pw(h3, 7)))
