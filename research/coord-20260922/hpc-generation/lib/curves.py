# curves.py -- deterministic generator of integer polynomial curves t -> (p(t), q(t)); curve id -> (p, q, meta).
# Families (all with p of degree n, q of degree s, 3 <= n <= 8, n < s <= 15, gcd(n, s) = 1 unless noted):
#   nofold    q = int A p' (A of degree s - n, random), coefficient range R      -> generic no-fold (mostly U_{n,s})
#   sparse    as nofold with most coefficients of p and A zero                   -> no-fold, often non-generic
#   cc        two cusps in one fibre: p' = h (t-r1)(t-r2)(t-r3), r3 chosen so that p(r1) = p(r2); q = int A p'
#   cn        cusp + node in one fibre: p = (t-r)^2 prod(t-a_i), q = int A p', q(a1) = q(a2) imposed (linear in A)
#   nn        two nodes in one fibre: p = prod(t-a_i), q = int A p', q(a1) = q(a2), q(a3) = q(a4)
#   trip      triple point: p = prod(t-a_i), q = int A p', q(a1) = q(a2) = q(a3)
#   fold      q random of degree s (q' not divisible by p': folds at the critical points of p)
#   pfold     partial fold: p' = c prod(t - r_i) (integer r_i), q' = A prod_{i in S}(t - r_i): cusps on S, folds off S
# The certificate of the stratum is computed afterwards from the certified monodromy (pieces per critical value).
import random
from math import gcd
from fractions import Fraction as Fr
import sympy as sp

t = sp.Symbol("t")
TYPES = [(n, s) for n in range(3, 9) for s in range(n + 1, 16) if gcd(n, s) == 1]
FAMILIES = ["nofold", "nofold", "nofold", "sparse", "cc", "cn", "nn", "trip", "fold", "pfold"]


def _int_poly(e):
    P = sp.Poly(sp.expand(e), t)
    den = sp.ilcm(*[sp.fraction(sp.nsimplify(c))[1] for c in P.all_coeffs()])
    P = sp.Poly(sp.expand(e * den), t)
    g = sp.igcd(*[int(c) for c in P.all_coeffs()])
    return [int(c) // g for c in reversed(P.all_coeffs())]


def _A(rng, deg, R, lead):
    return lead * t ** deg + sum(rng.randint(-R, R) * t ** i for i in range(deg))


def _q_from(Ap):
    return sp.integrate(sp.expand(Ap), t)


def _solve_A(rng, n, s, R, p, conds):
    """A = sum a_k t^k (k <= s-n, a_{s-n} = s/n-ish fixed 1), conditions q(u) = q(v) for (u, v) in conds, q = int A p'.
    Free coefficients random; a_1..a_k solved (rational; a_0 drops out since p vanishes at the fibre points)."""
    d = s - n; k = len(conds)
    if d < k + 1: return None
    a = sp.symbols(f"a0:{d + 1}")
    A = sum(a[i] * t ** i for i in range(d + 1))
    q = sp.integrate(sp.expand(A * sp.diff(p, t)), t)
    sub = {a[d]: 1, a[0]: rng.randint(-R, R)}
    for i in range(k + 1, d): sub[a[i]] = rng.randint(-R, R)
    eqs = [sp.expand((q.subs(t, u) - q.subs(t, v)).subs(sub)) for u, v in conds]
    sol = sp.solve(eqs, a[1:k + 1], dict=True)
    if not sol or any(a[i] not in sol[0] for i in range(1, k + 1)): return None
    sub.update(sol[0])
    if any(not sp.sympify(sub[a[i]]).is_rational for i in range(1, k + 1)): return None
    return sp.expand(q.subs(sub))


def make(cid, maxtry=40):
    """curve id -> dict(pc, qc, family, n, s, R) or None."""
    rng = random.Random(1000003 * cid + 17)
    for trial in range(maxtry):
        n, s = rng.choice(TYPES)
        fam = rng.choice(FAMILIES)
        R = rng.choice([1, 2, 3, 3, 5, 10])
        try:
            out = _make(rng, fam, n, s, R)
        except (ZeroDivisionError, ValueError, TypeError, IndexError):
            out = None
        if out is None: continue
        p, q = out
        pc, qc = _int_poly(p), _int_poly(q)
        if len(pc) - 1 != n or len(qc) - 1 != s: continue
        return dict(cid=cid, family=fam, n=n, s=s, R=R, pc=pc, qc=qc, trial=trial)
    return None


def _make(rng, fam, n, s, R):
    if fam in ("nofold", "sparse"):
        dens = 1.0 if fam == "nofold" else 0.3
        c = lambda: rng.randint(-R, R) if rng.random() < dens else 0
        p = t ** n + sum(c() * t ** i for i in range(1, n))
        A = sp.Rational(s, n) * t ** (s - n) + sum(c() * t ** i for i in range(s - n))
        return p, _q_from(A * sp.diff(p, t))
    if fam == "cc":
        if n < 4: return None
        r1, r2 = rng.sample(range(-R - 1, R + 2), 2)
        h = _A(rng, n - 4, R, 1)
        r3 = sp.Symbol("r3")
        dp = (t - r1) * (t - r2) * (t - r3) * h
        I = sp.integrate(sp.expand(dp), (t, r1, r2))
        sol = sp.solve(I, r3)
        if not sol or not sol[0].is_rational: return None
        p = sp.integrate(sp.expand(dp.subs(r3, sol[0])), t)
        return p, _q_from(_A(rng, s - n, R, 1) * sp.diff(p, t))
    if fam in ("cn", "nn", "trip"):
        pts = rng.sample(range(-R - 2, R + 3), n)
        if fam == "cn":
            if n < 4: return None
            r = pts[0]; a = pts[1:n - 1]
            p = (t - r) ** 2 * sp.prod([t - ai for ai in a])
            conds = [(a[0], a[1])]
        elif fam == "nn":
            if n < 4: return None
            p = sp.prod([t - ai for ai in pts]); conds = [(pts[0], pts[1]), (pts[2], pts[3])]
        else:
            p = sp.prod([t - ai for ai in pts]); conds = [(pts[0], pts[1]), (pts[0], pts[2])]
        q = _solve_A(rng, n, s, R, sp.expand(p), conds)
        return (sp.expand(p), q) if q is not None else None
    if fam == "fold":
        p = t ** n + sum(rng.randint(-R, R) * t ** i for i in range(1, n))
        q = rng.randint(1, R) * t ** s + sum(rng.randint(-R, R) * t ** i for i in range(1, s))
        return p, q
    if fam == "pfold":
        r = rng.sample(range(-R - 2, R + 3), n - 1)
        S = [ri for ri in r if rng.random() < 0.5]
        if len(S) in (0, n - 1): S = r[:max(1, (n - 1) // 2)]
        dp = sp.prod([t - ri for ri in r]); p = sp.integrate(sp.expand(n * dp), t)
        k = len(S)
        if s - 1 - k < 0: return None
        qd = _A(rng, s - 1 - k, R, 1) * sp.prod([t - ri for ri in S])
        return p, sp.integrate(sp.expand(qd), t)
    return None


# ---------------------------------------------------------------- campaign FF (frame-free defect): v2 families
#   uni   one big unibranch point at t = 0: p = t^a u(t), q = t^b v(t) (u(0) v(0) != 0, 2 <= a < b)
#   e6f   one E6 point (a, b) = (3, 4) + folds: p = t^3 u(t), q = t^4 v(t)  (the one-E6-plus-fold family)
#   a2h   one A_{2h} point (a, b) = (2, 2h+1) + folds/nodes: p = t^2 u(t), q = t^(2h+1) v(t)
#   qh    quasi-homogeneous controls (t^n, t^s) (torus-knot groups; pure-power fibre, Theorem A)
FAMILIES2 = ["uni"] * 6 + ["e6f"] * 6 + ["a2h"] * 4 + ["qh"] + ["fold"] * 2 + ["pfold"] * 2 + \
    ["cc", "cn", "nn", "trip"] + ["nofold"] * 2 + ["sparse"] * 2
TYPES_ALL = [(n, s) for n in range(3, 9) for s in range(n + 1, 16)]


def _unit(rng, deg, R):
    c0 = rng.choice([v for v in range(-R, R + 1) if v != 0])
    return c0 + sum(rng.randint(-R, R) * t ** i for i in range(1, deg)) + rng.choice([v for v in range(-R, R + 1) if v != 0]) * t ** deg \
        if deg > 0 else sp.Integer(c0)


def make2(cid, maxtry=60):
    rng = random.Random(7000003 * cid + 29)
    for trial in range(maxtry):
        fam = rng.choice(FAMILIES2); R = rng.choice([1, 1, 2, 3, 5])
        try:
            if fam in ("uni", "e6f", "a2h", "qh"):
                n, s = rng.choice(TYPES_ALL)
                if fam == "e6f": a, b = 3, 4
                elif fam == "a2h": a, b = 2, rng.choice([3, 5, 7, 9])
                elif fam == "qh": a, b = n, s
                else:
                    a = rng.randint(2, n); b = rng.randint(a + 1, s)
                    if gcd(a, b) != 1: continue
                if not (a <= n and b <= s and a < b): continue
                p = sp.expand(t ** a * _unit(rng, n - a, R)); q = sp.expand(t ** b * _unit(rng, s - b, R))
                out = (p, q)
            else:
                n, s = rng.choice(TYPES)
                out = _make(rng, fam, n, s, R)
        except (ZeroDivisionError, ValueError, TypeError, IndexError):
            out = None
        if out is None: continue
        pc, qc = _int_poly(out[0]), _int_poly(out[1])
        if len(pc) - 1 != n or len(qc) - 1 != s: continue
        return dict(cid=cid, family=fam, n=n, s=s, R=R, pc=pc, qc=qc, trial=trial)
    return None


# campaign FF1 generator: biased to the nonabelian regime found in probes (s = n+1, n+2: generic and special
# strata of adjacent types), the one-E6-plus-fold family at every s, small unibranch families, and 20% unbiased.
def make3(cid, maxtry=80):
    rng = random.Random(9000011 * cid + 3)
    for trial in range(maxtry):
        u = rng.random(); R = rng.choice([1, 1, 2, 2, 3, 5])
        n = rng.randint(3, 8)
        try:
            if u < 0.20:
                m = make2(10 ** 7 + cid * 97 + trial)
                if m: m.update(cid=cid, family="any:" + m["family"]); return m
                continue
            elif u < 0.45:
                fam = "e6f"; n = rng.randint(4, 8); s = rng.randint(n + 1, 15); a, b = 3, 4
            elif u < 0.55:
                fam = "uni"; s = rng.randint(n + 1, min(15, n + 3)); a = rng.randint(2, n); b = rng.randint(a + 1, s)
                if gcd(a, b) != 1: continue
            elif u < 0.60:
                fam = "a2h"; s = rng.randint(n + 1, min(15, n + 3)); a, b = 2, rng.choice([3, 5, 7])
                if b > s: continue
            else:
                fam = rng.choice(["adj-nofold"] * 4 + ["adj-sparse", "adj-cc", "adj-pfold", "adj-fold", "adj-cn"])
                s = n + (1 if rng.random() < 0.7 or n % 2 == 0 else 2)
                if fam == "adj-cn": s = n + 2
                if s > 15: continue
                out = _make(rng, fam[4:], n, s, R)
                if out is None: continue
                pc, qc = _int_poly(out[0]), _int_poly(out[1])
                if len(pc) - 1 != n or len(qc) - 1 != s: continue
                return dict(cid=cid, family=fam, n=n, s=s, R=R, pc=pc, qc=qc, trial=trial)
            if not (a <= n and b <= s): continue
            p = sp.expand(t ** a * _unit(rng, n - a, R)); q = sp.expand(t ** b * _unit(rng, s - b, R))
            pc, qc = _int_poly(p), _int_poly(q)
            if len(pc) - 1 != n or len(qc) - 1 != s: continue
            return dict(cid=cid, family=fam, n=n, s=s, R=R, pc=pc, qc=qc, trial=trial, sing=[a, b])
        except (ZeroDivisionError, ValueError, TypeError, IndexError):
            continue
    return None
