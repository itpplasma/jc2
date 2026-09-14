#!/usr/bin/env python3
"""Regression of h9-newton-fan-detecting-weight-recon-20260914.md (SymPy only).

Reconnaissance, not a proof. The F-only source test of H9 Theorem 1
(r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md, (2)-(4)) is run
at every exposed weight of the marked corners:

    F = A(v) t^s + lower,   J_(v,t)(F,G) = -C(v) t^(T-1) + lower,        (2)
    L(R) = s Z R' + (s Z' - T Z A'/A) R = C,   Z = monic rad(A),         (3)
    constant C, r = deg Z >= 2:  j = T d/s - r in Z_{>=0}, deg R = j.    (4)

Finite image test: a polynomial solution R has degree in
{deg C - r + 1} union {j} (top coefficient lc(R)(s(deg R + r) - T d)), so
solving (3) on polynomials of degree <= max of that set is exact. The
cokernel dimension reported is dim C[v]/L(C[v]) = r - 1 + dim ker L.
Face strata: a face on an edge with K+1 lattice points, step dj and least
exponent jlow is v^jlow P(v^dj); with t distinct roots of P (all nonzero),
r = dj t + [jlow > 0]; root patterns are the partitions of K into t parts
with symbolic roots beta_i, so every zero stratum of the face is kept.

Part (a), d=4 sheared chart (Opus/Astra notes): F = A^m + E, A the
seven-parameter root form, E the descended remainder basis transported by
the shear; r = t^a, w = t^b v gives (T, C) = (2a+b, a kappa) for a > b,
(a+2b, a kappa v) for a < b, (3a, a kappa (1+v)) for a = b.
Recorded (R1-R6, m = 3 and 5):
R1 generic fan of supp F: one positive edge (3m,3m-1) from (m,3m) to
   (4m-1,0), FAIL for every root stratum (j = (9m-1)/(4m-1) - 3m).
R2 first edges (far vertex with i > m): 36 (m=3) / 105 (m=5); FAIL for
   every root stratum at all of them except the (2,1) ray (m+K, 3m-2K),
   whose t = 1 face v^(3m-2K)(v^2-beta)^K has L(1) = (10m-10K) beta:
   PASS for K != m, FAIL (constants in the kernel, coker 3) for K = m.
R3 Lemma P faces M^m at (3,2),(2,1),(3,1): j = -1/3, 0, 1/2; all FAIL.
R4 marked-corner reachability: cancelling every i > m monomial of A^m by
   descended E forces [e, b, f] = 0; cancelling all but the (2,1) ray
   forces [e, (m-1) a b - f] = 0 and leaves the ray coefficients k >= 2
   free (rank = number of ray points - 1): the K != m blind spots exist
   in the marked corner and have (2,1) as their only positive weight.
R5 all candidate edges (near vertex with i >= m): 213 root-pattern
   systems at m=3 (67 PASS, 146 FAIL); with --full also m=5: 1376 (287 PASS, 1089 FAIL).
R6 the witness polynomials of R2/R3 are as recorded.
Part (b), H5 (2,3) d=6 (R7-R9): global fan of the marked support has four
edges, only (0,1) applicable (PASS, R degree 1, coker 1); at u=0 the
first-edge slope is <= 1/2 so s <= 0 (not applicable); at u=lambda on
the order-27 stratum: 46 far vertices with 3 <= theta <= 4, 72
root-pattern systems; theta = 3 single-orbit faces z^j (z-beta)^(12-j)
PASS for j in {2,4,5,7,8,10,11} and FAIL (72 kappa) for j in {3,6,9};
theta = 4 t=1 faces PASS for j in {5,7,8,9,10}, FAIL (kappa) at j = 6,
all with z^11 coefficient -K beta != 0, incompatible with order 27; on
the decide-23 edge (2,0): t=1 PASS; t=2 patterns (9,1),(8,2),(6,4),(5,5)
have PASS loci (recorded ratio polynomials), (7,3) FAILs for all roots;
t=3: (4,3,3),(4,4,2),(5,3,2),(6,3,1) never pass, (8,1,1),(7,2,1),(6,2,2),
(5,4,1) have zero-dimensional PASS loci (recorded ratio polynomials).
No Groebner basis beyond R4 and the recorded ratio loci; no numerical
roots; every constant symbolic. Default run < 60 s; --full ~ +25 s.
"""
import sys
import time
from fractions import Fraction as Q
from math import gcd, comb, ceil
from collections import defaultdict, Counter
import sympy as sp
from sympy.polys.matrices import DomainMatrix

started = time.monotonic()
DEADLINE = 58.0
v = sp.Symbol("v")
kappa, lam = sp.symbols("kappa lambda")
a_, b_, d_, e_, f_, g_, h_ = sp.symbols("a b d e f g h")
checks = 0
failures = []


def check(ok, label):
    global checks
    checks += 1
    print(("PASS " if ok else "FAIL ") + label)
    if not ok:
        failures.append(label)
    if time.monotonic() - started > DEADLINE:
        print("TIMEOUT: hard deadline exceeded")
        sys.exit(2)


# ---------------------------------------------------------------- algebra
def clean(p):
    return {k: c for k, c in p.items() if c != 0}


def dict_mul(p, q):
    out = defaultdict(lambda: 0)
    for (i1, j1), c1 in p.items():
        for (i2, j2), c2 in q.items():
            out[i1+i2, j1+j2] += c1*c2
    return clean({k: (sp.expand(c) if isinstance(c, sp.Basic) else c) for k, c in out.items()})


def dict_pow(p, n):
    out = {(0, 0): 1}
    for _ in range(n):
        out = dict_mul(out, p)
    return out


def shear(p, sign=1):
    """u = w + sign*r on a coefficient map in (r,u), result in (r,w)."""
    out = defaultdict(lambda: 0)
    for (i, j), c in p.items():
        for l in range(j+1):
            out[i+j-l, l] += c*comb(j, l)*sign**(j-l)
    return clean(dict(out))


def remainder_basis(m):
    """Descended remainder basis in literal (r,u) (Astra note section 2)."""
    depth, total = 3*m-4, 4*m-1
    out = []
    for ell in range(total+1):
        for d in range(min(depth, (total-ell)//2)+1):
            out.append({(ell+d, d): Q(1)})
    for h in range(1, total+1):
        z = (h+1)//2
        for d in range(min(depth-h, (total-h)//2)-z+1):
            out.append({(d+k, h+d+k): Q(comb(z, k)) for k in range(z+1)})
    return out


def root_form():
    return {(1, 3): -1, (1, 2): a_, (0, 2): -1, (2, 1): b_, (1, 1): d_, (0, 1): a_,
            (3, 0): e_, (2, 0): f_, (1, 0): g_, (0, 0): h_}


def rat(c):
    return sp.Rational(c.numerator, c.denominator) if isinstance(c, Q) else c


def upper_right_hull(points):
    pts = sorted(set(points))
    top = max(pts, key=lambda p: (p[1], p[0]))
    right = max(pts, key=lambda p: (p[0], p[1]))
    hull, cur = [top], top
    while cur != right:
        best = None
        for p in pts:
            if p[0] < cur[0] or p == cur or (p[0] == cur[0] and p[1] >= cur[1]):
                continue
            if best is None:
                best = p
                continue
            cross = (best[0]-cur[0])*(p[1]-cur[1]) - (best[1]-cur[1])*(p[0]-cur[0])
            far = (p[0]-cur[0])**2+(p[1]-cur[1])**2 > (best[0]-cur[0])**2+(best[1]-cur[1])**2
            if cross > 0 or (cross == 0 and far):
                best = p
        hull.append(best)
        cur = best
    return hull


def edge_weight(p, q):
    a, b = -(q[1]-p[1]), q[0]-p[0]
    g = gcd(abs(a), abs(b))
    return a//g, b//g


def source_data(a, b):
    if a > b:
        return 2*a+b, a*kappa
    if a < b:
        return a+2*b, a*kappa*v
    return 3*a, a*kappa*(1+v)


def radical_from_roots(jlow, dj, roots):
    Z = v if jlow > 0 else sp.Integer(1)
    for beta in roots:
        Z *= (v**dj - beta)
    return sp.expand(Z)


def operator_L(s, T, A, Z):
    ZAA = sp.cancel(Z*sp.diff(A, v)/A)
    assert sp.denom(sp.together(ZAA)) == 1
    ZAA = sp.expand(ZAA)
    return lambda R: sp.expand(s*Z*sp.diff(R, v) + (s*sp.diff(Z, v) - T*ZAA)*R)


def image_test(s, T, C, A, Z, params):
    r, d = sp.degree(Z, v), sp.degree(A, v)
    degC = sp.degree(sp.expand(C), v)
    cands = [degC - r + 1] if degC - r + 1 >= 0 else []
    jres = sp.Rational(T*d, s) - r
    if jres.is_integer and jres >= 0:
        cands.append(int(jres))
    if not cands:
        return dict(verdict="FAIL", reason="degree", r=r, d=d, jres=jres, N=None,
                    coker=r-1, ker=0, witness=[])
    N = max(cands)
    L = operator_L(s, T, A, Z)
    rho = sp.symbols(f"rho0:{N+1}")
    expr = L(sum(rho[k]*v**k for k in range(N+1))) - C
    rows = sp.Poly(expr, v).all_coeffs()[::-1]
    nrows = N + r
    rows = (rows + [0]*nrows)[:nrows]
    M = sp.Matrix([[sp.expand(row).coeff(rho[k]) for k in range(N+1)] for row in rows])
    Cvec = sp.Matrix([-(sp.expand(row).subs({q: 0 for q in rho})) for row in rows])
    K = sp.QQ.frac_field(*params) if params else sp.QQ
    dM = DomainMatrix.from_Matrix(M).convert_to(K)
    dAug = DomainMatrix.from_Matrix(M.row_join(Cvec)).convert_to(K)
    rk, rka = dM.rank(), dAug.rank()
    witness = []
    if rka > rk:
        null = dM.transpose().nullspace().to_Matrix()
        for k in range(null.rows):
            yC = sp.together(sum(null[k, l]*Cvec[l] for l in range(nrows)))
            num = sp.factor(sp.numer(yC))
            if num != 0:
                witness.append(num)
    return dict(verdict="FAIL" if rka > rk else "PASS", reason="linear algebra", r=r, d=d,
                jres=jres, N=N, coker=nrows-rk, ker=N+1-rk, witness=witness)


def strata_by_integrality(s, T, degC, d, K, dj, jlow):
    out = []
    for t in range(1, K+1):
        r = dj*t + (1 if jlow > 0 else 0)
        jres = sp.Rational(T*d, s) - r
        adm = (degC - r + 1 >= 0) or (jres.is_integer and jres >= 0)
        out.append((t, r, jres, "undecided" if adm else "FAIL"))
    return out


def partitions(n, k, mx=None):
    if mx is None:
        mx = n
    if k == 0:
        if n == 0:
            yield ()
        return
    for first in range(min(n, mx), 0, -1):
        for rest in partitions(n-first, k-1, first):
            yield (first,)+rest


def stratum_test(a, b, s, K, dj, jlow, t, mult, T=None, C=None):
    betas = sp.symbols(f"beta1:{t+1}")
    A = v**jlow
    for be, mu in zip(betas, mult):
        A *= (v**dj - be)**mu
    A = sp.expand(A)
    Z = radical_from_roots(jlow, dj, betas)
    if T is None:
        T, C = source_data(a, b)
    res = image_test(s, T, C, A, Z, [kappa]+list(betas))
    res["betas"] = betas
    res["A"] = A
    return res


# ---------------------------------------------------------------- part (a)
def d4_supports(m):
    Am = dict_pow(root_form(), m)
    basis = [shear(B) for B in remainder_basis(m)]
    E = set()
    for B in basis:
        E |= set(B)
    return Am, basis, E


def edge_lattice(p, q):
    g = gcd(q[0]-p[0], p[1]-q[1])
    return g, (p[1]-q[1])//g, q[1], p[1]      # K, dj, jlow, d


def all_strata_fail(a, b, s, K, dj, jlow, d):
    T, C = source_data(a, b)
    return all(x[3] == "FAIL" for x in
               strata_by_integrality(s, T, sp.degree(sp.expand(C), v), d, K, dj, jlow))


def part_a(m, full):
    Am, basis, E = d4_supports(m)
    pts = set(Am) | E
    top = (m, 3*m)
    # R1: generic fan
    hull = upper_right_hull(pts)
    fan = [(edge_weight(p, q), p, q) for p, q in zip(hull, hull[1:])]
    fan = [x for x in fan if x[0][0] > 0 and x[0][1] > 0]
    ok = fan == [((3*m, 3*m-1), top, (4*m-1, 0))]
    (a, b), p, q = fan[0]
    K, dj, jlow, d = edge_lattice(p, q)
    s = a*p[0]+b*p[1]
    ok = ok and all_strata_fail(a, b, s, K, dj, jlow, d)
    check(ok, f"R1 m={m}: generic fan = {{(3m,3m-1)}} {top}->{q}, FAIL for every root stratum")
    # R2: first edges
    fars = sorted(p for p in pts if p[0] > m)
    fail_all, ray = [], {}
    for q in fars:
        a, b = edge_weight(top, q)
        K, dj, jlow, d = edge_lattice(top, q)
        s = a*m + b*3*m
        if all_strata_fail(a, b, s, K, dj, jlow, d):
            fail_all.append(q)
        else:
            assert (a, b) == (2, 1)
            und = [t for t, r, jr, vd in strata_by_integrality(s, 5, 0, d, K, dj, jlow) if vd == "undecided"]
            assert und == [1]
            res = stratum_test(a, b, s, K, dj, jlow, 1, (K,))
            ray[K] = res
    nfar = {3: 36, 5: 105}[m]
    check(len(fars) == nfar and len(fail_all) == nfar - (3*m)//2, f"R2 m={m}: {len(fars)} first edges, {len(fail_all)} FAIL for every root stratum")
    ok = True
    for K, res in ray.items():
        A, Z = res["A"], radical_from_roots(3*m-2*K, 2, res["betas"])
        L1 = operator_L(5*m, 5, A, Z)(sp.Integer(1))
        ok = ok and sp.expand(L1 - (10*m-10*K)*res["betas"][0]) == 0
        if K == m:
            ok = ok and res["verdict"] == "FAIL" and res["coker"] == 3 and res["ker"] == 1 and res["witness"] == [2*kappa]
        else:
            ok = ok and res["verdict"] == "PASS" and res["coker"] == 2 and res["ker"] == 0
    check(ok and sorted(ray) == list(range(1, (3*m)//2+1)),
          f"R2 m={m}: (2,1) ray K=1..{(3*m)//2}: L(1)=(10m-10K)beta, PASS for K!=m, FAIL at K=m")
    # R3: Lemma P faces
    got = []
    for (a, b), M, par in [((3, 2), -v**3+e_, e_), ((2, 1), -v**3+b_*v, b_), ((3, 1), -v**3+f_, f_)]:
        s = m*(a+3*b)
        T, C = source_data(a, b)
        res = image_test(s, T, C, sp.expand(M**m), sp.expand(-M), [kappa, par])
        got.append((res["jres"], res["verdict"], res["coker"], res["ker"], res["witness"]))
    exp = [(sp.Rational(-1, 3), "FAIL", 2, 0, []), (0, "FAIL", 3, 1, [2*kappa]), (sp.Rational(1, 2), "FAIL", 2, 0, [])]
    check(got == exp, f"R3 m={m}: Lemma P faces j=-1/3,0,1/2 all FAIL, coker 2,3,2")
    # R4: reachability in the marked corner
    def conditions(excl):
        mons = sorted(p for p in pts if p[0] > m and p not in excl)
        M = sp.Matrix([[rat(B.get(p, 0)) for p in mons] for B in basis])
        null = DomainMatrix.from_Matrix(M).convert_to(sp.QQ).nullspace().to_Matrix()
        target = sp.Matrix([Am.get(p, 0) for p in mons])
        conds = [sp.expand((null[k, :]*target)[0]) for k in range(null.rows)]
        return [c for c in conds if c != 0], null.rows
    c1, n1 = conditions(set())
    G1 = list(sp.groebner(c1, e_, b_, f_, a_, d_, g_, h_, order="lex"))
    rayp = [(m+k, 3*m-2*k) for k in range(1, (3*m)//2+1)]
    c2, n2 = conditions(set(rayp))
    G2 = list(sp.groebner(c2, e_, b_, f_, a_, d_, g_, h_, order="lex"))
    check(n1 == 3 and G1 == [e_, b_, f_], f"R4 m={m}: full cancellation of i>m forces [e, b, f] (cokernel 3)")
    check(n2 == 2 and G2 == [e_, (m-1)*a_*b_ - f_], f"R4 m={m}: cancellation off the (2,1) ray forces [e, (m-1)ab-f]")
    off = sorted(p for p in pts if p[0] > m and p not in rayp)
    Moff = sp.Matrix([[rat(B.get(p, 0)) for p in off] for B in basis])
    ker = DomainMatrix.from_Matrix(Moff.T).convert_to(sp.QQ).nullspace().to_Matrix()
    Mray = sp.Matrix([[rat(B.get(p, 0)) for p in rayp] for B in basis])
    rk = DomainMatrix.from_Matrix(ker*Mray).convert_to(sp.QQ).rank()
    check(rk == len(rayp)-1 and rayp[0] not in E,
          f"R4 m={m}: ray coefficients k>=2 free under off-ray cancellation (rank {rk} of {len(rayp)}; k=1 fixed by A^m)")
    # R5: all candidate edges
    if m == 3 or full:
        pairs = [(p, q) for p in pts for q in pts
                 if q[0] > p[0] and q[1] < p[1] and p[0] >= m and (p[0] > m or p == top)]
        verd = Counter()
        nsys = 0
        for p, q in pairs:
            a, b = edge_weight(p, q)
            K, dj, jlow, d = edge_lattice(p, q)
            s = a*p[0]+b*p[1]
            T, C = source_data(a, b)
            for t, r, jr, vd in strata_by_integrality(s, T, sp.degree(sp.expand(C), v), d, K, dj, jlow):
                if vd != "undecided":
                    continue
                for mult in partitions(K, t):
                    nsys += 1
                    res = stratum_test(a, b, s, K, dj, jlow, t, mult)
                    verd[res["verdict"]] += 1
        exp = {3: (372, 213, 67, 146), 5: (3290, 1376, 287, 1089)}[m]
        check((len(pairs), nsys, verd["PASS"], verd["FAIL"]) == exp,
              f"R5 m={m}: {len(pairs)} candidate edges, {nsys} root-pattern systems, {verd['PASS']} PASS / {verd['FAIL']} FAIL (root-dependent)")


# ---------------------------------------------------------------- part (b)
def h5_global_support():
    """H5 (1) for h=2: -6 <= j <= 12, max(0, ceil(j/2)) <= a <= 12 + 2j."""
    return {(a, j) for j in range(-6, 13) for a in range(max(0, ceil(j/2)), 12+2*j+1)}


def full_hull_edges(points):
    pts = sorted(set(points))

    def cross(o, p, q):
        return (p[0]-o[0])*(q[1]-o[1]) - (p[1]-o[1])*(q[0]-o[0])
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull = lower[:-1] + upper[:-1]
    out = []
    for p, q in zip(hull, hull[1:]+hull[:1]):
        al, be = q[1]-p[1], -(q[0]-p[0])
        g = gcd(abs(al), abs(be))
        out.append((al//g, be//g, p, q))
    return out


def pass_locus(res):
    """Dehomogenize beta1 = 1 and describe the common zeros of the witness
    polynomials with all roots nonzero and distinct. Returns
    ('empty' | 'curve' | list of (factor, beta3 expression))."""
    betas = list(res["betas"])
    W = [sp.expand(w.subs(betas[0], 1)/kappa) for w in res["witness"]]
    W = [w for w in W if w != 0]
    rest = betas[1:]
    if not rest:
        return "empty" if any(w.is_number and w != 0 for w in W) else "curve"
    G = sp.groebner(W, *reversed(rest), order="lex", domain=sp.QQ)
    if list(G) == [1]:
        return "empty"
    uni = [g for g in G if g.free_symbols <= {rest[0]}]
    if not uni:
        return "curve"
    good = []
    for fac, _ in sp.factor_list(uni[0])[1]:
        if fac.free_symbols != {rest[0]}:
            continue
        degen = [rest[0], rest[0]-1]
        if len(rest) == 2:
            lin = [g for g in G if rest[1] in g.free_symbols]
            b3 = sp.solve(lin[0], rest[1])
            if len(b3) != 1:
                continue
            b3 = b3[0]
            degen += [sp.numer(sp.together(x)) for x in (b3, b3-1, b3-rest[0])]
        else:
            b3 = None
        if all(sp.degree(sp.gcd(fac, q), rest[0]) == 0 for q in degen):
            good.append((fac, b3))
    return good or "empty"


def part_b():
    pts = h5_global_support()
    edges = full_hull_edges(pts)
    ws = sorted((al, be) for al, be, p, q in edges)
    appl = []
    for al, be, p, q in edges:
        s = max(al*a+be*j for a, j in pts)
        T = al+be
        if s > 0 and T > 0:
            appl.append((al, be, s, T))
    ok = ws == [(-2, 1), (-1, 0), (0, 1), (1, -2)] and appl == [(0, 1, 12, 1)]
    A = sp.expand(v**6*(v-lam)**30)
    res = image_test(12, 1, -kappa, A, sp.expand(v*(v-lam)), [kappa, lam])
    ok = ok and res["verdict"] == "PASS" and res["jres"] == 1 and res["coker"] == 1 and res["ker"] == 0
    # explicit R = A phi / Z with phi = U3 (5)'s remainder (sign of C = -kappa beta)
    R = -kappa*(2*v-3*lam)/(18*lam**2)
    ok = ok and sp.expand(operator_L(12, 1, A, sp.expand(v*(v-lam)))(R) + kappa) == 0
    check(ok, "R7 H5 global fan: 4 edges, only (0,1) applicable; starting weight PASS (R degree 1, coker 1)")
    slope = max(Q(6-max(0, ceil(j/2)), 12-j) for j in range(-6, 12))
    check(slope == Q(1, 2), "R7 H5 local fan at u=0: first-edge slope <= 1/2, s = 12b-6a <= 0, Theorem 1 not applicable")
    rows = []
    for j in range(2, 12):
        for k in ([27] if j == 11 else range(max(0, 4*j-18), 3*j-6+1)):
            th = Q(30-k, 12-j)
            if not (3 <= th <= 4):
                continue
            b, a = th.numerator, th.denominator
            s, T, C = 12*b-30*a, b-a, a*kappa
            g = gcd(12-j, 30-k)
            K, dj, jlow = g, (12-j)//g, j
            systems = []
            for t, r, jr, vd in strata_by_integrality(s, T, 0, 12, K, dj, jlow):
                if vd != "undecided":
                    continue
                for mult in partitions(K, t):
                    res = stratum_test(a, b, s, K, dj, jlow, t, mult, T, C)
                    res["z11"] = sp.Poly(res["A"], v).coeff_monomial(v**11)
                    systems.append((t, mult, res))
            rows.append(((j, k), th, (a, b), K, dj, systems))
    nsys = sum(len(r[5]) for r in rows)
    check(len(rows) == 46 and nsys == 72, f"R8 H5 local fan at lambda, order 27: {len(rows)} far vertices with 3<=theta<=4, {nsys} root-pattern systems")
    single3 = {r[0][0]: r[5][0][2] for r in rows if r[1] == 3}
    ok = all(res["verdict"] == ("FAIL" if j % 3 == 0 else "PASS") for j, res in single3.items())
    ok = ok and all(res["witness"] == [72*kappa] for j, res in single3.items() if j % 3 == 0)
    ok = ok and all(res["coker"] == 1 and res["ker"] == 0 for j, res in single3.items() if j % 3)
    check(ok and sorted(single3) == list(range(2, 12)), "R8 theta=3 t=1 faces z^j(z-beta)^(12-j): PASS for j=2,4,5,7,8,10,11; FAIL (72 kappa) for j=3,6,9")
    single4 = {r[0][0]: (r[5][0][2], r[3]) for r in rows if r[1] == 4}
    ok = sorted(single4) == [5, 6, 7, 8, 9, 10]
    for j, (res, K) in single4.items():
        ok = ok and res["verdict"] == ("FAIL" if j == 6 else "PASS") and sp.expand(res["z11"] + K*res["betas"][0]) == 0
    ok = ok and single4[6][0]["witness"] == [kappa]
    check(ok, "R8 theta=4 t=1 faces: PASS for j=5,7,8,9,10, FAIL (kappa) at j=6; z^11 coefficient -K beta != 0 (order 26, not 27)")
    above = [r for r in rows if 3 < r[1] < 4]
    check(all(not r[5] for r in above) and len(above) == 30, "R8 the 30 far vertices with 3<theta<4 FAIL for every root stratum (integrality)")
    edge20 = [r for r in rows if r[0] == (2, 0)][0][5]
    table = {}
    for t, mult, res in edge20:
        table[mult] = (res["verdict"], res["coker"], pass_locus(res) if res["witness"] else "all")
    exp_empty = {(7, 3), (4, 3, 3), (4, 4, 2), (5, 3, 2), (6, 3, 1)}
    got_empty = {mult for mult, (vd, ck, loc) in table.items() if loc == "empty"}
    ok = got_empty == exp_empty and table[(10,)][0] == "PASS"
    b2 = sp.Symbol("beta2")
    ok = ok and table[(6, 4)][2][0][0] == b2 - 3 and table[(5, 5)][2][0][0] == b2**2 - 4*b2 + 1
    ok = ok and table[(9, 1)][2][0][0] == 5*b2**2 - 12*b2 + 9 and table[(8, 2)][2][0][0] == 2*b2**2 - 5*b2 + 5
    ok = ok and table[(6, 2, 2)][2][0][0] == b2**2 - 3*b2 + 3
    # the order-27 mark: z^11 coefficient -sum m_i beta_i nonzero on every PASS locus
    for t, mult, res in edge20:
        loc = table[mult][2]
        if isinstance(loc, list):
            for fac, b3 in loc:
                z11 = res["z11"].subs(res["betas"][0], 1)
                if b3 is not None:
                    z11 = z11.subs(res["betas"][2], b3)
                z11 = sp.numer(sp.together(z11))
                ok = ok and sp.degree(sp.gcd(sp.Poly(fac, b2), sp.Poly(z11, b2)), b2) == 0
        elif loc == "all":
            ok = ok and sp.expand(res["z11"] + 10*res["betas"][0]) == 0
    check(ok, "R9 decide-23 edge (2,0): PASS loci as recorded, z^11 mark nonzero on them; (7,3),(4,3,3),(4,4,2),(5,3,2),(6,3,1) never pass")
    return table


if __name__ == "__main__":
    full = "--full" in sys.argv
    for m in (3, 5):
        part_a(m, full)
    table = part_b()
    for mult, (vd, ck, loc) in sorted(table.items(), key=lambda x: (len(x[0]), x[0]), reverse=False):
        print(f"   (2,0) pattern {mult}: {vd} coker {ck} pass-locus {loc}")
    print(f"{checks - len(failures)}/{checks} PASS in {time.monotonic()-started:.1f} s")
    sys.exit(1 if failures else 0)
