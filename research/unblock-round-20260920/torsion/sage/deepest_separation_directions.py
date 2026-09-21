#!/usr/bin/env python3
"""Exact computation of the conjugate-separation direction space V_inf and
V = V_inf ∩ I (Astra, C/infinity-separation-conductor-20260921.md, definitions
(1)-(3)) and of the C/298 literal protected space W for deepest special-
infinity members q = Pol_{>=1}(Qt(p^{1/r})) (torsion/42 normal form).

All arithmetic is exact: truncated power series over Q (fractions), and the
finite local-algebra conditions at the Galois orbit of a bad parameter t0
are computed in K = Q[theta]/(h(theta)), h an irreducible factor of
gcd(p', q'), then split into rational conditions coordinate-wise.
Only unibranch bad points (ordinary nodes impose no condition) are handled;
a multibranch bad point is reported and the case is skipped.

Usage: python3 deepest_separation_directions.py [case ...]   (see CASES)
Consumer: torsion/48 section 5.  Author: Fable/Claude, 21 Sep 2026.
"""
import sys
from fractions import Fraction as Fr
from itertools import product
import sympy
from sympy import symbols, Poly, gcd, diff, factor_list, QQ

T = symbols('t')

# ------------------------------------------------------------ Q power series
def ps_mul(a, b, M):
    c = [Fr(0)] * (M + 1)
    for i, ai in enumerate(a):
        if ai == 0: continue
        for j in range(0, M + 1 - i):
            c[i + j] += ai * b[j]
    return c

def ps_inv(a, M):
    assert a[0] != 0
    b = [Fr(0)] * (M + 1); b[0] = 1 / a[0]
    for k in range(1, M + 1):
        b[k] = -sum(a[i] * b[k - i] for i in range(1, k + 1)) / a[0]
    return b

def ps_pow_frac(f, alpha, M):
    """f^alpha for f[0]=1 (J.C.P. Miller recurrence)."""
    g = [Fr(0)] * (M + 1); g[0] = Fr(1)
    for k in range(1, M + 1):
        g[k] = sum((alpha * i - (k - i)) * f[i] * g[k - i] for i in range(1, k + 1)) / k
    return g

def poly_coeffs(p):
    P = Poly(p, T); n = P.degree()
    return [Fr(int(P.coeff_monomial(T**k).p), int(P.coeff_monomial(T**k).q)) for k in range(n + 1)], n

# ------------------------------------------------------------ deepest member
def deepest_member(p, r, Qt, M=60):
    """q = Pol_{>=1}(Qt(w)), w=p^{1/r}, Qt dict {j: coeff}; returns sympy poly."""
    pc, n = poly_coeffs(p); mp = n // r
    f = [Fr(0)] * (M + 1)          # p(1/v) v^n = 1 + a(v): f[i] = coefficient of v^i = p_{n-i}
    for i in range(min(n, M) + 1): f[i] = pc[n - i]
    q = {}
    for j, cj in Qt.items():
        g = ps_pow_frac(f, Fr(j, r), M)
        for i, gi in enumerate(g):
            k = mp * j - i
            if k >= 1 and gi != 0:
                q[k] = q.get(k, Fr(0)) + Fr(cj) * gi
    return sum(sympy.Rational(c.numerator, c.denominator) * T**k for k, c in q.items() if c != 0)

# ------------------------------------------------------------ inverse branch
def inverse_branch(pc, n, M):
    """y(u) with p(y/u) u^n = 1, y(0)=1, as list of length M+1 (power series in u)."""
    def P_eval(y):
        # sum_k p_k y^k u^{n-k}
        tot = [Fr(0)] * (M + 1); ypow = [Fr(1)] + [Fr(0)] * M
        pows = [ypow]
        for k in range(1, n + 1):
            pows.append(ps_mul(pows[-1], y, M))
        for k in range(n + 1):
            if pc[k] == 0: continue
            sh = n - k
            for i in range(0, M + 1 - sh):
                tot[i + sh] += pc[k] * pows[k][i]
        tot[0] -= 1
        # derivative in y: sum_k k p_k y^{k-1} u^{n-k}
        der = [Fr(0)] * (M + 1)
        for k in range(1, n + 1):
            if pc[k] == 0: continue
            sh = n - k
            for i in range(0, M + 1 - sh):
                der[i + sh] += k * pc[k] * pows[k - 1][i]
        return tot, der
    y = [Fr(1)] + [Fr(0)] * M
    for _ in range(12):
        F, Fy = P_eval(y)
        corr = ps_mul(F, ps_inv(Fy, M), M)
        if all(c == 0 for c in corr): break
        y = [y[i] - corr[i] for i in range(M + 1)]
    F, _ = P_eval(y)
    assert all(c == 0 for c in F), "inverse branch did not converge"
    return y

def laurent_basis(pc, n, s, M):
    """For i<s: dict k -> [z^k] (t^i)(tau(z)), exact for k >= i - M."""
    y = inverse_branch(pc, n, M)
    out = []; ypow = [Fr(1)] + [Fr(0)] * M
    for i in range(s):
        d = {i - l: c for l, c in enumerate(ypow) if c != 0}
        out.append(d)
        ypow = ps_mul(ypow, y, M)
    return out

# ------------------------------------------------------------ number field K
class NF:
    """K = Q[theta]/(h), h monic irreducible given by coefficient list (low->high)."""
    def __init__(self, h):
        self.h = [Fr(c) for c in h]; self.d = len(h) - 1
        assert self.h[-1] == 1
    def red(self, a):
        a = list(a) + [Fr(0)] * max(0, self.d - len(a))
        for k in range(len(a) - 1, self.d - 1, -1):
            c = a[k]
            if c == 0: continue
            for i in range(self.d + 1):
                a[k - self.d + i] -= c * self.h[i]
        return a[:self.d]
    def mul(self, a, b):
        c = [Fr(0)] * (2 * self.d - 1)
        for i, ai in enumerate(a):
            if ai == 0: continue
            for j, bj in enumerate(b):
                c[i + j] += ai * bj
        return self.red(c)
    def add(self, a, b): return [x + y for x, y in zip(a, b)]
    def sub(self, a, b): return [x - y for x, y in zip(a, b)]
    def scal(self, s, a): return [s * x for x in a]
    def zero(self): return [Fr(0)] * self.d
    def one(self): return [Fr(1)] + [Fr(0)] * (self.d - 1)
    def const(self, c): return [Fr(c)] + [Fr(0)] * (self.d - 1)
    def theta(self): return [Fr(0), Fr(1)] + [Fr(0)] * (self.d - 2) if self.d > 1 else [Fr(0)]
    def iszero(self, a): return all(x == 0 for x in a)
    def inv(self, a):
        # extended Euclid in Q[x] for a and h
        def pdeg(v):
            for i in range(len(v) - 1, -1, -1):
                if v[i] != 0: return i
            return -1
        def pdivmod(u, v):
            u = list(u); dv = pdeg(v); q = [Fr(0)] * max(1, len(u))
            while pdeg(u) >= dv and dv >= 0:
                du = pdeg(u); c = u[du] / v[dv]; q[du - dv] += c
                for i in range(dv + 1): u[du - dv + i] -= c * v[i]
            return q, u
        r0, r1 = list(self.h), list(a) + [Fr(0)]
        s0, s1 = [Fr(0)], [Fr(1)]
        while pdeg(r1) > 0:
            q, r = pdivmod(r0, r1)
            s = [Fr(0)] * (max(len(s0), len(s1) + len(q)))
            for i, si in enumerate(s0): s[i] += si
            for i, qi in enumerate(q):
                for j, sj in enumerate(s1): s[i + j] -= qi * sj
            r0, r1, s0, s1 = r1, r, s1, s
        c = r1[pdeg(r1)]
        assert pdeg(r1) == 0
        return self.red([x / c for x in s1])

def local_conditions(p, q, hpoly, s, cmax=40):
    """Rational linear conditions on m=sum m_i t^i (i<s) for m in A_P at every
    root t0 of h (irreducible): computed in K=Q[theta]/(h), x = t - theta.
    Returns list of rational rows (length s) and the conductor."""
    hc = [Fr(int(c.p), int(c.q)) for c in Poly(hpoly, T).all_coeffs()[::-1]]
    hc = [c / hc[-1] for c in hc]                      # monic
    K = NF(hc); th = K.theta() if K.d > 1 else K.const(-hc[0])
    def shift(poly):
        # coefficients of poly(x + theta) - poly(theta) in x, as lists over K, truncated at cmax
        pc_, n_ = poly_coeffs(poly)
        # binomial expansion: sum_k p_k (x+theta)^k
        out = [K.zero() for _ in range(cmax)]
        thpow = [K.one()]
        for k in range(1, n_ + 1): thpow.append(K.mul(thpow[-1], th))
        from math import comb
        for k in range(n_ + 1):
            if pc_[k] == 0: continue
            for i in range(1, min(k, cmax - 1) + 1):
                out[i] = K.add(out[i], K.scal(pc_[k] * comb(k, i), thpow[k - i]))
        return out
    P1, Q1 = shift(p), shift(q)
    def series_mul(a, b):
        c = [K.zero() for _ in range(cmax)]
        for i in range(cmax):
            if K.iszero(a[i]): continue
            for j in range(cmax - i):
                if K.iszero(b[j]): continue
                c[i + j] = K.add(c[i + j], K.mul(a[i], b[j]))
        return c
    def order(v):
        for i in range(cmax):
            if not K.iszero(v[i]): return i
        return cmax
    oP, oQ = order(P1), order(Q1)
    assert oP >= 1 and oQ >= 1
    if oP == 1 or oQ == 1:
        return [], 0  # smooth point (not bad)
    # monomials P1^a Q1^b with a*oP + b*oQ < cmax
    vecs = []
    Pp = [[K.one()] + [K.zero()] * (cmax - 1)]
    while len(Pp) * oP < cmax: Pp.append(series_mul(Pp[-1], P1))
    Qp = [[K.one()] + [K.zero()] * (cmax - 1)]
    while len(Qp) * oQ < cmax: Qp.append(series_mul(Qp[-1], Q1))
    for a in range(len(Pp)):
        for b in range(len(Qp)):
            if a * oP + b * oQ >= cmax: continue
            vecs.append(series_mul(Pp[a], Qp[b]))
    # row reduce over K (columns = x^k), record leading orders
    rows = [list(v) for v in vecs]
    piv_rows = {}  # order -> row (normalized)
    for v in rows:
        v = list(v)
        while True:
            o = order(v)
            if o >= cmax: break
            if o in piv_rows:
                c = v[o]; w = piv_rows[o]
                v = [K.sub(v[i], K.mul(c, w[i])) for i in range(cmax)]
            else:
                inv = K.inv(v[o]); v = [K.mul(inv, x) for x in v]
                piv_rows[o] = v; break
    orders = set(piv_rows)
    c = cmax
    for k in range(cmax - 1, -1, -1):
        if k in orders: c = k
        else: break
    assert c < cmax, "conductor not reached; enlarge cmax"
    # conditions: jet mod x^c lies in span of pivot rows truncated; equivalently
    # after eliminating pivots the residual must vanish at non-pivot orders < c
    gaps = [k for k in range(c) if k not in orders]
    # jets of t^i = (x+theta)^i
    from math import comb
    thpow = [K.one()]
    for k in range(1, s): thpow.append(K.mul(thpow[-1], th))
    cond_rows = []
    # For each basis t^i compute residual after reduction by pivots, entries at gaps.
    residuals = []
    for i in range(s):
        v = [K.zero() for _ in range(cmax)]
        for kk in range(0, min(i, cmax - 1) + 1):
            v[kk] = K.scal(Fr(comb(i, kk)), thpow[i - kk])
        # reduce by pivots in increasing order, but only using pivots at orders < c
        for o in sorted(piv_rows):
            if o >= c: break
            if not K.iszero(v[o]):
                cc = v[o]; w = piv_rows[o]
                v = [K.sub(v[j], K.mul(cc, w[j])) for j in range(cmax)]
        residuals.append(v)
    for g in gaps:
        for coord in range(K.d):
            row = [residuals[i][g][coord] for i in range(s)]
            if any(x != 0 for x in row): cond_rows.append(row)
    return cond_rows, c

# ------------------------------------------------------------ rational nullspace
def nullspace(rows, s):
    rows = [list(r) for r in rows if any(x != 0 for x in r)]
    piv = []; R = []
    for r in rows:
        r = list(r)
        for (pc_, pr) in zip(piv, R):
            if r[pc_] != 0:
                c = r[pc_]; r = [r[i] - c * pr[i] for i in range(s)]
        lead = next((i for i in range(s) if r[i] != 0), None)
        if lead is None: continue
        r = [x / r[lead] for x in r]
        # eliminate from previous
        for idx in range(len(R)):
            if R[idx][lead] != 0:
                c = R[idx][lead]; R[idx] = [R[idx][i] - c * r[i] for i in range(s)]
        piv.append(lead); R.append(r)
    free = [i for i in range(s) if i not in piv]
    basis = []
    for f in free:
        v = [Fr(0)] * s; v[f] = Fr(1)
        for (pc_, pr) in zip(piv, R): v[pc_] = -pr[f]
        basis.append(v)
    return basis

def in_Cp(v, p, s):
    m = sum(sympy.Rational(c.numerator, c.denominator) * T**i for i, c in enumerate(v))
    r_ = Poly(m, T); pp = Poly(p, T); n = pp.degree()
    while r_.degree() >= n:
        qq, rr = r_.div(pp)
        if rr.degree() > 0: return False
        r_ = qq
    return r_.degree() <= 0

# ------------------------------------------------------------ protected space W (C/298)
def protected_conditions(p, q, s, cmax=None):
    pc, n = poly_coeffs(p); qc, s_ = poly_coeffs(q); assert s_ == s
    cmax = cmax or 6 * s
    M = cmax
    # series in v=1/t: p(1/v) = v^{-n} P(v), q(1/v) = v^{-s} Qv(v)
    Pv = [Fr(0)] * (M + 1); Qv = [Fr(0)] * (M + 1)
    for i in range(n + 1): Pv[i] = pc[n - i]
    for i in range(s + 1): Qv[i] = qc[s - i]
    Qinv = ps_inv(Qv, M)
    X = [Fr(0)] * (M + 1); Z = [Fr(0)] * (M + 1)
    xm = ps_mul(Pv, Qinv, M)
    for i in range(M + 1 - (s - n)): X[i + s - n] = xm[i]      # X = v^{s-n} P/Q
    for i in range(M + 1 - s): Z[i + s] = Qinv[i]              # Z = v^s / Q
    def order(v):
        for i in range(M + 1):
            if v[i] != 0: return i
        return M + 1
    vecs = []
    Xp = [[Fr(1)] + [Fr(0)] * M]
    while order(Xp[-1]) + (s - n) <= M: Xp.append(ps_mul(Xp[-1], X, M))
    Zp = [[Fr(1)] + [Fr(0)] * M]
    while order(Zp[-1]) + s <= M: Zp.append(ps_mul(Zp[-1], Z, M))
    for a in range(len(Xp)):
        for b in range(len(Zp)):
            if a * (s - n) + b * s > M: continue
            vecs.append(ps_mul(Xp[a], Zp[b], M))
    piv_rows = {}
    for v in vecs:
        v = list(v)
        while True:
            o = order(v)
            if o > M: break
            if o in piv_rows:
                c = v[o]; w = piv_rows[o]; v = [v[i] - c * w[i] for i in range(M + 1)]
            else:
                v = [x / v[o] for x in v]; piv_rows[o] = v; break
    orders = set(piv_rows); c = M + 1
    for k in range(M, -1, -1):
        if k in orders: c = k
        else: break
    assert c <= M, "conductor at infinity not reached"
    gaps = [k for k in range(c) if k not in orders]
    rows = []
    residuals = []
    for i in range(s):
        # t^i / q = v^{s-i} Qinv
        v = [Fr(0)] * (M + 1)
        for l in range(M + 1 - (s - i)): v[l + s - i] = Qinv[l]
        for o in sorted(piv_rows):
            if o >= c: break
            if v[o] != 0:
                cc = v[o]; w = piv_rows[o]; v = [v[j] - cc * w[j] for j in range(M + 1)]
        residuals.append(v)
    for g in gaps:
        row = [residuals[i][g] for i in range(s)]
        if any(x != 0 for x in row): rows.append(row)
    return rows, c

# ------------------------------------------------------------ analysis
def analyse(p, q, M=None, verbose=True):
    pc, n = poly_coeffs(p); qc, s = poly_coeffs(q)
    M = M or (3 * s + 10)
    lb = laurent_basis(pc, n, s, M)
    Qz = {}
    for i, c in enumerate(qc):
        if c == 0: continue
        for k, v in lb[i].items() if i < s else []:
            Qz[k] = Qz.get(k, Fr(0)) + c * v
    # top term i = s
    ytop = None
    y = inverse_branch(pc, n, M)
    ypow = [Fr(1)] + [Fr(0)] * M
    for _ in range(s): ypow = ps_mul(ypow, y, M)
    for l, c in enumerate(ypow):
        if c != 0: Qz[s - l] = Qz.get(s - l, Fr(0)) + qc[s] * c
    divs = [d for d in range(2, n + 1) if n % d == 0]
    ed = {}
    for d in divs:
        ks = [k for k, c in Qz.items() if c != 0 and k % d != 0]
        ed[d] = max(ks) if ks else None
        if ed[d] is not None and ed[d] < s - M + 2:
            raise RuntimeError("truncation too short for e_d")
    rows = []
    for d, e in ed.items():
        if e is None: raise RuntimeError(f"e_{d} = -infinity within truncation: non-birational?")
        for k in range(e, s):
            if k % d != 0:
                rows.append([lb[i].get(k, Fr(0)) for i in range(s)])
    Vinf = nullspace(rows, s)
    # bad points
    g = gcd(Poly(diff(p, T), T), Poly(diff(q, T), T))
    bad_info = []
    if g.degree() > 0:
        _, facs = factor_list(g.as_expr(), T)
        for h, mult in facs:
            cr, c = local_conditions(p, q, h, s)
            bad_info.append((str(h), c, len(cr)))
            rows += cr
    V = nullspace(rows, s)
    shear = (s - 1) // n + 1
    # shears 1,p,...,p^k lie in V (zero tail, in every local algebra): assert, then
    # nonshear dimension = dim V - shears; also list one non-shear basis vector.
    pp = Poly(p, T)
    for i in range(shear):
        vec = [Fr(0)] * s
        for (k,), c in Poly((pp ** i).as_expr(), T).terms():
            vec[k] = Fr(int(c.p), int(c.q))
        assert all(sum(r_[j] * vec[j] for j in range(s)) == 0 for r_ in rows), "shear not in V"
    nonshear = [v for v in V if not in_Cp(v, p, s)][:max(0, len(V) - shear)]
    rowsW, cinf = protected_conditions(p, q, s)
    for h, mult in (factor_list(g.as_expr(), T)[1] if g.degree() > 0 else []):
        cr, c = local_conditions(p, q, h, s); rowsW += cr
    W = nullspace(rowsW, s)
    WC = [v for v in W if in_Cp(v, p, s)]
    nonshearW = [v for v in W if not in_Cp(v, p, s)]
    nonshearW = nonshearW[:max(0, len(W) - max(len(WC), 1))] if len(W) > 0 else []
    res = dict(n=n, s=s, e_d=ed, bad=bad_info, dimVinf=len(Vinf), dimV=len(V), shears=shear,
               nonshearV=len(V)-shear, dimW=len(W), cinf=cinf)
    if verbose:
        print(f"p={p}; q={q}")
        print(f"  n={n} s={s} e_d={ed} bad={bad_info}")
        print(f"  dim V_inf={len(Vinf)} dim V={len(V)} shears={shear} nonshear(V)={len(V)-shear} | dim W={len(W)} c_inf={cinf}")
        for v in nonshear[:2]:
            print("   V direction:", sum(sympy.Rational(c.numerator, c.denominator) * T**i for i, c in enumerate(v)))
    return res

CASES = {
    'C293': (T**4 + 4*T, 2, {3: 1, 1: 6}),
    'A': (T**4 + T, 2, {3: 1}),
    'B': (T**4 + T, 2, {5: 1}),
    'F': (T**4 + T, 2, {3: 1, 1: 1}),
    'G': (T**4 + T, 2, {7: 1}),
    'H': (T**4 + T, 2, {9: 1}),
    'I': (T**6 + T, 3, {5: 1}),
    'J': (T**6 + T, 3, {7: 1}),
    'K': (T**6 + T**4, 2, {3: 1}),
    'L': (T**6 + T**2 - 3*T, 3, {4: 1}),
    'M': (T**4 + 3*T**2 + T, 2, {5: 1}),
    'N': (T**4 + 3*T**2 + T, 2, {7: 1}),
    'CODEX414': (T**4 + T, 2, {7: 1, 1: Fr(35, 128)}),   # deepest-rotational-multicore (1): three A2 cusps
}

if __name__ == '__main__':
    keys = sys.argv[1:] or ['C293', 'A', 'B', 'F']
    for k in keys:
        p, r, Qt = CASES[k]
        q = deepest_member(p, r, Qt)
        print(f"=== case {k}: (p, r, Qt) = ({p}, {r}, {Qt})")
        analyse(p, q)
