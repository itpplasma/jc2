"""Independent H_1 bookkeeping for w8r3 (k=2 Seifert filling; k=1 E1/E2 solve).
Oracle 1: Smith normal form of the abelianised Seifert presentation of
D(g1,g2)=<c1,c2,h | g1*c1+b1*h, g2*c2+b2*h>, boundary torus basis
(fibre h, section boundary q = c1+c2+c*h), filled along a slope.
Oracle 2: brute-force integer solutions of (E1),(E2) in K' coordinates,
compared with the closed form derived by hand in proof.md s.3."""
from math import gcd
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy import ZZ

def h1_order(rows):  # rows: relations in generators (c1,c2,h); returns |H1| or 0 if infinite
    M = Matrix(rows)
    S = smith_normal_form(M, domain=ZZ)
    d = [abs(S[i, i]) for i in range(min(S.shape))]
    if len(d) < 3 or 0 in d: return 0
    p = 1
    for x in d: p *= x
    return p

bad = 0; n = 0
for g1 in range(2, 7):
    for g2 in range(2, 7):
        for b1 in range(1, g1):
            for b2 in range(1, g2):
                if gcd(b1, g1) != 1 or gcd(b2, g2) != 1: continue
                base = [[g1, 0, b1], [0, g2, b2]]
                # fibre filling: kill h -> order g1*g2 (= |H1(L1 # L2)|)
                o = h1_order(base + [[0, 0, 1]]); n += 1
                if o != g1 * g2: bad += 1
                # slopes alpha = q + j*h (Delta(alpha,h)=1), q = c1+c2
                for j in range(-8, 9):
                    o = h1_order(base + [[1, 1, j]])
                    if o == 1 and gcd(g1, g2) != 1: bad += 1
                # slopes with Delta(alpha,h)=m>=2: alpha = m*q + j*h, gcd(m,j)=1
                for m in range(2, 4):
                    for j in range(-8, 9):
                        if gcd(m, j) != 1: continue
                        if h1_order(base + [[m, m, j]]) == 1: pass  # H1 alone cannot exclude; not asserted
print("oracle1 fibre-filling and gcd checks:", n, "cases, bad =", bad)

# Oracle 2: basis (beta, lambda') on dN(K'), beta.lambda' = 1.
# h = c*beta + d*lambda', m_M = x*beta + y*lambda', |y| = g.
# (E2) rs*x = mu*c ; (E1) c*y - d*x = +-1.  Torus-knot case c=-AB, d=1.
bad2 = 0; hits = 0
for A in range(2, 6):
    for B in range(2, 6):
        if gcd(A, B) != 1: continue
        c, d = -A * B, 1
        for g in range(1, 5):
            for y in (g, -g):
                for x in range(-200, 201):
                    if abs(c * y - d * x) != 1: continue
                    for rs in range(1, 400):
                        if (rs * x) % c: continue
                        mu = rs * x // c
                        if mu <= 0: continue
                        hits += 1
                        sgn = +1 if x == -(A*B*g + 1) else (-1 if x == -(A*B*g - 1) else 0)
                        ok = (y == g and sgn != 0 and (A*B) % 1 == 0
                              and mu * A * B == rs * (A*B*g + sgn) and rs % (A*B) == 0)
                        if not ok: bad2 += 1
print("oracle2 E1/E2 solutions:", hits, "bad =", bad2)
