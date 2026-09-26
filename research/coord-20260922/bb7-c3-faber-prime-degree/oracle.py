"""bb7 oracle (own code; uses nothing from proof.md beyond the predictions).
O1 mate search over GF(pr): is there Q, deg_u Q<=DU, deg_f Q<=DF, with P_f Q_u - P_u Q_f = 1 ?
   Prediction (Thm C_p): for deg_u P = 5 or 7 a mate exists only for automorphism components
   (A constant, P = g(v)+lam f+c after v=a u+b).  Positive controls must find a mate.
O2 Lemma S on random TAME automorphisms (P,Q) with deg_u P>=2: after reducing Q mod C[P]
   (strip c P^k while deg_u P | deg_u Q), check deg_u P*deg Q~ == deg P*deg_u Q~ and the
   same with deg_f.  (Predicted equal whenever deg_u P>=2 and Q~ not in C[f]... see proof.md.)
Usage: timeout 120 python3 oracle.py [seed]"""
import random, sys
pr = 32003
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = random.Random(seed)
def norm(a): return {k: w % pr for k, w in a.items() if w % pr}
def add(*ps):
    r = {}
    for a in ps:
        for k, w in a.items(): r[k] = (r.get(k, 0) + w) % pr
    return norm(r)
def mul(a, b):
    r = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items(): r[(i+k, j+l)] = (r.get((i+k, j+l), 0) + x*y) % pr
    return norm(r)
def sm(c, a): return norm({k: c*w for k, w in a.items()})
def pw(a, n):
    r = {(0, 0): 1}
    for _ in range(n): r = mul(r, a)
    return r
def d_f(a): return norm({(i-1, j): i*x for (i, j), x in a.items() if i})
def d_u(a): return norm({(i, j-1): j*x for (i, j), x in a.items() if j})
F, U, ONE = {(1, 0): 1}, {(0, 1): 1}, {(0, 0): 1}
def c(k): return {(0, 0): k % pr}
def poly_f(coeffs): return norm({(i, 0): w for i, w in enumerate(coeffs)})
def rpf(deg): return poly_f([rng.randrange(pr) for _ in range(deg)] + [rng.randrange(1, pr)])
def compose_u(g, v):  # g(v) for g dict in (0,j)
    r = {}
    for (i, j), w in g.items(): r = add(r, sm(w, mul(pw(v, j), {(i, 0): 1})))
    return r
def jac(P, Q): return add(mul(d_f(P), d_u(Q)), sm(-1, mul(d_u(P), d_f(Q))))

def has_mate(P, DU, DF):
    Pf, Pu = d_f(P), d_u(P)
    unk = [(i, j) for i in range(DF+1) for j in range(DU+1)]
    rows = {}
    for col, (i, j) in enumerate(unk):
        m = {}
        if j: m = add(m, mul(Pf, {(i, j-1): j}))
        if i: m = add(m, mul(Pu, {(i-1, j): -i}))
        for mon, w in m.items(): rows.setdefault(mon, {})[col] = w
    if (0, 0) not in rows: return False
    n = len(unk)
    mat = [[r.get(k, 0) for k in range(n)] + [1 if mon == (0, 0) else 0] for mon, r in rows.items()]
    pv_r = 0
    for col in range(n):
        pv = next((r for r in range(pv_r, len(mat)) if mat[r][col]), None)
        if pv is None: continue
        mat[pv_r], mat[pv] = mat[pv], mat[pv_r]
        iv = pow(mat[pv_r][col], pr-2, pr)
        mat[pv_r] = [x*iv % pr for x in mat[pv_r]]
        for r in range(len(mat)):
            if r != pv_r and mat[r][col]:
                t = mat[r][col]; mat[r] = [(x - t*y) % pr for x, y in zip(mat[r], mat[pv_r])]
        pv_r += 1
    return all(any(row[:n]) or row[n] == 0 for row in mat)

print("== seed", seed)
cases = []
for d in (5, 7):
    b = rpf(2)
    v = add(U, b)                                   # v = u + b(f), A = 1
    g = {(0, j): rng.randrange(pr) for j in range(2, d)}; g[(0, d)] = 1
    cases.append((d, f"pos d={d}: g(u+b)+3f+1, A=1", add(compose_u(g, v), sm(3, F), ONE), True))
    a = add(F, c(2))                                # v = (f+2)u + b : A=(f+2)^d nonconstant
    cases.append((d, f"neg d={d}: v^{d}+v^2+f, v=(f+2)u+b", add(pw(add(mul(a, U), b), d), pw(add(mul(a, U), b), 2), F), False))
    cases.append((d, f"neg d={d}: A=f^2 non-power, random rest", add({(2, d): 1}, *[mul(rpf(4), {(0, j): 1}) for j in range(d)], F), False))
    cases.append((d, f"neg d={d}: u^{d}+f^2 u+f (A const, p nonconst)", add({(0, d): 1}, {(2, 1): 1}, F), False))
    cases.append((d, f"neg d={d}: u^{d}+f^2 (P_f vanishes on f=0)", add({(0, d): 1}, {(2, 0): 1}), False))
bad = 0
for d, name, P, exp in cases:
    DU, DF = (d + 3, 14) if d == 5 else (d + 1, 10)
    got = has_mate(P, DU, DF)
    bad += got != exp
    print(f"O1 {name}: mate(deg_u<={DU},deg_f<={DF})={got} expect {exp}")

def degs(P):
    return max(i+j for i, j in P), max(j for _, j in P), max(i for i, _ in P)
def tame():  # compose random triangular/linear maps; returns (P,Q) with J = const
    P, Q = F, U
    for _ in range(3):
        k = rng.randrange(2, 4)
        h = {(0, j): rng.randrange(1, pr) for j in range(k + 1)}
        P, Q = Q, add(P, compose_u(h, Q))           # (x,y)->(y, x+h(y)) : J preserved up to sign
        if rng.random() < 0.5:
            s = rng.randrange(1, pr); P, Q = add(P, sm(s, Q)), Q
    # source shear u -> u + f^m (and f -> f + c u with prob 1/2 first) so deg, deg_u, deg_f differ
    def subst(X, fx, ux):
        r = {}
        for (i, j), w in X.items(): r = add(r, sm(w, mul(pw(fx, i), pw(ux, j))))
        return r
    m = rng.randrange(2, 4); ux = add(U, {(m, 0): 1})
    P, Q = subst(P, F, ux), subst(Q, F, ux)
    return P, Q
ok = 0; tried = 0
for t in range(12):
    P, Q = tame()
    J = jac(P, Q)
    assert set(J) <= {(0, 0)} and J, "not Keller"
    d = degs(P)[1]
    if d < 2: continue
    # reduce Q modulo C[P] by u-degree
    while True:
        n = degs(Q)[1] if Q else 0
        if not Q or n % d: break
        A = {(i, 0): w for (i, j), w in P.items() if j == d}; qn = {(i, 0): w for (i, j), w in Q.items() if j == n}
        k = n // d; Ak = pw(A, k)
        ia, ja = max(Ak); iq, jq = max(qn)
        cst = qn[(iq, jq)] * pow(Ak[(ia, ja)], pr - 2, pr) % pr
        Q = add(Q, sm(-cst, pw(P, k)))
    if not Q: continue
    tried += 1
    (DP, dP, fP), (DQ, dQ, fQ) = degs(P), degs(Q)
    good = DP*dQ == DQ*dP and fP*dQ == fQ*dP
    ok += good
    print(f"O2 tame #{t}: (deg,deg_u,deg_f) P={degs(P)} Q~={degs(Q)} proportional={good}")
print(f"O2 summary: {ok}/{tried} proportional;  O1 mismatches: {bad}")
sys.exit(1 if bad or ok != tried else 0)
