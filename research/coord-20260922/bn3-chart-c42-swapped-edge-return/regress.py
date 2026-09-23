"""Regression of the swapped-lower-edge pole lemma (m=2, pole omega=(1,-3) value 2).
Input per cell: the IIb corner A_t (P_t=P by GGHV (13)) and A_(t+1), from printed [ALG] chains.
Output: eta=(-a,b), 2a<b, eta weight, normalized swapped start (A,B), p/q from Thm 2.6(2)
alignment on the weight-(b-a) line, integrality of st(F), W' off-face test, q>1."""
from fractions import Fraction as Fr
from math import gcd
cells = [  # name, A_t, A_(t+1), status of the cell
 ("C42 d24", (12, 30), (Fr(16, 3), 10), "target"),
 ("C45 d24", (12, 33), (Fr(11, 3), 8), "excluded Opus IPWS"),
 ("G44 d22", (11, 33), (Fr(19, 4), 8), "excluded Luna IPWS"),
 ("G28 d14 F9", (7, 21), (Fr(11, 7), 2), "reviewed d<=22 table"),
 ("G32 d16 F22", (8, 24), (Fr(7, 2), 6), "reviewed d<=22 table"),
 ("G33 d18 F17", (9, 24), (Fr(11, 3), 8), "reviewed d<=22 table"),
 ("G36 d18 t=1", (9, 24), (Fr(11, 3), 8), "reviewed d<=22 table (t=1 corner)"),
 ("C48a/b t=1 HINT", (12, 33), (Fr(11, 3), 8), "open; t-clause not verified"),
 ("C48e t=1 HINT", (12, 30), (Fr(16, 3), 10), "open; t-clause not verified"),
 ("C48c/d t=0 HINT", (12, 36), (Fr(21, 4), 9), "open; t-clause not verified"),
]
m = 2
for name, At, An, st in cells:
    At = (Fr(At[0]), Fr(At[1])); An = (Fr(An[0]), Fr(An[1]))
    dx, dy = At[0]-An[0], At[1]-An[1]
    r = dy/dx; rho, sig = r.numerator, -r.denominator      # normal (rho,sig) to (dx,dy)
    assert rho*dx+sig*dy == 0
    mlam = An[1]*m; k0 = (An[0]-mlam/m*Fr(-sig, rho))*m
    # swapped: eta=(sig,rho)=(-a,b); face from (0,k0) to (2At[1],2At[0])
    a, b = -sig, rho
    A, B = At[1], At[0]
    wn = b*B-a*A                                           # normalized eta weight
    pq = Fr(b-a)/wn; p, q = pq.numerator, pq.denominator
    j = pq*B; i = pq*A; integral = j.denominator == 1 and i.denominator == 1
    # face points on -a i + b j = m*wn between j=k0 and j=2B (swapped coords (i,j)); omega=i-3j
    hits = [jj for jj in range(int(k0), int(2*B)+1) if (b*jj-m*wn) % a == 0
            and (b*jj-m*wn)//a - 3*jj == 2]
    print(f"{name:16s} eta=(-{a},{b}) 2a<b:{2*a<b} b=3a:{b==3*a} k0={k0} mlam={mlam} "
          f"w_eta={m*wn} (A,B)=({A},{B}) p/q={pq} st(F)=({i},{j}) int:{integral} "
          f"omega=2 on face:{bool(hits)} q>1:{q>1} qm={q*m} -> {'EMPTY' if (q>1 and integral and 2*a<b and not hits) else 'silent'} [{st}]")
