#!/usr/bin/env python3
"""Independent oracle for the H10 R4 'local continuation' checkpoint
(r3-h10-universal-endgame-gpt-6-astra-pro-20260914-r4-local-continuation.md).
Everything below is computed from definitions (the edge data, the ODE, the
Jacobian), not from the note's formulas.  SymPy only.

O1  Edge data of the H5 primary edge (6,15)->(1,0): slope p/q, D=Lp-Kq,
    deg R = L(p-q)/D, computed from the vertex coordinates.
O2  Residue arithmetic of D R' - C (H'/H) R = const at a root of H of
    multiplicity e, symbolic in e: R must vanish simply, and the exact
    resonance C e = D is impossible for (D,C)=(3,2).
O3  For H = z*prod(z-a_i)^{r_i}, deg 5 nonzero part, every partition with
    <= 3 distinct nonzero roots: direct linear solvability of
    3 H R' - 2 H' R = H over polynomials R of degree <= 4 (root positions
    symbolic, one root normalized to 1 by z-scaling).  Which partitions
    survive the FIRST-source local test alone?
O4  The partition count of the checkpoint (5 into <=3 parts, no part 2,3).
O5  Abhyankar control C=x^2 y (y+1)^3, D=x y (y+1): J(C,D) = C from the
    definition; the top forms are (x y^2)^2, (x y^2)^1 (common power,
    vanishing top bracket), and the source is NOT a constant.
O6  The H9 12.1 angular-contact controls for n=3m-1 and n=4m-1 recomputed
    from the recurrence (m=2,3): the third family's exit equation IS
    soluble at the angular level, so any exclusion of n=3m-1 must come
    from a higher-order recursion that the checkpoint does not exhibit.
"""
import sys, time, itertools
import sympy as sp
from sympy import Rational as Q

t0 = time.time()
z, e, k, c = sp.symbols('z e k c')
results = []
def rec(name, ok, info=''):
    results.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + ('  [' + info + ']' if info else ''))

# ---------- O1: edge data from the vertices ----------
L, K, l_, k_ = 6, 15, 1, 0
p_over_q = Q(K - k_, L - l_)
p, q = p_over_q.p, p_over_q.q
D = L * p - K * q
degR = Q(L * (p - q), D)
rec('O1 edge (6,15)->(1,0): p/q=3, D=3, C=p-q=2, deg R=4',
    (p, q, D, p - q, degR) == (3, 1, 3, 2, 4), f'p={p} q={q} D={D} degR={degR}')
Dv, Cv = D, p - q  # (3,2) = the checkpoint's N_(m,n)(3,2,r) labels

# ---------- O2: residue arithmetic, symbolic multiplicity ----------
# R = c (z-a)^k + ..., H'/H = e/(z-a) + regular.  Lowest term of
# D R' - C (H'/H) R is (D k - C e) c (z-a)^(k-1).
lowest = sp.expand(Dv * k - Cv * e)
# k=0 (R(a)!=0): coefficient -C e c of (z-a)^(-1) must vanish -> impossible (e>=1).
rec('O2a k=0 impossible: residue coefficient -C e != 0 for e>=1',
    lowest.subs(k, 0) == -Cv * e and Cv != 0)
# k>=2: LHS has order >= 1 at a, but RHS is a nonzero constant -> impossible.
# k=1: (D - C e) c_1 = const != 0 requires D != C e.  For (3,2): e = 3/2 not integer.
res_e = sp.solve(sp.Eq(lowest.subs(k, 1), 0), e)
rec('O2b k=1 forced; exact resonance C e = D has no integer e for (3,2)',
    res_e == [Q(3, 2)], f'e={res_e}')

# ---------- O3: direct solvability per partition ----------
def partitions(n, max_parts):
    out = []
    def go(rem, mx, cur):
        if rem == 0:
            if len(cur) <= max_parts: out.append(tuple(cur))
            return
        for pp in range(min(rem, mx), 0, -1):
            go(rem - pp, pp, cur + [pp])
    go(n, n, [])
    return out

def solvability(part):
    """Return (generic_solvable, elimination_ideal_conditions) for
    H = z * prod (z-a_i)^{r_i}, a_1 = 1 (scaling), all a_i distinct nonzero,
    and R polynomial of degree <= 4 with 3 H R' - 2 H' R = H."""
    nroots = len(part)
    a = [sp.Integer(1)] + list(sp.symbols(f'a2:{nroots+1}')) if nroots > 1 else [sp.Integer(1)]
    H = z
    for ai, ri in zip(a, part):
        H *= (z - ai) ** ri
    H = sp.expand(H)
    cs = sp.symbols('c0:5')
    R = sum(ci * z**i for i, ci in enumerate(cs))
    expr = sp.expand(3 * H * sp.diff(R, z) - 2 * sp.diff(H, z) * R - H)
    eqs = sp.Poly(expr, z).all_coeffs()
    params = a[1:]
    # linear system in cs over Q(params)
    M, b = sp.linear_eq_to_matrix(eqs, cs)
    # generic solvability: rank test over the fraction field
    rM = M.rank(simplify=True)
    rMb = M.row_join(b).rank(simplify=True)
    generic = (rM == rMb)
    conds = None
    if not generic and params:
        # eliminate cs: Groebner basis, lex with cs first
        G = sp.groebner(eqs, *cs, *params, order='lex', domain='QQ')
        conds = [g for g in G.exprs if not any(g.has(ci) for ci in cs)]
        # remove the degenerate loci (a_i = 0, a_i = a_j, a_i = 1)
        conds = [sp.factor(g) for g in conds]
    return generic, conds, M.shape, rM

parts = partitions(5, 3)
rec('O3-0 partitions of 5 with <=3 parts', set(parts) == {(5,), (4, 1), (3, 2), (3, 1, 1), (2, 2, 1)}, str(parts))
survivors = {}
for part in parts:
    generic, conds, shape, rM = solvability(part)
    if generic:
        survivors[part] = 'generic'
        info = 'solvable for GENERIC root positions'
    else:
        # is there a nondegenerate special locus?  conds = elimination ideal
        nondeg = []
        for g in (conds or []):
            f = sp.factor_list(g)[1]
            keep = [fac for fac, mult in f if not (fac.is_number or
                    any(sp.simplify(fac - s) == 0 for s in list(sp.symbols('a2:4')) + [ai - 1 for ai in sp.symbols('a2:4')])
                    or any(sp.simplify(fac - (sp.symbols('a2') - sp.symbols('a3'))) == 0 for _ in [0]))]
            nondeg.append(keep)
        survivors[part] = ('special', conds)
        info = f'NOT generically solvable; elimination ideal in roots: {conds}'
    print(f'    partition {part}: {info}')
rec('O3-1 (5) H=z(z-1)^5 admits a polynomial R (two-root face, Lemma 9 / H9 (R4.6))',
    survivors[(5,)] == 'generic')
# explicit R for (5)
Hs = sp.expand(z * (z - 1) ** 5); cs = sp.symbols('c0:5'); R = sum(ci * z**i for i, ci in enumerate(cs))
sol = sp.solve(sp.Poly(sp.expand(3 * Hs * sp.diff(R, z) - 2 * sp.diff(Hs, z) * R - Hs), z).all_coeffs(), cs)
R5 = sp.factor(R.subs(sol))
rec('O3-2 explicit R for (5): simple zeros at 0 and 1, degree 4', sp.degree(R5, z) == 4 and R5.subs(z, 0) == 0 and R5.subs(z, 1) == 0, f'R={R5}')

def explicit_R(H):
    cs = sp.symbols('c0:5'); R = sum(ci * z**i for i, ci in enumerate(cs))
    eqs = sp.Poly(sp.expand(3 * H * sp.diff(R, z) - 2 * sp.diff(H, z) * R - H), z).all_coeffs()
    sol = sp.solve(eqs, cs, dict=True)
    return sp.factor(R.subs(sol[0])) if sol else None
R32 = explicit_R(sp.expand(z * (z - 1)**3 * (z - 3)**2))
rec('O3-3 (3,2) at H=z(z-1)^3(z-3)^2 HAS a polynomial R: the first-source test alone cannot exclude r=2,3',
    R32 is not None and sp.degree(R32, z) == 4, f'R={R32}')
a41 = sp.solve(2 * z**2 - 5 * z + 5, z)[0]
R41 = explicit_R(sp.expand(z * (z - 1)**4 * (z - a41)))
rec('O3-4 (4,1) at 2a^2-5a+5=0 HAS a polynomial R (two nondegenerate complex loci)',
    R41 is not None and sp.degree(R41, z) == 4, f'a={a41}')
R32g = explicit_R(sp.expand(z * (z - 1)**3 * (z - 2)**2))
rec('O3-5 (3,2) at a generic position (a=2) has NO polynomial R', R32g is None)

# ---------- O4: the checkpoint's partition count ----------
allowed = [pp for pp in parts if not any(r in (2, 3) for r in pp)]
rec('O4 removing parts 2,3 leaves exactly (5),(4,1)', set(allowed) == {(5,), (4, 1)}, str(allowed))
# the checkpoint's arithmetic is NOT checkable here: which r forces which (m,n)
# relation is never derived in the note.  Record the H9 (R4.8) exit relations instead:
m, n = sp.symbols('m n', integer=True)
def exit_rel(Lv, Kv):  # H9 (R4.8): n L - (n-m) K = 1
    return sp.solve(sp.Eq(n * Lv - (n - m) * Kv, 1), n)[0]
rec('O4b H9 (R4.8) exits: (3,4)->n=4m-1, (3,5)->2n=5m-1, (2,3)->n=3m-1',
    (exit_rel(3, 4), exit_rel(3, 5), exit_rel(2, 3)) == (4*m - 1, (5*m - 1) / 2, 3*m - 1))
sols = [(Lv, Kv, sp.solve(sp.Eq((m + 1) * Lv - Kv, 1), m)) for Lv in range(1, 4) for Kv in range(0, 6)]
sols = [(Lv, Kv, s) for Lv, Kv, s in sols if s and s[0].is_integer and s[0] >= 2]
print('    INFO O4d: (R4.8) nL-(n-m)K=1 with n=m+1 forces K=nL-1, i.e. (L,K) in {(1,m),(2,2m+1),...}; solutions m>=2 in the box L<=3,K<=5:', sols, '-- none is a vertex of the H9 secondary graph; the checkpoint never says where n=m+1 comes from')

# ---------- O5: Abhyankar control ----------
x, y = sp.symbols('x y')
Cab = x**2 * y * (y + 1)**3; Dab = x * y * (y + 1)
Jab = sp.expand(sp.diff(Cab, x) * sp.diff(Dab, y) - sp.diff(Cab, y) * sp.diff(Dab, x))
rec('O5a Abhyankar: J(C,D) = C (nonconstant source)', sp.expand(Jab - Cab) == 0 and sp.Poly(Jab, x, y).total_degree() == 6)
topC = sp.Poly(Cab, x, y); topD = sp.Poly(Dab, x, y)
tC = sum(cf * x**i * y**j for (i, j), cf in topC.terms() if i + j == 6)
tD = sum(cf * x**i * y**j for (i, j), cf in topD.terms() if i + j == 3)
rec('O5b top forms (x y^2)^2, (x y^2)^1: common power, top bracket zero, gcd(2,1)=1',
    sp.expand(tC - (x * y**2)**2) == 0 and sp.expand(tD - x * y**2) == 0 and sp.expand(sp.diff(tC, x) * sp.diff(tD, y) - sp.diff(tC, y) * sp.diff(tD, x)) == 0)
# the checkpoint's ODE needs a CONSTANT source: with J = C the analogue of (N2) is not available
rec('O5c the constant-source hypothesis kappa != 0 excludes the Abhyankar pair (J has 4 monomials, no constant term)',
    Jab.subs({x: 0, y: 0}) == 0 and len(sp.Poly(Jab, x, y).terms()) == 4)

# ---------- O6: H9 12.1 angular-contact controls for the three families ----------
def contact_control(mv, d):
    nv = d * mv - 1; a = nv - mv
    qd = {d: sp.Integer(1)}
    for j in range(d, 0, -1):
        qd[j - 1] = -qd[j] * (mv * j - 1) / (mv * (d - j + 1))
    X = z**a
    P = X - 1; Qp = sum(qd[j] * X**j for j in range(d + 1))
    f = z * P; g = z * Qp
    br = sp.expand(mv * f * sp.diff(g, z) - nv * sp.diff(f, z) * g)
    return br, a * qd[0], nv
for mv, d in [(2, 3), (3, 3), (2, 4), (3, 4)]:
    br, q0a, nv = contact_control(mv, d)
    rec(f'O6 H9 12.1 control m={mv}, n={nv} (family n={d}m-1): m f g\' - n f\' g = a q0 z, q0 != 0',
        sp.expand(br - q0a * z) == 0 and q0a != 0, f'a*q0={q0a}')

npass = sum(1 for _, ok in results if ok); nfail = len(results) - npass
print(f'\n{npass} PASS, {nfail} FAIL in {time.time() - t0:.1f} s (SymPy {sp.__version__})')
sys.exit(0 if nfail == 0 else 1)
