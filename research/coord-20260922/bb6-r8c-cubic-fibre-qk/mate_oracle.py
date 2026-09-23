"""Independent behavioural oracle (uses nothing from proof.md): for a given cubic-in-u P in GF(pr)[f,u],
is there Q with deg_u Q <= DU, deg_f Q <= DF and P_f Q_u - P_u Q_f = 1 ?  Linear solve over GF(pr).
Positive controls must report a mate; the theorem predicts none for every P with nonconstant u^3
coefficient (cell shapes N1-N3, near-miss N5) and none for constant A with nonconstant p (N4).
Usage: timeout 120 python3 mate_oracle.py [seed [DU DF]]   (log: seed 1 at 7,30; seed 2 at 10,40)"""
import random, sys
pr = 32003
DU, DF = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (7, 30)
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = random.Random(seed)

def mul(a, b):
    r = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            r[(i+k, j+l)] = (r.get((i+k, j+l), 0) + x*y) % pr
    return {k: w for k, w in r.items() if w}

def add(*ps):
    r = {}
    for a in ps:
        for k, w in a.items():
            r[k] = (r.get(k, 0) + w) % pr
    return {k: w for k, w in r.items() if w}

def pw(a, n):
    r = {(0, 0): 1}
    for _ in range(n):
        r = mul(r, a)
    return r

def d_f(a): return {(i-1, j): i*x % pr for (i, j), x in a.items() if i}
def d_u(a): return {(i, j-1): j*x % pr for (i, j), x in a.items() if j}
F, U, ONE = {(1, 0): 1}, {(0, 1): 1}, {(0, 0): 1}
def c(k): return {(0, 0): k % pr}
def rnd_f(lo, hi): return {(i, 0): rng.randrange(1, pr) for i in range(lo, hi+1)}

def has_mate(P):
    Pf, Pu = d_f(P), d_u(P)
    unk = [(i, j) for i in range(DF+1) for j in range(DU+1)]
    rows = {}
    for col, (i, j) in enumerate(unk):   # J(P, f^i u^j) = Pf*j f^i u^(j-1) - Pu*i f^(i-1) u^j
        m = {}
        if j: m = add(m, mul(Pf, {(i, j-1): j}))
        if i: m = add(m, mul(Pu, {(i-1, j): (-i) % pr}))
        for mon, w in m.items():
            rows.setdefault(mon, {})[col] = w
    n = len(unk)
    mat = [[r.get(k, 0) for k in range(n)] + [1 if mon == (0, 0) else 0] for mon, r in rows.items()]
    if (0, 0) not in rows:
        return False
    # Gaussian elimination mod pr; consistent iff no row [0..0 | nonzero]
    piv_r = 0
    for col in range(n):
        pv = next((r for r in range(piv_r, len(mat)) if mat[r][col]), None)
        if pv is None: continue
        mat[piv_r], mat[pv] = mat[pv], mat[piv_r]
        inv = pow(mat[piv_r][col], pr-2, pr)
        mat[piv_r] = [x*inv % pr for x in mat[piv_r]]
        for r in range(len(mat)):
            if r != piv_r and mat[r][col]:
                fct = mat[r][col]
                mat[r] = [(x - fct*y) % pr for x, y in zip(mat[r], mat[piv_r])]
        piv_r += 1
    return all(any(row[:n]) or row[n] == 0 for row in mat)

cases = []
v1 = add(F, U)
cases.append(("P1 pos (f+u)^3+u", add(pw(v1, 3), U), True))
v2 = add(U, {(2, 0): 1})
cases.append(("P2 pos (u+f^2)^3+2(u+f^2)+5f+1", add(pw(v2, 3), mul(c(2), v2), mul(c(5), F), ONE), True))
# N1/N2: row-8c (1,6,1) cell shape: in_N P = u^2 (N weight 19j-4i <= 38), A=f^6 or f^9 (deg A<=10), random rest
for e3 in (6, 9):
    A = {(i, 3): w for (i, _), w in rnd_f(e3, e3).items()}
    B = {(i, 2): w for (i, _), w in rnd_f(0, 8).items()}
    C = {(i, 1): w for (i, _), w in rnd_f(0, 8).items()}
    D = rnd_f(1, 8)
    cases.append((f"N cell A=c f^{e3}, random B,C,D", add(A, B, C, D), False))
# N3: cell shape with square-root structure: P=(f^2 u + f)^3 + u^2 + f  (A=f^6)
cases.append(("N3 (f^2u+f)^3+u^2+f", add(pw(add({(2, 1): 1}, F), 3), {(0, 2): 1}, F), False))
# N4: A constant, p nonconstant
cases.append(("N4 u^3+(f^2+1)u+f", add({(0, 3): 1}, {(2, 1): 1}, U, F), False))
# N5: critical-point-free near miss with A=f^3: (fu)^3+(fu)+f
fu = {(1, 1): 1}
cases.append(("N5 (fu)^3+f (no critical pts)", add(pw(fu, 3), F), False))
bad = 0
for name, P, expect in cases:
    got = has_mate(P)
    bad += (got != expect)
    print(f"{name:40s} mate(deg_u<={DU},deg_f<={DF}) = {got}  expected {expect}")
print("seed", seed, "ALL AS PREDICTED" if not bad else f"{bad} MISMATCH")
