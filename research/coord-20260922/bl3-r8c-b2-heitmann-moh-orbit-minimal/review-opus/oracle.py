# Reviewer oracle (independent code path from cells.py).
# Part A: chart cells from raw (deg P, deg Q) pairs, compositeness via sympy.factorint.
# Part B: Lemma R moves on genuine Jacobian pairs (random tame automorphisms over Q, and
#         their shears): check R1 (divisible degrees => top forms proportional powers, (T) lowers),
#         R3 (max degree never rises) and termination.
import random, sys
from math import gcd
from sympy import symbols, expand, Poly, factorint, diff, Rational
x, y = symbols('x y')

def composite_not4(G):
    f = factorint(G); return sum(f.values()) >= 2 and G != 4
# A: pairs with degP:degQ = 2:3 exactly, G = gcd
res = {}
for d in range(8, 41, 2):
    cells = []
    for dp in range(2, 2*(2*d+1)+1):
        for dq in range(dp+1, 3*(2*d+1)+1):
            G = gcd(dp, dq)
            if (dp//G, dq//G) != (2, 3) or dp*3 != dq*2: continue
            if G < 16 or G > 2*d+1 or not composite_not4(G): continue
            cells.append((dp, dq))
    res[d] = (cells, [c for c in cells if max(c) > 100])
first = min(d for d in res if res[d][1])
print("A: first d with Moh survivors:", first, res[first][1])
print("A: d=10 pre-Moh", res[10][0], "post", res[10][1])
print("A: d=20 post", res[20][1])
removed = sorted({c for d in res for c in res[d][0] if c not in res[d][1]})
print("A: removed G:", sorted({c[0]//2 for c in removed}))

# B
random.seed(20260923)
def deg(p): return Poly(p, x, y).total_degree()
def top(p):
    P = Poly(p, x, y); D = P.total_degree()
    return sum(c*x**i*y**j for (i, j), c in P.terms() if i+j == D)
def rnd_aut():
    P, Q = x, y
    for _ in range(3):
        k = random.randint(2, 3); c = Rational(random.randint(1, 5), random.randint(1, 3))
        P, Q = expand(P + c*Q**k), Q          # triangular in target
        a, b = random.randint(1, 3), random.randint(1, 3)
        P, Q = expand(a*P + b*Q), expand(b*P + (a+1)*Q)  # linear mix
    return P, Q
bad = 0
for trial in range(6):
    P, Q = rnd_aut()
    if trial % 2: P = expand(P + Q)          # shear control
    J0 = expand(diff(P, x)*diff(Q, y) - diff(P, y)*diff(Q, x))
    assert J0.is_number and J0 != 0
    mx = max(deg(P), deg(Q)); steps = 0
    while deg(P) + deg(Q) > 2:
        if deg(P) > deg(Q): P, Q = Q, P
        a, b = deg(P), deg(Q)
        if b % a:            # automorphism: AMS/JvdK says this cannot happen
            bad += 1; break
        tP, tQ = top(P), top(Q)
        c = Poly(tQ, x, y).coeffs()[0] / Poly(expand(tP**(b//a)), x, y).coeffs()[0]
        assert expand(tQ - c*tP**(b//a)) == 0      # R1: Q_top = c P_top^(b/a)
        Q = expand(Q - c*P**(b//a))
        assert deg(Q) < b and max(deg(P), deg(Q)) <= mx   # R2, R3
        steps += 1
    print(f"B: trial {trial} start max {mx}, steps {steps}, end degs {deg(P)},{deg(Q)}")
print("B: non-divisible stalls on automorphisms:", bad)
sys.exit(0 if bad == 0 else 1)
