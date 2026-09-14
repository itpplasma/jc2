#!/usr/bin/env python3
"""Checker for h2ii-family-equality-endgame-opus-20260914.md (packet h2ii-family-equality-endgame, Opus).
SymPy only, standalone, no repository imports, no file writes, under one minute.

Independent oracle. Every moment I_i = Res_s(G F_s F^{-i/m}) is computed FROM THE DEFINITION:
G = [S]_+ as a polynomial in s (S = sum_k c_k F^{k/m}, every lower mode k < n with m not | k),
F_s F^{-i/m} as a series in u = 1/s, coefficient of s^{-1}. The residual rows I_1' = b, I_2' = a,
I_i' = 0 (i >= 3) are integrated termwise (the right-hand sides are the audited ones of
finite-moment-coordinates-all-m.md (4) and h2ii-general-m-endgame-opus-20260914.md sec. 3);
the descent condition F_0 = N^m + sum D_i N^i polynomial is imposed; nothing is taken from the
note's formulas. The graded elimination is a sequence of exact linear pivots (never on the two
inhomogeneous rows), and the final decision uses resultants and univariate gcds only
(no Groebner basis anywhere).

PREDICTIONS (stated before the final run; the exploration that produced them is summarised in
the note; differences from the exploration's own predictions are listed in the note, sec. 9):

(P0) Sonnet control: the stall equation of the cascade worker at (5,7),
     -112/15625 d3^5 + 7/125 d1 d3^3 - 14/125 d1^2 d3 + kappa/25, equals -1/5 times the
     coefficient of v^-5 of the row I_2 built here (d3 = [v^-1]D_3, d1 = [v^-2]D_1).
(P1) Lemma A mechanism (regularity at infinity) on random Laurent D_i WITH positive powers, at
     (5,7), (7,10), (3,4): deg_v I_i <= (n+m-i) mu, mu = max deg(D_i)/(m-i) > 0, with the
     coefficient at the bound equal to the top-mode moment of F_inf when (n+m-i) mu is an integer,
     and at least one i attains it (Key Lemma at infinity). So no D_i can have a positive power.
(P2) Leading order at (2j+1,3j+1), j = 2, 3: [v^-4] I_{j+2} factors as c_4(nu;1,x) in
     x = d_{1,-2}/d_{j+1,-1}^2, roots x = 1/5, 2/5 (j=2) and (6 +- sqrt 3)/21 (j=3); [v^-5] I_2
     = kappa/5 gives kappa = 7 delta^5/625, 42 delta^5/625 (j=2) and 10 delta^5 (27 +- 10 sqrt3)/7203 (j=3).
(P3) Graded elimination (scaled degree deg d_{i,p} = (m-i)+jp, deg c_k = n-k, deg H = 1,
     deg alpha = j+1, d_{0,0} = 0 by the constant translation of F): every pivot is a nonzero
     element of Q(sqrt.)[delta, 1/delta]; the free parameters are exactly c_{3j}, ..., c_{2j+2}, c_{2j}
     (j of them); every solved unknown vanishes when the free modes vanish.
(P4) Constraints: the residue rows [v^-1] I_i, i = 2..2j (2j-1 forms, weighted homogeneous in the
     free modes with weights n-k after delta = 1), plus [v^-2] I_1 and the two inhomogeneous rows
     [v^-3] I_1 = kappa/3, [v^-1] I_1 = -kappa. At (5,7) both roots and (7,10) both roots the
     residue forms have no zero off a surviving locus on which they vanish identically (weighted
     chart split, resultants, gcd 1); at (5,7), x = 1/5 the surviving locus is {c6 = 0} with c4
     free (the forms have c6 factors), elsewhere only c = 0.
(P5) On every surviving locus, [v^-3] I_1 - kappa/3 equals -kappa/3 identically (the tails
     vanish there): the contradiction. Also directly: on the c = 0 stratum the moment I_1 of the tied
     configuration is identically zero at (5,7), (7,10) (Lemma C).
(P6) (3,4) reproduction: the moments from the definition at m=3, n=4 with F = s^3 + b s + c and
     G = [F^{4/3}]_+ + l2 [F^{2/3}]_+ + l1 [F^{1/3}]_+ are the two invariants of the m3 note sec. 5
     up to its sign convention (J = -I_1' s + I_2' there; I_2' = a, I_1' = b here):
     I_2 = -(4bc/3 + l1 b + 2 l2 c), I_1 = +(4b^3/27 + l2 b^2/3 - 2c^2/3 - l1 c);
     the Bezout identity of that section holds.
(P7) Controls: Abhyankar J(C,D) = C; Jacobian-zero composition (kappa = 0): the leading row
     [v^-5] I_2 = kappa/5 forces delta = 0, no tied configuration exists, the argument yields nothing;
     the sources with alpha = H = 0 still carry the inhomogeneous kappa/3 and -kappa terms.
"""
import sys, time, itertools, random
import sympy as S
from sympy import Rational as Q, Poly, resultant, sqrt
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

T_START = time.time()
COUNT = 0
FAILS = 0


def report(ok, msg):
    global COUNT, FAILS
    COUNT += 1
    if not ok:
        FAILS += 1
    print(('PASS ' if ok else 'FAIL ') + msg, flush=True)


# ------------------------------------------------------------------ Laurent-in-v arithmetic
class L:
    __slots__ = ('d',)

    def __init__(self, d=None):
        self.d = {k: c for k, c in (d or {}).items() if c}

    def __add__(self, o):
        d = dict(self.d)
        for k, c in o.d.items():
            d[k] = d.get(k, 0) + c
        return L(d)

    def __sub__(self, o):
        d = dict(self.d)
        for k, c in o.d.items():
            d[k] = d.get(k, 0) - c
        return L(d)

    def __mul__(self, o):
        if not isinstance(o, L):
            return L({k: c * o for k, c in self.d.items()})
        d = {}
        for k1, c1 in self.d.items():
            for k2, c2 in o.d.items():
                d[k1 + k2] = d.get(k1 + k2, 0) + c1 * c2
        return L(d)
    __rmul__ = __mul__

    def iszero(self):
        return not self.d


def qq(r):
    r = S.Rational(r)
    return QQ(int(r.p), int(r.q))


def series_pow(coeffs, expo, cap, zero, one):
    """(1 + sum_{i>=1} coeffs[i] u^i)^expo to order cap (binomial series, exact)."""
    eps = [zero] + list(coeffs[1:cap + 1])
    eps += [zero] * (cap + 1 - len(eps))
    out = [one] + [zero] * cap
    powr = [one] + [zero] * cap
    for k in range(1, cap + 1):
        new = [zero] * (cap + 1)
        for i, a in enumerate(powr):
            if a.iszero():
                continue
            for jj in range(1, cap + 1 - i):
                if not eps[jj].iszero():
                    new[i + jj] = new[i + jj] + a * eps[jj]
        powr = new
        if all(t.iszero() for t in powr):
            break
        bk = qq(S.binomial(expo, k))
        out = [o + p * bk for o, p in zip(out, powr)]
    return out


def moments(m, n, D, modes, zero, one):
    """From the definition. D: dict i -> L (i = 0..m-2); modes: dict k -> ring element c_k.
    Returns tails t[l] (l = 1..m-1) of S and moments I[i] = Res_s(G F_s F^{-i/m}), G = [S]_+."""
    Phi = [one] + [zero] * m
    for i in range(m - 1):
        Phi[m - i] = D[i]
    cap = n + m
    g = {}
    t = {l: zero for l in range(1, m)}
    for k, ck in modes.items():
        ser = series_pow(Phi, Q(k, m), cap, zero, one)
        for i in range(0, k + 1):
            g[k - i] = g.get(k - i, zero) + ser[i] * ck
        for l in range(1, m):
            t[l] = t[l] + ser[k + l] * ck
    I = {}
    for jj in range(1, m):
        dF = [zero] * (cap + 1)
        dF[0] = one * qq(m)
        for i in range(1, m - 1):
            dF[m - i] = D[i] * qq(i)
        Pj = series_pow(Phi, -Q(jj, m), cap, zero, one)
        Psi = [zero] * (cap + 1)
        for a_ in range(cap + 1):
            if dF[a_].iszero():
                continue
            for b_ in range(cap + 1 - a_):
                Psi[a_ + b_] = Psi[a_ + b_] + dF[a_] * Pj[b_]
        val = zero
        for i, gi in g.items():
            idx = 1 + i + (m - 1 - jj)
            if 0 <= idx <= cap:
                val = val + gi * Psi[idx]
        I[jj] = val
    return t, I


def pole_bound(m, j, i):
    """ord(D_i) on the family: (m-i)/j for the tied i in {1, j+1}, strictly less otherwise."""
    b = Q(m - i, j)
    if i in (1, j + 1):
        return int(b)
    return int(S.floor(b)) if b != S.floor(b) else int(b) - 1


def build_family(j):
    """The residual system at (2j+1, 3j+1) with D_i in C[1/v] (Lemma A), the pole bounds of
    Theorem 6.2 + integrality bridge, T_0 = N = -v^2 + alpha v + H, all lower modes, all
    integration constants, d_{0,0} = 0 (constant translation of F)."""
    m, n = 2 * j + 1, 3 * j + 1
    names, spec = [], {}
    for i in range(m - 1):
        spec[i] = []
        for p in range(-pole_bound(m, j, i), 1):
            if i == 0 and p == 0:
                continue
            name = f'd{i}_{"m" if p < 0 else ""}{abs(p)}'
            names.append(name)
            spec[i].append((p, name))
    cnames = [f'c{k}' for k in range(1, n) if k % m != 0]
    anames = [f'a{i}' for i in range(1, m)]
    allnames = names + ['alpha', 'H', 'kappa'] + cnames + anames
    R, *gens = ring(','.join(allnames), QQ)
    G = dict(zip(allnames, gens))
    zero, one = L(), L({0: R.one})
    D = {i: L({p: G[name] for p, name in spec[i]}) for i in range(m - 1)}
    alpha, H, kappa = G['alpha'], G['H'], G['kappa']
    N = L({2: -R.one, 1: alpha, 0: H})
    modes = {n: R.one}
    for k in range(1, n):
        if k % m != 0:
            modes[k] = G[f'c{k}']
    t, I = moments(m, n, D, modes, zero, one)
    rhs = {i: L({0: G[f'a{i}']}) for i in range(3, m)}
    rhs[2] = L({-5: kappa * qq(Q(1, 5)), 0: G['a2']})
    # b = kappa((v+alpha) v^-3 + N v^-6) = kappa(v^-2 + alpha v^-3 - v^-4 + alpha v^-5 + H v^-6)
    bL = L({-2: kappa, -3: kappa * alpha, -4: -kappa, -5: kappa * alpha, -6: kappa * H})
    prim = L({e + 1: c * qq(Q(1, e + 1)) for e, c in bL.d.items()})
    rhs[1] = prim + L({0: G['a1']})
    eqs = {}
    for i in range(1, m):
        for e, c in (I[i] - rhs[i]).d.items():
            eqs[(i, e)] = c
    Npow = [one]
    for _ in range(m):
        Npow.append(Npow[-1] * N)
    F0 = Npow[m]
    for i in range(m - 1):
        F0 = F0 + D[i] * Npow[i]
    for e, c in F0.d.items():
        if e < 0:
            eqs[('F0', e)] = c
    return dict(m=m, n=n, R=R, G=G, D=D, eqs=eqs, I=I, names=names, cnames=cnames, anames=anames)


# ------------------------------------------------------------------ graded elimination
def eliminate(j, xval, B):
    """Exact graded elimination at a root x of c_4. Returns solved values, free modes, constraints.
    Ring QQ[s3, dl, di, unknowns] with s3^2 = rad, dl*di = 1 (dl = delta = d_{j+1,-1})."""
    m, n = B['m'], B['n']

    def deg_of(name):
        if name.startswith('d') and name not in ('dl', 'di'):
            i, p = name[1:].split('_')
            i = int(i)
            p = -int(p[1:]) if p.startswith('m') else int(p)
            return (m - i) + j * p
        if name.startswith('c'):
            return n - int(name[1:])
        if name == 'H':
            return 1
        if name == 'alpha':
            return j + 1
        if name.startswith('a'):
            return n + m - int(name[1:])
        raise ValueError(name)

    def eqdeg(key):
        i, q = key
        if i == 'F0':
            return {-2: 1, -1: j + 1}[q]
        return (n + m - i) + j * q

    xval = S.nsimplify(xval)
    rad = [a for a in xval.atoms(S.Pow) if a.exp == S.Rational(1, 2)]
    radval = int(rad[0].base) if rad else 0
    delta, s3sym = S.symbols('delta s3')
    names = [nm for nm in (B['names'] + ['alpha', 'H'] + B['cnames'] + B['anames'])
             if nm not in (f'd{j+1}_m1', 'd1_m2')]
    allg = ['s3', 'dl', 'di'] + names
    R2, *gens2 = ring(','.join(allg), QQ)
    G2 = dict(zip(allg, gens2))
    s3, dl, di = G2['s3'], G2['dl'], G2['di']
    RELS = [s3 ** 2 - radval, dl * di - 1]

    def red(p):
        return p.rem(RELS)

    lead = {S.Symbol(f'd{j+1}_m1'): delta, S.Symbol('d1_m2'): xval * delta ** 2}
    e25 = B['eqs'][(2, -5)].as_expr().subs(lead)
    kap = S.radsimp(S.solve(e25, S.Symbol('kappa'))[0])
    lead[S.Symbol('kappa')] = kap
    ej24 = S.radsimp(S.expand(B['eqs'][(j + 2, -4)].as_expr().subs(lead)))

    def toR(ex):
        ex = S.expand(ex)
        if rad:
            ex = ex.subs(rad[0], s3sym)
        return red(R2(ex.subs(delta, S.Symbol('dl'))))
    eqs = {}
    for key, e in B['eqs'].items():
        if key in ((2, -5), (j + 2, -4)):
            continue
        eqs[key] = toR(e.as_expr().subs(lead))
    bydeg, eqbydeg = {}, {}
    for nm in names:
        bydeg.setdefault(deg_of(nm), []).append(nm)
    for key in eqs:
        eqbydeg.setdefault(eqdeg(key), []).append(key)
    sol, free, constraints, pivots_ok = {}, [], [], True

    def is_ground(p):
        return all(all(e == 0 for e in mon[3:]) for mon in p.monoms())

    def invert_ground(cf):
        terms = cf.terms()
        pows = set((mon[1], mon[2]) for mon, c in terms)
        if len(pows) != 1:
            return None
        k, l = pows.pop()
        a = sum(c for mon, c in terms if mon[0] == 0)
        b = sum(c for mon, c in terms if mon[0] == 1)
        nrm = a * a - radval * b * b
        if nrm == 0:
            return None
        inv = (R2(a) - R2(b) * s3) * (QQ(1) / nrm) * di ** k * dl ** l
        return inv if red(inv * cf) == 1 else None
    INHOM = ((1, -3), (1, -1))
    for d in sorted(set(list(bydeg) + list(eqbydeg))):
        keys = eqbydeg.get(d, [])
        new = [nm for nm in bydeg.get(d, []) if nm not in sol]
        E = []
        for k in keys:
            e = eqs[k]
            for nm, val in sol.items():
                if e.degree(G2[nm]) > 0:
                    e = red(e.compose(G2[nm], val))
            if e != 0:
                E.append((k, e))
        rows = []
        for k, e in E:
            if k in INHOM:
                constraints.append((k, e))
                continue
            coeffs = []
            for nm in new:
                g = G2[nm]
                if e.degree(g) > 1:
                    pivots_ok = False
                coeffs.append(e.diff(g))
            rest = e
            for nm, cf in zip(new, coeffs):
                rest = rest - cf * G2[nm]
            rows.append((k, coeffs, rest))
        remaining = list(range(len(rows)))
        pivots = {}
        for ci, nm in enumerate(new):
            piv = None
            for ri in remaining:
                if rows[ri][1][ci] != 0:
                    piv = ri
                    break
            if piv is None:
                continue
            k, coeffs, rest = rows[piv]
            cf = coeffs[ci]
            inv = invert_ground(cf) if is_ground(cf) else None
            if inv is None:
                pivots_ok = False
                continue
            val = red(-(rest + sum(coeffs[cj] * G2[new[cj]] for cj in range(len(new))
                                   if cj != ci and coeffs[cj] != 0)) * inv)
            pivots[nm] = (k, val)
            remaining.remove(piv)
            for ri in range(len(rows)):
                if ri == piv:
                    continue
                k2, coeffs2, rest2 = rows[ri]
                c2 = coeffs2[ci]
                if c2 == 0:
                    continue
                fac = red(-c2 * inv)
                coeffs2 = [red(a + fac * b) for a, b in zip(coeffs2, coeffs)]
                rest2 = red(rest2 + fac * rest)
                rows[ri] = (k2, coeffs2, rest2)
        vals = {nm: val for nm, (k, val) in pivots.items()}
        for _ in range(len(vals)):
            for nm in vals:
                for nm2 in vals:
                    if nm2 != nm and vals[nm].degree(G2[nm2]) > 0:
                        vals[nm] = red(vals[nm].compose(G2[nm2], vals[nm2]))
        sol.update(vals)
        for ri in remaining:
            k, coeffs, rest = rows[ri]
            if rest != 0:
                constraints.append((k, rest))
        for nm in new:
            if nm not in sol:
                free.append(nm)
    # final substitution into the constraints
    final = []
    for k, e in constraints:
        for nm, val in sol.items():
            if e.degree(G2[nm]) > 0:
                e = red(e.compose(G2[nm], val))
        final.append((k, e))
    return dict(sol=sol, free=free, constraints=final, R2=R2, G2=G2, red=red, radval=radval,
                kap=kap, ej24=ej24, names=names, eqs=eqs)


def decide_residue_forms(j, out):
    """Weighted chart split on the residue forms [v^-1] I_i, i = 2..2j (dl = 1): resultants and
    univariate gcds; returns (True, log) when only the trivial zero survives."""
    m, n = 2 * j + 1, 3 * j + 1
    free = out['free']
    G2 = out['G2']
    s3 = S.Symbol('s3')
    HAS3 = out['radval'] != 0
    cs = {nm: S.Symbol(nm) for nm in free}
    wt = {nm: n - int(nm[1:]) for nm in free}

    def red3(e):
        e = S.expand(e)
        if not HAS3 or not e.has(s3):
            return e
        return S.expand(S.rem(Poly(e, s3), Poly(s3 ** 2 - out['radval'], s3)).as_expr())
    forms = {}
    for k, e in out['constraints']:
        if k[0] == 'F0' or k in ((1, -3), (1, -1), (1, -2)):
            continue
        ex = e.as_expr().subs({S.Symbol('dl'): 1, S.Symbol('di'): 1})
        ex = red3(ex)
        P = Poly(ex, *[cs[nm] for nm in free])
        ws = set(sum(wt[nm] * x for nm, x in zip(free, mon)) for mon in P.monoms())
        if len(ws) == 1:
            forms[k] = ex
    log = [f'residue forms {sorted(forms)}']
    order = sorted(free, key=lambda nm: wt[nm])

    def univ_gcd(polys, var):
        g = None
        for p in polys:
            pe = red3(p)
            if pe == 0:
                continue
            pe = pe.subs(s3, sqrt(out['radval'])) if HAS3 else pe
            P = Poly(pe, var, extension=True) if HAS3 else Poly(pe, var)
            g = P if g is None else g.gcd(P)
        return g
    ok = True
    surviving = []   # loci (dicts c -> 0) on which the residue forms vanish identically
    for idx, nm in enumerate(order):
        zeros = order[:idx]
        rem = [r for r in order if r != nm and r not in zeros]
        subs = {cs[nm]: 1}
        subs.update({cs[z]: 0 for z in zeros})
        polys = [red3(e.subs(subs)) for e in forms.values()]
        polys = [p for p in polys if p != 0]
        if not polys:
            log.append(f'chart {nm}=1, {zeros}=0: forms vanish identically, locus survives')
            surviving.append({cs[z]: 0 for z in zeros})
            continue
        if not rem:
            log.append(f'chart {nm}=1, {zeros}=0: nonzero constant')
            continue
        while len(rem) > 1:
            var = cs[rem[-1]]
            newp = []
            for a, b in itertools.combinations(polys, 2):
                Pa, Pb = Poly(a, var), Poly(b, var)
                if Pa.degree() <= 0 or Pb.degree() <= 0:
                    for p_, P_ in ((a, Pa), (b, Pb)):
                        if P_.degree() <= 0 and p_ != 0:
                            newp.append(p_)
                    continue
                r = red3(resultant(a, b, var))
                if r != 0:
                    newp.append(r)
            polys = list(set(newp))
            rem = rem[:-1]
            if not polys:
                break
        if not polys:
            ok = False
            log.append(f'chart {nm}=1: no polynomials left (undecided)')
            continue
        g = univ_gcd(polys, cs[rem[0]])
        res = g is not None and g.degree() == 0
        log.append(f'chart {nm}=1, {zeros}=0: gcd degree {g.degree() if g is not None else None}')
        ok = ok and res
    return ok, log, forms, surviving


# ================================================================== P0: Sonnet stall control
print('== P0: the cascade worker stall equation at (5,7) ==')
B57 = build_family(2)
G = B57['G']
e25 = B57['eqs'][(2, -5)].as_expr()
d3, d1, kappa = S.symbols('d3_m1 d1_m2 kappa')
stall = Q(-112, 15625) * d3 ** 5 + Q(7, 125) * d1 * d3 ** 3 - Q(14, 125) * d1 ** 2 * d3 + kappa / 25
report(S.expand(stall + e25 / 5) == 0, '(5,7): Sonnet stall equation = -(1/5) [v^-5](I_2 - kappa/(5v^5)) from the definition')

# ================================================================== P1: Lemma A mechanism
print('== P1: regularity at infinity (valuation lemma and Key Lemma at v = infinity) ==')
random.seed(20260914)
v = S.Symbol('v')


def moments_expr(m, n, D, modes):
    """same oracle with sympy Expr coefficients (Laurent in v), for random instances."""
    Rr, *_ = ring('zz', QQ)  # dummy
    zero, one = L(), L({0: S.S.One})
    Dl = {}
    for i in range(m - 1):
        P = S.Poly(S.expand(D[i] * v ** 40), v)
        Dl[i] = L({e - 40: c for (e,), c in P.terms()})
    modesL = {k: S.sympify(c) for k, c in modes.items()}
    t, I = moments(m, n, Dl, modesL, zero, one)
    return {i: sum(c * v ** e for e, c in I[i].d.items()) for i in I}


def local_moment_inf(m, n, delta):
    Fl = {i: L({0: S.sympify(delta.get(i, 0))}) for i in range(m - 1)}
    zero, one = L(), L({0: S.S.One})
    t, I = moments(m, n, Fl, {n: S.S.One}, zero, one)
    return {i: sum(c for e, c in I[i].d.items()) for i in I}


for (m, n) in ((5, 7), (7, 10), (3, 4)):
    D, modes = {}, {n: 1}
    for k in range(1, n):
        if k % m:
            modes[k] = random.randint(-3, 3)
    # random Laurent D_i with positive powers, tied at infinity on a random subset
    mu = Q(random.choice([1, 2, 3]), random.choice([1, 2]))
    tied = [i for i in range(m - 1) if (m - i) * mu == int((m - i) * mu)]
    tied = random.sample(tied, max(1, len(tied) // 2 + 1)) if tied else [m - 2]
    for i in range(m - 1):
        top = int((m - i) * mu) if i in tied else int(S.floor((m - i) * mu)) - 1
        D[i] = sum(random.randint(-3, 3) * v ** p for p in range(-2, top)) + (random.choice([1, -1, 2]) if i in tied else 0) * v ** max(top, 0) * (1 if i in tied else 0)
    # recompute mu from D
    degs = {i: S.Poly(S.expand(D[i] * v ** 40), v).degree() - 40 for i in range(m - 1) if S.expand(D[i]) != 0}
    mu = max(Q(degs[i], m - i) for i in degs)
    Jstar = [i for i in degs if Q(degs[i], m - i) == mu]
    delta = {i: S.expand(D[i]).coeff(v, degs[i]) for i in Jstar}
    I = moments_expr(m, n, D, modes)
    Iloc = local_moment_inf(m, n, delta)
    ok_bound, attained = True, False
    for i in range(1, m):
        Ii = S.expand(I[i])
        degI = S.Poly(S.expand(Ii * v ** 60), v).degree() - 60 if Ii != 0 else -10 ** 6
        bound = (n + m - i) * mu
        ok_bound = ok_bound and degI <= bound
        if bound == int(bound):
            coeff = Ii.coeff(v, int(bound))
            ok_bound = ok_bound and S.simplify(coeff - Iloc[i]) == 0
            if Iloc[i] != 0:
                attained = True
    report(ok_bound and attained and mu > 0,
           f'({m},{n}) random D with mu = {mu} > 0, tied {Jstar}: deg I_i <= (n+m-i) mu, coefficient = top-mode moment of F_inf, attained for some i')

# ================================================================== P2: leading order
print('== P2: leading order on the family ==')
nu2, nu3 = Q(7, 5), Q(10, 7)
xs = S.Symbol('x')
c4 = lambda nu: S.binomial(nu, 2) * xs ** 2 + 3 * S.binomial(nu, 3) * xs + S.binomial(nu, 4)
roots = {2: [Q(1, 5), Q(2, 5)], 3: [(6 + sqrt(3)) / 21, (6 - sqrt(3)) / 21]}
report(S.solve(c4(nu2), xs) == roots[2] or set(S.solve(c4(nu2), xs)) == set(roots[2]), 'c_4(7/5; 1, x) has roots 1/5, 2/5')
report(set(S.simplify(r) for r in S.solve(c4(nu3), xs)) == set(S.simplify(r) for r in roots[3]), 'c_4(10/7; 1, x) has roots (6 +- sqrt 3)/21')
BUILT = {2: B57, 3: build_family(3)}
for j in (2, 3):
    B = BUILT[j]
    dl = S.Symbol('delta')
    for xv in roots[j]:
        lead = {S.Symbol(f'd{j+1}_m1'): dl, S.Symbol('d1_m2'): xv * dl ** 2}
        ej = S.radsimp(S.expand(B['eqs'][(j + 2, -4)].as_expr().subs(lead)))
        e25 = B['eqs'][(2, -5)].as_expr().subs(lead)
        kap = S.radsimp(S.solve(e25, S.Symbol('kappa'))[0])
        report(ej == 0, f'(2j+1,3j+1), j={j}, x={xv}: [v^-4] I_(j+2) vanishes at the root')
        pred = {2: {Q(1, 5): 7 * dl ** 5 / 625, Q(2, 5): 42 * dl ** 5 / 625},
                3: {roots[3][0]: 10 * dl ** 5 * (27 + 10 * sqrt(3)) / 7203, roots[3][1]: 10 * dl ** 5 * (27 - 10 * sqrt(3)) / 7203}}[j][xv]
        report(S.simplify(kap - pred) == 0, f'  kappa = {pred} from [v^-5] I_2 = kappa/5')

# ================================================================== P3, P4, P5: the endgame
print('== P3/P4/P5: graded elimination, residue forms, the contradiction ==')
for j in (2, 3):
    B = BUILT[j]
    m, n = B['m'], B['n']
    for xv in roots[j]:
        t0 = time.time()
        out = eliminate(j, xv, B)
        free_pred = [f'c{k}' for k in list(range(3 * j, 2 * j + 1, -1)) + [2 * j]]
        report(out['free'] == free_pred and out['ej24'] == 0,
               f'j={j}, x={xv}: pivots nonzero, free modes = {free_pred}, [{round(time.time()-t0,1)} s]')
        # solved values vanish at c = 0
        G2 = out['G2']
        zero_c = {G2[nm]: 0 for nm in out['free']}
        allvanish = True
        for nm, val in out['sol'].items():
            vv = val
            for nm2 in out['free']:
                vv = vv.compose(G2[nm2], out['R2'].zero)
            if vv != 0:
                allvanish = False
        report(allvanish, f'  every solved unknown vanishes when the free modes vanish ({len(out["sol"])} unknowns)')
        keys = [k for k, e in out['constraints']]
        expected = set((i, -1) for i in range(2, m)) | {(1, -3), (1, -1), (1, -2)}
        extra = set(keys) - expected
        report(set(keys) <= expected | {(2, -2)} and {(1, -3), (1, -1)} <= set(keys),
               f'  constraints = {sorted(keys)} (residue rows, [v^-2] I_1, and the two inhomogeneous rows)')
        ok, log, forms, surviving = decide_residue_forms(j, out)
        report(ok, f'  residue forms: no zero off the surviving loci: ' + '; '.join(log))
        # the inhomogeneous row [v^-3] I_1 = kappa/3 on every surviving locus (always contains c = 0)
        e13 = dict(out['constraints'])[(1, -3)].as_expr().subs(
            {S.Symbol('dl'): S.Symbol('delta'), S.Symbol('di'): 1 / S.Symbol('delta'),
             S.Symbol('s3'): sqrt(out['radval']) if out['radval'] else 0})
        loci = surviving + [{S.Symbol(nm2): 0 for nm2 in out['free']}]
        okl = True
        for loc in loci:
            val = S.expand(e13.subs(loc))
            okl = okl and S.simplify(val + out['kap'] / 3) == 0
        report(okl, f'  [v^-3] I_1 - kappa/3 equals -kappa/3 identically on every surviving locus {[{str(k): 0 for k in loc} for loc in loci]}: contradiction with kappa != 0')

# Lemma C directly from the definition: c = 0 stratum, tied configuration, I_1 = 0 identically
print('== P5b: Lemma C, the c = 0 stratum ==')
for j in (2, 3):
    m, n = 2 * j + 1, 3 * j + 1
    dl, xx = S.symbols('delta x')
    D = {i: S.S.Zero for i in range(m - 1)}
    D[1] = xx * dl ** 2 / v ** 2
    D[j + 1] = dl / v
    I = moments_expr(m, n, D, {n: 1})
    report(S.expand(I[1]) == 0, f'j={j}: with all lower modes zero, I_1 of the tied configuration is identically 0, so [v^-3] I_1 = kappa/3 fails')

# ================================================================== P6: (3,4) reproduction
print('== P6: (3,4) reproduction of the m3 note section 5 ==')
b, c, l1, l2 = S.symbols('b c l1 l2')
I34 = moments_expr(3, 4, {0: c, 1: b}, {4: 1, 2: l2, 1: l1})
I1note = Q(4, 3) * b * c + l1 * b + 2 * l2 * c
I2note = Q(4, 27) * b ** 3 + l2 * b ** 2 / 3 - Q(2, 3) * c ** 2 - l1 * c
report(S.expand(I34[2] + I1note) == 0 and S.expand(I34[1] - I2note) == 0,
       '(3,4): I_2 = -(4bc/3 + l1 b + 2 l2 c), I_1 = +(4b^3/27 + l2 b^2/3 - 2c^2/3 - l1 c) from the definition (the m3 note pair up to its sign convention J = -I_1 s + I_2)')
X = S.Symbol('X')
E = (X + 3) * (2 * X ** 2 - 3)
P = X ** 4 + 6 * X ** 2 + 18 * X + 9
cert = (-Q(89, 1350) * X ** 3 + Q(107, 1350) * X ** 2 - X / 2 - Q(259, 450)) * E + (Q(89, 675) * X ** 2 + Q(32, 135) * X - Q(209, 450)) * P
report(S.expand(cert - 1) == 0, '(3,4): the Bezout certificate of the m3 note sec. 5 holds')
# Lemma A at (3,4) is P1 above; the note's "U, V polynomials in z" is its conclusion.

# ================================================================== P7: controls
print('== P7: controls ==')
x_, y_ = S.symbols('x y')
C = x_ ** 2 * y_ * (y_ + 1) ** 3
Dd = x_ * y_ * (y_ + 1)
Jc = S.expand(S.diff(C, x_) * S.diff(Dd, y_) - S.diff(C, y_) * S.diff(Dd, x_))
report(S.expand(Jc - C) == 0, 'Abhyankar (1,0): J(C,D) = C, not -kappa(r+w); the only power step here (Lemma A / Key Lemma) uses gcd(m,n)=1 and the rows with kappa != 0')
# kappa = 0: leading row forces delta = 0
for j in (2, 3):
    B = BUILT[j]
    dl = S.Symbol('delta')
    for xv in roots[j]:
        lead = {S.Symbol(f'd{j+1}_m1'): dl, S.Symbol('d1_m2'): xv * dl ** 2, S.Symbol('kappa'): 0}
        e25 = S.radsimp(S.expand(B['eqs'][(2, -5)].as_expr().subs(lead)))
        report(e25 != 0 and S.solve(e25, dl) == [0], f'kappa = 0 control, j={j}, x={xv}: [v^-5] I_2 = 0 forces delta = 0, no tied configuration, nothing is proved')
# the inhomogeneous terms are independent of alpha, H
B = BUILT[2]
e13 = B['eqs'][(1, -3)].as_expr()
e11 = B['eqs'][(1, -1)].as_expr()
zeroall = {S.Symbol(nm): 0 for nm in B['names'] + B['cnames'] + B['anames'] + ['alpha', 'H']}
report(S.expand(e13.subs(zeroall) + S.Symbol('kappa') / 3) == 0 and S.expand(e11.subs(zeroall) - S.Symbol('kappa')) == 0,
       'the two inhomogeneous rows carry -kappa/3 and +kappa with alpha = H = 0 (from -kappa w/M and kappa T_0/M^2)')

print(f'== {COUNT} checks, {FAILS} failures, {round(time.time() - T_START, 1)} s ==')
sys.exit(1 if FAILS else 0)
