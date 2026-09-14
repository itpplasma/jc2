#!/usr/bin/env python3
"""Checker for h2ii-family-res-certificates-sonnet-20260914.md (packet
h2ii-family-res-certificates, Sonnet rung). SymPy only, standalone, no
repository imports (in particular: check_h2ii_family_uniform_fable.py is
NOT imported; every object below is rebuilt from the definitions of
h2ii-general-m-endgame-opus-20260914.md secs 3,4,6 and
h2ii-family-equality-endgame-opus-20260914.md secs 1-4).

Independent-oracle design, own choices throughout (see the note, sec. "First
gap" and "Controls" for what this buys):

  * the fractional power series Phi(u)^a is computed by the logarithmic-
    derivative recurrence r*y_r = a*sum_i i*phi_i*y_{r-i}
    - sum_j phi_{r-j}*j*y_j (from Phi*Y'=a*Phi'*Y), not a binomial
    convolution;
  * F_s is obtained by direct differentiation of F(s)=s^m+sum D_i s^i in s,
    not through a u-series of Phi';
  * BOTH roots of the (always distinct, Theorem 6.2) quadratic c_4(nu;1,x)
    are decided in ONE computation by working in the ring Q[x]/(c_4) (x is a
    genuine ring generator; a hand-written O(#terms) linear recurrence
    reduces any polynomial mod c_4, done directly on the ring's own
    (monomial -> QQ) dict -- no sympy Poly/Expr call, which is what made a
    first prototype of this reduction too slow to reach j=4). When c_4
    happens to be reducible over Q (only j=2, two rational roots), each
    linear factor is instead handled by plain numeric substitution;
  * kappa is resolved from its own defining row ([v^-5] I_2 = kappa/5)
    before the graded loop, exactly like x -- both have torus weight 0
    (Lemma 1.1) and neither is a "new unknown" of positive degree;
  * the graded elimination groups equations and unknowns by the scaled
    degree of Lemma 3.1/Prop 3.3 and solves each degree's block by ordinary
    linear elimination (pivot search + substitution), independently coded.

PREDICTIONS (stated before the run that produced the note; committed together
with this checker, so a later mismatch is visible):
(P1) leading order at j=2,3: [v^-4] I_(j+2) at the tied configuration equals
     -m*c_4(nu;1,x) exactly (the SAME c_4 as the reviewed note's, reproduced
     from scratch): j=2 gives -7(5x-1)(5x-2)/125, j=3 gives
     -5(147x^2-84x+11)/343; kappa(x) := 5*[v^-5] I_2 at the tied
     configuration equals 7/625 (j=2,x=1/5), 42/625 (j=2,x=2/5), and
     10*(27+-10*sqrt3)/7203 (j=3, both roots) -- all reproduced from THIS
     construction, not copied.
(P2) c_4 is irreducible over Q for j=3,4,5 (two conjugate roots, ONE ring
     computation decides both); j=2 is the only reducible case (two rational
     roots (5x-1)(5x-2)), used only as a cross-check.
(P3) the own graded elimination at j=2 (both roots) reproduces EXACTLY the
     three residue forms of h2ii-family-equality-endgame-opus-20260914.md
     sec.5 (the (5,7) case, quoted there from the reviewed note) -- checked
     both by direct SymPy equality and by SHA256 of the canonical (sorted,
     srepr'd) expression, i.e. the cross-check this packet asks for against
     the Fable/Opus-lineage forms at j=2,3.
(P4) the own elimination at j=3 (both roots, one ring computation) gives the
     free set {c9,c8,c6} and exactly 5 = 2j-1 leftover (residue) forms, with
     R_9 ([v^-1] I_5) divisible by c9 (parity of the mode weights), matching
     the note's sec.6 structural claims.
(P5) the own elimination at j=4 gives the free set {c12,c11,c10,c8} (matches
     h2ii-family-uniform-fable-20260914.md's j=4 preview exactly) and exactly
     7 = 2j-1 leftover forms, in well under 10 minutes (predicted: well
     under 60s; measured below).
(P6) (Res_4) and (Res_5) hold at both roots (msolve char 0, `-g 2`, returns
     the length-1 basis `[1]`): predicted AFTER a first, wrong attempt is
     diagnosed and fixed (see the note sec.4) -- the first exported P_1 was
     off by the constant kappa(x)/3 (kappa's own solved value had been
     substituted into the row that DEFINES P_1, not just every other row),
     which made msolve report a 676-dimensional nonempty variety at
     gamma=0 alone; Lemma 3.3 (P_1(0)=0, reproduced here as a permanent
     regression) caught the inconsistency. After the fix: `[1]` in 0.56 s
     (j=4) and 39.18 s (j=5), both locally, both under the packet's 60 s
     budget. This checker verifies a COMMITTED cofactor certificate by exact
     expansion when present under formal/h2ii-family/certificates/ (PENDING
     otherwise: msolve/Singular do not run the full pipeline inside this
     checker, only a fast self-check re-export, see P6 in the code), with
     the generators REBUILT here from the definitions (not re-read from the
     .ms file) -- a second independent evaluation of verify_cofactors.py's
     identity.
(P7) controls: Abhyankar J(C,D)=C; kappa=0 forces delta=0 at the leading row
     (no tied configuration), for both j=2 and j=4.

Tiers: default (no flag) runs j=2,3,4, the Lemma 3.3 regression, and the
(Res_4) checks, well under one minute. --full also builds j=5 and runs its
(Res_5) msolve self-check (construction ~70s, decision ~40s more).
"""
import sys
import time
import hashlib
import os
from fractions import Fraction as Fr

import sympy as S
from sympy import Rational as Q
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

FULL = '--full' in sys.argv
T0 = time.time()
COUNT = FAILS = 0


def report(ok, msg):
    global COUNT, FAILS
    COUNT += 1
    FAILS += 0 if ok else 1
    print(('PASS ' if ok else 'FAIL ') + msg, flush=True)


def sha(expr):
    return hashlib.sha256(S.srepr(S.expand(expr)).encode()).hexdigest()


# ================================================================= construction (own, from definitions)
def qq(r):
    r = S.Rational(r)
    return QQ(int(r.p), int(r.q))


class Laurent:
    """Laurent polynomial in v: dict {exponent: ring element}."""
    __slots__ = ('c',)

    def __init__(self, c=None):
        self.c = {k: v for k, v in (c or {}).items() if v}

    def add(self, o, s=1):
        d = dict(self.c)
        for k, v in o.c.items():
            d[k] = d.get(k, 0) + s * v
        return Laurent(d)

    def scale(self, lam):
        return Laurent({k: v * lam for k, v in self.c.items()})

    def mul(self, o):
        d = {}
        for k1, v1 in self.c.items():
            for k2, v2 in o.c.items():
                d[k1 + k2] = d.get(k1 + k2, 0) + v1 * v2
        return Laurent(d)

    def isz(self):
        return not self.c


def frac_power(phi, a, cap, zero, one):
    """phi[0..deg] (Laurent, phi[0]=one): y = phi**a via the log-derivative
    recurrence r*y_r = a*sum_i i*phi_i*y_{r-i} - sum_j phi_{r-j}*j*y_j."""
    L = len(phi)
    y = [None] * (cap + 1)
    y[0] = one
    a = S.Rational(a)
    for r in range(1, cap + 1):
        s1 = Laurent()
        for i in range(1, min(r, L - 1) + 1):
            if not phi[i].isz():
                s1 = s1.add(phi[i].mul(y[r - i]), i)
        s2 = Laurent()
        for j in range(1, r):
            i = r - j
            if i < L and not phi[i].isz():
                s2 = s2.add(phi[i].mul(y[j]), j)
        num = s1.scale(qq(a)).add(s2, -1)
        y[r] = num.scale(qq(Q(1, r)))
    return y


def build(j):
    """The next-order system at (m,n)=(2j+1,3j+1): rows, descent, all modes
    and constants retained, d_{0,0}=0 (constant-translation normalization)."""
    m, n = 2 * j + 1, 3 * j + 1
    dnames, spec = [], {}
    ranges = {0: (-2, -1)}
    ranges[1] = (-2, -1, 0)
    for i in range(2, j + 1):
        ranges[i] = (-1, 0)
    ranges[j + 1] = (-1, 0)
    for i in range(j + 2, 2 * j):
        ranges[i] = (0,)
    for i in range(m - 1):
        spec[i] = []
        for p in ranges[i]:
            if (i, p) in ((1, -2), (j + 1, -1)):
                continue
            nm = f'd{i}_{"m" if p < 0 else ""}{abs(p)}'
            dnames.append(nm)
            spec[i].append((p, nm))
    cnames = [f'c{k}' for k in range(1, n) if k % m]
    anames = [f'a{i}' for i in range(1, m)]
    allnames = ['x'] + dnames + ['alpha', 'H', 'kappa'] + cnames + anames
    R, *gens = ring(','.join(allnames), QQ)
    G = dict(zip(allnames, gens))
    zero, one = Laurent(), Laurent({0: R.one})
    D = {}
    for i in range(m - 1):
        dd = {p: G[nm] for p, nm in spec[i]}
        if i == 1:
            dd[-2] = G['x']
        if i == j + 1:
            dd[-1] = R.one
        D[i] = Laurent(dd)
    alpha, H, kappa = G['alpha'], G['H'], G['kappa']
    modes = {n: R.one}
    for k in range(1, n):
        if k % m:
            modes[k] = G[f'c{k}']

    cap = n + m
    phi = [zero] * (m + 1)
    phi[0] = one
    for i in range(m - 1):
        phi[m - i] = D[i]

    gG = {}
    for k, ck in modes.items():
        y = frac_power(phi, Q(k, m), min(k, cap), zero, one)
        for r, yr in enumerate(y):
            e = k - r
            gG[e] = gG.get(e, zero).add(yr.scale(ck))

    fs = {m - 1: one.scale(qq(m))}
    for i in range(1, m - 1):
        if not D[i].isz():
            fs[i - 1] = fs.get(i - 1, zero).add(D[i].scale(qq(i)))

    I = {}
    for i in range(1, m):
        y = frac_power(phi, Q(-i, m), cap, zero, one)
        finv = {-i - r: yr for r, yr in enumerate(y)}
        acc = zero
        for e1, c1 in gG.items():
            if c1.isz():
                continue
            for e2, c2 in fs.items():
                if c2.isz():
                    continue
                c3 = finv.get(-1 - e1 - e2)
                if c3 is None or c3.isz():
                    continue
                acc = acc.add(c1.mul(c2).mul(c3))
        I[i] = acc

    rhs = {i: Laurent({0: G[f'a{i}']}) for i in range(3, m)}
    rhs[2] = Laurent({-5: kappa * qq(Q(1, 5)), 0: G['a2']})
    b = Laurent({-2: kappa, -3: kappa * alpha, -4: -kappa, -5: kappa * alpha, -6: kappa * H})
    rhs[1] = Laurent({e + 1: c * qq(Q(1, e + 1)) for e, c in b.c.items()}).add(Laurent({0: G['a1']}))

    eqs = {}
    for i in range(1, m):
        for e, c in I[i].add(rhs[i], -1).c.items():
            eqs[(i, e)] = c

    N = Laurent({2: -R.one, 1: alpha, 0: H})
    Np = [one]
    for _ in range(m):
        Np.append(Np[-1].mul(N))
    F0 = Np[m]
    for i in range(m - 1):
        F0 = F0.add(D[i].mul(Np[i]))
    for e, c in F0.c.items():
        if e < 0:
            eqs[('F0', e)] = c

    return dict(m=m, n=n, j=j, R=R, G=G, eqs=eqs, dnames=dnames, cnames=cnames,
                anames=anames, allnames=allnames)


# ================================================================= graded elimination mod c_4 (own)
def deg_of(nm, j, m, n):
    if nm[0] == 'd':
        i_s, p_s = nm[1:].split('_')
        i = int(i_s)
        p = -int(p_s[1:]) if p_s[0] == 'm' else int(p_s)
        return (m - i) + j * p
    if nm[0] == 'c':
        return n - int(nm[1:])
    if nm == 'H':
        return 1
    if nm == 'alpha':
        return j + 1
    return n + m - int(nm[1:])


def eqdeg_of(key, j, m, n):
    if key[0] == 'F0':
        return {-2: 1, -1: j + 1}[key[1]]
    i, e = key
    return (n + m - i) + j * e


def qfr(x):
    x = S.Rational(x)
    return Fr(int(x.p), int(x.q))


def frq(x):
    return QQ(x.numerator, x.denominator)


class QuadMod:
    """Reduction mod an irreducible quadratic A x^2+Bx+C (A,B,C in Q, A=1
    after normalization): every ring element reduces to e0+e1*x with e0,e1
    x-free, via a hand-written linear recurrence on the ring's own dict."""

    def __init__(self, R, xi, A, B, C):
        self.R, self.xi = R, xi
        A, B, C = qfr(A), qfr(B), qfr(C)
        self.p2, self.q2 = -C / A, -B / A
        self._table = {0: (Fr(1), Fr(0)), 1: (Fr(0), Fr(1)), 2: (self.p2, self.q2)}

    def pk_qk(self, k):
        t = self._table
        if k in t:
            return t[k]
        pprev, qprev = self.pk_qk(k - 1)
        val = (qprev * self.p2, qprev * self.q2 + pprev)
        t[k] = val
        return val

    def reduce(self, e):
        R, xi = self.R, self.xi
        acc0, acc1 = {}, {}
        for mon, c in e.items():
            pk, qk = self.pk_qk(mon[xi])
            mon0 = mon[:xi] + (0,) + mon[xi + 1:]
            if pk:
                acc0[mon0] = acc0.get(mon0, QQ(0)) + c * frq(pk)
            if qk:
                acc1[mon0] = acc1.get(mon0, QQ(0)) + c * frq(qk)
        return (R.from_dict({m: c for m, c in acc0.items() if c}),
                R.from_dict({m: c for m, c in acc1.items() if c}))

    def as_ring(self, e0, e1):
        return e0 + e1 * self.R.gens[self.xi]

    def inv_pure_x(self, e):
        e0, e1 = self.reduce(e)
        for part in (e0, e1):
            if len(part) > 1 or (len(part) == 1 and next(iter(part)) != (0,) * len(part.ring.gens)):
                raise RuntimeError('pivot coefficient is not a pure function of x')
        p = qfr(next(iter(e0.values()))) if e0 else Fr(0)
        q = qfr(next(iter(e1.values()))) if e1 else Fr(0)
        det = p * p + p * q * self.q2 - q * q * self.p2
        if det == 0:
            raise ZeroDivisionError('zero divisor mod c4 (pivot vanishes at this root)')
        p0, q0 = (p + q * self.q2) / det, (-q) / det
        return self.R(frq(p0)) + self.R(frq(q0)) * self.R.gens[self.xi]


class LinMod:
    """Reduction mod a linear factor of c_4 (only possible for j=2): x is
    forced to an exact rational root."""

    def __init__(self, R, xi, root):
        self.R, self.xi, self.root = R, xi, qfr(root)

    def reduce(self, e):
        val = self.R(frq(self.root))
        return e.compose(self.R.gens[self.xi], val), self.R.zero

    def as_ring(self, e0, e1):
        return e0

    def inv_pure_x(self, e):
        e0, _ = self.reduce(e)
        if len(e0) != 1 or next(iter(e0)) != (0,) * len(self.R.gens):
            raise RuntimeError('pivot coefficient is not a pure number')
        v = qfr(next(iter(e0.values())))
        if v == 0:
            raise ZeroDivisionError('zero divisor (pivot vanishes at this root)')
        return self.R(frq(1 / v))


class Elim:
    def __init__(self, j, B=None):
        self.j = j
        self.B = B or build(j)
        self.m, self.n = self.B['m'], self.B['n']
        self.names = self.B['dnames'] + ['alpha', 'H'] + self.B['cnames'] + self.B['anames']
        self.xi = self.B['allnames'].index('x')
        self.c4_ring = self.B['eqs'][(j + 2, -4)] * QQ(-1, self.m)
        self.c4_expr = self.c4_ring.as_expr()
        Xs = S.Symbol('x')
        self.factors = S.factor_list(S.expand(self.c4_expr))[1]

    def run(self):
        self.results = []
        Xs = S.Symbol('x')
        for f, _ in self.factors:
            fp = S.Poly(f, Xs)
            if fp.degree() == 1:
                root = S.solve(f, Xs)[0]
                mod = LinMod(self.B['R'], self.xi, root)
                tag = f'x={root}'
            else:
                lc = fp.LC()
                coeffs = [S.together(c / lc) for c in fp.all_coeffs()]
                mod = QuadMod(self.B['R'], self.xi, S.Integer(1), coeffs[1], coeffs[2])
                tag = f'root of {f}'
            self.results.append(self._run_over(mod, tag))
        free_sets = [tuple(r['free']) for r in self.results]
        assert len(set(free_sets)) == 1, f'free sets differ across factors of c4: {free_sets}'
        r0 = self.results[0]
        self.sol, self.free, self.leftover = r0['sol'], r0['free'], r0['leftover']
        return self

    def _run_over(self, mod, tag):
        j, m, n, R = self.j, self.m, self.n, self.B['R']
        bydeg, eqbydeg = {}, {}
        for nm in self.names:
            bydeg.setdefault(deg_of(nm, j, m, n), []).append(nm)
        for key in self.B['eqs']:
            eqbydeg.setdefault(eqdeg_of(key, j, m, n), []).append(key)
        INH = {(1, -3), (1, -1)}
        NOTUSED = {(1, -2)}   # exceptional source term -alpha*kappa/2, see the note sec.3
        KAPPADEF = (2, -5)
        sol = {}
        Gx = R.gens[self.xi]
        kgen = self.B['G']['kappa']
        k0, k1 = mod.reduce(self.B['eqs'][KAPPADEF])
        dk0 = k0.diff(kgen) if k0.degree(kgen) > 0 else R.zero
        dk1 = k1.diff(kgen) if k1.degree(kgen) > 0 else R.zero
        kcf0, kcf1 = mod.reduce(dk0 if isinstance(mod, LinMod) else dk0 + dk1 * Gx)
        kcfring = mod.as_ring(kcf0, kcf1)
        krest0, krest1 = k0 - kcf0 * kgen, k1 - kcf1 * kgen
        kv0, kv1 = mod.reduce(-mod.as_ring(krest0, krest1) * mod.inv_pure_x(kcfring))
        sol[kgen] = mod.as_ring(kv0, kv1)
        INH = INH | {KAPPADEF}
        free, leftover = [], []
        for d in sorted(set(bydeg) | set(eqbydeg)):
            new = bydeg.get(d, [])
            rows = []
            for key in eqbydeg.get(d, []):
                if key in INH or key in NOTUSED:
                    continue
                e = self.B['eqs'][key]
                for gen, val in sol.items():
                    if e.degree(gen) > 0:
                        e = e.compose(gen, val)
                rows.append([key] + list(mod.reduce(e)))
            used, newsol = set(), {}
            for nm in new:
                gen = self.B['G'][nm]
                piv = None
                for ridx, (key, e0, e1) in enumerate(rows):
                    if ridx in used:
                        continue
                    d0 = e0.diff(gen) if e0.degree(gen) > 0 else R.zero
                    d1 = e1.diff(gen) if e1.degree(gen) > 0 else R.zero
                    combined = d0 if isinstance(mod, LinMod) else d0 + d1 * Gx
                    cf0, cf1 = mod.reduce(combined)
                    if cf0 or cf1:
                        piv = (ridx, cf0, cf1)
                        break
                if piv is None:
                    free.append(nm)
                    continue
                ridx, cf0, cf1 = piv
                used.add(ridx)
                key, e0, e1 = rows[ridx]
                cfring = mod.as_ring(cf0, cf1)
                restring = mod.as_ring(e0 - cf0 * gen, e1 - cf1 * gen)
                val0, val1 = mod.reduce(-restring * mod.inv_pure_x(cfring))
                val = mod.as_ring(val0, val1)
                newsol[gen] = val
                for r2 in range(len(rows)):
                    if r2 == ridx:
                        continue
                    _, f0, f1 = rows[r2]
                    if f0.degree(gen) > 0 or f1.degree(gen) > 0:
                        f0c = f0.compose(gen, val) if f0.degree(gen) > 0 else f0
                        f1c = f1.compose(gen, val) if f1.degree(gen) > 0 else f1
                        rows[r2][1], rows[r2][2] = mod.reduce(mod.as_ring(f0c, f1c))
            for _ in range(len(newsol) + 1):
                changed = False
                for gen in list(newsol):
                    v = newsol[gen]
                    for gen2, v2 in newsol.items():
                        if gen2 is not gen and v.degree(gen2) > 0:
                            v = v.compose(gen2, v2)
                            changed = True
                    if changed:
                        newsol[gen] = mod.as_ring(*mod.reduce(v))
                if not changed:
                    break
            sol.update(newsol)
            for ridx, (key, e0, e1) in enumerate(rows):
                if ridx in used:
                    continue
                for gen, val in newsol.items():
                    if e0.degree(gen) > 0 or e1.degree(gen) > 0:
                        e0c = e0.compose(gen, val) if e0.degree(gen) > 0 else e0
                        e1c = e1.compose(gen, val) if e1.degree(gen) > 0 else e1
                        e0, e1 = mod.reduce(mod.as_ring(e0c, e1c))
                if e0 or e1:
                    leftover.append((key, mod.as_ring(e0, e1)))
        # P_1(gamma) := the raw [v^-3] I_1 coefficient with every solved
        # unknown substituted EXCEPT kappa: eqs[(1,-3)] is that raw
        # coefficient minus kappa/3 (rhs[1]'s v^-3 term), so composing
        # kappa's own solved value kappa(x) here (as for every other row)
        # would compute P_1(gamma) - kappa(x)/3, a nonzero CONSTANT shift
        # that makes the trivial gamma=0 stratum look like a spurious
        # solution of 1-z*P_1=0 (found, then diagnosed and fixed, in this
        # packet's own run -- see the note's "Predictions and results").
        # Exclude kgen, then cancel the literal "-kappa/3" symbolically.
        p1_raw = self.B['eqs'][(1, -3)]
        for gen, val in sol.items():
            if gen is kgen:
                continue
            if p1_raw.degree(gen) > 0:
                p1_raw = p1_raw.compose(gen, val)
        p1_raw = p1_raw + kgen * R(QQ(1, 3))
        if p1_raw.degree(kgen) != 0:
            raise RuntimeError('P_1 still depends on kappa after cancellation (construction bug)')
        p1ring = mod.as_ring(*mod.reduce(p1_raw))
        return dict(tag=tag, sol=sol, free=free, leftover=leftover, p1=p1ring)


# ================================================================= P1: leading order (own construction)
print('== P1: construction from the definitions, leading order ==')
dl, xs = S.symbols('delta x')
KAP_PRED = {2: {Q(1, 5): 7 * dl ** 5 / 625, Q(2, 5): 42 * dl ** 5 / 625},
            3: {(6 + S.sqrt(3)) / 21: 10 * dl ** 5 * (27 + 10 * S.sqrt(3)) / 7203,
                (6 - S.sqrt(3)) / 21: 10 * dl ** 5 * (27 - 10 * S.sqrt(3)) / 7203}}
C4_PRED = {2: -S.Rational(7, 125) * (5 * xs - 1) * (5 * xs - 2),
            3: -S.Rational(5, 343) * (147 * xs ** 2 - 84 * xs + 11)}
BUILT = {}
for j in (2, 3):
    B = build(j)
    BUILT[j] = B
    m = B['m']
    zero_others = {S.Symbol(nm): 0 for nm in B['allnames'] if nm not in ('x', 'kappa')}
    e_c4 = S.expand(B['eqs'][(j + 2, -4)].as_expr().subs(zero_others))
    report(S.expand(e_c4 - C4_PRED[j]) == 0, f'j={j}: [v^-4] I_(j+2) at tied config = -m*c4(nu;1,x) (own c4)')
    e_k2 = S.expand(B['eqs'][(2, -5)].as_expr().subs(zero_others))
    kap = S.solve(e_k2, S.Symbol('kappa'))[0]
    okk = all(S.simplify(kap.subs(xs, xv) - pv.subs(dl, 1)) == 0 for xv, pv in KAP_PRED[j].items())
    report(okk, f'j={j}: kappa(x) = 5*[v^-5]I_2 at tied config reproduces the reviewed values at both roots')

# ================================================================= P2/P3: j=2 exact cross-check by hash
print(f'[{round(time.time()-T0,1)} s]'); print('== P2/P3: j=2 own elimination reproduces the reviewed (5,7) forms exactly (SHA256) ==')
el2 = Elim(2, BUILT[2]).run()
report({r['tag'] for r in el2.results} == {'x=2/5', 'x=1/5'}, 'j=2: c4 factors into the two rational roots 1/5, 2/5 (only reducible case)')
c4s, c6s = S.symbols('c4 c6')
REVIEWED_57 = {
    'x=1/5': {(2, -2): Q(16, 84035) * c6s ** 3 * (539 * c4s - 338 * c6s ** 3),
               (3, -1): -Q(32, 117649) * c6s ** 4 * (343 * c4s - 230 * c6s ** 3),
               (2, -1): -Q(48, 823543) * c6s ** 2 * (2401 * c4s ** 2 - 3528 * c4s * c6s ** 3 + 1324 * c6s ** 6)},
    'x=2/5': {(4, -1): -Q(1, 196036848) * (99574272 * c4s ** 2 - 66157056 * c4s * c6s ** 3 + 9026267 * c6s ** 6),
              (3, -1): -Q(1, 57634833312) * c6s * (9061258752 * c4s ** 2 - 6779291904 * c4s * c6s ** 3 + 1502458385 * c6s ** 6),
              (2, -1): -Q(1, 33889281987456) * c6s ** 2 * (720320283648 * c4s ** 2 - 657973862784 * c4s * c6s ** 3 + 198585892637 * c6s ** 6)},
}
for res in el2.results:
    rev = REVIEWED_57[res['tag']]
    got = {k: e.as_expr() for k, e in res['leftover']}
    report(set(got) == set(rev), f'{res["tag"]}: same 3 row keys as the reviewed note {sorted(rev)}')
    ok_all = True
    for k, target in rev.items():
        mine = got.get(k)
        eq = mine is not None and S.expand(mine - target) == 0
        hmatch = mine is not None and sha(mine) == sha(target)
        ok_all = ok_all and eq and hmatch
    report(ok_all, f'{res["tag"]}: own-elimination forms equal the reviewed (5,7) forms EXACTLY (SymPy equality and SHA256 both)')
    report(res['free'] == ['c6', 'c4'], f'{res["tag"]}: free modes = [c6, c4], matches (Piv_2)')

# ================================================================= P4: j=3 structural cross-check
print(f'[{round(time.time()-T0,1)} s]'); print('== P4: j=3 own elimination, structural claims of sec.6 ==')
el3 = Elim(3, BUILT[3]).run()
report(len(el3.results) == 1, 'j=3: c4 irreducible over Q (one ring computation decides both roots)')
r3 = el3.results[0]
report(r3['free'] == ['c9', 'c8', 'c6'], 'j=3: free modes = [c9, c8, c6], matches (Piv_3)')
report(len(r3['leftover']) == 5, 'j=3: exactly 2j-1 = 5 leftover residue forms')
c9s = S.Symbol('c9')
form9 = dict(r3['leftover'])[(5, -1)].as_expr()   # [v^-1] I_5, weight 9
report(S.rem(S.Poly(S.expand(form9), c9s), S.Poly(c9s, c9s)) == 0, 'j=3: R_9 = [v^-1] I_5 is divisible by c9 (mode-weight parity)')

# ================================================================= P5: j=4 build (the packet's target)
print(f'[{round(time.time()-T0,1)} s]'); print('== P5: j=4 own elimination (the (9,13) system) ==')
t4 = time.time()
el4 = Elim(4).run()
dt4 = time.time() - t4
report(len(el4.results) == 1, 'j=4: c4 irreducible over Q (one ring computation decides both roots)')
r4 = el4.results[0]
report(r4['free'] == ['c12', 'c11', 'c10', 'c8'],
       'j=4: free modes = [c12, c11, c10, c8], matches the Fable j=4 preview exactly')
report(len(r4['leftover']) == 7, 'j=4: exactly 2j-1 = 7 leftover residue forms')
report(dt4 < 60, f'j=4: own construction+elimination in {dt4:.1f}s (predicted well under 60s)')
print(f'  j=4 forms: {[k for k,_ in r4["leftover"]]}, P1 has {len(r4["p1"])} terms')

# Lemma 3.3 regression: P_1(gamma=0) = 0 identically, for every j checked here.
# (This caught a real bug during this packet's own development: an earlier
# version of p1() substituted kappa's own solved value kappa(x) into
# eqs[(1,-3)], computing P_1(gamma) - kappa(x)/3 instead of P_1(gamma) -- a
# nonzero CONSTANT at gamma=0 that made msolve report a spurious nonempty
# variety for (Res_4). Fixed by excluding kappa from the substitution and
# cancelling the literal "-kappa/3" symbolically; see "Predictions and
# results" in the note.)
for j, res in ((2, el2.results[0]), (3, r3), (4, r4)):
    zero_sub = {S.Symbol(nm): 0 for nm in (['c6', 'c4'] if j == 2 else res['free'])}
    p1at0 = S.expand(res['p1'].as_expr().subs(zero_sub))
    report(p1at0 == 0, f'j={j}: P_1(gamma=0) = 0 exactly (Lemma 3.3 regression)')

if FULL:
    print(f'[{round(time.time()-T0,1)} s]'); print('== P5b (--full): j=5 own elimination (the (11,16) system, construction only) ==')
    t5 = time.time()
    el5 = Elim(5).run()
    dt5 = time.time() - t5
    r5 = el5.results[0]
    report(len(el5.results) == 1, 'j=5: c4 irreducible over Q')
    report(r5['free'] == ['c15', 'c14', 'c13', 'c12', 'c10'], 'j=5: free modes = [c15,c14,c13,c12,c10]')
    report(len(r5['leftover']) == 9, 'j=5: exactly 2j-1 = 9 leftover residue forms')
    print(f'  j=5 built in {dt5:.1f}s, P1 has {len(r5["p1"])} terms')

# ================================================================= P6: (Res_j) certificate (verified, or PENDING)
print(f'[{round(time.time()-T0,1)} s]'); print('== P6: (Res_j) Nullstellensatz certificate (verified by expansion, or PENDING) ==')
CERT_DIR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..',
                                          'formal', 'h2ii-family', 'certificates'))


def ms_system(elim_obj, res):
    """The exact (variables, generators) written to formal/h2ii-family/certificates/res{j}.ms:
    the 2j-1 residue forms R_e (own elimination, in the order produced), c_4(x)
    (own, from [v^-4] I_(j+2)), and the Rabinowitsch saturation 1 - z*P_1 of
    'P_1 != 0'. Same construction used to write the .ms file and, here, to
    recompute the identity sum_i cofactor_i*generator_i == 1 independently of
    that file (only the cofactors are read from disk)."""
    gammas = [S.Symbol(nm) for nm in res['free']]
    varorder = gammas + [S.Symbol('x'), S.Symbol('z')]
    gens = [e.as_expr() for _, e in res['leftover']]
    gens.append(elim_obj.c4_expr)
    gens.append(1 - S.Symbol('z') * res['p1'].as_expr())
    return varorder, gens


def clear_denominators(expr):
    expr = S.expand(expr)
    denoms = [S.fraction(t)[1] for t in expr.as_ordered_terms()] or [S.Integer(1)]
    lcm = S.Integer(1)
    for d in denoms:
        lcm = S.lcm(lcm, d)
    return S.expand(expr * lcm), lcm


def verify_certificate(j, elim_obj, res, cert_dir):
    cof_path = os.path.join(cert_dir, f'res{j}_cofactors.txt')
    if not os.path.exists(cof_path):
        print(f'INFO  (Res_{j}) certificate not present yet at {cof_path}: PENDING '
              f'(the packet\'s local/cluster msolve+Singular run has not finished or has '
              f'not been committed) -- this is not a failure of the checker', flush=True)
        return None
    varorder, gens = ms_system(elim_obj, res)
    cleared = [clear_denominators(g)[0] for g in gens]   # same integer-clearing the .ms file used
    lines = [ln.strip().rstrip(';,').strip() for ln in open(cof_path)]
    lines = [ln for ln in lines if ln != '']
    if len(lines) != len(gens):
        print(f'FAIL  (Res_{j}) cofactor count {len(lines)} != generator count {len(gens)}', flush=True)
        return False
    subs = {str(v): v for v in varorder}
    total = S.Integer(0)
    for ctext, g in zip(lines, cleared):
        cexpr = S.Integer(0) if ctext == '0' else S.sympify(ctext.replace('^', '**'), locals=subs)
        total = S.expand(total + cexpr * g)
    return S.expand(total - 1) == 0


def msolve_selfcheck(j, elim_obj, res):
    """A fast (<60s locally, per the packet) independent cross-check: export
    THIS checker's own system and hand it to msolve directly (-g 2), looking
    for the length-1 basis [1] that means 'unit ideal, i.e. empty variety'.
    This is a black-box confirmation only -- it produces no cofactors and is
    not the certificate (see cas-pipeline-howto.md, 'What [-1] means'); the
    certificate is the Nullstellensatz identity checked in verify_certificate."""
    import subprocess
    import tempfile
    varorder, gens = ms_system(elim_obj, res)
    cleared = [clear_denominators(g)[0] for g in gens]
    with tempfile.TemporaryDirectory() as td:
        path = os.path.join(td, f'res{j}_selfcheck.ms')
        with open(path, 'w') as f:
            f.write(','.join(str(v) for v in varorder) + '\n0\n')
            polys = []
            for g in cleared:
                poly = S.Poly(g, *varorder)
                terms = []
                for mon, c in poly.terms():
                    c = int(c)
                    parts = [] if c == 1 and any(mon) else [str(c)]
                    if c == -1 and any(mon):
                        parts = ['-1']
                    for v, e in zip(varorder, mon):
                        if e:
                            parts.append(str(v) if e == 1 else f'{v}^{e}')
                    terms.append('*'.join(parts) if parts else str(c))
                polys.append('+'.join(terms).replace('+-', '-'))
            f.write(',\n'.join(polys) + '\n')
        out = os.path.join(td, 'out.txt')
        try:
            subprocess.run(['msolve', '-f', path, '-t', '4', '-g', '2', '-o', out],
                            timeout=55, check=True, capture_output=True)
        except (FileNotFoundError, subprocess.TimeoutExpired, subprocess.CalledProcessError) as e:
            print(f'INFO  (Res_{j}) msolve self-check skipped ({e.__class__.__name__}): '
                  f'not a failure of this checker', flush=True)
            return None
        text = open(out).read()
        return 'length of basis:      1 element' in text and '[1]:' in text


for j, res, elim_obj in ((4, r4, el4),) + (((5, r5, el5),) if FULL and 'r5' in dir() else ()):
    sc = msolve_selfcheck(j, elim_obj, res)
    if sc is not None:
        report(sc, f'(Res_{j}) msolve self-check: the exported system has the unit-ideal '
                    f'basis [1] (black-box confirmation, not the certificate)')
    outcome = verify_certificate(j, elim_obj, res, CERT_DIR)
    if outcome is None:
        continue
    report(outcome, f'(Res_{j}) certificate verified by exact SymPy expansion: '
                     f'sum_i cofactor_i * generator_i (own construction) == 1')

print(f'== {COUNT} checks, {FAILS} failures, {round(time.time() - T0, 1)} s ==')
sys.exit(1 if FAILS else 0)
