#!/usr/bin/env python3
"""T9 (15 Sep 2026): exact module membership of b^N in the rank-two residual
module (13) of r5-resj-miner-astra-20260914.md, own implementation.

Scope. Corrected normalized GGV equation (9),(11) of
h2ii-family-resj-astra-20260914.md with q monic of degree d, q'(0)=0,
q(0)=c=mu3, deg A=2d, A(0)=-c^2/4, A'(0)=b=mu2, c*A''(0)=-6*mu1, mu0 from
the y^3 coefficient. Field K=Q(w), w^2=3d (both roots of the leading
quadratic are the two embeddings w->+-sqrt(3d); every identity proved over
the abstract field K holds at BOTH roots by Galois conjugation, and K is a
field for every d with 3d nonsquare, i.e. every d in 4..11). Rows
R_e=[y^(4d-e)]E, 2d<=e<=4d-4, are obtained by my own descending solve of the
expanded equation E (the miner's H_r recurrence is not used). The module
(13) is rebuilt by exact division in c, and the target (14) is b^N mod phi.

Membership test. b^N mod phi lies in the S-module (13), S=K[q1..q_(d-2)],
iff the weight-N(2d-1) K-linear system (columns: monomial multiples of the
4d-8 module generators; rows: the two weight components) is solvable. The
solve is multimodular (nmod_mat rref of the Q-linear doubling of K) with
rational reconstruction, and the verdict is EXACT only after the
reconstructed cofactors verify the identity in K[q,c] by exact fmpq_mpoly
arithmetic; nonmembership is certified by an exact left-kernel vector y
with y*M=0 and y*target!=0, verified exactly. Modular-only results are
labelled MODULAR.

PREDICTIONS made before the computation (see the note for the outcome):
P1 rows R_e reproduce the miner's build_companion(d) columns at d=4,5,6
   under x=(4*lambda*(4d-3)+3(2d+1))/(12(2d-1)) and lambda=(3+2w)/(12-16d).
P2 b^3 in (13) at d=4,5,6 (miner), b^2 not; b never (weight 2d-1<2d).
P3 j=6,d=7: b^3 in (13) exactly (the 2433x2487 weight-39 system is
   solvable), b^2 not.
P4 the cofactors are not unique; the minimal row support is not the
   full set of rows.
OUTCOMES (t9-resj-module-membership-20260915.md): P1 TRUE (d=4..7);
P2 TRUE, exact; P3 FALSE: at d=7 the weight-39 system has rank 2379 of
2433 rows and b^3 is NOT in the module modulo three primes at both
roots (exact certificate: cluster job), while b^4 IS in I_7 exactly
(weights 40..46 are spanned); P4 TRUE but every minimal support spans
the whole weight component. The exponent is set by the socle weight of
the (q,c)-primary ideal I_d: s(d) = 14, 21, 30, 39 for d = 4..7.

Default run (<60 s): d=4,5,6 exact (P1, P2, socle weights, d=4 cofactors).
`--d D [--N N]`: modular ranks at both embeddings for one larger degree;
`--cert` adds the exact Dixon certificate (d=7 exceeds the 10-minute local
cap: cluster); `--full A B`: full-row-rank tests at weights A..B (exact
spanning, e.g. `--d 7 --full 40 46` for b^4 in I_7).
"""
from __future__ import annotations
import argparse, hashlib, json, signal, sys, time
from fractions import Fraction
from math import gcd, isqrt
sys.set_int_max_str_digits(0)
from flint import fmpq, fmpq_mat, fmpq_mpoly, fmpq_mpoly_ctx, Ordering, nmod_mat

# ---------------------------------------------------------------- field K[y,q,c]
class KP:
    """Element P0+P1*w of K[y,q1..q_(d-2),c], w^2=D, P0,P1 fmpq_mpoly."""
    __slots__ = ('a', 'b', 'ctx')

    def __init__(self, a, b, ctx):
        self.a, self.b, self.ctx = a, b, ctx

    def __bool__(self):
        return not (self.a.is_zero() and self.b.is_zero())

    def _lift(self, o):
        return o if isinstance(o, KP) else self.ctx.const(o)

    def __add__(self, o):
        o = self._lift(o)
        return KP(self.a + o.a, self.b + o.b, self.ctx)
    __radd__ = __add__

    def __neg__(self):
        return KP(-self.a, -self.b, self.ctx)

    def __sub__(self, o):
        return self + (-self._lift(o))

    def __rsub__(self, o):
        return self._lift(o) + (-self)

    def __mul__(self, o):
        o = self._lift(o)
        D = self.ctx.D
        return KP(self.a * o.a + D * (self.b * o.b),
                  self.a * o.b + self.b * o.a, self.ctx)
    __rmul__ = __mul__

    def conj(self):
        return KP(self.a, -self.b, self.ctx)

    def is_const(self):
        return self.a.is_constant() and self.b.is_constant()

    def const_pair(self):
        assert self.is_const()
        return (fmpq(self.a.coefficient(0)) if not self.a.is_zero() else fmpq(0),
                fmpq(self.b.coefficient(0)) if not self.b.is_zero() else fmpq(0))

    def norm_const(self):
        a, b = self.const_pair()
        return a * a - self.ctx.D * b * b

    def inv_const(self):
        """Inverse of a constant unit of K."""
        a, b = self.const_pair()
        n = a * a - self.ctx.D * b * b
        if n == 0:
            raise ZeroDivisionError('non-unit constant of K')
        return self.ctx.const(a / n, -b / n)

    def __truediv__(self, o):
        o = self._lift(o)
        return self * o.inv_const()

    def coeff_y(self):
        """dict n -> KP coefficient of y^n (y is generator 0)."""
        acc = {}
        for part, idx in ((self.a, 0), (self.b, 1)):
            for mon, co in part.terms():
                n = mon[0]
                acc.setdefault(n, [{}, {}])[idx][(0,) + tuple(mon[1:])] = co
        R = self.ctx.R
        return {n: KP(R.from_dict(v[0]), R.from_dict(v[1]), self.ctx)
                for n, v in acc.items()}

    def deg_in(self, i):
        return max(self.a.degrees()[i] if not self.a.is_zero() else -1,
                   self.b.degrees()[i] if not self.b.is_zero() else -1)

    def weight(self):
        """Weight with wt(q_i)=i, wt(c)=d, wt(y)=0; None if inhomogeneous."""
        ws = set()
        for part in (self.a, self.b):
            for mon in part.monoms():
                ws.add(sum(w * e for w, e in zip(self.ctx.weights, mon)))
        return ws

    def nterms(self):
        return len(self.a.monoms()) + len(self.b.monoms())


class Field:
    """K[y,q1..q_(d-2),c] with K=Q(w), w^2=3d."""

    def __init__(self, d):
        self.d = d
        self.D = 3 * d
        names = ('y',) + tuple('q%d' % i for i in range(1, d - 1)) + ('c',)
        self.names = names
        self.R = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
        gens = self.R.gens()
        self.y = KP(gens[0], self.R.from_dict({}), self)
        self.q = [KP(g, self.R.from_dict({}), self) for g in gens[1:-1]]
        self.c = KP(gens[-1], self.R.from_dict({}), self)
        self.weights = (0,) + tuple(range(1, d - 1)) + (d,)
        # leading root: lambda=(3+2w)/(12-16d) solves (6-8d)L^2-3L+3/8=0
        self.lam = self.const(fmpq(3, 12 - 16 * d), fmpq(2, 12 - 16 * d))

    def const(self, a, b=0):
        return KP(self.R.from_dict({(0,) * len(self.names): fmpq(a)}) if a else self.R.from_dict({}),
                  self.R.from_dict({(0,) * len(self.names): fmpq(b)}) if b else self.R.from_dict({}),
                  self)

    @property
    def zero(self):
        return self.const(0)


# ---------------------------------------------------------------- rows R_e
def expanded_E(F, A, q, b, mu1, mu0):
    """E = left minus right of (9), expanded as in (6) of the miner note,
    recomputed here from (9) directly: 6(A-q^2/4+cq/4-by/6)^2-4yAA'
    -6(cq/4-by/6)^2+by q^2-3mu1 y^2 q+6mu0 y^3."""
    y, c = F.y, F.c
    V = c * q * fmpq(1, 4) - b * y * fmpq(1, 6)
    W = V - q * q * fmpq(1, 4)
    Ay = KP(A.a.derivative(0), A.b.derivative(0), F)
    return (6 * (A + W) * (A + W) - 4 * y * A * Ay - 6 * V * V
            + b * y * q * q - 3 * mu1 * y * y * q + 6 * mu0 * y * y * y)


def build_rows(d, verbose=False):
    """Own descending solve. Returns dict(F, q, A, coef a_r, b, mu1, mu0,
    rows R_e for 2d<=e<=4d-4) after verifying every other y-coefficient of
    E vanishes identically."""
    F = Field(d)
    y, c, lam = F.y, F.c, F.lam
    q = ypow(F, d)
    for i, qi in enumerate(F.q, start=1):
        q = q + qi * ypow(F, d - i)
    q = q + c
    a = {0: lam}
    A = lam * ypow(F, 2 * d)
    zero = F.zero
    # top coefficient check: (6-8d) lam^2 - 3 lam + 3/8 = 0
    top = expanded_E(F, A, q, zero, zero, zero).coeff_y().get(4 * d, zero)
    assert not top, 'leading quadratic not satisfied'
    for r in range(1, 2 * d):
        # coefficient of y^(4d-r) is affine in a_r: solve from two evaluations
        b = a.get(2 * d - 1, zero)
        E0 = expanded_E(F, A, q, b, zero, zero).coeff_y().get(4 * d - r, zero)
        A1 = A + ypow(F, 2 * d - r)
        b1 = F.const(1) if r == 2 * d - 1 else b
        E1 = expanded_E(F, A1, q, b1, zero, zero).coeff_y().get(4 * d - r, zero)
        unit = E1 - E0
        assert unit.is_const(), 'pivot is not a constant'
        expect = (12 - 16 * d + 4 * r) * lam - 3
        if r == 2 * d - 1:
            expect = (6 - 8 * d) * lam - fmpq(3, 2)
        assert not (unit - expect), 'pivot differs from the note (5)'
        ar = -(E0 / unit)
        a[r] = ar
        A = A + ar * ypow(F, 2 * d - r)
        if verbose:
            print('  a_%d: terms=%d weight=%s' % (r, ar.nterms(), sorted(ar.weight())))
    b = a[2 * d - 1]
    a[2 * d] = -(c * c) * fmpq(1, 4)
    A = A + a[2 * d]
    mu1 = -(c * a[2 * d - 2]) * fmpq(1, 3)
    E0 = expanded_E(F, A, q, b, mu1, zero).coeff_y().get(3, zero)
    mu0 = -(E0 * fmpq(1, 6))
    assert not (mu0 - b * a[2 * d - 2] * fmpq(1, 3)), 'mu0 differs from (3)'
    E = expanded_E(F, A, q, b, mu1, mu0).coeff_y()
    for n in list(range(0, 4)) + list(range(2 * d + 1, 4 * d + 1)):
        assert not E.get(n), 'coefficient y^%d does not vanish' % n
    rows = {e: E.get(4 * d - e, zero) for e in range(2 * d, 4 * d - 3)}
    for e, R in rows.items():
        assert R.weight() == {e}, 'row weight mismatch at e=%d' % e
    assert set(E) <= set(4 * d - e for e in rows), 'unexpected extra coefficient'
    return dict(d=d, F=F, q=q, A=A, a=a, b=b, mu1=mu1, mu0=mu0, rows=rows)


def ypow(F, n):
    return KP(F.R.gen(0) ** n, F.R.from_dict({}), F)


# ---------------------------------------------------------------- module (13)
def c_split(F, P, maxdeg):
    """Coefficients of P as a polynomial in c (generator -1)."""
    out = [[{}, {}] for _ in range(maxdeg + 1)]
    for part, idx in ((P.a, 0), (P.b, 1)):
        for mon, co in part.terms():
            k = mon[-1]
            assert k <= maxdeg, 'unexpected c-degree %d' % k
            out[k][idx][tuple(mon[:-1]) + (0,)] = co
    return [KP(F.R.from_dict(v[0]), F.R.from_dict(v[1]), F) for v in out]


def build_module(M):
    """The rank-two presentation: phi=c^2+ell*c+h (R_(2d)/eta_d), every
    other row reduced modulo phi to sigma_e+rho_e*c, its c-multiple
    (-rho_e*h, sigma_e-rho_e*ell), b=u*c+v and the targets b^N mod phi for
    N=1,2,3, each obtained by exact division in c."""
    d, F, rows, b = M['d'], M['F'], M['rows'], M['b']
    c = F.c
    h0, l0, eta = c_split(F, rows[2 * d], 2)
    assert eta.is_const(), 'c^2 coefficient of R_(2d) is not constant'
    a_, b_ = eta.const_pair()
    norm = eta.norm_const()
    expect = fmpq(-(d - 3) * (27 * d ** 3 - 64 * d ** 2 + 48 * d - 9),
                  4 * (3 * d - 4) ** 2 * (4 * d - 3))
    assert norm == expect, 'norm of eta_d differs from (12)'
    inv = eta.inv_const()
    ell, h = l0 * inv, h0 * inv
    phi = c * c + ell * c + h
    assert not (phi * eta - rows[2 * d])
    cols, colw, sig, rho = [], [], {}, {}
    for e in range(2 * d + 1, 4 * d - 3):
        P = rows[e]
        p = c_split(F, P, e // d)
        # reduce sum p_k c^k modulo phi from the top (c^2=-ell c-h)
        hi = [F.zero, F.zero]
        s, r = p[0], p[1]
        # Horner-like: c^k mod phi computed iteratively
        ck = [(F.const(1), F.zero), (F.zero, F.const(1))]
        for k in range(2, len(p)):
            s0, s1 = ck[-1]
            ck.append((-(s1 * h), s0 - s1 * ell))       # c*(s0+s1 c) mod phi
        for k in range(2, len(p)):
            s = s + p[k] * ck[k][0]
            r = r + p[k] * ck[k][1]
        # exact check: P - (s + r c) is divisible by phi
        assert exact_divisible(F, P - s - r * c, phi), 'reduction failed e=%d' % e
        sig[e], rho[e] = s, r
        cols.append((s, r)); colw.append(e)
        cols.append((-(r * h), s - r * ell)); colw.append(e + d)
    assert len(cols) == 4 * d - 8
    v, u = c_split(F, b, 1)
    targets = {}
    t = (v, u)
    targets[1] = t
    for N in (2, 3):
        s0, s1 = t
        # (s0+s1 c)(v+u c) mod phi
        t = (s0 * v - s1 * u * h, s0 * u + s1 * v - s1 * u * ell)
        targets[N] = t
    cub = (v * v * v - 3 * u * u * v * h + u * u * u * ell * h,
           3 * u * v * v - 3 * u * u * v * ell + u * u * u * (ell * ell - h))
    assert not (cub[0] - targets[3][0]) and not (cub[1] - targets[3][1]), '(14)'
    return dict(M=M, eta=eta, ell=ell, h=h, phi=phi, u=u, v=v, sigma=sig,
                rho=rho, cols=cols, colw=colw, targets=targets)


def exact_divisible(F, P, phi):
    """P divisible by the monic-in-c quadratic phi: synthetic division."""
    if not P:
        return True
    p = c_split(F, P, max(P.deg_in(len(F.names) - 1), 0))
    ell, h = c_split(F, phi, 2)[1], c_split(F, phi, 2)[0]
    # divide from the top: coefficients p[k], k descending
    p = list(p)
    for k in range(len(p) - 1, 1, -1):
        qk = p[k]
        p[k - 1] = p[k - 1] - qk * ell
        p[k - 2] = p[k - 2] - qk * h
        p[k] = F.zero
    return not p[0] and not p[1]


# ---------------------------------------------------------------- miner cross-check
def miner_to_KP(F, P):
    """Map a miner Quad a+b*x (x the miner's root generator) to KP over
    w: x=(3d-w)/(6(2d-1)); a+b*x = (a+3d*b/(6(2d-1))) - (b/(6(2d-1))) w."""
    d = F.d
    s = fmpq(1, 6 * (2 * d - 1))
    def conv(poly):
        dct = {}
        for mon, co in poly.items():
            dct[(0,) + tuple(int(e) for e in mon)] = fmpq(int(co.numerator), int(co.denominator))
        return F.R.from_dict(dct)
    A, B = conv(P.a), conv(P.b)
    return KP(A + (3 * d) * s * B, -s * B, F)


def compare_with_miner(d):
    """P1: my rows, b and module columns equal the miner's under the root
    isomorphism (the miner's files are imported for comparison only)."""
    from check_r5_resj_miner import build as miner_build
    from check_r5_resj_companion import build_companion
    M = build_rows(d)
    F = M['F']
    mm = miner_build(d, verify=True)
    assert not (M['b'] - miner_to_KP(F, mm['b'])), 'b differs from miner'
    for e in M['rows']:
        assert not (M['rows'][e] - miner_to_KP(F, mm['E'][e])), 'row %d differs' % e
    W = build_module(M)
    cm = build_companion(d, mm)
    for name in ('ell', 'h', 'u', 'v'):
        assert not (W[name] - miner_to_KP(F, cm[name])), name + ' differs'
    for (s, r), (s2, r2) in zip(W['cols'], cm['columns']):
        assert not (s - miner_to_KP(F, s2)) and not (r - miner_to_KP(F, r2))
    assert W['colw'] == cm['column_weights']
    for mine, theirs in zip(W['targets'][3], cm['cubic']):
        assert not (mine - miner_to_KP(F, theirs))
    return True


# ---------------------------------------------------------------- weight-T system
def monomials_of_weight(weights, T):
    """All exponent tuples of weight T in variables of the given weights."""
    out = []
    def rec(i, rem, cur):
        if i == len(weights):
            if rem == 0:
                out.append(tuple(cur))
            return
        w = weights[i]
        for e in range(rem // w + 1):
            cur.append(e); rec(i + 1, rem - e * w, cur); cur.pop()
    rec(0, T, [])
    return out


def kp_terms(P):
    """Iterate (monomial tuple without y, (a, b)) for a KP with y-degree 0."""
    acc = {}
    for mon, co in P.a.terms():
        acc.setdefault(tuple(mon[1:]), [fmpq(0), fmpq(0)])[0] += co
    for mon, co in P.b.terms():
        acc.setdefault(tuple(mon[1:]), [fmpq(0), fmpq(0)])[1] += co
    return acc


def build_system(W, N, gens=None, target=None, T=None):
    """K-linear system for b^N mod phi (or an explicit target pair
    (t0, t1) of weight T, T-d) in the S-module (13), restricted to the
    generators with indices in `gens` (default all). Returns dict with
    the sparse K-columns, the K-target, and the labelling."""
    M = W['M']; d, F = M['d'], M['F']
    if target is None:
        target_pair = W['targets'][N]
        T = N * (2 * d - 1)
    else:
        target_pair = target
        assert T is not None
    qw = tuple(range(1, d - 1))
    rowmons = {}
    for comp, wt in ((0, T), (1, T - d)):
        if wt < 0:
            continue
        for m in monomials_of_weight(qw, wt):
            rowmons[(comp, m + (0,))] = len(rowmons)
    columns, labels = [], []
    gens = range(len(W['cols'])) if gens is None else gens
    for k in gens:
        s, r = W['cols'][k]
        wk = W['colw'][k]
        if T - wk < 0:
            continue
        st, rt = kp_terms(s), kp_terms(r)
        for m in monomials_of_weight(qw, T - wk):
            col = {}
            for comp, terms in ((0, st), (1, rt)):
                for mon, (a, b) in terms.items():
                    key = (comp, tuple(x + y for x, y in zip(mon, m + (0,))))
                    col[rowmons[key]] = (a, b)
            columns.append(col); labels.append((k, m))
    target = {}
    for comp, P in enumerate(target_pair):
        for mon, (a, b) in kp_terms(P).items():
            target[rowmons[(comp, mon)]] = (a, b)
    return dict(W=W, N=N, T=T, rowmons=rowmons, nrows=len(rowmons),
                columns=columns, labels=labels, target=target)


def doubled_entries(sysm, D):
    """Q-linear doubling: (a+bw)(z0+z1 w) -> rows (re, im), cols (z0, z1)."""
    R, C = sysm['nrows'], len(sysm['columns'])
    ent = {}
    for j, col in enumerate(sysm['columns']):
        for i, (a, b) in col.items():
            ent[(2 * i, 2 * j)] = a; ent[(2 * i, 2 * j + 1)] = D * b
            ent[(2 * i + 1, 2 * j)] = b; ent[(2 * i + 1, 2 * j + 1)] = a
    tgt = {}
    for i, (a, b) in sysm['target'].items():
        tgt[2 * i] = a; tgt[2 * i + 1] = b
    return 2 * R, 2 * C, ent, tgt


# ---------------------------------------------------------------- modular solve
PRIMES_START = (1 << 62) + 135  # scanned upward with a primality test

def next_primes(n, start=PRIMES_START):
    out, p = [], start
    while len(out) < n:
        if is_probable_prime(p):
            out.append(p)
        p += 2
    return out


def is_probable_prime(n):
    if n < 2:
        return False
    for sp in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % sp == 0:
            return n == sp
    dd, s = n - 1, 0
    while dd % 2 == 0:
        dd //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, dd, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def fmpq_mod(v, p):
    num, den = int(v.numer()), int(v.denom())
    if den % p == 0:
        raise ZeroDivisionError('denominator divisible by prime')
    return num % p * pow(den, -1, p) % p


def rat_reconstruct(r, m):
    """Wang rational reconstruction of r mod m; None if it fails."""
    r %= m
    bound = isqrt(m // 2)
    r0, r1 = m, r
    s0, s1 = 0, 1
    while r1 > bound:
        qt = r0 // r1
        r0, r1 = r1, r0 - qt * r1
        s0, s1 = s1, s0 - qt * s1
    if s1 == 0 or abs(s1) > bound:
        return None
    if s1 < 0:
        r1, s1 = -r1, -s1
    if gcd(r1, s1) != 1:
        return None
    return Fraction(r1, s1)


def crt_pair(a1, m1, a2, m2):
    """Combine a1 mod m1 and a2 mod m2 (coprime)."""
    t = (a2 - a1) * pow(m1, -1, m2) % m2
    return a1 + m1 * t, m1 * m2


def modular_particular(R2, C2, ent, tgt, p):
    """rref of the doubled augmented system mod p: returns (rank,
    consistent, pivot columns, particular solution dict col->value)."""
    flat = [0] * (R2 * (C2 + 1))
    for (i, j), v in ent.items():
        flat[i * (C2 + 1) + j] = fmpq_mod(v, p)
    for i, v in tgt.items():
        flat[i * (C2 + 1) + C2] = fmpq_mod(v, p)
    A = nmod_mat(R2, C2 + 1, flat, p)
    Rf, rank = A.rref()
    pivots, sol = [], {}
    consistent = True
    for i in range(rank):
        row = [int(Rf[i, j]) for j in range(C2 + 1)]
        j = next(k for k, v in enumerate(row) if v)
        if j == C2:
            consistent = False
            break
        pivots.append(j)
        sol[j] = row[C2]
    return rank, consistent, tuple(pivots), sol


def solve_reconstruct(R2, C2, ent, tgt, max_primes=40, verbose=False):
    """Multimodular particular solution (free variables 0) with rational
    reconstruction. Returns dict(status, rank, pivots, solution) where
    solution maps doubled column index -> Fraction; status in
    {'inconsistent-modular', 'reconstructed', 'unstable'}."""
    primes = next_primes(max_primes)
    acc, mod, profile = None, 1, None
    last = None
    for p in primes:
        rank, cons, piv, sol = modular_particular(R2, C2, ent, tgt, p)
        if not cons:
            return dict(status='inconsistent-modular', rank=rank, prime=p)
        if profile is None:
            profile, acc, mod = (rank, piv), {j: v for j, v in sol.items()}, p
        elif (rank, piv) != profile:
            if verbose:
                print('  prime %d: pivot profile differs (rank %d), skipped' % (p, rank))
            continue
        else:
            acc = {j: crt_pair(acc[j], mod, sol[j], p)[0] for j in acc}
            mod *= p
        rec = {}
        ok = True
        for j, v in acc.items():
            f = rat_reconstruct(v, mod)
            if f is None:
                ok = False; break
            rec[j] = f
        if verbose:
            print('  prime %d: rank %d, modulus bits %d, reconstruction %s'
                  % (p, rank, mod.bit_length(), 'ok' if ok else 'fails'))
        if ok and last is not None and rec == last:
            return dict(status='reconstructed', rank=rank, pivots=piv,
                        solution=rec, modulus_bits=mod.bit_length(), nprimes=len(str(mod)))
        last = rec if ok else None
    return dict(status='unstable', rank=profile[0] if profile else None)


# ---------------------------------------------------------------- exact verification
def cofactors_from_solution(sysm, sol):
    """Group the doubled solution into S-cofactors z_k in K[q] per module
    generator k (dict k -> KP)."""
    F = sysm['W']['M']['F']
    per = {}
    for j, (k, m) in enumerate(sysm['labels']):
        z0 = sol.get(2 * j, Fraction(0)); z1 = sol.get(2 * j + 1, Fraction(0))
        if z0 == 0 and z1 == 0:
            continue
        mon = (0,) + m + (0,)
        per.setdefault(k, [{}, {}])
        if z0:
            per[k][0][mon] = fmpq(z0.numerator, z0.denominator)
        if z1:
            per[k][1][mon] = fmpq(z1.numerator, z1.denominator)
    return {k: KP(F.R.from_dict(v[0]), F.R.from_dict(v[1]), F) for k, v in per.items()}


def verify_cofactors(W, N, cof):
    """EXACT: sum_k cof_k * generator_k == b^N mod phi in K[q]^2, and the
    lifted identity sum_k cof_k*(c^(k odd))*R_e + w*phi == b^N in K[q,c]."""
    F = W['M']['F']; c = F.c; d = W['M']['d']
    acc0, acc1 = F.zero, F.zero
    for k, z in cof.items():
        s, r = W['cols'][k]
        acc0 = acc0 + z * s
        acc1 = acc1 + z * r
    t0, t1 = W['targets'][N]
    if (acc0 - t0) or (acc1 - t1):
        return False
    # lift: element sum_k z_k c^(k%2) R_(e_k) - b^N must be divisible by phi
    lifted = F.zero
    for k, z in cof.items():
        e = 2 * d + 1 + k // 2
        term = z * W['M']['rows'][e]
        if k % 2:
            term = term * c
        lifted = lifted + term
    bN = F.const(1)
    for _ in range(N):
        bN = bN * W['M']['b']
    return exact_divisible(F, lifted - bN, W['phi'])


# ---------------------------------------------------------------- M2 export (oracle)
def kp_str(P):
    """String a + (b)*w of a KP (y-degree 0), CAS-readable."""
    a = P.a.str().replace('y', 'y') if not P.a.is_zero() else '0'
    b = P.b.str() if not P.b.is_zero() else '0'
    return '(%s)+(%s)*w' % (a, b)


def export_m2(M, path, degree_limit, targets=(3, 2)):
    """Macaulay2 script: GB of the residual ideal over K=QQ[w]/(w^2-3d)
    truncated at the weighted DegreeLimit and normal forms of b^N."""
    d, F = M['d'], M['F']
    names = ','.join(F.names[1:])
    weights = ','.join(str(w) for w in F.weights[1:])
    lines = ['K = toField(QQ[w]/(w^2-%d));' % (3 * d),
             'S = K[%s, Degrees => {%s}, MonomialOrder => GRevLex];' % (names, weights),
             'I = ideal(%s);' % ', '.join(kp_str(R) for e, R in sorted(M['rows'].items())),
             'b = %s;' % kp_str(M['b']),
             'G = gb(I, DegreeLimit => %d);' % degree_limit]
    for N in targets:
        lines.append('r%d = b^%d %% G;' % (N, N))
        lines.append('print("b^%d in I truncated at weight %d: " | toString(r%d == 0));' % (N, degree_limit, N))
    lines.append('exit 0;')
    with open(path, 'w') as f:
        f.write('\n'.join(lines) + '\n')
    return path


def export_m2_modp(M, path, p, root_sign=1, powers=(3, 4, 5, 6)):
    """MODULAR oracle script: full weighted GB over ZZ/p at ONE root
    w -> +-sqrt(3d) mod p (p with 3d a quadratic residue), Hilbert series,
    dimension, and normal forms of b^N. Labelled MODULAR."""
    from sympy.ntheory import sqrt_mod
    d, F = M['d'], M['F']
    s = sqrt_mod(3 * d, p)
    assert s is not None, 'need 3d to be a square mod p'
    s = s * root_sign % p
    names = ','.join(F.names[1:])
    weights = ','.join(str(w) for w in F.weights[1:])
    def kstr(P):
        return '(%s)+(%s)*%d' % (P.a.str() if not P.a.is_zero() else '0',
                                 P.b.str() if not P.b.is_zero() else '0', s)
    lines = ['S = ZZ/%d[%s, Degrees => {%s}, MonomialOrder => GRevLex];' % (p, names, weights),
             'I = ideal(%s);' % ', '.join(kstr(R) for e, R in sorted(M['rows'].items())),
             'b = %s;' % kstr(M['b']),
             'G = gb I;',
             'print("dim S/I: " | toString(dim I));',
             'print("degrees of GB elements: " | toString(sort apply(flatten entries gens G, f -> (degree f)#0)));',
             'H = hilbertSeries(I, Reduce => true); print("hilbert series: " | toString H);']
    for N in powers:
        lines.append('print("b^%d in I (mod %d, root %d): " | toString(b^%d %% G == 0));' % (N, p, s, N))
    lines.append('exit 0;')
    with open(path, 'w') as f:
        f.write('\n'.join(lines) + '\n')
    return path


# ---------------------------------------------------------------- embedded modular rank
def sqrt_mod_prime(a, p):
    """Tonelli-Shanks; None if a is not a square mod p."""
    a %= p
    if a == 0:
        return 0
    if pow(a, (p - 1) // 2, p) != 1:
        return None
    if p % 4 == 3:
        return pow(a, (p + 1) // 4, p)
    qq, s = p - 1, 0
    while qq % 2 == 0:
        qq //= 2; s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, cc, t, r = s, pow(z, qq, p), pow(a, qq, p), pow(a, (qq + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p; i += 1
        bb = pow(cc, 1 << (m - i - 1), p)
        m, cc, t, r = i, bb * bb % p, t * bb * bb % p, r * bb % p
    return r


def embedded_rank(sysm, D, p, sign=1, with_target=False):
    """Rank mod p of the K-system at the embedding w -> sign*sqrt(D) mod p
    (p must split), optionally of the augmented [M | target]. A rank equal
    to the number of rows is an EXACT certificate that the columns span
    the whole weight component over K (nonzero minor lifts)."""
    s = sqrt_mod_prime(D, p)
    assert s is not None, 'prime does not split'
    s = s * sign % p
    R, C = sysm['nrows'], len(sysm['columns'])
    Cc = C + (1 if with_target else 0)
    A = nmod_mat(R, Cc, p)
    for j, col in enumerate(sysm['columns']):
        for i, (a, b) in col.items():
            A[i, j] = (fmpq_mod(a, p) + fmpq_mod(b, p) * s) % p
    if with_target:
        for i, (a, b) in sysm['target'].items():
            A[i, C] = (fmpq_mod(a, p) + fmpq_mod(b, p) * s) % p
    return A.rank(), R, C


# ---------------------------------------------------------------- specialization q_i -> 0
def specialize_zero(sysm, killed):
    """The system modulo the ideal (q_i : i in killed) (1-based indices
    into q1..q_(d-2)): rows and multipliers avoiding the killed variables.
    Nonmembership after specialization implies nonmembership before
    (enlarging the ideal); membership does NOT lift back."""
    kill = set(k - 1 for k in killed)
    def clean(mon):
        return all(mon[i] == 0 for i in kill)
    rowmap, rowmons = {}, {}
    for (comp, mon), i in sysm['rowmons'].items():
        if clean(mon):
            rowmap[i] = len(rowmons); rowmons[(comp, mon)] = rowmap[i]
    columns, labels = [], []
    for col, (k, m) in zip(sysm['columns'], sysm['labels']):
        if not clean(m):
            continue
        newcol = {rowmap[i]: v for i, v in col.items() if i in rowmap}
        if newcol:
            columns.append(newcol); labels.append((k, m))
    target = {rowmap[i]: v for i, v in sysm['target'].items() if i in rowmap}
    return dict(W=sysm['W'], N=sysm['N'], T=sysm['T'], rowmons=rowmons,
                nrows=len(rowmons), columns=columns, labels=labels,
                target=target, killed=tuple(sorted(killed)))


# ---------------------------------------------------------------- exact nonmembership (Dixon)
def _nmod_from_entries(R, C, ent, p, transpose=False):
    if transpose:
        flat = [0] * (C * R)
        for (i, j), v in ent.items():
            flat[j * R + i] = fmpq_mod(v, p)
        return nmod_mat(C, R, flat, p)
    flat = [0] * (R * C)
    for (i, j), v in ent.items():
        flat[i * C + j] = fmpq_mod(v, p)
    return nmod_mat(R, C, flat, p)


def _pivot_columns(A):
    Rf, rank = A.rref()
    piv, ncols = [], A.ncols()
    for i in range(rank):
        for j in range(ncols):
            if int(Rf[i, j]):
                piv.append(j); break
    return piv, rank


def exact_nonmembership_certificate(sysm, D, p, verbose=False):
    """EXACT certificate that the target is not in the K-column span:
    a rational vector y on the doubled rows with y*M'=0 and y*t'!=0.
    The pivot structure is chosen modulo p; the vector is solved exactly
    (flint Dixon) and verified exactly. Returns dict or None."""
    R2, C2, ent, tgt = doubled_entries(sysm, D)
    aug = dict(ent)
    for i, v in tgt.items():
        aug[(i, C2)] = v
    t0 = time.time()
    # independent rows of [M'|t']: pivot columns of its transpose
    Pp, rank_aug = _pivot_columns(_nmod_from_entries(R2, C2 + 1, aug, p, transpose=True))
    # among them, independent rows of M' and the one dependent row f
    pos = {i: k for k, i in enumerate(Pp)}
    sub = {(pos[i], j): v for (i, j), v in ent.items() if i in pos}
    piv_rows, rank_M = _pivot_columns(_nmod_from_entries(len(Pp), C2, sub, p, transpose=True))
    if rank_aug != rank_M + 1:
        return None
    P = [Pp[k] for k in piv_rows]
    f = [Pp[k] for k in range(len(Pp)) if k not in set(piv_rows)][0]
    # independent columns of M'[P,:]
    posP = {i: k for k, i in enumerate(P)}
    subP = {(posP[i], j): v for (i, j), v in ent.items() if i in posP}
    Q, rank_P = _pivot_columns(_nmod_from_entries(len(P), C2, subP, p))
    assert rank_P == len(P) == len(Q)
    if verbose:
        print('  modular pivot structure: rank %d, free row %d (%.1fs)' % (rank_M, f, time.time() - t0), flush=True)
    # exact solve alpha * B = M'[f, Q]  <=>  B^T alpha^T = rhs^T
    n = len(P)
    posQ = {j: k for k, j in enumerate(Q)}
    Bt = fmpq_mat(n, n)
    for (i, j), v in ent.items():
        if i in posP and j in posQ:
            Bt[posQ[j], posP[i]] = v
    rhs = fmpq_mat(n, 1)
    for (i, j), v in ent.items():
        if i == f and j in posQ:
            rhs[posQ[j], 0] = v
    t1 = time.time()
    alpha = Bt.solve(rhs, algorithm='dixon')
    if verbose:
        print('  exact Dixon solve %dx%d: %.1fs' % (n, n, time.time() - t1), flush=True)
    y = {P[k]: Fraction(int(alpha[k, 0].numer()), int(alpha[k, 0].denom())) for k in range(n)}
    y[f] = Fraction(-1)
    # exact verification, integer arithmetic per column
    t2 = time.time()
    den = 1
    for v in y.values():
        den = den * v.denominator // gcd(den, v.denominator)
    Y = {i: int(v * den) for i, v in y.items()}
    cols = {}
    for (i, j), v in ent.items():
        if i in Y:
            cols.setdefault(j, []).append((i, v))
    for j, lst in cols.items():
        cd = 1
        for _, v in lst:
            dv = int(v.denom()); cd = cd * dv // gcd(cd, dv)
        acc = 0
        for i, v in lst:
            acc += Y[i] * (int(v.numer()) * (cd // int(v.denom())))
        if acc != 0:
            return dict(status='verification-failed', column=j)
    cd, acc = 1, 0
    for i, v in tgt.items():
        dv = int(v.denom()); cd = cd * dv // gcd(cd, dv)
    for i, v in tgt.items():
        if i in Y:
            acc += Y[i] * (int(v.numer()) * (cd // int(v.denom())))
    if acc == 0:
        return dict(status='verification-failed', column='target')
    hbits = max(max(abs(v.numerator), v.denominator).bit_length() for v in y.values())
    if verbose:
        print('  exact verification y*M=0, y*t!=0: %.1fs, support %d, height %d bits' % (time.time() - t2, len(y), hbits), flush=True)
    digest = hashlib.sha256(json.dumps([[i, format(y[i].numerator, 'x'), format(y[i].denominator, 'x')] for i in sorted(y)]).encode()).hexdigest()
    return dict(status='NOT-IN-EXACT', rank=rank_M // 2, support=len(y), height_bits=hbits,
                free_row=f, sha256=digest, y=y)


# ---------------------------------------------------------------- socle weight
def monomial_kp(F, exps):
    """Monomial q^exps (exps over q1..q_(d-2), c=0) as a KP."""
    return KP(F.R.from_dict({(0,) + tuple(exps) + (0,): fmpq(1)}), F.R.from_dict({}), F)


def full_component_in_ideal(W, t, p, sign=1):
    """EXACT test that the whole weight-t component of S[c]/(phi) lies in
    the module (13): full row rank of the weight-t system modulo a split
    prime (any target; the zero target is used)."""
    F = W['M']['F']
    S = build_system(W, None, target=(F.zero, F.zero), T=t)
    rk, R, C = embedded_rank(S, 3 * W['M']['d'], p, sign)
    return rk == R, rk, R, C


def socle_certificate(W, s, p, p0, tries=200):
    """EXACT: some monomial of weight s (q-variables only, c-degree 0) is
    not in I_d, by a left-kernel certificate; returns (exps, cert)."""
    d, F = W['M']['d'], W['M']['F']
    for exps in monomials_of_weight(tuple(range(1, d - 1)), s)[:tries]:
        S = build_system(W, None, target=(monomial_kp(F, exps), F.zero), T=s)
        rk = embedded_rank(S, 3 * d, p, 1)[0]
        rka = embedded_rank(S, 3 * d, p, 1, with_target=True)[0]
        if rka > rk:
            cert = exact_nonmembership_certificate(S, 3 * d, p0)
            if cert and cert['status'] == 'NOT-IN-EXACT':
                return exps, cert
    return None, None


# ---------------------------------------------------------------- weighted substitutions
def substitute_module(W, images):
    """Apply the weight-preserving ring map q_i -> images[i] (fmpq_mpoly of
    the same context, y- and c-free) to every module column and target.
    Nonmembership in the image module implies nonmembership in (13);
    membership does not lift back."""
    F = W['M']['F']
    args = list(F.R.gens())
    for i, img in images.items():
        args[i] = img
    def psi(P):
        return KP(P.a.compose(*args), P.b.compose(*args), F)
    W2 = dict(W)
    W2['cols'] = [(psi(s), psi(r)) for s, r in W['cols']]
    W2['targets'] = {N: (psi(t0), psi(t1)) for N, (t0, t1) in W['targets'].items()}
    W2['killed'] = tuple(sorted(images))
    return W2


def substituted_system(W, N, images):
    """System of the image module with the substituted variables removed."""
    W2 = substitute_module(W, images)
    S = build_system(W2, N)
    return specialize_zero(S, W2['killed'])


# ---------------------------------------------------------------- truncated Macaulay system in K[q,c]
def macaulay_system(M, T, target, qweight_max=None):
    """Weight-T Macaulay system of the ideal (R_(2d),...,R_(4d-4)) in
    K[q1..q_(d-2),c] (c kept as a variable), rows restricted to monomials
    whose q-part has weight <= qweight_max (i.e. the ideal enlarged by the
    monomial ideal of q-weight > qweight_max; nonmembership there implies
    nonmembership in I_d). Same sparse format as build_system."""
    d, F = M['d'], M['F']
    wts = tuple(range(1, d - 1)) + (d,)
    rowmons = {}
    for m in monomials_of_weight(wts, T):
        if qweight_max is None or sum(i * e for i, e in zip(range(1, d - 1), m[:-1])) <= qweight_max:
            rowmons[(0, m)] = len(rowmons)
    columns, labels = [], []
    for e, R in sorted(M['rows'].items()):
        if T - e < 0:
            continue
        rt = kp_terms(R)
        for m in monomials_of_weight(wts, T - e):
            col = {}
            for mon, (a, b) in rt.items():
                key = (0, tuple(x + y for x, y in zip(mon, m)))
                if key in rowmons:
                    col[rowmons[key]] = (a, b)
            if col:
                columns.append(col); labels.append((e, m))
    tgt = {}
    for mon, (a, b) in kp_terms(target).items():
        key = (0, mon)
        if key in rowmons:
            tgt[rowmons[key]] = (a, b)
    return dict(W=None, N=None, T=T, rowmons=rowmons, nrows=len(rowmons),
                columns=columns, labels=labels, target=tgt, qweight_max=qweight_max)


# ---------------------------------------------------------------- exports for cluster jobs
def export_system(sysm, D, path):
    """Sparse K-system as gzipped JSON: rows, cols, D, entries [i,j,a,b]
    with a,b rational strings, target [i,a,b]."""
    import gzip
    ent = []
    for j, col in enumerate(sysm['columns']):
        for i, (a, b) in col.items():
            ent.append([i, j, str(a), str(b)])
    tgt = [[i, str(a), str(b)] for i, (a, b) in sysm['target'].items()]
    obj = dict(rows=sysm['nrows'], cols=len(sysm['columns']), D=D, T=sysm['T'],
               entries=ent, target=tgt)
    with gzip.open(path, 'wt') as f:
        json.dump(obj, f)
    h = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    return len(ent), h


def export_singular_modp(M, path, p, root_sign=1, powers=(3, 4, 5, 6)):
    """MODULAR Singular script (cluster): weighted std over ZZ/p at ONE
    root, vdim, socle weight from kbase, normal forms of b^N."""
    d, F = M['d'], M['F']
    s = sqrt_mod_prime(3 * d, p)
    assert s is not None, 'need 3d to be a square mod p'
    s = s * root_sign % p
    names = ','.join(F.names[1:])
    weights = ','.join(str(w) for w in F.weights[1:])
    def kstr(P):
        return '(%s)+(%s)*%d' % (P.a.str() if not P.a.is_zero() else '0',
                                 P.b.str() if not P.b.is_zero() else '0', s)
    lines = ['ring r = %d, (%s), wp(%s);' % (p, names, weights),
             'option(redSB);',
             'ideal I = %s;' % ', '.join(kstr(R) for e, R in sorted(M['rows'].items())),
             'poly b = %s;' % kstr(M['b']),
             'int t0 = timer;',
             'ideal G = std(I);',
             'print("std seconds: " + string(timer - t0));',
             'print("dim: " + string(dim(G)));',
             'print("vdim (colength): " + string(vdim(G)));',
             'ideal K = kbase(G);',
             'int mx = 0; int i;',
             'for (i = 1; i <= size(K); i++) { if (deg(K[i]) > mx) { mx = deg(K[i]); } }',
             'print("socle weight (max weighted degree of a standard monomial): " + string(mx));',
             'int cnt = 0; for (i = 1; i <= size(K); i++) { if (deg(K[i]) == mx) { cnt++; } }',
             'print("HF at socle weight: " + string(cnt));']
    for N in powers:
        lines.append('print("b^%d in I (mod %d, root %d): " + string(reduce(b^%d, G) == 0));' % (N, p, s, N))
    lines.append('quit;')
    with open(path, 'w') as f:
        f.write('\n'.join(lines) + '\n')
    return path

# ---------------------------------------------------------------- regression
RECORDED = {
    # exact nonmembership certificates (d, target): sha256 of the kernel vector
    (4, 'b^2'): '9b354c6389e33ea3127cac43675bf6c7fe6baf1cf24ba8bc9e464a383ee7e258',
    (5, 'b^2'): 'bb985a607acb0d15c4f45bd4337960a846084627f3e9b2e001ebf6db5e69d1ca',
    (6, 'b^2'): 'cb14170e4e56bdcccc0999528df768cb09fb9b8b60564f1579022a5ce51cbb15',
    (4, 'socle'): ((0, 7), '9b354c6389e33ea3127cac43675bf6c7fe6baf1cf24ba8bc9e464a383ee7e258'),
    (5, 'socle'): ((0, 0, 7), 'ce54f8a9e201259bd1a4c76441690feae1fd2a59dc1543ec769a70781bc98ba9'),
    (6, 'socle'): ((0, 0, 2, 6), '78a450faabf236aba2711db1baaa6bcecc4d2ff9ccca410f8012ef3bccfe59f1'),
}
SOCLE = {4: 14, 5: 21, 6: 30, 7: 39}
CERT_PRIME = PRIMES_START + 4  # first probable prime >= PRIMES_START (checked at run time)


def split_prime(D, start=PRIMES_START):
    p = start
    while not (is_probable_prime(p) and sqrt_mod_prime(D, p) is not None):
        p += 2
    return p


def check(fast=True):
    t0 = time.time()
    npass = 0
    def ok(msg):
        nonlocal npass
        npass += 1
        print('PASS ' + msg, flush=True)
    for d in (4, 5, 6):
        assert compare_with_miner(d)
        ok('d=%d rows, b, module (13) and cubic target (14) equal the miner (own solve)' % d)
    for d in range(4, 9):
        M = build_rows(d); W = build_module(M)
        assert W['eta'].norm_const() != 0
        ok('d=%d eta_d unit, norm %s = (12); ell, h, u, v weights %s'
           % (d, W['eta'].norm_const(), (sorted(W['ell'].weight()), sorted(W['h'].weight()),
                                         sorted(W['u'].weight()), sorted(W['v'].weight()))))
    p0 = next_primes(1)[0]
    for d in (4, 5, 6):
        M = build_rows(d); W = build_module(M)
        D = 3 * d
        ps = split_prime(D)
        # b: no column of weight 2d-1 at all
        S1 = build_system(W, 1)
        assert S1['nrows'] > 0 and not S1['columns']
        ok('d=%d b itself: weight 2d-1=%d below every generator, not in (13) (exact, by weight)' % (d, 2 * d - 1))
        # b^3: full row rank modulo a split prime at both embeddings (exact)
        S3 = build_system(W, 3)
        for sign in (1, -1):
            rk, R, C = embedded_rank(S3, D, ps, sign)
            assert rk == R, (d, sign, rk, R)
        ok('d=%d b^3 in (13): weight-%d system %dx%d has full row rank mod %d at both embeddings '
           '(nonzero maximal minor lifts to K: EXACT, whole weight component in I_d)' % (d, S3['T'], R, C, ps))
        # b^2: exact nonmembership certificate
        S2 = build_system(W, 2)
        cert = exact_nonmembership_certificate(S2, D, p0)
        assert cert and cert['status'] == 'NOT-IN-EXACT'
        assert cert['sha256'] == RECORDED[(d, 'b^2')], cert['sha256']
        ok('d=%d b^2 not in (13): exact left-kernel vector y (support %d, height %d bits) with y*M=0, y*b^2!=0; sha256 %s'
           % (d, cert['support'], cert['height_bits'], cert['sha256'][:16]))
        # socle weight s(d): an exact non-member monomial of weight s(d) and
        # full row rank at the d consecutive weights s(d)+1..s(d)+d (then
        # every weight > s(d) lies in I_d: each monomial is a variable of
        # weight <= d times a monomial of weight > s(d), induction)
        sw = SOCLE[d]
        exps, scert = socle_certificate(W, sw, ps, p0, tries=3)
        assert exps == RECORDED[(d, 'socle')][0] and scert['sha256'] == RECORDED[(d, 'socle')][1]
        for tt in range(sw + 1, sw + d + 1):
            full, rk, R, C = full_component_in_ideal(W, tt, ps)
            assert full, (d, tt, rk, R)
        ok('d=%d socle weight s=%d EXACT: monomial q^%s of weight %d not in I_d (kernel certificate sha256 %s); '
           'weights %d..%d full row rank => HF_K(t)=0 for all t>%d, I_d is (q,c)-primary, b^N in I_d iff N(2d-1)>%d or ... (N=3 here)'
           % (d, sw, exps, sw, scert['sha256'][:16], sw + 1, sw + d, sw, sw))
    # d=4: explicit cofactors reconstructed and verified exactly, including the lift to K[q,c]
    M = build_rows(4); W = build_module(M); S3 = build_system(W, 3)
    R2, C2, ent, tgt = doubled_entries(S3, 12)
    res = solve_reconstruct(R2, C2, ent, tgt, max_primes=60)
    assert res['status'] == 'reconstructed'
    cof = cofactors_from_solution(S3, res['solution'])
    assert verify_cofactors(W, 3, cof)
    ok('d=4 explicit identity b^3 = sum (m_e + n_e c) R_e mod phi, cofactors on %s, verified in K[q,c] (EXACT)'
       % sorted(set(9 + k // 2 for k in cof)))
    print('%d PASS, %.1fs' % (npass, time.time() - t0))


def transcript(d, N, cert=False, full=None):
    """Larger case, recorded as a transcript: modular ranks at both
    embeddings, optionally the exact certificate (full row rank =>
    membership; Dixon left-kernel vector => nonmembership) and the
    full-row-rank tests at a range of weights."""
    t0 = time.time()
    D = 3 * d
    ps = split_prime(D)
    p0 = next_primes(1)[0]
    M = build_rows(d); W = build_module(M)
    print('d=%d: rows built, eta_d = %s + (%s) w, norm %s, %.1fs' % (
        d, W['eta'].const_pair()[0], W['eta'].const_pair()[1], W['eta'].norm_const(), time.time() - t0), flush=True)
    if full:
        for tt in range(full[0], full[1] + 1):
            t = time.time()
            ok, rk, R, C = full_component_in_ideal(W, tt, ps)
            print('weight %d: rank %d of %d rows (%d columns) mod %d: %s (%.1fs)' % (
                tt, rk, R, C, ps, 'FULL ROW RANK, whole component in I_d (EXACT)' if ok
                else 'not spanned (HF_K >= %d exact)' % (R - C if R > C else 0), time.time() - t), flush=True)
        return
    S = build_system(W, N)
    print('N=%d weight-%d K-system: %d rows x %d columns, built %.1fs' % (
        N, S['T'], S['nrows'], len(S['columns']), time.time() - t0), flush=True)
    if not S['columns']:
        print('VERDICT d=%d N=%d: NOT IN (EXACT, no generator of weight <= %d)' % (d, N, S['T']))
        return
    verdict = None
    for sign in (1, -1):
        t = time.time()
        rk, R, C = embedded_rank(S, D, ps, sign)
        rka = embedded_rank(S, D, ps, sign, with_target=True)[0]
        print('embedding w->%+d sqrt(%d) mod %d: rank %d, augmented %d, rows %d: %s (%.1fs)'
              % (sign, D, ps, rk, rka, R, 'b^%d IN (mod p)' % N if rka == rk else 'b^%d NOT IN (mod p)' % N,
                 time.time() - t), flush=True)
        if rk == R:
            verdict = 'IN-EXACT (full row rank: nonzero maximal minor lifts to K)'
        elif rka == rk:
            verdict = verdict or 'IN-MODULAR (cofactor reconstruction not attempted)'
        else:
            verdict = verdict or 'NOT-IN-MODULAR'
    if verdict.startswith('NOT-IN') and cert:
        t = time.time()
        c = exact_nonmembership_certificate(S, D, p0, verbose=True)
        if c and c['status'] == 'NOT-IN-EXACT':
            verdict = 'NOT-IN-EXACT (left-kernel vector, support %d, height %d bits, sha256 %s)' % (
                c['support'], c['height_bits'], c['sha256'])
        else:
            verdict = 'NOT-IN-MODULAR (exact certificate failed: %s)' % (c and c['status'])
        print('certificate stage %.1fs' % (time.time() - t), flush=True)
    print('VERDICT d=%d N=%d: %s; total %.1fs' % (d, N, verdict, time.time() - t0), flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--d', type=int, help='one larger degree: modular ranks (transcript)')
    ap.add_argument('--N', type=int, default=3)
    ap.add_argument('--cert', action='store_true', help='exact Dixon certificate for a NOT-IN verdict')
    ap.add_argument('--full', type=int, nargs=2, metavar=('A', 'B'), help='full-row-rank tests at weights A..B')
    args = ap.parse_args()
    if args.d is None:
        def expired(*_):
            raise TimeoutError('58-second budget exceeded')
        signal.signal(signal.SIGALRM, expired); signal.alarm(58)
        check()
    else:
        transcript(args.d, args.N, cert=args.cert, full=args.full)
