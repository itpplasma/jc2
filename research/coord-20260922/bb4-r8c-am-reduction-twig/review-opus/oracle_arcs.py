"""Reviewer oracle (Opus), independent of check_twig.py: valuations along random ARCS (not 2-variable charts),
several random arcs per divisor stacked, exact Laurent polys (Mbar: truncated power series), dense GF(p) elimination.
Setting: f=x', u=(y'-beta(x'))/(c x'^5), beta(0)=0, deg beta<=4 (WLOG: f^5*gamma absorbed into u).
Arcs: N: x'=a t^4, y'=b t | E3: x'=t, y'=y0 | E2: x'=w, y'=1/t | E1: x'=1/(t w), y'=1/(t^2 w)
      Mbar: x'=1/(tD), y'=1/(t^2 D), D=l0+t w  (Mbar = blow-up of the point w1=y'/x'^2=l0 on E1)."""
import random, sys
p = 1000003; seed = int(sys.argv[1]) if len(sys.argv) > 1 else 11; random.seed(seed)
IM, JM, K, PREC = 16, 6, int(sys.argv[2]) if len(sys.argv) > 2 else 24, 40
R = lambda: random.randrange(1, p); inv = lambda x: pow(x % p, p - 2, p)
b = [0] + [R() for _ in range(4)]; c = R(); l0 = R()
def mul(A, B, top=None):
    C = {}
    for e1, x in A.items():
        for e2, y in B.items():
            e = e1 + e2
            if top is None or e < top: C[e] = (C.get(e, 0) + x * y) % p
    return {e: v for e, v in C.items() if v}
def lin(*terms):
    C = {}
    for s, A in terms:
        for e, v in A.items(): C[e] = (C.get(e, 0) + s * v) % p
    return {e: v for e, v in C.items() if v}
def pw(A, n, top=None):
    Rr = {0: 1}
    for _ in range(n): Rr = mul(Rr, A, top)
    return Rr
def arc(kind):
    """return (f(t), u(t)) as Laurent dicts for a random arc through a generic point of divisor `kind`"""
    if kind == 'N':
        a, bb = R(), R(); x = {4: a}; y = {1: bb}
    elif kind == 'E3': x = {1: 1}; y = {0: R()}
    elif kind == 'E2': x = {0: R()}; y = {-1: 1}
    elif kind == 'E1': w = R(); x = {-1: inv(w)}; y = {-2: inv(w)}
    if kind != 'Mb':
        top = None; xinv5 = pw({-e: inv(v) for e, v in x.items()}, 5)   # x is a monomial on these arcs
        beta = lin(*[(b[k], pw(x, k)) for k in range(1, 5)])
        return x, mul(lin((1, y), (-1, beta)), {e: v * inv(c) % p for e, v in xinv5.items()}), None
    w = R(); il = inv(l0); Dinv = {k: il * pow((-w * il) % p, k, p) % p for k in range(PREC + IM + 5)}
    D = {0: l0, 1: w}; top = PREC
    f = mul({-1: 1}, Dinv, top + IM)                        # 1/(tD)
    u = lin((inv(c), mul({3: 1}, pw(D, 4))), *[((-b[k] * inv(c)) % p, mul({5 - k: 1}, pw(D, 5 - k))) for k in range(1, 5)])
    return f, u, top
mons = [(i, j) for i in range(IM + 1) for j in range(JM + 1)]
def table(kind):
    out = []
    for _ in range(K):
        f, u, top = arc(kind); T = top + IM if top is not None else None
        fp = [pw(f, i, T) for i in range(IM + 1)]; up = [pw(u, j, T) for j in range(JM + 1)]
        out.append([mul(fp[i], up[j], top) for (i, j) in mons])
    return out
TAB = {k: table(k) for k in ('N', 'E3', 'E2', 'E1', 'Mb')}
def conds(kind, below):
    rows = []
    for arcrow in TAB[kind]:
        exps = sorted({e for d in arcrow for e in d if e < below})
        rows += [[d.get(e, 0) for d in arcrow] for e in exps]
    return rows
def nullspace(rows, n):
    M = [r[:] for r in rows]; piv = []; r0 = 0
    for col in range(n):
        pr = next((r for r in range(r0, len(M)) if M[r][col]), None)
        if pr is None: continue
        M[r0], M[pr] = M[pr], M[r0]; iv = inv(M[r0][col]); M[r0] = [v * iv % p for v in M[r0]]
        for r in range(len(M)):
            if r != r0 and M[r][col]:
                fct = M[r][col]; M[r] = [(v - fct * w) % p for v, w in zip(M[r], M[r0])]
        piv.append(col); r0 += 1
    free = [k for k in range(n) if k not in piv]; basis = []
    for fc in free:
        v = [0] * n; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = (-M[i][fc]) % p
        basis.append(v)
    return basis
def val(kind, vec, arcidx=0):
    tot = {}
    for k, s in enumerate(vec):
        if s: tot = lin((1, tot), (s, TAB[kind][arcidx][k]))
    return min(tot) if tot else None
n = len(mons)
# ---------------- tests ----------------
e = lambda i, j: [1 if m == (i, j) else 0 for m in mons]
chk = [(val('N', e(i, j)) == 4*i - 19*j and val('E3', e(i, j)) == i - 5*j and val('E2', e(i, j)) == -j) for (i, j) in mons]
print(f'seed {seed} box i<={IM} j<={JM} ({n} monomials), {K} random arcs per divisor')
print(f'T0 monomial formulas v_N=4i-19j, v_E3=i-5j, v_E2=-j on all monomials: {sum(chk)}/{n} ok;'
      f' v_E1(f)={val("E1", e(1,0))}, ord_Mb(f)={val("Mb", e(1,0))}, ord_Mb(u)={val("Mb", e(0,1))}')
regM = conds('Mb', 0); OY = nullspace(regM, n)
print(f'T1 dim O(Y) in box = {len(OY)}; dim{{span: v_N>=1}} = {len(nullspace(conds("N", 1), n))} (nonvacuity);'
      f' dim{{O(Y): v_N>=0}} = {len(nullspace(regM + conds("N", 0), n))} (Lemma P: 1); dim{{O(Y): v_N>=1}} = {len(nullspace(regM + conds("N", 1), n))} (0)')
bad = 0; nz = 0; zmax = [0, 0, 0]
for trial in range(60):
    sub = [v for v in OY if random.random() < (0.5 if trial % 2 else 0.1)] or [random.choice(OY)]
    S = [0] * n
    for v in sub:
        r = R(); S = [(x + r * y) % p for x, y in zip(S, v)]
    if not any(S[k] for k, (i, j) in enumerate(mons) if (i, j) != (0, 0)): continue
    s1, s2, s3, sN = (-val(k, S) for k in ('E1', 'E2', 'E3', 'N'))
    m0 = val('Mb', S); m0 = PREC if m0 is None else m0
    agree = all(val(k, S, 1) == val(k, S, 0) for k in ('E1', 'E2', 'E3', 'N'))
    degu = max(j for k, (i, j) in enumerate(mons) if S[k])
    z1, z2, z3 = s2 - s1 - m0, s3 - 2*s2 + s1, sN - 4*s3 + s2
    ok = agree and m0 >= 0 and s2 == degu and min(z1, z2, z3) >= 0 and sN >= 3*s3 >= 3*s2 and sN >= 1
    nz += 1; bad += (not ok); zmax = [max(a, bq) for a, bq in zip(zmax, (z1, z2, z3))]
print(f'T2 random nonconstant S in O(Y): {nz} tested, {bad} violations of [s2=deg_u, z_i>=0 from twig relations, sN>=3s3>=3s2, sN>=1];'
      f' max observed (z1,z2,z3) = {tuple(zmax)}')
def J(P, Q):
    out = {}
    for (i, j), x in P.items():
        for (k, l), y in Q.items():
            co = (i * l - j * k) * x * y % p
            if co: out[(i + k - 1, j + l - 1)] = (out.get((i + k - 1, j + l - 1), 0) + co) % p
    return {m: v for m, v in out.items() if v}
def solvable(P, basis):
    """is there Q in span(basis) with J(P,Q) == 1 ?  (affine system via rank comparison)"""
    cols = [J(P, {mons[k]: v[k] for k in range(n) if v[k]}) for v in basis]
    keys = sorted({m for cdict in cols for m in cdict} | {(0, 0)})
    A = [[cdict.get(m, 0) for cdict in cols] for m in keys]; rhs = [1 if m == (0, 0) else 0 for m in keys]
    rk = lambda rows: len(rows[0]) - len(nullspace([list(r) for r in zip(*rows)], len(rows))) if rows and rows[0] else 0
    rA = len(basis) - len(nullspace(A, len(basis))) if basis else 0
    rAb = (len(basis) + 1) - len(nullspace([r + [s] for r, s in zip(A, rhs)], len(basis) + 1))
    return rAb == rA
low = nullspace(regM + conds('N', -18), n)          # h in O(Y) with v_N(h) >= -18
Ps = [{(0, 1): 1}]
for _ in range(2):
    h = [0] * n
    for v in low:
        r = R(); h = [(x + r * y) % p for x, y in zip(h, v)]
    P = {mons[k]: h[k] for k in range(n) if h[k]}; P[(0, 1)] = (P.get((0, 1), 0) + 1) % p; Ps.append(P)
full = [e(i, j) for (i, j) in mons]
for t, P in enumerate(Ps):
    PinOY = val('Mb', [P.get(m, 0) for m in mons]); PinOY = PREC if PinOY is None else PinOY
    print(f'T3 P{t} (in_N P = u, ord_Mb P = {PinOY}, #terms {len(P)}): Q in O(Y)-box with J(P,Q)=1 solvable? {solvable(P, OY)};'
          f'  control, Q in full box (Y dropped): {solvable(P, full)}')
