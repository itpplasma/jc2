"""Independent oracle for T123/actual-gluing packets 01 and 02 (Opus review).
Pure stdlib. Oracles differ from the packets' derivations:
  02: lens-space closure. Glue the cap to the E_inf-side solid torus of an
      extra chain vertex of weight -binf; |H1| of a linear plumbing boundary
      is |det| of its intersection matrix (computed by Bareiss, no
      continuant recurrence). For every binf this equals |alpha - c*binf|
      iff the cap meridian is +-(alpha, -c) in (d, h0).
      Also: Smith form of the cap's own presentation is Z (no torsion).
  01: |H1| of the filled Seifert manifold from the full abelianized
      presentation (generators q1,q2,d_1..d_b,h), by Bareiss determinant,
      versus |A*B*sum u + B*beta1 + A*beta2|.
"""
import itertools, json, random
from math import gcd

def det(M):  # Bareiss fraction-free integer determinant
    M = [r[:] for r in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k]:
                    M[k], M[i] = M[i], M[k]; sign = -sign; break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

def smith_invariants(M):  # invariant factors of integer matrix (rows=relations)
    M = [r[:] for r in M]; m, n = len(M), len(M[0]); inv = []; t = 0
    while t < min(m, n):
        piv = [(abs(M[i][j]), i, j) for i in range(t, m) for j in range(t, n) if M[i][j]]
        if not piv: break
        _, i, j = min(piv); M[t], M[i] = M[i], M[t]
        for r in M: r[t], r[j] = r[j], r[t]
        done = False
        while not done:
            done = True
            for i in range(t + 1, m):
                q = M[i][t] // M[t][t]
                for j in range(t, n): M[i][j] -= q * M[t][j]
                if M[i][t]:
                    done = False; M[t], M[i] = M[i], M[t]
            for j in range(t + 1, n):
                q = M[t][j] // M[t][t]
                for i in range(t, m): M[i][j] -= q * M[i][t]
                if M[t][j]:
                    done = False
                    for r in M: r[t], r[j] = r[j], r[t]
        inv.append(abs(M[t][t])); t += 1
    return inv, n - t  # nonzero invariant factors, free rank

def chain_matrix(ws):  # linear plumbing, self-intersections -w
    n = len(ws)
    return [[(-ws[i] if i == j else (1 if abs(i - j) == 1 else 0)) for j in range(n)] for i in range(n)]

def packet02(b0, tail):
    s = len(tail)
    cont = lambda xs: det([[ (xs[i] if i == j else (-1 if abs(i-j)==1 else 0)) for j in range(len(xs))] for i in range(len(xs))]) if xs else 1
    alpha = cont(tail) if s else 1
    beta = cont(tail[1:]) if s else 0
    c = b0 * alpha - beta
    ok = gcd(alpha, c) == 1
    for binf in range(-3, 7):
        full = abs(det(chain_matrix([binf, b0] + tail)))
        ok &= full == abs(alpha - c * binf)
    # cap presentation: gens d,h0..hs ; relations (2)
    R = []
    n = s + 2
    r = [0] * n; r[0] = 1; r[1] = -b0
    if s: r[2] = 1
    R.append(r)
    for i in range(1, s + 1):
        r = [0] * n; r[i] += 1; r[i + 1] -= tail[i - 1]
        if i < s: r[i + 2] += 1
        R.append(r)
    invs, free = smith_invariants(R)
    ok &= free == 1 and all(x == 1 for x in invs)
    return ok

def packet01(A, B, b1, b2, fills):
    # gens: q1,q2,h,d_1..d_b ; fills: list of (a_j,t_j)
    b = len(fills); n = 3 + b
    R = [[A, 0, b1] + [0] * b, [0, B, b2] + [0] * b, [1, 1, 0] + [1] * b]
    for j, (a, t) in enumerate(fills):
        r = [0, 0, t] + [0] * b; r[3 + j] = a; R.append(r)
    order = abs(det(R))
    u = [(-t if a == -1 else t) for a, t in fills]
    return order == abs(A * B * sum(u) + B * b1 + A * b2)

random.seed(20260922)
n2 = bad2 = 0
for s in range(0, 5):
    for tail in itertools.product(range(2, 6), repeat=s):
        for b0 in range(-2, 6):
            n2 += 1; bad2 += not packet02(b0, list(tail))
n1 = bad1 = 0
for _ in range(4000):
    A, B = random.randint(2, 9), random.randint(2, 9)
    b1 = random.choice([x for x in range(1, A) if gcd(x, A) == 1])
    b2 = random.choice([x for x in range(1, B) if gcd(x, B) == 1])
    fills = [(random.choice([1, -1]), random.randint(-5, 5)) for _ in range(random.randint(1, 4))]
    n1 += 1; bad1 += not packet01(A, B, b1, b2, fills)
# negative control: a nonregular filling (|a|=2) must break the formula somewhere
neg = sum(not packet01(3, 4, 1, 1, [(2, t)]) for t in (1, 3, 5))
print(json.dumps({"packet02_cases": n2, "packet02_fail": bad2,
                  "packet01_cases": n1, "packet01_fail": bad1,
                  "negative_nonregular_detected": neg}, indent=1))
