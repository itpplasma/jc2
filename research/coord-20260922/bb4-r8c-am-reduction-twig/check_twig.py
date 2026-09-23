"""Chart oracle (GF(p)) for the twig monotonicity used in Theorem AM1 (bb4).
Independent of the intersection-number path of NQ s.3: valuations are ord_z in explicit blow-up
charts over (x',y'), with f=x', u=(y'-beta(x'))/(c x'^5), random beta (deg<=4, beta(0)=0), c, l0.
 N : x'=z^4 w, y'=z          E3: x'=z, y'=w
 E1: x'=1/(zw), y'=1/(z^2 w)  Mb: x'=1/(zD), y'=1/(z^2 D), D=l0+zw (unit along z=0)
(T0/T1) Lemma P: no nonzero S in O(Y) (ord_Mb>=0) of bounded bidegree has v_N>=1; v_N>=0 gives constants only.
(T2) random S in O(Y): -v_N >= -3 v_E1 + 7 ord_Mb.
(T3) the checkpoint box (v_E1>=-2, deg_u<=2, v_E3>=-5, v_N>=-19) meets O(Y) with u-coefficient != 0."""
import random, sys
p = 1000003
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
random.seed(seed)
IM, JM = int(sys.argv[2]) if len(sys.argv) > 2 else 12, int(sys.argv[3]) if len(sys.argv) > 3 else 4
b = [0] + [random.randrange(p) for _ in range(4)]
c = random.randrange(1, p); l0 = random.randrange(1, p); ci = pow(c, p - 2, p)
def mul(A, B):
    C = {}
    for (a1, a2), x in A.items():
        for (b1, b2), y in B.items():
            k = (a1 + b1, a2 + b2); C[k] = (C.get(k, 0) + x * y) % p
    return {k: v for k, v in C.items() if v}
def add(A, B, s=1):
    C = dict(A)
    for k, v in B.items(): C[k] = (C.get(k, 0) + s * v) % p
    return {k: v for k, v in C.items() if v}
def pw(A, n):
    R = {(0, 0): 1}
    for _ in range(n): R = mul(R, A)
    return R
def mono(e1, e2, co=1): return {(e1, e2): co % p}
D = {(0, 0): l0, (1, 1): 1}
def u_num_den(ch):
    """return (numerator Laurent dict U) with u = U exactly, D-powers cleared separately for Mb"""
    if ch == 'N':
        num = add(mono(1, 0), {(4*k, k): b[k] for k in range(1, 5)}, -1)
        return mul(num, mono(-20, -5, ci))
    if ch == 'E3':
        num = add(mono(0, 1), {(k, 0): b[k] for k in range(1, 5)}, -1)
        return mul(num, mono(-5, 0, ci))
    if ch == 'E1':
        num = add(mono(-2, -1), {(-k, -k): b[k] for k in range(1, 5)}, -1)
        return mul(num, mono(5, 5, ci))
fx = {'N': mono(4, 1), 'E3': mono(1, 0), 'E1': mono(-1, -1)}
mons = [(i, j) for j in range(JM + 1) for i in range(IM + 1)]
def poly(ch, i, j):
    if ch == 'Mb':   # f^i u^j * D^IM = z^{j-i} D^{j-i+IM} N1^j c^-j, N1 = z^2 D^3 - sum b_k z^{4-k} D^{4-k}
        N1 = mul(mono(2, 0), pw(D, 3))
        for k in range(1, 5): N1 = add(N1, mul(mono(4 - k, 0, b[k]), pw(D, 4 - k)), -1)
        return mul(mul(mono(j - i, 0, pow(ci, j, p)), pw(D, j - i + IM)), pw(N1, j))
    return mul(pw(fx[ch], i), pw(u_num_den(ch), j))
PP = {(ch, t): poly(ch, *t) for ch in ('N', 'E3', 'E1', 'Mb') for t in mons}
def cond(ch, below):
    rows = {}
    for col, t in enumerate(mons):
        for (o, l), v in PP[(ch, t)].items():
            if o < below: rows.setdefault((o, l), {})[col] = v
    return list(rows.values())
def nullspace(rows, n):
    piv = {}; R = []
    for r in rows:
        r = dict(r)
        for pc, pr in piv.items():
            if pc in r:
                f = r[pc]
                for k, v in pr.items(): r[k] = (r.get(k, 0) - f * v) % p
                r = {k: v for k, v in r.items() if v}
        if not r: continue
        pc = min(r); inv = pow(r[pc], p - 2, p); r = {k: v * inv % p for k, v in r.items()}
        for qc in list(piv):
            if pc in piv[qc]:
                f = piv[qc][pc]; q = dict(piv[qc])
                for k, v in r.items(): q[k] = (q.get(k, 0) - f * v) % p
                piv[qc] = {k: v for k, v in q.items() if v}
        piv[pc] = r
    free = [k for k in range(n) if k not in piv]
    basis = []
    for fc in free:
        v = [0] * n; v[fc] = 1
        for pc, r in piv.items(): v[pc] = (-r.get(fc, 0)) % p
        basis.append(v)
    return basis
def val(ch, vec):
    tot = {}
    for k, t in enumerate(mons):
        if vec[k]: tot = add(tot, PP[(ch, t)], vec[k])
    return min(o for (o, l) in tot) - (IM if False else 0) if tot else 10**9
def vMb(vec):
    tot = {}
    for k, t in enumerate(mons):
        if vec[k]: tot = add(tot, PP[('Mb', t)], vec[k])
    return min(o for (o, l) in tot) if tot else 10**9   # D-power is a unit: no shift in z
n = len(mons)
reg = cond('Mb', 0); OY = nullspace(reg, n)
print(f'seed {seed} box i<={IM} j<={JM}: dim span {n}, dim O(Y)-part {len(OY)}')
print(f'T0 nonvacuity: dim{{S in span: v_N>=1}} = {len(nullspace(cond("N", 1), n))}, dim{{S in O(Y): v_N>=0}} = {len(nullspace(reg + cond("N", 0), n))} (Lemma P predicts 1: constants)')
W = nullspace(reg + cond('N', 1), n)
bad = [v for v in W if val('E1', v) < 1]
print(f'T1 dim{{S in O(Y): v_N>=1}} = {len(W)}; min v_E1 on basis = {min((val("E1", v) for v in W), default=None)}; violations {len(bad)}')
Wn = nullspace(reg + cond('N', 1) + cond('E1', 1), n)
print(f'   dim with additionally v_E1>=1 = {len(Wn)} (equal => T1 holds on the whole space)')
viol = 0
for trial in range(40):
    v = [0] * n
    for x in OY:
        r = random.randrange(p)
        v = [(a + r * y) % p for a, y in zip(v, x)]
    if trial % 2: v = [a if random.random() < 0.3 else 0 for a in v]  # sparse: may leave O(Y)
    vN, v1, vM = val('N', v), val('E1', v), vMb(v)
    if vM < 0: continue
    if not (-vN >= -3 * v1 + 7 * vM): viol += 1
print('T2 violations of -v_N >= -3 v_E1 + 7 ord_Mbar on random O(Y) elements:', viol)
cols2 = [{k: 1} for k, (i, j) in enumerate(mons) if j > 2]
V = nullspace(reg + cond('E1', -2) + cond('E3', -5) + cond('N', -19) + cols2, n)
iu = mons.index((0, 1))
print(f'T3 dim(checkpoint box in O(Y)) = {len(V)}; basis vectors with u-coefficient != 0: {sum(1 for v in V if v[iu])}')
import itertools
for trial in range(20):
    v = [0] * n
    for x in V:
        r = random.randrange(p); v = [(a + r * y) % p for a, y in zip(v, x)]
    if v[iu] and val('E1', v) == -2 and val('E3', v) == -5 and val('N', v) == -19: print('   sample (v_E1, v_E3, v_N, ord_Mb) =', val('E1', v), val('E3', v), val('N', v), vMb(v), '(exact checkpoint orders)'); break
