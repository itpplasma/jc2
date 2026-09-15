#!/usr/bin/env python3
"""R8-2: definition-derived residual maximal-rank certificates.

AUTHOR PROOF, not an independent referee report.  No all-d MR claim.
Default: exact d=4; d=5 over both split residues of 30071, with the
flat-prefix lifting theorem in the companion note; inverse-system and
hostile controls.  No repository imports, network, or Groebner bases.
Requires Python 3.10+, SymPy, NumPy.  A POSIX 58-second deadline is enforced.

Frozen targets: CI/prefix lengths d4: 90,70,66; d5: 572,406,359,338.
All multiplication ranks must equal min(source dimension,target dimension).
The d4 artificial last row q1*R11 must FAIL maximal rank despite cutoff 14.
"""
from __future__ import annotations

from functools import lru_cache
import signal
from time import perf_counter

import numpy as np
import sympy as s
from sympy.polys.matrices import DomainMatrix
from sympy.polys.rings import ring

START = perf_counter()
COUNT = 0
PRIME = 30071


def require(label: str, condition: bool) -> None:
    global COUNT
    if not condition:
        raise AssertionError("FAIL: " + label)
    COUNT += 1
    print("PASS: " + label, flush=True)


def deadline(_signum, _frame) -> None:
    raise TimeoutError("58-second checker deadline exceeded; no PASS is claimed")


def build(d: int, rational_root=None, point=None):
    """Construct every row from the ORIGINAL square, retaining c and all zeros.

    point is used only for the explicitly labelled d7 hostile control.
    Otherwise no free coordinate or leading-root embedding is specialized.
    """
    if d < 3:
        raise ValueError("d must be at least three")
    if rational_root is not None:
        K = s.QQ
        lam = K.convert(rational_root)
    else:
        if s.integer_nthroot(3*d, 2)[1]:
            raise ValueError("Split rational leading roots must be run separately")
        K = (s.QQ.algebraic_field(s.sqrt(3*d), s.I) if point is not None
             else s.QQ.algebraic_field(s.sqrt(3*d)))
        lam = K.from_sympy((3 + 2*s.sqrt(3*d))/(12-16*d))
    require(f"d{d}: exact leading equation", (6-8*d)*lam**2-3*lam+K(3)/8 == K.zero)
    rr = ring(",".join([f"q{i}" for i in range(1, d-1)] + ["c"]), K)
    R, vs = rr[0], rr[1:]
    coords = (vs if point is None else
              tuple(R.ground_new(K.from_sympy(s.sympify(v))) for v in point))
    if len(coords) != d-1:
        raise ValueError("Wrong number of point coordinates")
    c = coords[-1]
    L = 4*d+1

    def zero():
        return [R.zero for _ in range(L)]

    def scale(a, v):
        return [x*v for x in a]

    def add(*args):
        return [sum((a[i] for a in args), R.zero) for i in range(L)]

    def mul(a, b):
        out = zero()
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b[:L-i]):
                    if y:
                        out[i+j] += x*y
        return out

    def shift(a, k):
        return [R.zero]*k + a[:L-k]

    def square_error(q, a, b=R.zero, m1=R.zero, m0=R.zero):
        q2 = mul(q, q)
        h = scale(q, c/4)
        h[1] -= b/6
        inner = add(a, scale(q2, -s.Rational(1, 4)), h)
        der = [(i+1)*a[i+1] for i in range(L-1)] + [R.zero]
        out = add(scale(mul(inner, inner), 6),
                  scale(shift(mul(a, der), 1), -4),
                  scale(mul(h, h), -6), scale(shift(q2, 1), b),
                  scale(shift(q, 2), -3*m1))
        out[3] += 6*m0
        return out

    q = zero()
    q[d], q[0] = R.one, c
    for i, qi in enumerate(coords[:-1], 1):
        q[d-i] = qi
    a = zero()
    a[2*d], a[0] = R.ground_new(lam), -c*c/4
    for k in range(2*d-1, 1, -1):
        e0 = square_error(q, a)[2*d+k]
        test = list(a)
        test[k] += 1
        pivot = square_error(q, test)[2*d+k]-e0
        if not (pivot.is_ground and pivot):
            raise AssertionError("Nonunit high-row pivot")
        a[k] = -e0.quo_ground(pivot.get((0,)*len(vs)))
    e0 = square_error(q, a)[2*d+1]
    test = list(a)
    test[1] += 1
    pivot = square_error(q, test, R.one)[2*d+1]-e0
    if not (pivot.is_ground and pivot):
        raise AssertionError("Nonunit b-row pivot")
    b = -e0.quo_ground(pivot.get((0,)*len(vs)))
    a[1] = b
    m1, m0 = -c*a[2]/3, b*a[2]/3
    ee = square_error(q, a, b, m1, m0)

    # A separately expanded oracle; the square expression above is not reused.
    q2 = mul(q, q)
    der = [(i+1)*a[i+1] for i in range(L-1)] + [R.zero]
    expanded = add(scale(mul(a, a), 6), scale(mul(a, q2), -3),
                   scale(mul(q2, q2), s.Rational(3, 8)),
                   scale(mul(a, q), 3*c),
                   scale(mul(q2, q), -3*c/4),
                   scale(shift(mul(a, der), 1), -4),
                   scale(shift(a, 1), -2*b),
                   scale(shift(q2, 1), 3*b/2),
                   scale(shift(q, 2), c*a[2]))
    expanded[3] += 2*b*a[2]
    require(f"d{d}: original square equals independent expanded oracle", ee == expanded)
    require(f"d{d}: EVERY coefficient outside residual window vanishes",
            all(v == 0 for k, v in enumerate(ee) if not 4 <= k <= 2*d))
    rows = {e: ee[4*d-e] for e in range(2*d, 4*d-3)}
    if point is None:
        ws = tuple(range(1, d-1))+(d,)
        require(f"d{d}: all residual weights and b weight from definitions",
                all(sum(i*w for i, w in zip(mon, ws)) == e
                    for e, f in rows.items() for mon in f) and
                all(sum(i*w for i, w in zip(mon, ws)) == 2*d-1 for mon in b))
    return R, vs, rows, b


@lru_cache(None)
def mons(ws: tuple[int, ...], t: int):
    if t < 0:
        return ()
    if not ws:
        return ((),) if t == 0 else ()
    return tuple((i,)+a for i in range(t//ws[0]+1)
                 for a in mons(ws[1:], t-i*ws[0]))


def macaulay(ws, polys, t):
    mm = mons(tuple(ws), t)
    pos = {a: i for i, a in enumerate(mm)}
    rows = []
    for e, f in sorted(polys.items()):
        for a in mons(tuple(ws), t-e):
            rows.append({pos[tuple(x+y for x, y in zip(a, b))]: k
                         for b, k in f.items()})
    K = next(iter(polys.values())).ring.domain
    mat = DomainMatrix({i: r for i, r in enumerate(rows)},
                       (len(rows), len(mm)), K)
    return mm, mat


def series(ws, degrees, N):
    h = [1]+[0]*N
    for w in ws:
        for n in range(w, N+1):
            h[n] += h[n-w]
    for e in degrees:
        for n in range(N, e-1, -1):
            h[n] -= h[n-e]
    return h


def positive_truncation(h):
    end = next((i for i, v in enumerate(h) if v <= 0), len(h))
    return h[:end]+[0]*(len(h)-end)


def next_hf(h, k):
    return [max(v-(h[t-k] if t >= k else 0), 0) for t, v in enumerate(h)]


def contraction(f, dual, K):
    """Polynomial contraction on divided powers (NO factorial coefficients)."""
    out = {}
    for a, k in f.items():
        for b, v in dual.items():
            if all(x <= y for x, y in zip(a, b)):
                e = tuple(y-x for x, y in zip(a, b))
                out[e] = out.get(e, K.zero)+k*v
    return {a: v for a, v in out.items() if v}


def check_d4():
    R, vs, rows, b = build(4)
    K, ws, soc = R.domain, (1, 2, 4), 20
    hs, matrices = {}, {}
    for k in (10, 11, 12):
        polys = {e: f for e, f in rows.items() if e <= k}
        hs[k] = []
        for t in range(soc+5):
            mm, mat = macaulay(ws, polys, t)
            echelon, pivots = mat.rref()
            matrices[k, t] = (mm, mat, echelon)
            hs[k].append(len(mm)-len(pivots))
    require("d4: CI HF including the COMPLETE stopping window 21..24",
            hs[10] == series(ws, range(8, 11), 24))
    require("d4: prefix lengths 90,70,66", [sum(hs[k]) for k in hs] == [90, 70, 66])
    for k in (11, 12):
        require(f"d4: R{k} maximal rank in EVERY weight",
                hs[k] == next_hf(hs[k-1], k))
    require("d4: 66 = 90 - 20 - 4", (sum(hs[10])-sum(hs[11]),
                                             sum(hs[11])-sum(hs[12])) == (20, 4))
    require("d4: full Froberg series", hs[12] ==
            positive_truncation(series(ws, range(8, 13), 24)))
    require("d4: first and full tail quotients BOTH have top weight 14",
            all(max(t for t, h in enumerate(hs[k]) if h) == 14 for k in (11, 12)))
    require("d4: no monomial of weight <=14 belongs to the full I4",
            all(all(len(row) != 1 for row in matrices[12, t][2].to_dod().values())
                for t in range(15)))

    # Exact, finite Macaulay definition of Phi_20, normalized at C^[5].
    mm, mat, _ = matrices[10, soc]
    kernel = mat.nullspace().to_list()
    require("d4: CI inverse top is one-dimensional", len(kernel) == 1)
    v = kernel[0]
    normalizer = v[mm.index((0, 0, 5))]
    require("d4: specified inverse-system normalization is nonzero", bool(normalizer))
    phi = {a: x/normalizer for a, x in zip(mm, v) if x}
    require("d4: original CI rows annihilate Phi_20",
            all(not contraction(rows[e], phi, K) for e in (8, 9, 10)))
    psi = contraction(rows[11], phi, K)
    ranks = []
    for t in range(10):
        cols = [contraction(R.from_dict({a: K.one}), psi, K) for a in mons(ws, t)]
        basis = mons(ws, 9-t)
        pos = {a: i for i, a in enumerate(basis)}
        mat = DomainMatrix({i: {pos[a]: x for a, x in col.items()}
                            for i, col in enumerate(cols)}, (len(cols), len(basis)), K)
        ranks.append(len(mat.rref()[1]))
    require("d4: independent contracted inverse has rank profile 1,1,2,2,4,4,2,2,1,1",
            ranks == [1, 1, 2, 2, 4, 4, 2, 2, 1, 1])
    require("d4: contracted inverse agrees with the actual multiplication maps",
            ranks == [hs[10][t+11]-hs[11][t+11] for t in range(10)])

    # A tailored hostile replacement, not a canonical GGV row.
    artificial = vs[0]*rows[11]
    mm, mat = macaulay(ws, {e: f for e, f in rows.items() if e <= 11}, 12)
    v = [artificial.get(a, K.zero) for a in mm]
    aug = mat.vstack(DomainMatrix([v], (1, len(mm)), K))
    require("hostile tail: q1*R11 acts as zero on the first-tail quotient",
            len(aug.rref()[1]) == len(mat.rref()[1]))
    require("hostile tail: zero map is NOT maximal (dimensions 1 -> 7)",
            hs[11][0] == 1 and hs[11][12] == 7)
    print("d4 exact: R11 rank total 20; R12 rank total 4; full length 66", flush=True)


def gf_rank(rows, n: int) -> int:
    """Dense Gaussian rank over F_30071. int64 products are provably safe."""
    if not rows:
        return 0
    A = np.zeros((len(rows), n), dtype=np.int64)
    for i, row in enumerate(rows):
        for j, v in row.items():
            A[i, j] = v
    h = 0
    for j in range(n):
        nz = np.flatnonzero(A[h:, j])
        if len(nz) == 0:
            continue
        pivot = h+int(nz[0])
        A[[h, pivot], :] = A[[pivot, h], :]
        A[h, j:] = A[h, j:]*pow(int(A[h, j]), -1, PRIME) % PRIME
        factors = A[h+1:, j].copy()
        A[h+1:, j:] = (A[h+1:, j:]-factors[:, None]*A[h, j:]) % PRIME
        h += 1
        if h == len(rows):
            break
    return h


def reduce_coeff(a, w: int) -> int:
    result = 0
    for c in a.to_list():
        den = int(c.denominator) % PRIME
        if den == 0:
            raise ArithmeticError("Bad prime: a coefficient denominator vanishes")
        result = (result*w+int(c.numerator)*pow(den, -1, PRIME)) % PRIME
    return result


def check_d5():
    R, vs, original, b = build(5)
    ws, soc = (1, 2, 3, 5), 35
    roots = [int(v) for v in s.sqrt_mod(15, PRIME, all_roots=True)]
    require("d5: prime and BOTH distinct split residues", s.isprime(PRIME) and len(roots) == 2)
    require("modular oracle: int64 bound", PRIME**2+PRIME < 2**63)
    # Small independent modular-rank calibration against exact finite-field rref.
    sample = [{0: 2, 1: 3, 2: 4}, {0: 4, 1: 6, 2: 8}, {1: 1, 2: 5}]
    dm = DomainMatrix({i: {j: s.GF(PRIME)(v) for j, v in row.items()}
                       for i, row in enumerate(sample)}, (3, 3), s.GF(PRIME))
    require("modular oracle: independent SymPy field-rank calibration",
            gf_rank(sample, 3) == len(dm.rref()[1]) == 2)
    for w in roots:
        rows = {e: {a: reduce_coeff(k, w) for a, k in f.items()}
                for e, f in original.items()}
        hs = {k: [] for k in range(13, 17)}
        for t in range(soc+6):
            mm = mons(ws, t)
            pos = {a: i for i, a in enumerate(mm)}
            mac = []
            for e, f in sorted(rows.items()):
                for a in mons(ws, t-e):
                    mac.append({pos[tuple(x+y for x, y in zip(a, b))]: v
                                for b, v in f.items()})
                if e >= 13:
                    hs[e].append(len(mm)-gf_rank(mac, len(mm)))
        require(f"d5 residue w={w}: CI HF and stopping window 36..40",
                hs[13] == series(ws, range(10, 14), 40))
        for k in (14, 15, 16):
            require(f"d5 residue w={w}: R{k} maximal in EVERY weight",
                    hs[k] == next_hf(hs[k-1], k))
        require(f"d5 residue w={w}: prefix lengths 572,406,359,338",
                [sum(hs[k]) for k in hs] == [572, 406, 359, 338])
        require(f"d5 residue w={w}: full Froberg series",
                hs[16] == positive_truncation(series(ws, range(10, 17), 40)))
        print(f"d5 residue {w}: all weights verified; characteristic-zero conclusion "
              "uses the note's flat-prefix lifting theorem", flush=True)


def check_controls():
    # Keep the genuine d3 exception and distinguish both rational leading roots.
    for lam in (-s.Rational(1, 4), s.Rational(1, 12)):
        R, vs, rows, b = build(3, rational_root=lam)
        axis = [f.evaluate(vs[0], 0) for f in rows.values()]
        require(f"d3 c-axis control, lambda={lam}",
                all(v == 0 for v in axis) if lam < 0 else any(v != 0 for v in axis))
    x, y, u, v = s.symbols("x y u v")
    jac = lambda p, q: s.expand(s.diff(p, x)*s.diff(q, y)-s.diff(p, y)*s.diff(q, x))
    C, D = x*x*y*(y+1)**3, x*y*(y+1)
    require("Abhyankar control: Jacobian(C,D)=C, not a nonzero constant", jac(C, D) == s.expand(C))
    f = x+y*y+x*y
    require("composition control: Jacobian(f^2,f^3)=0", jac(f*f, f**3) == 0)
    for n, k in ((2, 2), (3, 2), (5, 3)):
        P, Q = x+y**n, y+(x+y**n)**k
        inv_y, inv_x = v-u**k, u-(v-u**k)**n
        require(f"automorphism control n={n},k={k}: J=1 and FOUR inverse identities",
                jac(P, Q) == 1 and
                s.expand(inv_x.subs({u: P, v: Q}, simultaneous=True)-x) == 0 and
                s.expand(inv_y.subs({u: P, v: Q}, simultaneous=True)-y) == 0 and
                s.expand(P.subs({x: inv_x, y: inv_y}, simultaneous=True)-u) == 0 and
                s.expand(Q.subs({x: inv_x, y: inv_y}, simultaneous=True)-v) == 0)

    # Refute the inverse-polynomial/Grassmannian surrogate, not actual GGV.
    z = s.Symbol("z")
    Q = (1-z*z)*(1-s.I*z**5)
    quotient, remainder = s.div(1-z**20, Q, z, extension=s.I)
    require("d7 surrogate: Q divides 1-z^20 with quotient degree 13",
            remainder == 0 and s.degree(quotient, z) == 13)
    co = [s.expand(Q).coeff(z, j) for j in range(8)]
    h = [s.S.One]
    for n in range(1, 20):
        h.append(s.expand(-sum(co[j]*h[n-j] for j in range(1, min(7, n)+1))))
    require("d7 surrogate: missing coefficient z^6, c nonzero, h14..h19 zero",
            co[6] == 0 and co[7] != 0 and all(h[n] == 0 for n in range(14, 20)))
    _, _, actual, _ = build(7, point=(0, -1, 0, 0, -s.I, s.I))
    require("d7 surrogate is rejected by the ACTUAL canonical first row", bool(actual[14]))


def check_formal_identities():
    # These finite arithmetic regressions do NOT prove the all-d theorems.
    d = s.Symbol("d", integer=True, positive=True)
    require("symbolic all-d CI exponent identity", s.expand((d-1)*(2*d-1)-d*(2*d-3)) == 1)
    expected = {4: (14, 66), 5: (21, 338), 6: (30, 1709),
                7: (39, 8621), 8: (49, 43133), 9: (61, 215702)}
    for d in range(4, 10):
        N, ws = d*(2*d-3)+d, tuple(range(1, d-1))+(d,)
        ci = series(ws, range(2*d, 3*d-1), N)
        length = s.factorial(3*d-2)/(s.factorial(2*d-1)*d*s.factorial(d-2))
        require(f"formal d{d}: CI degree, length and reciprocity",
                max(i for i, v in enumerate(ci) if v) == d*(2*d-3) and
                sum(ci) == length and ci[:d*(2*d-3)+1] == ci[:d*(2*d-3)+1][::-1])
        full = positive_truncation(series(ws, range(2*d, 4*d-3), N))
        require(f"formal d{d}: controller fingerprint ARITHMETIC ONLY",
                (max(i for i, v in enumerate(full) if v), sum(full)) == expected[d])
        sequential = ci
        for k in range(3*d-1, 4*d-3):
            sequential = next_hf(sequential, k)
        require(f"formal d{d}: sequential/product agreement ARITHMETIC ONLY", sequential == full)


def main() -> None:
    if hasattr(signal, "SIGALRM"):
        signal.signal(signal.SIGALRM, deadline)
        signal.alarm(58)
    check_d4()
    check_d5()
    check_controls()
    check_formal_identities()
    elapsed = perf_counter()-START
    require("runtime strictly below 60 seconds", elapsed < 60)
    if hasattr(signal, "SIGALRM"):
        signal.alarm(0)
    print(f"SUCCESS: {COUNT} checks; {elapsed:.3f} seconds. "
          "AUTHOR PROOF d4/d5; uniform MR not proved.", flush=True)


if __name__ == "__main__":
    main()
