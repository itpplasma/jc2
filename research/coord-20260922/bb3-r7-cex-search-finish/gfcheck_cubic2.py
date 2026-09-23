"""Fast pure-Python (no sympy) GF(p) cross-check, method B, for the cubic-
shear saturated verdict. Same gcd-multiplicity test as gfcheck.py's
approach but hand-rolled modular polynomial arithmetic for speed."""
import random

p = 100003
random.seed(20260923)

def polymulmod(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            r[i + j] = (r[i + j] + ai * bj) % p
    return r

def polyaddmod(a, b, s=1):
    n = max(len(a), len(b))
    r = [0] * n
    for i in range(len(a)):
        r[i] = a[i]
    for i in range(len(b)):
        r[i] = (r[i] + s * b[i]) % p
    return trim(r)

def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a = a[:-1]
    return a

def polyderiv(a):
    if len(a) <= 1:
        return [0]
    return trim([(i * a[i]) % p for i in range(1, len(a))])

def polydivmod(a, b):
    a = a[:]
    db = len(b) - 1
    lb_inv = pow(b[-1], p - 2, p)
    q = [0] * max(1, len(a) - db)
    while len(a) - 1 >= db and any(x != 0 for x in a):
        da = len(a) - 1
        coef = (a[-1] * lb_inv) % p
        shift = da - db
        q[shift] = coef
        for i in range(len(b)):
            a[shift + i] = (a[shift + i] - coef * b[i]) % p
        a = trim(a)
        if len(a) == 1 and a[0] == 0:
            break
    return q, a

def polygcd(a, b):
    a, b = trim(a[:]), trim(b[:])
    while not (len(b) == 1 and b[0] == 0):
        _, r = polydivmod(a, b)
        a, b = b, trim(r)
    return a

def evalpoly(a, x):
    r = 0
    for c in reversed(a):
        r = (r * x + c) % p
    return r

# Xi as coefficient lists (index = power of t)
SUPPORTS = {
    "S1_cusp_swap":    ([0, 0, 1], [0, 0, 0, 1], [0, 0, 0, 1], [0, 0, 1]),
    "S2_cusp_quartic": ([0, 0, 1], [0, 0, 0, 1], [0, 0, 0, 1], [0, -1 % p, 0, 0, 1]),
    "S3_shift_cusps":  ([0, 0, 1], [0, 1, 0, 1], [0, 1, 1], [0, 0, 0, 1]),
    "S4_deg3_deg4":    ([0, -1 % p, 0, 1], [0, 0, 1], [0, 0, 1], [0, 0, -1 % p, 0, 1]),
}

def build_f(Xi, Yi, bv, g2v, g3v):
    # f = Xi + b*(Yi + g2*Xi^2 + g3*Xi^3)
    Xi2 = polymulmod(Xi, Xi)
    Xi3 = polymulmod(Xi2, Xi)
    inner = polyaddmod(Yi, [ (g2v * c) % p for c in Xi2 ])
    inner = polyaddmod(inner, [ (g3v * c) % p for c in Xi3 ])
    f = polyaddmod(Xi, [ (bv * c) % p for c in inner ])
    return trim(f)

def pure_power_root(fp):
    fp = trim(fp)
    if len(fp) == 1 and fp[0] == 0:
        return False, None
    m = len(fp) - 1
    if m <= 0:
        return False, None
    fpp = polyderiv(fp)
    if len(fpp) == 1 and fpp[0] == 0:
        return (m == 0), None
    g = polygcd(fp, fpp)
    if len(g) - 1 != m - 1:
        return False, None
    if len(g) == 2:
        lc, c0 = g[1], g[0]
        t0 = (-c0 * pow(lc, p - 2, p)) % p
        return True, t0
    return True, None

N = 30000
total_hits = 0
for name, (X1, Y1, X2, Y2) in SUPPORTS.items():
    hits = []
    for _ in range(N):
        bv = random.randrange(1, p)
        g2v = random.randrange(0, p)
        g3v = random.randrange(0, p)
        f1 = build_f(X1, Y1, bv, g2v, g3v)
        f2 = build_f(X2, Y2, bv, g2v, g3v)
        f1p = polyderiv(f1)
        f2p = polyderiv(f2)
        ok1, t01 = pure_power_root(f1p)
        if not ok1 or t01 is None:
            continue
        ok2, t02 = pure_power_root(f2p)
        if not ok2 or t02 is None:
            continue
        a1 = evalpoly(f1, t01)
        a2 = evalpoly(f2, t02)
        if a1 == a2:
            hits.append((bv, g2v, g3v, t01, t02, a1))
    print(f"[{name}] scanned {N} random (b,g2,g3) in GF({p})^3; matched-fibre hits: {len(hits)}")
    if hits:
        print("  sample:", hits[0])
    total_hits += len(hits)
print("TOTAL hits:", total_hits)
