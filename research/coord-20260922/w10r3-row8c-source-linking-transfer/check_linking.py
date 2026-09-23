#!/usr/bin/env python3
"""PATH A (linking transfer F_*[g~] = sum lk(g~,K~) F_*[mu~_K~]); integers only, no covering model.
H_1(E) coords (lk K_1, lk K_2); (r1,s1)=(r2,s2)=(2,3), lk(K_1,K_2)=s1 s2=9, [l_x]=(3,0), [l_y]=(0,3).
Cap image on side i: -h_i + (r+s-1) mu_i (w9r3 (S) with l=-h); retained image mu_i.
Leaf V~_1: Seifert solid torus, exceptional core = cap core C~ (cone 4), retained cores regular fibres,
winding 4 with the SAME sign (omega(M,h~)=+4 resp. +1 on the two filling tori)."""
from math import gcd
r, s, lk = 2, 3, 9
h1, h2 = (r*s, lk), (lk, r*s)
cap1 = (-h1[0] + (r+s-1), -h1[1]); cap2 = (-h2[0], -h2[1] + (r+s-1)); mu1, mu2 = (1, 0), (0, 1)
add = lambda *vs: tuple(sum(v[i] for v in vs) for i in range(2)); mul = lambda t, v: (t*v[0], t*v[1])
toT = lambda v: (v[0]//3, v[1]//3) if v[0] % 3 == 0 and v[1] % 3 == 0 else None     # (l_x,l_y) coords
dot = lambda a, b: -a[0]*b[1] + a[1]*b[0]                                            # l_y.l_x = 1
for sign_l in (-1, +1):          # -1: l=-h (derived); +1: sensitivity run with the opposite convention
    c1 = (sign_l*h1[0] + (r+s-1), sign_l*h1[1])
    muV = add(c1, mul(4, mu1), mul(4, mu1))                     # 1*cap core + 4*R1 + 4*R2
    m, fh1 = toT(muV), mul(3, (2, 3))                           # F(h~_1) = o_1 h_1 = 3 h_1 in (l_x,l_y)
    assert abs(dot(m, fh1)) == 9*4                              # |mu~_V . h~_1| = 4 upstairs, degree 9
    lams = []
    for q in range(-8, 9):                                      # h~_1 = 4 lam~ + q mu~_V
        v = (fh1[0] - q*m[0], fh1[1] - q*m[1])
        if gcd(q, 4) == 1 and v[0] % 4 == 0 and v[1] % 4 == 0: lams.append((v[0]//4, v[1]//4))
    lam = lams[0]; det = abs(m[0]*lam[1] - m[1]*lam[0])
    inL = lambda v: any(((v[0]*lam[1] - v[1]*lam[0]) % det == 0, )) and \
        (v[0]*lam[1] - v[1]*lam[0]) % det == 0 and (m[0]*v[1] - m[1]*v[0]) % det == 0
    o = lambda v: next(t for t in range(1, 40) if inL(mul(t, v)))
    print(f'l={"-h" if sign_l < 0 else "+h"}: F(mu~_V)={muV} -> (l_x,l_y) {m}; Lambda=<{m},{lam}> index {det};'
          f' o_1={o((2,3))} o_2={o((3,2))}')
    if sign_l > 0: continue
    # option (1,9): partner piece of degree 9 over P_2, one inner torus n=9, fibre degree 9
    fh2 = mul(9, (3, 2))
    print('  (1,9)-missing: X~ = Seifert(disk; 3, 4) torus-knot exterior needs |mu~_V.h~_2| = 1; got',
          abs(dot(m, fh2))//9)
    muX = toT(mul(3, mu2))                                      # X~ solid torus, retained core winds 3
    print('  (1,9)-retained: X~ solid torus, F(mu_X) =', muX, 'in Lambda:', inL(muX),
          '; mu~_V.mu_X upstairs =', dot(m, muX), '/ 9')
    print('  (3,3): excluded since o_2 =', o((3, 2)), '!= 3')
# second path for (1,9) without linking inside X~: X~ a Seifert solid torus with one cone alpha (retained:
# alpha=3, core of V_2 lift) needs a primitive curve mu_X on T~ with |mu_X.h~_2|=alpha and |mu~_V.mu_X|=1;
# upstairs pairings = downstairs/9.  X~ torus-knot exterior needs |mu~_V.h~_2| = 1.
m = (2, -3); fh2 = (27, 18)
for alpha in (3,):
    sols = [(x, y) for x in range(-200, 201) for y in range(-200, 201)
            if abs(dot((x, y), fh2)) == 9*alpha and abs(dot(m, (x, y))) == 9]
    print(f'  brute force: curves mu_X on T with |mu_X.h~_2|={alpha}, |mu~_V.mu_X|=1 upstairs:', sols)
