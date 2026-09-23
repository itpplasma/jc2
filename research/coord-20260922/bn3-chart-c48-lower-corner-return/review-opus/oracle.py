# Reviewer oracle (fresh, independent of routeA/routeB): exact Fractions, own dict
# polynomials, own bracket, own Gaussian elimination. No sympy.
from fractions import Fraction as Fr
from math import comb
import random, sys
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 7)

def pmul(a, b):
    r = {}
    for (i1, j1), c1 in a.items():
        for (i2, j2), c2 in b.items():
            k = (i1 + i2, j1 + j2); r[k] = r.get(k, 0) + c1 * c2
    return {k: v for k, v in r.items() if v != 0}

def ppow(a, n):
    r = {(Fr(0), 0): Fr(1)}
    for _ in range(n): r = pmul(r, a)
    return r

def univ_to_face(coeffs, rho, k, s=0, swap=False):
    # face x^k * y^s-free: x^k * sum c_n (x y^rho)^n  (orig coords, direction (rho,-1))
    d = {}
    for n, c in enumerate(coeffs):
        if c: d[(Fr(k + n), rho * n)] = Fr(c)
    return d

def upoly_mul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r

def upow(a, n):
    r = [Fr(1)]
    for _ in range(n): r = upoly_mul(r, a)
    return r

def shift_start(face, rho, lam, m):
    # apply y -> y + lam * x^(-1/rho) to the (rho,-1) face in orig coords; return st/m
    out = {}
    for (i, j), c in face.items():
        for r in range(j + 1):  # y^r (lam x^(-1/rho))^(j-r)
            key = (i - Fr(j - r, rho), r)
            out[key] = out.get(key, 0) + c * comb(j, r) * lam ** (j - r)
    out = {k: v for k, v in out.items() if v != 0}
    jmin = min(j for (_, j) in out)
    st = [k for k in out if k[1] == jmin][0]
    en = max(out, key=lambda k: k[1])
    return (st[0] / m, Fr(st[1], m)), (en[0] / m, Fr(en[1], m))

print("(A) behavioural (2.5): shift the IIb face by phi and read A_(t+1)")
while True:
    s1 = [Fr(random.randint(-9, 9)) for _ in range(3)] + [Fr(1)]
    if s1[0] != 0 and sum(s1) != 0: break
print(' random s1 (low->high) =', [str(c) for c in s1], ' s1(0),s1(1) nonzero')
cases = [
  ("C48a", 3, 2, upoly_mul(upow([-1, 1], 16), upow(s1, 2)), 2, (Fr(11, 3), Fr(8))),
  ("C48b", 3, 2, upow([-1, 1], 16), 2, (Fr(11, 3), Fr(8))),
  ("C48c/d", 4, 6, upow([-1, 1], 18), 2, (Fr(21, 4), Fr(9))),
  ("C48e P m=2", 3, 4, upow([-1, 1], 20), 2, (Fr(16, 3), Fr(10))),
  ("C48e Q m=3", 3, 6, upow([-1, 1], 30), 3, (Fr(16, 3), Fr(10))),
]
for name, rho, k, q, m, target in cases:
    face = univ_to_face(q, rho, k)
    st, en = shift_start(face, rho, Fr(1), m)
    print(f" {name}: face x^{k} q(x y^{rho}), deg q={len(q)-1}; en/m={tuple(map(str,en))}; "
          f"new st/m={tuple(map(str,st))}; printed A_(t+1)={tuple(map(str,target))}; match={st==target}")
# C48b alternative: IIb at (4,-1) from A0=(12,36): best possible multiplicity is 18 (single root)
face = univ_to_face(upow([-1, 1], 18), 4, 6)
st, _ = shift_start(face, 4, Fr(1), 2)
print(f" C48b IIb-at-(4,-1) max-multiplicity face gives A1={tuple(map(str,st))} (printed (9,24)): "
      f"so IIb impossible, IIa forced")
# C48b IIa (4,-1) face swapped: endpoints (18,48),(24,72) -> (48,18),(72,24); st = (1,-1)-max
pts = [(48, 18), (72, 24)]
print(f" C48b swapped (-1,4) IIa edge start = {max(pts, key=lambda p: p[0]-p[1])} = (6g,2g) with g=12")

print("(B) auxiliary [F,l]=l in swapped (X,Y), full Laurent weight-(rho-1) ansatz, own solver")
def bracket(a, b):
    r = {}
    for (i1, j1), c1 in a.items():
        for (i2, j2), c2 in b.items():
            c = c1 * c2 * (i1 * j2 - j1 * i2)
            if c:
                k = (i1 + i2 - 1, j1 + j2 - 1); r[k] = r.get(k, 0) + c
    return {k: v for k, v in r.items() if v != 0}

def solve(rows, rhs, n):
    A = [row[:] + [b] for row, b in zip(rows, rhs)]
    piv, r = [], 0
    for c in range(n):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]
        inv = 1 / A[r][c]; A[r] = [v * inv for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                f = A[i][c]; A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
    if any(all(v == 0 for v in row[:n]) and row[n] != 0 for row in A): return None, None
    x = [Fr(0)] * n
    for i, c in enumerate(piv): x[c] = A[i][n]
    return x, n - len(piv)

def aux(name, rho, s, q, J=15, m=2, pole=2):
    l = {}
    for n, c in enumerate(q):
        if c: l[(rho * n, n + s)] = Fr(c)
    mons = [(1 - rho, 0)] + [(rho * (j - 1) + 1, j) for j in range(1, J + 1)]
    for (i, j) in mons: assert -i + rho * j == rho - 1
    cols = [bracket({m: Fr(1)}, l) for m in mons]
    keys = sorted(set(k for c in cols for k in c) | set(l))
    rows = [[c.get(k, Fr(0)) for c in cols] for k in keys]
    x, ker = solve(rows, [l.get(k, Fr(0)) for k in keys], len(mons))
    S = max(l, key=lambda p: p[0] - p[1])
    if x is None:
        print(f" {name}: NO auxiliary (unsolvable)"); return
    supp = [m for m, v in zip(mons, x) if v != 0]
    stF = max(supp, key=lambda p: p[0] - p[1])
    ratio = Fr(stF[1]) / Fr(S[1], m)
    assert Fr(stF[0]) / Fr(S[0], m) == ratio
    print(f" {name}: S={S}, S/m=({Fr(S[0],m)},{Fr(S[1],m)}) m={m}, c0={x[0]}, kernel={ker}, "
          f"st(F)={stF}, ratio={ratio}, q={ratio.denominator}, qm={m*ratio.denominator}, "
          f"qm|pole {pole}? {pole % (m*ratio.denominator) == 0}")

aux("C48a rational pt (t-1)^16(t-1/9)^6", 3, 2, upoly_mul(upow([-1, 1], 16), upow([Fr(-1, 9), 1], 6)))
aux("C48a random s1 (t-1)^16 s1^2", 3, 2, upoly_mul(upow([-1, 1], 16), upow(s1, 2)))
aux("C48b (t-1)^16", 3, 2, upow([-1, 1], 16))
aux("C48c/d Y^6 (X^4Y-1)^18", 4, 6, upow([-1, 1], 18))
aux("C48e P-face Y^4 (X^3Y-1)^20", 3, 4, upow([-1, 1], 20))
aux("C48e Q-face Y^6 (X^3Y-1)^30", 3, 6, upow([-1, 1], 30), J=20, m=3, pole=3)
