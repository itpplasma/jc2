#!/usr/bin/env python3
"""Independent oracle for r3-h5-decide-23-gpt-6-astra-pro-20260914.md (Opus review).

Computed from definitions: F = sum f_j v^j with f_12 = B^6, B = u(u-lambda)^5,
F^(k/6) expanded at v = infinity with leading B^k v^(2k) via the Miller
recurrence for (1+eps)^q in t = 1/v; coefficients are Laurent series in
delta = u - lambda mod a prime, with absolute-precision tracking.
No formula of the note is used except as a PREDICTION to be tested.
"""
import sys, random
import numpy as np
import sympy as sp

P = 1000003
BIG = 10**6
PREC = 520          # relative delta precision kept in every series
random.seed(20260914)

def inv(a): return pow(int(a) % P, P - 2, P)
def frac(n, d): return (n % P) * inv(d) % P

class D:
    """Truncated Laurent series in delta mod P: coefficients c[i] for exponent lo+i,
    known exactly for exponents < hi (absolute precision)."""
    __slots__ = ("lo", "c", "hi")
    def __init__(self, lo, c, hi):
        self.lo, self.c, self.hi = lo, np.array(c, dtype=np.int64) % P, hi
        self._trim()
    def _trim(self):
        n = self.hi - self.lo
        if n < len(self.c): self.c = self.c[:max(n, 0)]
        nz = np.nonzero(self.c)[0]
        if len(nz) and nz[0] > 0:
            self.lo += int(nz[0]); self.c = self.c[nz[0]:]
        elif len(nz) == 0:
            self.c = np.zeros(0, dtype=np.int64); self.lo = self.hi
    @staticmethod
    def zero(): return D(BIG, [], BIG)
    @staticmethod
    def const(a): return D(0, [a % P], BIG)
    def is_zero(self): return len(self.c) == 0
    def order(self):
        """delta-order if determined; None if zero to precision."""
        return None if self.is_zero() else self.lo
    def lead(self): return int(self.c[0]) if len(self.c) else 0
    def coeff(self, e):
        if e >= self.hi: raise ValueError("beyond precision")
        i = e - self.lo
        return int(self.c[i]) if 0 <= i < len(self.c) else 0
    def __add__(self, o):
        hi = min(self.hi, o.hi); lo = min(self.lo, o.lo)
        ends = [s.lo + len(s.c) for s in (self, o) if len(s.c)]
        n = max(min(hi, max(ends)) - lo, 0) if ends else 0
        c = np.zeros(n, dtype=np.int64)
        for s in (self, o):
            k = s.lo - lo; m = min(len(s.c), n - k)
            if m > 0: c[k:k + m] += s.c[:m]
        return D(lo, c, hi)
    def __neg__(self): return D(self.lo, (-self.c) % P, self.hi)
    def __sub__(self, o): return self + (-o)
    def scale(self, a): return D(self.lo, (self.c * (a % P)) % P, self.hi)
    def __mul__(self, o):
        if self.is_zero() or o.is_zero():
            return D(BIG, [], min(self.lo + o.hi, o.lo + self.hi) if not (self.is_zero() and o.is_zero()) else BIG)
        hi = min(self.lo + o.hi, o.lo + self.hi); lo = self.lo + o.lo
        n = min(hi - lo, len(self.c) + len(o.c))
        a = self.c[:n]; b = o.c[:n]
        c = np.convolve(a, b)[:n] % P
        return D(lo, c, hi)
    def shift(self, e): return D(self.lo + e, self.c, self.hi + e)
    def inverse(self):
        assert not self.is_zero()
        n = min(self.hi - self.lo, PREC)
        a = np.zeros(n, dtype=np.int64); a[:min(len(self.c), n)] = self.c[:n]
        a0i = inv(a[0])
        r = np.zeros(n, dtype=np.int64); r[0] = a0i
        for i in range(1, n):
            s = int(np.dot(a[1:i + 1], r[i - 1::-1][:i]) % P)
            r[i] = (-s * a0i) % P
        return D(-self.lo, r, -self.lo + n)
    def binom_pow(self, q_num, q_den):
        """(self)^(q) for a series with unit leading coefficient in delta^0 handled
        by caller; here self = 1 + x with x of positive order: binomial series."""
        assert self.lo == 0 and self.c[0] == 1
        x = D(self.lo, self.c.copy(), min(self.hi, self.lo + PREC)); x.c[0] = 0; x._trim()
        res = D.const(1); term = D.const(1); q = frac(q_num, q_den)
        k = 0
        while not term.is_zero() and term.lo < x.hi + 5 and k < 2000:
            k += 1
            term = (term * x).scale(frac(q - (k - 1), 1)).scale(inv(k))
            if term.is_zero() or term.lo >= res.hi: break
            res = res + term
        return res

def poly_in_delta(coeffs_u, lam):
    """polynomial sum a_i u^i (ints mod P) -> exact series in delta = u - lam."""
    x = sp.symbols("x")
    p = sp.Poly(sum(sp.Integer(int(a)) * (x + lam) ** i for i, a in enumerate(coeffs_u)), x)
    cs = [int(c) % P for c in reversed(p.all_coeffs())]
    return D(0, cs, BIG) if cs else D.zero()

class V:
    """Laurent series in v with D coefficients; dict exponent -> D."""
    def __init__(self, d=None): self.d = dict(d or {})
    def get(self, i): return self.d.get(i, D.zero())
    def __add__(self, o):
        r = V(self.d)
        for i, c in o.d.items(): r.d[i] = r.get(i) + c
        return r
    def __sub__(self, o): return self + o.scale(P - 1)
    def scale(self, a): return V({i: c.scale(a) for i, c in self.d.items()})
    def __mul__(self, o):
        r = {}
        for i, a in self.d.items():
            for j, b in o.d.items():
                r[i + j] = (r[i + j] + a * b) if (i + j) in r else a * b
        return V(r)
    def truncate(self, vmin): return V({i: c for i, c in self.d.items() if i >= vmin})

# ---------------------------------------------------------------- sixth roots
LAM = 7          # lambda (mod P), generic nonzero
def Bser(): return poly_in_delta([0, 1], LAM) * D(5, [1], BIG)      # u * delta^5
def Bpow(k):
    b = Bser()
    if k >= 0:
        r = D.const(1)
        for _ in range(k): r = r * b
        return r
    bi = b.inverse()
    r = D.const(1)
    for _ in range(-k): r = r * bi
    return r

def Fpower(F, k, vmin):
    """F^(k/6) at v=infinity, leading B^k v^(2k), all terms with v-exponent >= vmin.
    F: V with f_12 = B^6 exactly. Miller recurrence in t=1/v, q = k/6."""
    B6 = Bpow(6); B6i = B6.inverse()
    eps = {r: F.get(12 - r) * B6i for r in range(1, 19)}
    nmax = 2 * k - vmin
    q = frac(k, 6)
    p = [D.const(1)]
    for n in range(1, nmax + 1):
        acc = D.zero()
        for r in range(1, min(n, 18) + 1):
            if eps[r].is_zero(): continue
            coef = ((q + 1) * r - n) % P
            acc = acc + (eps[r] * p[n - r]).scale(coef)
        p.append(acc.scale(inv(n)))
    Bk = Bpow(k)
    return V({2 * k - n: Bk * p[n] for n in range(nmax + 1)})

def S_of(F, A, Dm, vmin=-12):
    """S = sum_k A_k F^(k/6) + sum_i D_i F^(-i/6); A: dict k->coef, Dm: dict i->coef."""
    S = V()
    for k, a in A.items():
        if a % P: S = S + Fpower(F, k, vmin).scale(a)
    for i, d in Dm.items():
        if d % P: S = S + Fpower(F, -i, vmin).scale(d)
    return S

def ordv(X, i):
    c = X.get(i)
    return None if c.is_zero() else c.lo

def randpoly(deg, lo_u=0):
    return [0] * lo_u + [random.randrange(1, P) for _ in range(deg - lo_u + 1)]

def Pd(coeffs): return poly_in_delta(coeffs, LAM)

results = []
def check(label, ok, info=""):
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + label + (("  [" + str(info) + "]") if info != "" else ""))

# ------------------------------------------------------------------ Test 0: machinery
def test0():
    F = V({12: Bpow(6)})
    for j in range(-6, 12): F.d[j] = Pd(randpoly(min(12 + 2 * j, 30), max(0, (j + 1) // 2)))
    R = Fpower(F, 1, -26)
    R6 = R * R; R6 = R6 * R6 * R6
    diff = (R6 - F).truncate(-4)   # R^6 exact down to v^(12-28)
    bad = [i for i, c in diff.d.items() if not c.is_zero()]
    check("T0 (F^(1/6))^6 == F through v^-4 (random supported F)", not bad, bad)
    R9 = Fpower(F, 9, -12); R3 = Fpower(F, 3, -26)
    diff = (R3 * R3 * R3 - R9).truncate(-8)   # R3^3 exact down to v^(18-32)
    bad = [i for i, c in diff.d.items() if not c.is_zero()]
    check("T0 (F^(1/2))^3 == F^(3/2) through v^-8", not bad, bad)
    # U3-reviewed order nu(s_-1) = 19k - 525 for k = nu(f_11) < 15 (independent replay)
    for k in (0, 2, 5, 14):
        F2 = V(F.d); F2.d[11] = Pd([0] * 6 + [random.randrange(1, P)] * 1) * D(k, [1], BIG)
        A = {9: 1}; A.update({kk: random.randrange(1, P) for kk in range(0, 9)})
        S = S_of(F2, A, {i: random.randrange(1, P) for i in range(1, 6)}, vmin=-1)
        check(f"T0 nu(s_-1) = 19k-525 at k={k}", ordv(S, -1) == 19 * k - 525, ordv(S, -1))

# ---------------------------------------------------- Test A: exact identities (SymPy)
def testA():
    u, lam, kap, c = sp.symbols("u lambda kappa c")
    B = u * (u - lam) ** 5; N = 2 * u * (u - lam) * (2 * u - 3 * lam) / (3 * lam ** 2)
    check("A1 N' - (B'/2B) N = 1", sp.simplify(sp.diff(N, u) - sp.diff(B, u) / (2 * B) * N - 1) == 0)
    h = kap * N / (12 * B ** 6)
    check("A2 row 0: -11 (B^6)' h - 12 B^6 h' + kappa = 0", sp.simplify(-11 * sp.diff(B ** 6, u) * h - 12 * B ** 6 * sp.diff(h, u) + kap) == 0)
    d = sp.symbols("delta")
    Ms = (B ** 3 * (-h)).subs(u, lam + d)
    lead = sp.limit(Ms * d ** 14, d, 0)
    check("A3 (7): M s_-11 ~ kappa/(18 lambda^3) delta^-14", sp.simplify(lead - kap / (18 * lam ** 3)) == 0, lead)
    check("A3' M s_-11 has no delta^-15 term", sp.limit(Ms * d ** 15, d, 0) == 0)
    # Abhyankar control from its source definition
    x, y = sp.symbols("x y")
    C = x ** 2 * y * (y + 1) ** 3; Dd = x * y * (y + 1)
    J = sp.diff(C, x) * sp.diff(Dd, y) - sp.diff(C, y) * sp.diff(Dd, x)
    check("A4 Abhyankar: J(C,D) = C (non-constant Jacobian, outside kappa != 0 rows)", sp.expand(J - C) == 0)
    # (12) recurrence and c_4 from the definition (1+a t+e t^2)^(3/2)
    t, a, e = sp.symbols("t alpha eta")
    ser = sp.series((1 + a * t + e * t ** 2) ** sp.Rational(3, 2), t, 0, 8).removeO()
    cs = [sp.expand(ser.coeff(t, j)) for j in range(8)]
    ok12 = all(sp.expand(j * cs[j] - (a * (sp.Rational(5, 2) - j) * cs[j - 1] + e * (5 - j) * cs[j - 2])) == 0 for j in range(2, 8))
    check("A5 recurrence (12) for j=2..7 from the defining series", ok12)
    check("A6 c_4 = 3(alpha^2-4eta)^2/128", sp.expand(cs[4] - 3 * (a ** 2 - 4 * e) ** 2 / 128) == 0)
    # tie determinant: vanishes iff k = -3
    k = sp.symbols("k")
    det = sp.binomial(k / 3, 2 * k + 10) + sp.binomial(k / 3, 2 * k + 9)
    vals = {kk: sp.nsimplify(sp.combsimp(det.subs(k, kk))) for kk in (8, 7, 5, 4, 2, 1, -1, -2, -3)}
    check("A7 tie determinant nonzero for k in K, zero for k=-3", all(vals[kk] != 0 for kk in (8, 7, 5, 4, 2, 1, -1, -2)) and vals[-3] == 0, vals[-3])
    # polar-face coefficient of f_11: -36 c u^34 from L^6 (definition)
    v = sp.symbols("v")
    L6 = sp.expand((v ** -1 * (u ** 2 * v - c) ** 2 * (u ** 2 * v - 4 * c)) ** 6)
    check("A8 [v^11] L^6 = -36 c u^34", sp.expand(sp.Poly(L6 * v ** 6, v).coeff_monomial(v ** 17) + 36 * c * u ** 34) == 0)

# ------------------------------------------- Test B: section 4.1 / 4.3 for q = 1 (nu(b) = 1)
def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % P
    return r
def polyadd(a, b):
    n = max(len(a), len(b)); return [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(n)]
def peval(a, x): return sum(c * pow(x, i, P) for i, c in enumerate(a)) % P
def umin(k): return [0] * k + [1]                    # u^k
def dpow(k):                                          # (u - lambda)^k as u-polynomial
    r = [1]
    for _ in range(k): r = polymul(r, [(-LAM) % P, 1])
    return r

def build_q1(j, r, tail_vanish, extra_H=None):
    """F = H^2 + E with H = M v^6 + b v^5 (+ M c_i v^i, i<5 given in extra_H), nu(b)=1,
    E_j = (u-lam)^r g, E_{j-1}(lam) = beta*eps (tail_vanish) or not; lower E random regular."""
    p = randpoly(12); b = polymul(polymul(dpow(1), umin(3)), p)      # nu_lambda(b) = 1, u^3 | b, deg 16
    beta = peval(p, LAM)                                             # b^(1)/M_0 = p(lam)
    M = polymul(umin(3), dpow(15))
    H = V({6: Pd(M), 5: Pd(b)})
    for i, ci in (extra_H or {}).items(): H.d[i] = Pd(polymul(M, ci))
    g = randpoly(6); eps = peval(g, LAM)
    E = V({j: Pd(polymul(dpow(r), g))})
    eta = beta * eps % P if tail_vanish else (beta * eps + 1) % P
    E.d[j - 1] = Pd(polyadd([eta], polymul([(-LAM) % P, 1], randpoly(5))))
    for i in range(j - 2, -7, -1): E.d[i] = Pd(randpoly(5))
    F = H * H + E
    return F, H, E, beta, eps

def testB():
    A = {9: 1, 6: random.randrange(1, P), 3: random.randrange(1, P), 0: random.randrange(1, P)}
    Dm = {3: random.randrange(1, P)}
    # 4.1: q=1 with nu(f_10) = 0, 1, and 2 (non-square face)
    for nf10, pred in ((0, (-10, -375)), (1, (-10, -361)), (2, (-9, -333))):
        F, H, E, beta, eps = build_q1(10, 3, True)
        F.d[10] = F.get(10) + Pd(polymul(dpow(nf10), randpoly(4)))        # spoil E_10 at order nf10
        S = S_of(F, A, Dm, vmin=-12)
        check(f"B1 q=1, nu(f_10)={nf10}: nu(s_{pred[0]}) = {pred[1]} (non-square face)", ordv(S, pred[0]) == pred[1], (ordv(S, -9), ordv(S, -10)))
    # square face at q=1 (nu(E_10)=3): s_-9, s_-10 orders rise above -333/-347
    F, H, E, beta, eps = build_q1(10, 3, True)
    S = S_of(F, A, Dm, vmin=-12)
    check("B2 q=1 square face, nu(E_10)=3: nu(s_-9) > -333 and nu(s_-10) > -347", ordv(S, -9) > -333 and ordv(S, -10) > -347, (ordv(S, -9), ordv(S, -10)))
    # monomial step at j=10, r=3..13: nu(s_-9) = W - 126, W = 2r - 211 (note 4.2), i.e. 2r - 337
    for r in (3, 8, 13):
        F, H, E, beta, eps = build_q1(10, r, True)
        S = S_of(F, A, Dm, vmin=-12)
        check(f"B3 q=1 j=10 r={r}: nu(s_-9) = 2r-337, nu(s_-10) = 2r-351", ordv(S, -9) == 2 * r - 337 and ordv(S, -10) == 2 * r - 351, (ordv(S, -9), ordv(S, -10)))
    # 4.3 boundary r = 14 at j = 10, 9, 5, 3, 2: tail case and tail-vanishing case
    cases = [(10, None), (9, {4: randpoly(3)}), (5, {i: randpoly(3) for i in range(0, 5)}),
             (3, {i: randpoly(3) for i in range(-2, 5)}), (2, {i: randpoly(3) for i in range(-3, 5)})]
    for j, extra in cases:
        W = 97 - 28 * j
        F, H, E, beta, eps = build_q1(j, 14, False, extra)
        S = S_of(F, A, Dm, vmin=-12)
        check(f"B4 q=1 j={j} r=14 tail case: nu(s_-9) = W-126 = {W-126}, nu(s_-10) = {W-140}",
              ordv(S, -9) == W - 126 and ordv(S, -10) == W - 140, (ordv(S, -9), ordv(S, -10)))
        F, H, E, beta, eps = build_q1(j, 14, True, extra)
        S = S_of(F, A, Dm, vmin=-12)
        o9 = ordv(S, -9); o13 = ordv(S, 2 * j - 7)
        check(f"B5 q=1 j={j} r=14 eta=beta*eps: nu(s_-9) > {W-126}, and nu(s_{2*j-7}) = -1 (pole in the regular band)",
              (o9 is None or o9 > W - 126) and o13 == -1, (o9, o13))
        # r = 15 at the same j: the v^(2j-7) coefficient is regular (absorbable case)
        F, H, E, beta, eps = build_q1(j, 15, False, extra)
        S = S_of(F, A, Dm, vmin=-12)
        o = ordv(S, 2 * j - 7)
        check(f"B6 q=1 j={j} r=15: nu(s_{2*j-7}) >= 0", o is None or o >= 0, o)

# ------------------------------------------------ Test C: section 3 multiplier criterion
def build_sec3(dE, hlow=-3):
    M = polymul(umin(3), dpow(15))
    H = V({6: Pd(M)})
    for i in range(hlow, 6): H.d[i] = Pd(randpoly(4))
    E = V({i: Pd(randpoly(4)) for i in range(-6, dE + 1)})
    return H * H + E, H, E

def testC():
    Mser = Pd(polymul(umin(3), dpow(15)))
    A = {9: 1, 6: random.randrange(1, P), 3: random.randrange(1, P), 0: random.randrange(1, P)}
    F, H, E = build_sec3(2)
    for label, Dm, idx, pred in (("D_4 != 0: [v^-2](H S) has pole order 5 (= D_4/B)", {3: 5, 4: 11, 5: 13}, -2, -5),
                                 ("D_4 = 0, D_5 != 0: [v^-2](H S) regular, [v^-4](H S) pole order 10 (= D_5/B^2)", {3: 5, 5: 13}, -4, -10),
                                 ("D_4 = D_5 = 0: [v^-5](H S) regular", {3: 5}, -5, None)):
        S = S_of(F, A, Dm, vmin=-11)
        HS = H * S
        o = ordv(HS, idx)
        ok = (o == pred) if pred is not None else (o is None or o >= 0)
        if label.startswith("D_4 = 0"): ok = ok and (ordv(HS, -2) is None or ordv(HS, -2) >= 0)
        check("C1 " + label, ok, (ordv(HS, -2), ordv(HS, -4), ordv(HS, -5)))
    # full identity (11) through v^-5: RHS built from H, E and a cube root of H (Miller recurrence)
    Dm = {3: 5, 4: 11, 5: 13}
    S = S_of(F, A, Dm, vmin=-11)
    HS = H * S
    Mi = Mser.inverse(); rho = {r: H.get(6 - r) * Mi for r in range(1, 10)}
    def Hpow(num, den, vmin):        # H^(num/den) with leading B^(3num/den) v^(6num/den), 3num/den integer
        q = frac(num, den); nmax = 6 * num // den - vmin
        p = [D.const(1)]
        for n in range(1, nmax + 1):
            acc = D.zero()
            for r in range(1, min(n, 9) + 1):
                if not rho[r].is_zero(): acc = acc + (rho[r] * p[n - r]).scale(((q + 1) * r - n) % P)
            p.append(acc.scale(inv(n)))
        Bk = Bpow(3 * num // den)
        return V({6 * num // den - n: Bk * p[n] for n in range(nmax + 1)})
    L = A[3]
    RHS = (H * H * H * H) + (H * H * E).scale(frac(3, 2)) + (E * E).scale(frac(3, 8)) + (H * F).scale(A[6]) \
          + (H * H).scale(L) + E.scale(frac(L, 2)) + H.scale(A[0]) + V({0: D.const(Dm[3])}) \
          + Hpow(-1, 3, -12).scale(Dm[4]) + Hpow(-2, 3, -12).scale(Dm[5])
    diff = (HS - RHS).truncate(-5)
    bad = [(i, c.lo) for i, c in diff.d.items() if not c.is_zero()]
    check("C2 identity (11): H S - RHS vanishes at every v^i, i >= -5 (omitted terms are O(v^-6))", not bad, bad)
    # hypothesis controls: d = 3 (E^3/H^2 reaches v^-5), or a K mode present
    F3, H3, E3 = build_sec3(3)
    S3 = S_of(F3, A, {3: 5}, vmin=-11)
    Ms = Mser * S3.get(-11)
    check("C3 control d=3: M s_-11 polar (hypothesis d<=2 load-bearing)", (not Ms.is_zero()) and Ms.lo < 0, Ms.lo)
    A8 = dict(A); A8[8] = 17
    S8 = S_of(F, A8, {3: 5}, vmin=-11)
    Ms = Mser * S8.get(-11)
    check("C4 control A_8 != 0 (mode 8 present): M s_-11 polar", (not Ms.is_zero()) and Ms.lo < 0, Ms.lo)

# ----------------------------- Test D: section 4.4 mode vanishing and the q=0 endgame chain
def build_q0(dE=0):
    p = randpoly(13); b = polymul(umin(3), p)                         # nu(b) = 0 (unit), u^3 | b
    M = polymul(umin(3), dpow(15))
    H = V({6: Pd(M), 5: Pd(b)})
    for i in range(-2, 5): H.d[i] = Pd(polymul(M, randpoly(3)))       # regular absorbed rows E_j/(2M)
    E = V({i: Pd(randpoly(4)) for i in range(-6, dE + 1)})
    return H * H + E, H, E

def testD():
    Mser = Pd(polymul(umin(3), dpow(15)))
    base = {9: 1, 6: random.randrange(1, P), 3: random.randrange(1, P), 0: random.randrange(1, P)}
    F, H, E = build_q0(0)
    S = S_of(F, base, {3: 5}, vmin=-11)
    HS = H * S
    ok = all((ordv(HS, i) is None or ordv(HS, i) >= 0) for i in (-2, -4, -5))
    check("D1 q=0 endpoint H (negative v-powers, E deg 0, K zero, D_4=D_5=0): [v^-2],[v^-4],[v^-5](H S) regular", ok, [ordv(HS, i) for i in (-2, -4, -5)])
    print("     (random data: s_-6..s_-10 orders", [ordv(S, i) for i in range(-10, -5)], "-- regularity there is the ROW hypothesis, not automatic)")
    T, om = 75, 15
    for k in (8, 7, 5, 4, 2, 1):
        Ak = dict(base); Ak[k] = random.randrange(1, P)
        S = S_of(F, Ak, {3: 5}, vmin=-10)
        pred = -T * k // 3 - 9 * om if (T * k) % 3 == 0 else None
        o = ordv(S, -9)
        check(f"D3 q=0 mode A_{k} != 0: nu(s_-9) = -Tk/3 - 9 omega = {pred if pred is not None else -T*k/3 - 9*om}", (o == pred) if pred is not None else (o is not None and 3 * o == -T * k - 27 * om), o)
    for i in (1, 2):
        Dm = {3: 5, i: random.randrange(1, P)}
        S = S_of(F, base, Dm, vmin=-10)
        o = ordv(S, -9)
        check(f"D4 q=0 mode D_{i} != 0: nu(s_-9) = T i/3 - 9 omega = {T*i//3 - 9*om}", o == T * i // 3 - 9 * om, o)
    # q = 1 endpoint: E of degree <= 1 with nu(E_1) >= 14, K modes zero
    F, H, E, beta, eps = build_q1(1, 14, True, {i: randpoly(3) for i in range(-2, 5)})
    S = S_of(F, base, {3: 5}, vmin=-11)
    HS = H * S
    ok = all((ordv(HS, i) is None or ordv(HS, i) >= 0) for i in (-2, -4, -5))
    check("D5 q=1 endpoint H (E deg<=1, nu(E_1)=14, K zero, D_4=D_5=0): [v^-2],[v^-4],[v^-5](H S) regular", ok, [ordv(HS, i) for i in (-2, -4, -5)])
    # note's q=2 local control: H = d^15 v^6 + d^2 v^5, E = d^14 v^10 + d v^9
    Hc = V({6: D(15, [1], BIG), 5: D(2, [1], BIG)}); Ec = V({10: D(14, [1], BIG), 9: D(1, [1], BIG)})
    Hinv = V({-6: D(-15, [1], BIG)})   # 1/H = d^-15 v^-6 (1 + d^-13 v^-1)^-1
    x = D(-13, [1], BIG); term = V({0: D.const(1)}); acc = V({0: D.const(1)})
    for n in range(1, 8):
        term = term * V({-1: x.scale(P - 1)}); acc = acc + term
    Hinv = Hinv * acc
    E2H = Ec * Ec * Hinv
    check("D6 note's q=2 control: E^2/H = d^13 v^14 + v^13 (regular), E^3/H^3 leading d^-3 v^12",
          E2H.get(14).lo == 13 and E2H.get(13).lo == 0 and (ordv(E2H, 12) is None or E2H.get(12).lo >= 0)
          and (Ec * Ec * Ec * Hinv * Hinv * Hinv).get(12).lo == -3, (E2H.get(14).lo, E2H.get(13).lo, ordv(E2H, 12)))

# --------------- Test E: the note's Jacobian-zero controls H_q (kappa = 0) in the chart, lambda = c = 1
def testE():
    global LAM
    LAM_saved = LAM; LAM = 1
    try:
        Mser = Pd(polymul(umin(3), dpow(15)))
        v_L3 = {}    # L^3 = v^-3 (u^2 v - 1)^6 (u^2 v - 4)^3 as V with u-polynomial coefficients
        u, v = sp.symbols("u v")
        L3 = sp.Poly(sp.expand((u ** 2 * v - 1) ** 6 * (u ** 2 * v - 4) ** 3), v)
        for (e,), coef in L3.terms():
            cu = sp.Poly(coef, u).all_coeffs()[::-1]
            v_L3[e - 3] = Pd([int(x) % P for x in cu])
        for q in (0, 1, 2, 5):
            H = V(v_L3)
            H.d[6] = H.get(6) + Pd(polymul(umin(3), dpow(15))) - Pd(umin(18))
            H.d[5] = H.get(5) + Pd(umin(16)).scale(18) - Pd(polymul(umin(16 - q), dpow(q))).scale(18)
            F = H * H + V({0: D.const(1)})
            f11 = F.get(11)
            S = S_of(F, {9: 1, 3: frac(-3, 2)}, {3: frac(3, 8)}, vmin=-11)
            regs = all((ordv(S, i) is None or ordv(S, i) >= 0) for i in range(-10, 0))
            s11 = S.get(-11)
            check(f"E1 control P=H_q^2+1, Q=H_q^3, q={q}: nu(f_11)={15+q}, s_-1..s_-10 regular, s_-11 = 0 (kappa=0 consistent)",
                  f11.lo == 15 + q and regs and s11.is_zero(), (f11.lo, [ordv(S, i) for i in range(-10, 0)], s11.lo if not s11.is_zero() else None))
    finally:
        LAM = LAM_saved

# --------------- Test I: exhaustive tie bookkeeping of sections 4.2-4.3 (pure arithmetic)
def testI():
    K = [8, 7, 5, 4, 2, 1, -1, -2]
    for q, pred in ((0, {(2, 5, -1), (4, 10, 1), (7, 5, 5), (9, 10, 7)}), (1, {(2, 5, -1), (4, 10, 1), (7, 6, 5), (9, 11, 7)})):
        om = 15 - q; T = 6 * om - 15
        ties = set()
        for j in range(1, 11):
            for r in range(1, om):
                if j == 10 and r < 2 * q + 1: continue
                W = T - 2 * om * j + 2 * r
                for k in K:
                    if 3 * W == -T * k: ties.add((j, r, k))
        check(f"I1 q={q}: monomial-step ties (j,r,k) with r<omega exactly as listed", ties == pred, sorted(ties))
        # r = omega boundary rows (only used for q=1): W = T - 2 om j + 2 om never equals -Tk/3, and never T
        bad = [(j, k) for j in range(2, 11) for k in K + [-3, -4, -5] if 3 * (T - 2 * om * j + 2 * om) == -T * k]
        check(f"I2 q={q}: r=omega boundary W has no tie with any mode k in K or D_3..D_5 for j=2..10", not bad, bad)
        # delta-order of the z^(2j-7) coefficient at weight W(r=omega) is omega-15 = -q
        check(f"I3 q={q}: W(r=omega) + omega(2j-7) = -q for all j", all(T - 2 * om * j + 2 * om + om * (2 * j - 7) == -q for j in range(1, 11)))
    # relative weight of E/H^2 positive in every used case
    ok = all(2 * (6 * (15 - q) - 15) + r - (15 - q) * j > 0 for q in (0, 1) for j in range(1, 11) for r in range(2 * q + 1 if j == 10 else 1, 16))
    check("I4 relative weight 2T + r - omega j > 0 for every (q,j,r) used", ok)

def main():
    test0(); testA(); testB(); testC(); testD(); testE(); testI()
    n = len(results); f = n - sum(results)
    print(f"ORACLE SUMMARY: {n} checks, {f} failures")
    return 0 if f == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
