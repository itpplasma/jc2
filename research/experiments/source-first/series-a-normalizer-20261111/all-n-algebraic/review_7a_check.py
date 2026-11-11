#!/usr/bin/env python3
"""Independent check of section 7a of attempt.md (Proposition E, Corollary, the
identity of "What this does not give") on polynomial solutions of

    (III)  3 (K^2 - K - r) = 2 U (r U - r)',   U(0) = K(0) = 1,

of exact degree d = 1..5 over the 2-adic numbers.

Method. The coefficient equations of (III) are solved exactly (msolve rational
parametrization; all solutions are re-substituted into (III) exactly, and for
d <= 4 the number of solutions is certified by a Groebner basis in Singular).
The 2-adic valuations of all u_j, k_j are computed for every solution from the
factorization of the parametrizing polynomial over Q_2 (PARI) and resultants,
and for d <= 4 a second time from number fields with Sage's Mac Lane
valuations.  All statements of section 7a are statements about the piecewise
linear functions s -> log2 of a Gauss norm at radius rho = 2^s, so they are
checked exactly on every linear piece of s > 0 and at s = 0, not only at
sample radii.  The zero counts are read off the Newton polygons (standard
theory); the script does not locate roots of U independently.

Run:  python3 review_7a_check.py [dmax, default 5] > review_7a_check.log
"""
import ast
import os
import subprocess
import sys
import tempfile
import time

from sage.all import (QQ, ZZ, Infinity, NumberField, PolynomialRing, Zmod, catalan_number,
                      ceil, pari)

V2 = QQ.valuation(2)
PT = PolynomialRing(QQ, 't')
DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 5

# Table of section 6 of attempt.md: d -> {(v(u_1..u_d), v(k_1..k_d)): number of solutions}
Q = QQ
TABLE = {
    1: {((-1,), (0,)): 2},
    2: {((Q(1)/2, -Q(1)/2), (0, 0)): 2},
    3: {((-1, 2, 0), (0, Q(1)/2, Q(3)/2)): 4},
    4: {((Q(1)/2, -Q(1)/2, Q(7)/4, 1), (0, 0, Q(5)/4, Q(3)/2)): 8,
        ((Q(1)/2, -1, 1, -Q(3)/2), (0, 1, Q(1)/2, -1)): 2},
    5: {((-1, 1, -Q(1)/2, 2, Q(1)/2), (0, Q(1)/4, 1, 1, Q(3)/2)): 16,
        ((-1, Q(21)/2, 18, Q(57)/2, 35), (0, Q(19)/2, Q(37)/2, Q(55)/2, 36)): 8,
        ((-1, Q(13)/2, 10, Q(33)/2, 19), (0, Q(11)/2, Q(21)/2, Q(31)/2, 20)): 4},
}
TABLE = {d: {(tuple(map(QQ, a)), tuple(map(QQ, b))): m for (a, b), m in rows.items()}
         for d, rows in TABLE.items()}


# ---------------------------------------------------------------- solving (III)

def equations(d):
    names = ['z'] + ['k%d' % i for i in range(1, d + 1)] + ['u%d' % i for i in range(1, d + 1)]
    R = PolynomialRing(QQ, names, order='degrevlex')
    g = R.gens()
    z, ks, us = g[0], list(g[1:d + 1]), list(g[d + 1:])
    S = PolynomialRing(R, 'r')
    r = S.gen()
    U = 1 + sum(us[i] * r**(i + 1) for i in range(d))
    K = 1 + sum(ks[i] * r**(i + 1) for i in range(d))
    F = 3 * (K**2 - K - r) - 2 * U * (r * U - r).derivative()
    eqs = [c for c in F.coefficients(sparse=False) if c != 0]
    return R, names, eqs + [z * us[-1] - 1]      # z u_d = 1: exact degree d


def parametrization(d):
    """msolve: the solutions are x = -p_x(t) / (c_x lw'(t)) for the roots t of lw.
    Returns lw in Z[t] and the dict x -> (p_x, c_x); the count is certified for d <= 4."""
    R, names, eqs = equations(d)
    with tempfile.TemporaryDirectory() as tmp:
        fin, fout = os.path.join(tmp, 'in.ms'), os.path.join(tmp, 'out.ms')
        with open(fin, 'w') as f:
            f.write(','.join(names) + '\n0\n')
            f.write(',\n'.join(str(e).replace(' ', '') for e in eqs) + '\n')
        subprocess.run(['msolve', '-P', '2', '-f', fin, '-o', fout], check=True, timeout=110)
        data = ast.literal_eval(open(fout).read().strip().rstrip(':'))
    assert data[0] == 0, 'not zero-dimensional'
    _char, _nvars, deg, vars_, _form, (_one, (lw, lwp, params)) = data[1]
    lw, lwp = PT(lw[1]), PT(lwp[1])
    assert lw.degree() == deg and lw.is_squarefree() and lwp == lw.derivative()
    par = {name: (PT(p[0][1]), ZZ(p[1])) for name, p in zip(vars_, params)}
    if len(params) == len(vars_) - 1:
        par[vars_[-1]] = (-PT.gen() * lwp, ZZ(1))            # the last variable is t itself
    certified = d <= 4
    if certified:
        assert R.ideal(eqs).vector_space_dimension() == deg
    print('d = %d: %d solutions (count %s)' % (
        d, deg, 'certified by a Groebner basis' if certified else 'from msolve, not certified'))
    return lw, par


def exact_check(d, lw, par):
    """Every root of lw gives a solution of (III) of exact degree d: checked in Q[t]/(lw)."""
    A = PT.quotient(lw, 'tb')
    inv = ~A(lw.derivative())
    val = {name: -A(p) * inv / c for name, (p, c) in par.items()}
    T = PolynomialRing(A, 'r')
    r = T.gen()
    U = T([A(1)] + [val['u%d' % i] for i in range(1, d + 1)])
    K = T([A(1)] + [val['k%d' % i] for i in range(1, d + 1)])
    assert 3 * (K**2 - K - r) == 2 * U * (r * U - r).derivative(), '(III) fails'
    assert val['z'] * val['u%d' % d] == 1


class PrecisionError(Exception):
    pass


def padic_profiles(d, lw, par, prec):
    """For every irreducible factor phi of lw over Q_2: (deg phi, v(u_0..u_d), v(k_0..k_d),
    first index j with k_j != x_j modulo the maximal ideal, or None if K is not integral).

    v(g(theta)) = v(Res(phi, g)) / deg phi for a root theta of phi.  phi is known modulo
    2^prec; with phi monic and g integral the resultant is then known modulo 2^prec, so a
    valuation below prec is exact."""
    n = lw.degree()
    a = [ZZ(c) for c in lw.list()]
    vn = a[n].valuation(2)
    # t = S / 2^m makes all roots integral
    m = max([0] + [ceil((vn - a[n - i].valuation(2)) / QQ(i)) for i in range(1, n + 1) if a[n - i]])
    ZS = PolynomialRing(ZZ, 'S')
    RM = PolynomialRing(Zmod(2**prec), 'S')

    def scaled(g):                               # g(t) = G(2^m t) / 2^(m deg g)
        e = g.degree()
        return ZS([ZZ(c) * 2**(m * (e - j)) for j, c in enumerate(g.list())]), m * e

    F = ZS([c // 2**vn for c in scaled(lw)[0].list()])
    assert F.leading_coefficient() % 2 == 1
    fa = pari(F).factorpadic(2, prec)
    phis = []
    for i in range(len(fa[0])):
        assert fa[1][i] == 1
        phi = ZS([ZZ(c) for c in fa[0][i].lift().Vecrev()])
        assert phi.is_monic()
        phis.append(phi)
    assert sum(phi.degree() for phi in phis) == n

    def val(g, phi):
        if g == 0:
            return Infinity
        G, shift = scaled(g)
        red = ZS([ZZ(c) for c in (RM(G) % RM(phi)).list()])
        res = phi.resultant(red) if red != 0 else ZZ(0)
        if res == 0 or res.valuation(2) >= prec - 1:
            raise PrecisionError
        return QQ(res.valuation(2)) / phi.degree() - shift

    lwp = lw.derivative()
    out = []
    for phi in phis:
        vden = val(lwp, phi)

        def v(name, shift_by=0):                 # valuation of (variable - shift_by)
            p, c = par[name]
            return val(p + shift_by * c * lwp, phi) - c.valuation(2) - vden

        vu = [QQ(0)] + [v('u%d' % j) for j in range(1, d + 1)]
        vk = [QQ(0)] + [v('k%d' % j) for j in range(1, d + 1)]
        jstar = None
        if min(vk) >= 0:
            for j in range(1, 4 * d + 4):
                xj = (-1)**(j - 1) * catalan_number(j - 1)        # X = sum x_j r^j, X + X^2 = r
                if (v('k%d' % j, xj) if j <= d else ZZ(xj).valuation(2)) == 0:
                    jstar = j
                    break
        out.append((phi.degree(), vu, vk, jstar))
    return out


def maclane_profiles(d, lw, par):
    """The same valuations from number fields and Sage's Mac Lane valuations (slow for
    d >= 5); also the closed form for d = 1 and the identity with X as formal series."""
    out = {}
    S = PT.gen()
    for fac, mult in lw.factor():
        fac = fac * fac.denominator()
        a, n = fac.leading_coefficient(), fac.degree()
        L = NumberField(a**(n - 1) * fac(S / a), 'b')        # monic integral, root a*t
        t = L.gen() / a
        den = lw.derivative()(t)
        x = {name: -p(t) / (c * den) for name, (p, c) in par.items()}
        u = [L(1)] + [x['u%d' % i] for i in range(1, d + 1)]
        k = [L(1)] + [x['k%d' % i] for i in range(1, d + 1)]
        if d == 1:                               # U = 1 - 3 (1 + h) r, K = 1 - (3 + 4 h) r, h^2 = 3/4
            h = -(u[1] + 3) / 3
            assert h**2 == QQ(3) / 4 and k[1] == -(3 + 4 * h)
        assert formal_identity(L, u, k)
        ws = V2.extensions(L)
        mults = [ZZ(w.residue_field().degree() / w.value_group().gen()) for w in ws]
        assert sum(mults) == n
        for w, mu in zip(ws, mults):
            key = (tuple(w(c) for c in u[1:]), tuple(w(c) for c in k[1:]))
            out[key] = out.get(key, 0) + mu
    return out


# ------------------------------------------- piecewise linear Gauss norm calculus
# A polynomial is a list of lines (j, c): log2 |a_j| rho^j = j s + c, s = log2 rho.

def lines(vals):
    return [(j, -v) for j, v in vals if v != Infinity]


def N(ls, s):
    return max(j * s + c for j, c in ls)


def D(ls, s):
    m = N(ls, s)
    return sorted(j for j, c in ls if j * s + c == m)


def crossings(ls):
    out = set()
    for a in range(len(ls)):
        for b in range(a + 1, len(ls)):
            (i, ci), (j, cj) = ls[a], ls[b]
            s = (ci - cj) / QQ(j - i)
            if s > 0:
                out.add(s)
    return out


def aff(ls, s):
    """Affine form (slope, intercept) of N(ls, .) near an interior point s."""
    dom = D(ls, s)
    assert len(dom) == 1
    j = dom[0]
    return (QQ(j), dict(ls)[j])


def comb(*terms):
    """Sum of coef * affine; a rational number stands for a constant."""
    sl = ic = QQ(0)
    for coef, f in terms:
        if isinstance(f, tuple):
            sl += coef * f[0]
            ic += coef * f[1]
        else:
            ic += coef * f
    return (sl, ic)


def ev(f, s):
    return f[0] * s + f[1]


def pos_on(f, a, b):
    """f > 0 on (a, b] if a == 0, on [a, b] otherwise; b None means infinity."""
    fa = ev(f, a)
    if b is None:
        return f[0] >= 0 and (fa > 0 or (a == 0 and fa >= 0 and f[0] > 0))
    return ev(f, b) > 0 and (fa > 0 or (a == 0 and fa >= 0))


def nonneg_on(f, a, b):
    return ev(f, a) >= 0 and (f[0] >= 0 if b is None else ev(f, b) >= 0)


def neg_slope_length(points):
    """Number of roots of positive valuation: length of the Newton polygon
    (lower convex hull of (j, v_j)) under segments of negative slope."""
    pts = sorted((j, v) for j, v in points if v != Infinity)
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (y2 - y1) * (p[0] - x1) >= (p[1] - y1) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(p)
    return sum(x2 - x1 for (x1, y1), (x2, y2) in zip(hull, hull[1:]) if y2 < y1)


# ------------------------------------------------------------------ the checks

def check_profile(d, vu, vk, jstar, fails):
    """vu[j], vk[j] (j = 0..d): 2-adic valuations of the coefficients of U, K."""
    Y = lines([(j, vu[j]) for j in range(1, d + 1)])
    W = lines([(j, vu[j] + V2(1 + j)) for j in range(1, d + 1)])
    K1 = lines([(j, vk[j]) for j in range(1, d + 1)])
    Ydict = dict(Y)

    def bad(msg):
        fails.append('d=%d vu=%s: %s' % (d, vu[1:], msg))

    brk = sorted(crossings(Y) | crossings(W) | crossings(K1))
    pieces = list(zip([QQ(0)] + brk, brk + [None]))
    seq = []
    for a, b in pieces:
        mid = a + 1 if b is None else (a + b) / 2
        fy, fw, fk = aff(Y, mid), aff(W, mid), aff(K1, mid)
        jy = int(fy[0])
        if not seq or seq[-1] != jy:
            seq.append(jy)
        # part 1
        if not pos_on(comb((2, fk), (-1, (QQ(1), QQ(0)))), a, b):
            bad('E1: kappa1^2 > rho fails on piece %s' % ((a, b),))
        if comb((2, fk), (-1, fy), (-1, fw), (1, QQ(1))) != (0, 0):
            bad('E1: kappa1^2 = y w / 2 fails on piece %s' % ((a, b),))
        # part 2 (interior of the piece, and both of its end points if > 0)
        if jy % 2 != d % 2:
            bad('E2: dominant index %d on piece %s' % (jy, (a, b)))
        for s in (a, b):
            if s is not None and s > 0 and any(j % 2 != d % 2 for j in D(Y, s)):
                bad('E2: dominant indices %s at s = %s' % (D(Y, s), s))
        # part 3
        if d % 2:
            if not nonneg_on(comb((1, fy), (-1, QQ(1)), (-1, fw)), a, b):
                bad('E3: w <= y/2 fails on piece %s' % ((a, b),))
            for j in range(2, d + 1, 2):
                if j in Ydict and not pos_on(comb((1, fw), (-1, (QQ(j), Ydict[j]))), a, b):
                    bad('E3: |y_%d| rho^%d < w fails on piece %s' % (j, j, (a, b)))
            if not nonneg_on(comb((1, fy), (-1, QQ(1)), (-1, fk)), a, b):
                bad('E3: kappa1 <= y/2 fails on piece %s' % ((a, b),))
        else:
            if comb((1, fw), (-1, fy)) != (0, 0):
                bad('E3: w = y fails on piece %s' % ((a, b),))
            if comb((1, fk), (-1, fy), (1, QQ(1) / 2)) != (0, 0):
                bad('E3: kappa1 = y / sqrt 2 fails on piece %s' % ((a, b),))

    # radius 1
    y1, k1 = N(Y, 0), N(K1, 0)
    if y1 < (1 if d % 2 else QQ(1) / 2):
        bad('||U - 1||_1 too small: 2^%s' % y1)
    if k1 < 0:
        bad('||K - 1||_1 < 1')

    # Corollary (d odd)
    nzU = neg_slope_length([(0, QQ(0))] + [(j, vu[j]) for j in range(1, d + 1)])
    dom1 = D(Y, 0)
    if d % 2:
        if nzU != dom1[0]:
            bad('Corollary: %d zeros in the open unit disc, smallest dominant index %d' % (nzU, dom1[0]))
        if nzU % 2 != 1 or any(j % 2 == 0 for j in dom1):
            bad('Corollary: parity fails, zeros %d, dominant indices %s' % (nzU, dom1))
        if nzU == 1 and not (vu[1] == -y1 and vu[1] <= -1):
            bad('Corollary: one zero but |U\'(0)| < 2')

    # identity of "What this does not give" (hypothesis ||K - 1||_1 = 1)
    ident = None
    if k1 == 0:
        nzW = 1 + neg_slope_length([(j - 1, vu[j] + V2(1 + j)) for j in range(1, d + 1)])
        ident = (jstar, nzU, nzW)
        if jstar != nzU + nzW:
            bad('identity: first difference at %s, zeros of U %d + zeros of W %d' % ident)

    samples = [(s, N(Y, s), N(W, s), N(K1, s)) for s in (QQ(0), QQ(1) / 8, QQ(1) / 2, QQ(1), QQ(3), QQ(12))]
    return seq, dom1, nzU, ident, samples


def formal_identity(L, u, k, prec=24):
    """(k1 - X)(1 + 2X + k1 - X) = (2/3) U W modulo r^prec, X + X^2 = r."""
    T = PolynomialRing(L, 'r')
    r = T.gen()
    X = sum((-1)**(j - 1) * catalan_number(j - 1) * r**j for j in range(1, prec))
    assert (X + X**2 - r).truncate(prec) == 0
    U, k1 = T(u), T(k) - 1
    Wp = (r * (U - 1)).derivative()
    lhs = ((k1 - X) * (1 + 2 * X + k1 - X)).truncate(prec)
    return lhs == (QQ(2) / 3 * U * Wp).truncate(prec)


def main():
    t0 = time.time()
    fails = []
    for d in range(1, DMAX + 1):
        lw, par = parametrization(d)
        exact_check(d, lw, par)
        prec = 1024
        while True:
            try:
                profiles = padic_profiles(d, lw, par, prec)
                break
            except PrecisionError:
                prec *= 2
        rows = {}
        for mult, vu, vk, jstar in profiles:
            seq, dom1, nzU, ident, samples = check_profile(d, vu, vk, jstar, fails)
            key = (tuple(vu[1:]), tuple(vk[1:]))
            if key in rows:
                rows[key][0] += mult
            else:
                rows[key] = [mult, seq, dom1, nzU, ident, samples]
        for (vu, vk), (mult, seq, dom1, nzU, ident, samples) in sorted(rows.items(), key=lambda x: -x[1][0]):
            print('  %2d solutions  v(u) = %s  v(k) = %s' % (mult, list(vu), list(vk)))
            print('      dominant index of Y for rho > 1: %s;  at rho = 1: %s;  max|u_j| = 2^(%s)' % (
                ' -> '.join(map(str, seq)), dom1, max(-v for v in vu)))
            print('      zeros of U in |r| < 1: %d;  identity (first difference, zeros U, zeros W): %s' % (
                nzU, ident if ident else 'hypothesis ||K-1||_1 = 1 not met'))
            print('      log2 of (y, w, kappa1) at rho = 2^s: ' + '; '.join(
                's=%s: (%s, %s, %s)' % t for t in samples))
        got = {key: v[0] for key, v in rows.items()}
        print('  valuations found with 2-adic precision %d' % prec)
        if d <= 4:
            same = maclane_profiles(d, lw, par) == got
            print('  same valuations from number fields (Mac Lane): %s' % same)
            if not same:
                fails.append('d=%d: the two valuation computations differ' % d)
        if d in TABLE:
            print('  table of section 6 reproduced: %s' % (got == TABLE[d]))
            if got != TABLE[d]:
                fails.append('d=%d: table of section 6 not reproduced' % d)
        sys.stdout.flush()

    # the literal product rule for dominant parts fails for k1 * k1 (d = 3, rho = sqrt 2):
    # indices 1, 2 are both dominant for k1, the cross term 2 k_1 k_2 r^3 is not dominant in k1^2
    vk = [QQ(0), QQ(1) / 2, QQ(3) / 2]
    s = QQ(1) / 2
    K1 = lines([(j + 1, v) for j, v in enumerate(vk)])
    print('d = 3, rho = sqrt 2: dominant indices of k1 %s, log2 norm of k1^2 %s, of the cross term 2 k_1 k_2 r^3 %s' % (
        D(K1, s), 2 * N(K1, s), 3 * s - 1 - vk[0] - vk[1]))

    # negative controls: the checks do fail on profiles that are not solutions
    for label, vu, vk in [
            ('d = 3 with v(u_2) = -3 (an even index dominant)', [0, -1, -3, 0], [0, 0, QQ(1) / 2, QQ(3) / 2]),
            ('d = 3 with v(u_1) = 0 (U\'(0) a unit, three zeros in the open disc)', [0, 0, 2, -1], [0, 0, QQ(1) / 2, QQ(3) / 2]),
            ('d = 2 with v(k_2) = 1', [0, QQ(1) / 2, -QQ(1) / 2], [0, 0, 1])]:
        ctl = []
        check_profile(len(vu) - 1, list(map(QQ, vu)), list(map(QQ, vk)), None, ctl)
        print('negative control, %s: %d checks fail' % (label, len(ctl)))
        if not ctl:
            fails.append('negative control passed: ' + label)

    print('failures: %d' % len(fails))
    for f in fails:
        print('  FAIL ' + f)
    print('time %.0f s' % (time.time() - t0))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
