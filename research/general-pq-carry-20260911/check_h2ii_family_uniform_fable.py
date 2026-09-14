#!/usr/bin/env python3
"""Checker for h2ii-family-uniform-fable-20260914.md (packet h2ii-family-uniform, Fable rung).
SymPy only, standalone, no repository imports, no file writes. Tier 1 (default) under one minute;
tier 2 (`--full`) adds the symbolic norms and the j = 4 elimination (both roots), minutes;
`--decide4` attempts the (Res_4) residue decision (not finished within 10 minutes in the author's runs).

Independent oracle. The next-order system on (m,n) = (2j+1, 3j+1) is built FROM THE DEFINITIONS
(own implementation, the Opus checker is not imported): I_i = [s^-1] (G F_s F^{-i/m}) with
G = sum_k c_k [s^k Phi^{k/m}]_+ over every mode k < n, m not | k, Phi = 1 + sum D_i u^{m-i},
D_i in C[1/v] with the audited pole caps, the rows I_1' = b, I_2' = a, I_i' = 0 integrated
termwise, the descent condition F_0 = N^m + sum D_i N^i in C[v], d_{0,0} = 0. The closed-form
linearization of the note (section 2) is computed from its formulas and compared against the
linear parts of that system; the pivot minors are recomputed symbolically in j (and e) from the
closed forms, their resultants with c_4 factored; the graded elimination and the residue decision
are an own implementation (linear pivots over Q(sqrt disc), resultants, univariate gcds; no
Groebner basis, no msolve).

PREDICTIONS (stated before the final run):
(P1) construction: [v^-4] I_{j+2} = -m delta^4 b_4(nu) and kappa = 5 [v^-5] I_2 at j = 2, 3 give
     kappa = 7 delta^5/625, 42 delta^5/625 (x = 1/5, 2/5) and 10 delta^5 (27 +- 10 sqrt 3)/7203.
(P2) the closed forms C(k,i) (modes) and D(i',i) (Laurent coefficients, independent of the
     v-exponent p') equal every linear coefficient of the direct system at the tied configuration
     for generic x: all pairs at j = 2 (264) and j = 3 (558); tier 2: j = 4.
(P3) constant translation F -> F + eps: (d_{0,0}, c_j) = (1, -nu) is in the kernel of the two
     linearized rows [v^-3] I_1 and [v^-2] I_{j+1}, identically in j and x.
(P4) pivot minors, resultant with c_4(nu;1,x) (up to nonzero rational constants):
     e=1:        j^8 (j+1)^4 (2j+1)^8 (3j+1)^8 (3j+2)^2 (4j+1)
     2<=e<=j:    j^7 (j+1)^3 (2j+1)^6 (3j+1)^7 (3j+2) (4j+1)        (independent of e)
     e=j+1:      j^8 (j+1)^4 (2j+1)^8 (3j+1)^8 (3j+2)^2 (4j+1)
     j+2<=e<=2j: j^4 (j+1) (2j+1)^4 (3j+1)^4 (e-3j-1)^2 (e-2j-1)^2 ((e-4j-4)^2 - 12(j+1))
     e=2j+1:     j^3 (j+1) (2j+1)^6 (3j+1)
     2j+2<=e<=3j: the c_{n-e} coefficient in [v^-1] I_{i_2} is -(n-e) exactly; the one in
     [v^-2] I_{i_1} vanishes iff x = (3j+2-e)/(4j+2) (at (j,e) = (2,6): x = 1/5, the reviewed case).
     None vanishes for j >= 2 in the stated e-ranges: (Piv_j) for every j.
(P5) own graded elimination at j = 2, 3 (both roots): every pivot nonzero, free modes exactly
     c_{3j}, ..., c_{2j+2}, c_{2j}, constraints one per degree 2j+1..4j+1 plus [v^-2] I_1;
     the (5,7) forms of the reviewed note reproduced; residue decision: only the trivial zero
     except {c_6 = 0} at (2, 1/5); [v^-3] I_1 - kappa/3 = -kappa/3 on every surviving locus.
     Tier 2: j = 4 both roots, free set (c12, c11, c10, c8); (Res_4) decision only with --decide4
     (prediction: only the trivial zero; falsifier: a surviving locus with nonzero tail).
(P6) controls: Abhyankar J(C,D) = C; kappa = 0 forces delta = 0 at the leading row; the three
     source terms of I_1 (kappa/3, -alpha kappa/2, -kappa) survive alpha = H = 0 only for the first
     and third.
"""
import sys, time, itertools
import sympy as S
from sympy import Rational as Q, Poly, resultant, sqrt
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


# ============================================================ construction from the definitions
class Lv:
    """Laurent polynomial in v with ring coefficients: dict exponent -> coefficient."""
    __slots__ = ('d',)

    def __init__(self, d=None):
        self.d = {k: c for k, c in (d or {}).items() if c}

    def __add__(self, o):
        d = dict(self.d)
        for k, c in o.d.items():
            d[k] = d.get(k, 0) + c
        return Lv(d)

    def __sub__(self, o):
        d = dict(self.d)
        for k, c in o.d.items():
            d[k] = d.get(k, 0) - c
        return Lv(d)

    def __mul__(self, o):
        if not isinstance(o, Lv):
            return Lv({k: c * o for k, c in self.d.items()})
        d = {}
        for k1, c1 in self.d.items():
            for k2, c2 in o.d.items():
                d[k1 + k2] = d.get(k1 + k2, 0) + c1 * c2
        return Lv(d)
    __rmul__ = __mul__

    def iszero(self):
        return not self.d


def qq(r):
    r = S.Rational(r)
    return QQ(int(r.p), int(r.q))


def upow(phi, expo, cap, zero, one):
    """(phi(u))^expo as a u-series to order cap, phi = 1 + O(u), binomial series (exact)."""
    eps = list(phi[1:cap + 1]) + [zero] * max(0, cap - len(phi) + 1)
    eps = [zero] + eps[:cap]
    out = [one] + [zero] * cap
    pw = [one] + [zero] * cap
    for k in range(1, cap + 1):
        nw = [zero] * (cap + 1)
        for i, a in enumerate(pw):
            if a.iszero():
                continue
            for e in range(1, cap + 1 - i):
                if not eps[e].iszero():
                    nw[i + e] = nw[i + e] + a * eps[e]
        pw = nw
        if all(t.iszero() for t in pw):
            break
        bk = qq(S.binomial(expo, k))
        out = [o + p * bk for o, p in zip(out, pw)]
    return out


def moments_def(m, n, D, modes, zero, one):
    """I_i = [s^-1] (G F_s F^{-i/m}) from the definition (everything as a series in u = 1/s)."""
    phi = [one] + [zero] * m
    for i in range(m - 1):
        phi[m - i] = D[i]
    cap = n + m
    g = {}
    for k, ck in modes.items():
        ser = upow(phi, Q(k, m), cap, zero, one)
        for i in range(k + 1):
            g[k - i] = g.get(k - i, zero) + ser[i] * ck
    dphi = [zero] * (cap + 1)
    dphi[0] = one * qq(m)
    for i in range(1, m - 1):
        dphi[m - i] = D[i] * qq(i)
    I = {}
    for i in range(1, m):
        pj = upow(phi, -Q(i, m), cap, zero, one)
        psi = [zero] * (cap + 1)
        for a in range(cap + 1):
            if dphi[a].iszero():
                continue
            for b in range(cap + 1 - a):
                psi[a + b] = psi[a + b] + dphi[a] * pj[b]
        val = zero
        for e, ge in g.items():
            idx = e + m - i
            if 0 <= idx <= cap:
                val = val + ge * psi[idx]
        I[i] = val
    return I


def pole_cap(j, i):
    b = Q(2 * j + 1 - i, j)
    if i in (1, j + 1):
        return int(b)
    return int(S.floor(b)) if b != S.floor(b) else int(b) - 1


def build(j):
    """The next-order system at (2j+1, 3j+1): rows, descent, all modes, all constants, d_{0,0}=0."""
    m, n = 2 * j + 1, 3 * j + 1
    dn, spec = [], {}
    for i in range(m - 1):
        spec[i] = []
        for p in range(-pole_cap(j, i), 1):
            if i == 0 and p == 0:
                continue
            nm = f'd{i}_{p}'.replace('-', 'm')
            dn.append(nm)
            spec[i].append((p, nm))
    cn = [f'c{k}' for k in range(1, n) if k % m]
    an = [f'a{i}' for i in range(1, m)]
    allv = dn + ['alpha', 'H', 'kappa'] + cn + an
    R, *gens = ring(','.join(allv), QQ)
    G = dict(zip(allv, gens))
    zero, one = Lv(), Lv({0: R.one})
    D = {i: Lv({p: G[nm] for p, nm in spec[i]}) for i in range(m - 1)}
    al, H, ka = G['alpha'], G['H'], G['kappa']
    modes = {n: R.one}
    for k in range(1, n):
        if k % m:
            modes[k] = G[f'c{k}']
    I = moments_def(m, n, D, modes, zero, one)
    rhs = {i: Lv({0: G[f'a{i}']}) for i in range(3, m)}
    rhs[2] = Lv({-5: ka * qq(Q(1, 5)), 0: G['a2']})
    b = Lv({-2: ka, -3: ka * al, -4: -ka, -5: ka * al, -6: ka * H})
    rhs[1] = Lv({e + 1: c * qq(Q(1, e + 1)) for e, c in b.d.items()}) + Lv({0: G['a1']})
    eqs = {}
    for i in range(1, m):
        for e, c in (I[i] - rhs[i]).d.items():
            eqs[(i, e)] = c
    N = Lv({2: -R.one, 1: al, 0: H})
    Np = [one]
    for _ in range(m):
        Np.append(Np[-1] * N)
    F0 = Np[m]
    for i in range(m - 1):
        F0 = F0 + D[i] * Np[i]
    for e, c in F0.d.items():
        if e < 0:
            eqs[('F0', e)] = c
    return dict(m=m, n=n, j=j, R=R, G=G, eqs=eqs, I=I, dn=dn, cn=cn, an=an, allv=allv)


# ============================================================ closed forms (note, section 2)
X, J, E = S.symbols('x j e')


def binom(a, r):
    out = S.Integer(1)
    for t in range(r):
        out *= (a - t)
    return out / S.factorial(r)


def br(r, a):
    """b_r(a) = [t^r] (1 + t + x t^2)^a."""
    return sum(binom(a, r - p) * binom(r - p, p) * X ** p for p in range(r // 2 + 1))


def Ccol(j, k, i, q, rmax):
    """coefficient of c_k in [v^-q] I_i at the tied configuration, delta = 1, q = (k+m-i)/j,
    rmax = floor(k/j)."""
    j = S.sympify(j)
    m = 2 * j + 1
    return (m / (m - i)) * sum((j * r - k) * br(r, k / m) * br(q - r, (m - i) / m) for r in range(0, rmax + 1))


def Dcol(j, ip, i, q0, r0):
    """coefficient of d_{ip,p'} in [v^-(q0-p')] I_i, q0 = (n+ip-i)/j, r0 = 2 + floor((ip-1)/j)."""
    j = S.sympify(j)
    m, n = 2 * j + 1, 3 * j + 1
    nu = n / m
    tB = sum((n - j * r) * br(r, nu) * br(q0 - r, -i / m) for r in range(4, q0 + 1))
    tA = -(n / (m - i)) * sum((j * (r - 1) - ip) * br(r, nu - 1) * br(q0 - r, (m - i) / m) for r in range(r0, q0 + 1))
    return tA + tB


def c4(j):
    j = S.sympify(j)
    return br(4, (3 * j + 1) / (2 * j + 1))


def kappa0(j):
    return 5 * Ccol(j, 3 * j + 1, 2, 5, 3)


def norm_c4(expr, j):
    """N = Res_x(numerator(expr), c_4) up to a nonzero constant: reduce modulo c_4 to A x + B,
    then N = c_2 B^2 - c_1 A B + c_0 A^2 (= A^2 c_4(-B/A)); N != 0 iff expr != 0 at both roots."""
    num = S.fraction(S.together(expr))[0]
    c0, c1, c2 = [S.together(S.fraction(S.together(c4(j)))[0].expand().coeff(X, k)) for k in range(3)]
    coeffs = Poly(S.expand(num), X).all_coeffs()      # highest first
    A = B = S.Integer(0)
    for a in coeffs:                                   # Horner with x^2 -> -(c1 x + c0)/c2
        A, B = S.cancel(B - A * c1 / c2), S.cancel(a - A * c0 / c2)
    return S.cancel(c2 * B ** 2 - c1 * A * B + c0 * A ** 2)


# ============================================================ own graded elimination (delta = 1)
def roots_c4(j):
    xs = S.solve(c4(j), X)
    rad = [a for a in S.radsimp(xs[0]).atoms(S.Pow) if a.exp == S.Rational(1, 2)]
    disc = int(rad[0].base) if rad else 0
    return [S.radsimp(r) for r in xs], disc


class Elim:
    """Graded elimination at a root x of c_4, delta = 1, over Q(sqrt disc) = Q[s3]/(s3^2 - disc)."""

    def __init__(self, j, xroot, disc, B=None):
        self.j, self.disc = j, disc
        B = B or build(j)
        self.B = B
        m, n = B['m'], B['n']
        self.m, self.n = m, n
        kap = S.solve(B['eqs'][(2, -5)].as_expr().subs({S.Symbol(f'd{j+1}_m1'): 1, S.Symbol('d1_m2'): xroot}),
                      S.Symbol('kappa'))[0]
        self.kap = S.radsimp(kap)
        names = [nm for nm in (B['dn'] + ['alpha', 'H'] + B['cn'] + B['an']) if nm not in (f'd{j+1}_m1', 'd1_m2')]
        self.names = names
        R2, *g2 = ring(','.join(['s3'] + names), QQ)
        self.R2, self.G2 = R2, dict(zip(['s3'] + names, g2))
        self.s3 = self.G2['s3']
        lead = {S.Symbol(f'd{j+1}_m1'): 1, S.Symbol('d1_m2'): xroot, S.Symbol('kappa'): self.kap}
        self.eqs = {}
        self.lead_ok = True
        for key, e in B['eqs'].items():
            ex = S.expand(e.as_expr().subs(lead))
            if key in ((2, -5), (j + 2, -4)):
                self.lead_ok = self.lead_ok and S.radsimp(ex) == 0
                continue
            if disc:
                ex = ex.subs(sqrt(disc), S.Symbol('s3'))
            self.eqs[key] = self.red(R2(ex))

    def red(self, p):
        return p if not self.disc else p.rem([self.s3 ** 2 - self.disc])

    def deg(self, nm):
        j, m, n = self.j, self.m, self.n
        if nm[0] == 'd':
            i, p = nm[1:].split('_')
            p = -int(p[1:]) if p[0] == 'm' else int(p)
            return (m - int(i)) + j * p
        if nm[0] == 'c':
            return n - int(nm[1:])
        if nm in ('H', 'alpha'):
            return {'H': 1, 'alpha': j + 1}[nm]
        return n + m - int(nm[1:])

    def eqdeg(self, key):
        i, q = key
        if i == 'F0':
            return {-2: 1, -1: self.j + 1}[q]
        return (self.n + self.m - i) + self.j * q

    def ground(self, p):
        return all(all(x == 0 for x in mon[1:]) for mon in p.monoms())

    def inv(self, c):
        a = sum(cf for mon, cf in c.terms() if mon[0] == 0)
        b = sum(cf for mon, cf in c.terms() if mon[0] == 1)
        nr = a * a - self.disc * b * b
        assert nr != 0
        return self.red((self.R2(a) - self.R2(b) * self.s3) * (QQ(1) / nr))

    def subs_sol(self, e, sol):
        for nm, val in sol.items():
            if e.degree(self.G2[nm]) > 0:
                e = self.red(e.compose(self.G2[nm], val))
        return e

    def run(self):
        INH = ((1, -3), (1, -1))
        bydeg, eqbydeg = {}, {}
        for nm in self.names:
            bydeg.setdefault(self.deg(nm), []).append(nm)
        for key in self.eqs:
            eqbydeg.setdefault(self.eqdeg(key), []).append(key)
        sol, free, cons, pivlog = {}, [], [], []
        self.linear_ok = True
        for d in sorted(set(bydeg) | set(eqbydeg)):
            new = bydeg.get(d, [])
            rows = []
            for key in eqbydeg.get(d, []):
                e = self.subs_sol(self.eqs[key], sol)
                if e == 0:
                    continue
                if key in INH:
                    cons.append((key, e))
                    continue
                coeffs = []
                for nm in new:
                    g = self.G2[nm]
                    cf = e.diff(g)
                    if e.degree(g) > 1 or not self.ground(cf):
                        self.linear_ok = False
                    coeffs.append(cf)
                rest = e
                for nm, cf in zip(new, coeffs):
                    rest = rest - cf * self.G2[nm]
                rows.append([key, coeffs, rest])
            used = set()
            for ci, nm in enumerate(new):
                piv = next((ri for ri in range(len(rows)) if ri not in used and rows[ri][1][ci] != 0), None)
                if piv is None:
                    continue
                used.add(piv)
                key, coeffs, rest = rows[piv]
                iv = self.inv(coeffs[ci])
                pivlog.append((d, nm, key))
                for ri in range(len(rows)):
                    if ri == piv:
                        continue
                    c2 = rows[ri][1][ci]
                    if c2 == 0:
                        continue
                    fac = self.red(-c2 * iv)
                    rows[ri][1] = [self.red(a + fac * b) for a, b in zip(rows[ri][1], coeffs)]
                    rows[ri][2] = self.red(rows[ri][2] + fac * rest)
            newsol = {}
            for ri in used:
                key, coeffs, rest = rows[ri]
                ci = next(c for c in range(len(new)) if coeffs[c] != 0)
                others = sum((coeffs[c] * self.G2[new[c]] for c in range(len(new)) if c != ci and coeffs[c] != 0), self.R2.zero)
                newsol[new[ci]] = self.red(-(rest + others) * self.inv(coeffs[ci]))
            for nm in new:
                if nm not in newsol:
                    free.append(nm)
            for _ in range(len(newsol)):
                for nm in newsol:
                    newsol[nm] = self.subs_sol(newsol[nm], {k: v for k, v in newsol.items() if k != nm})
            sol.update(newsol)
            for ri in range(len(rows)):
                if ri in used:
                    continue
                key, coeffs, rest = rows[ri]
                if rest != 0:
                    cons.append((key, rest))
        self.sol, self.free, self.pivlog = sol, free, pivlog
        self.cons = [(k, self.subs_sol(e, sol)) for k, e in cons]
        return self

    def expr(self, p):
        e = p.as_expr()
        return e.subs(S.Symbol('s3'), sqrt(self.disc)) if self.disc else e


def decide(el, keep=(3, 6, 99)):
    """weighted chart split on every homogeneous constraint: (ok, log, surviving loci).
    At each resultant stage only the `k` shortest polynomials are kept (a subset without a
    common zero certifies the chart); k escalates through `keep` if the gcd is not 1."""
    n, free, disc = el.n, el.free, el.disc
    cs = {nm: S.Symbol(nm) for nm in free}
    wt = {nm: n - int(nm[1:]) for nm in free}
    s3 = S.Symbol('s3')

    def red3(e):
        e = S.expand(e)
        if not disc or not e.has(s3):
            return e
        return S.expand(S.rem(Poly(e, s3), Poly(s3 ** 2 - disc, s3)).as_expr())

    def chain(polys, rem, k):
        while len(rem) > 1:
            var = cs[rem[-1]]
            newp = []
            for a, b in itertools.combinations(polys, 2):
                Pa, Pb = Poly(a, var), Poly(b, var)
                if Pa.degree() <= 0 or Pb.degree() <= 0:
                    for p_, P_ in ((a, Pa), (b, Pb)):
                        if P_.degree() <= 0:
                            newp.append(p_)
                    continue
                r = red3(resultant(a, b, var))
                if r != 0:
                    newp.append(r)
            polys = sorted(set(newp), key=lambda p: len(p.args))[:k]
            rem = rem[:-1]
            if not polys:
                return None
        g = None
        for p in polys:
            pe = p.subs(s3, sqrt(disc)) if disc else p
            P = Poly(pe, cs[rem[0]], extension=True) if disc else Poly(pe, cs[rem[0]])
            g = P if g is None else g.gcd(P)
        return g.degree()
    forms = {k: e.as_expr() for k, e in el.cons if k not in ((1, -3), (1, -1), (1, -2)) and k[0] != 'F0'}
    order = sorted(free, key=lambda nm: wt[nm])
    log, ok, surviving = [], True, []
    for idx, nm in enumerate(order):
        zeros = order[:idx]
        rem = [r for r in order if r != nm and r not in zeros]
        sb = {cs[nm]: 1}
        sb.update({cs[z]: 0 for z in zeros})
        polys = [p for p in (red3(f.subs(sb)) for f in forms.values()) if p != 0]
        if not polys:
            log.append(f'chart {nm}=1,{zeros}=0: all forms vanish identically (locus survives)')
            surviving.append(zeros)
            continue
        if not rem:
            log.append(f'chart {nm}=1,{zeros}=0: nonzero constant')
            continue
        polys = sorted(polys, key=lambda p: len(p.args))
        res = None
        for k in keep:
            res = chain(polys[:k], rem, k)
            if res == 0:
                break
        log.append(f'chart {nm}=1,{zeros}=0: gcd degree {res} (keep {k})')
        ok = ok and res == 0
    return ok, log, surviving


# ============================================================ P1: construction
print('== P1: construction from the definitions, leading order ==')
BUILT = {2: build(2), 3: build(3)}
dl, xs = S.symbols('delta x')
KAP_PRED = {2: {Q(1, 5): 7 * dl ** 5 / 625, Q(2, 5): 42 * dl ** 5 / 625},
            3: {(6 + sqrt(3)) / 21: 10 * dl ** 5 * (27 + 10 * sqrt(3)) / 7203,
                (6 - sqrt(3)) / 21: 10 * dl ** 5 * (27 - 10 * sqrt(3)) / 7203}}
for j in (2, 3):
    B = BUILT[j]
    m = B['m']
    lead = {S.Symbol(f'd{j+1}_m1'): dl, S.Symbol('d1_m2'): xs * dl ** 2}
    ej = S.expand(B['eqs'][(j + 2, -4)].as_expr().subs(lead))
    report(S.expand(ej + m * dl ** 4 * c4(j).subs(J, j)) == 0, f'j={j}: [v^-4] I_(j+2) = -m delta^4 b_4(nu) (c_4 of the reviewed note)')
    kap = S.solve(B['eqs'][(2, -5)].as_expr().subs(lead), S.Symbol('kappa'))[0]
    report(S.expand(kap - dl ** 5 * kappa0(j).subs(J, j).subs(X, xs)) == 0, f'j={j}: kappa = delta^5 kappa_0(x) with kappa_0 = 5 C(n,2) in closed form')
    okk = all(S.simplify(kap.subs(xs, xv) - pv) == 0 for xv, pv in KAP_PRED[j].items())
    report(okk, f'j={j}: kappa at both roots equals the reviewed values')

# ============================================================ P2: closed-form linearization
print(f'[{round(time.time()-T0,1)} s]'); print('== P2: closed forms C(k,i), D(i\',i) against the direct system at the tied configuration ==')


def check_linearization(j, B):
    m, n, G, R = B['m'], B['n'], B['G'], B['R']
    tied = {G[nm]: R.zero for nm in B['allv'] if nm != 'd1_m2'}
    tied[G[f'd{j+1}_m1']] = R.one
    tot = bad = 0
    for key, e in B['eqs'].items():
        if key[0] == 'F0':
            continue
        i, q = key[0], -key[1]
        for nm in B['dn'] + B['cn']:
            if nm in (f'd{j+1}_m1', 'd1_m2'):
                continue
            val = S.sympify(e.diff(G[nm]).subs(list(tied.items())).as_expr()).subs(S.Symbol('d1_m2'), X)
            if nm[0] == 'c':
                k = int(nm[1:])
                cf = Ccol(j, k, i, (k + m - i) // j, k // j) if (k + m - i) % j == 0 and (k + m - i) // j == q else 0
            else:
                ip, p = nm[1:].split('_')
                ip = int(ip)
                p = -int(p[1:]) if p[0] == 'm' else int(p)
                ok_ = (n + ip - i) % j == 0 and (n + ip - i) // j - p == q
                cf = Dcol(j, ip, i, (n + ip - i) // j, 2 + (ip - 1) // j) if ok_ else 0
            tot += 1
            bad += S.expand(val - cf) != 0
    return tot, bad


for j in (2, 3):
    tot, bad = check_linearization(j, BUILT[j])
    report(bad == 0 and tot == {2: 264, 3: 558}[j], f'j={j}: closed forms match all {tot} linear coefficients (generic x), mismatches {bad}')

# ============================================================ P3: constant translation kernel
print(f'[{round(time.time()-T0,1)} s]'); print('== P3: constant translation direction (d_00, c_j) = (1, -nu) in the kernel, symbolic j ==')
nu = (3 * J + 1) / (2 * J + 1)
for i, q0 in ((1, 3), (J + 1, 2)):
    k = S.cancel(Dcol(J, 0, i, q0, 1) - nu * Ccol(J, J, i, q0, 1))
    report(k == 0, f'row I_{i}: D(0,i) - nu C(j,i) = 0 identically in j, x')

# ============================================================ P4: pivot minors in closed form
print(f'[{round(time.time()-T0,1)} s]'); print('== P4: pivot minors and their norms N over the root field (note, section 4) ==')


def det(mat):
    return S.together(S.expand(S.Matrix(mat).det()))


def blocks(j, e):
    """the pivot minors per degree block, as matrices (columns = new unknowns)."""
    n = 3 * j + 1
    return {
        'e=1': [[Dcol(j, 0, 1, 3, 1), Dcol(j, j, 1, 4, 2), -kappa0(j) / 5], [Dcol(j, 0, j + 1, 2, 1), Dcol(j, j, j + 1, 3, 2), 0], [1, 0, X]],
        '2<=e<=j': [[Dcol(j, j + 1 - e, j + 2 - e, 3, 2), Dcol(j, 2 * j + 1 - e, j + 2 - e, 4, 3)],
                    [Dcol(j, j + 1 - e, 2 * j + 2 - e, 2, 2), Dcol(j, 2 * j + 1 - e, 2 * j + 2 - e, 3, 3)]],
        'e=j+1': [[Dcol(j, 0, 1, 3, 1), Dcol(j, j, 1, 4, 2), -kappa0(j) / 4], [Dcol(j, 0, j + 1, 2, 1), Dcol(j, j, j + 1, 3, 2), 0], [1, 0, X]],
        'j+2<=e<=2j': [[Dcol(j, 2 * j + 1 - e, 2 * j + 2 - e, 3, 2), Ccol(j, n - e, 2 * j + 2 - e, 3, 1)],
                       [Dcol(j, 2 * j + 1 - e, 3 * j + 2 - e, 2, 2), Ccol(j, n - e, 3 * j + 2 - e, 2, 1)]],
        'e=2j+1': [[Ccol(j, j, j + 1, 2, 1)]],
    }


def N_pred(name, j, e):
    return {
        'e=1': -Q(49, 4) * j ** 5 * (j + 1) ** 4 * (2 * j + 1) ** 2 * (3 * j + 1) ** 5 * (3 * j + 2) ** 2 * (4 * j + 1),
        '2<=e<=j': -3 * j ** 5 * (j + 1) ** 3 * (2 * j + 1) ** 2 * (3 * j + 1) ** 5 * (3 * j + 2) * (4 * j + 1),
        'e=j+1': -9 * j ** 5 * (j + 1) ** 4 * (2 * j + 1) ** 2 * (3 * j + 1) ** 5 * (3 * j + 2) ** 2 * (4 * j + 1),
        'j+2<=e<=2j': -4 * j ** 3 * (j + 1) * (2 * j + 1) ** 2 * (3 * j + 1) ** 3 * (e - 3 * j - 1) ** 2 * (e - 2 * j - 1) ** 2 * ((e - 4 * j - 4) ** 2 - 12 * (j + 1)),
        'e=2j+1': -4 * j ** 3 * (j + 1) * (2 * j + 1) ** 6 * (3 * j + 1),
    }[name]


E_RANGE = {'e=1': lambda j: [1], '2<=e<=j': lambda j: list(range(2, j + 1)), 'e=j+1': lambda j: [j + 1],
           'j+2<=e<=2j': lambda j: list(range(j + 2, 2 * j + 1)), 'e=2j+1': lambda j: [2 * j + 1]}
JMAX = 8
for name in E_RANGE:
    okb = True
    for jj in range(2, JMAX + 1):
        for ee in E_RANGE[name](jj):
            Nv = norm_c4(det(blocks(S.Integer(jj), S.Integer(ee))[name]), S.Integer(jj))
            r = S.cancel(Nv / N_pred(name, S.Integer(jj), S.Integer(ee)))
            okb = okb and r.is_Rational and r != 0
    report(okb, f'block {name}: N(j,e) is a nonzero rational multiple of the closed form of section 4 for j = 2..{JMAX}, every admissible e (exact identity: tier 2)')
n_, e_ = 3 * J + 1, E
report(S.cancel(Ccol(J, n_ - e_, 4 * J + 2 - e_, 1, 0) - (e_ - 3 * J - 1)) == 0, '2j+2<=e<=3j: coefficient of c_{n-e} in [v^-1] I_{i_2} is -(n-e) exactly (symbolic)')
report(S.cancel(Ccol(J, n_ - e_, 3 * J + 2 - e_, 2, 0) - (e_ - 3 * J - 1) * (e_ + (4 * J + 2) * X - 3 * J - 2) / (2 * (2 * J + 1))) == 0,
       '2j+2<=e<=3j: coefficient of c_{n-e} in [v^-2] I_{i_1} = (e-3j-1)(e + (4j+2) x - 3j - 2)/(2(2j+1)) (symbolic); zero iff x = (3j+2-e)/(4j+2)')
bad = [(jj, ee) for jj in range(2, 200) for ee in range(jj + 2, 2 * jj + 1) if (ee - 4 * jj - 4) ** 2 == 12 * (jj + 1)]
report(not bad, '(e-4j-4)^2 = 12(j+1) has no solution with j+2 <= e <= 2j, j < 200 (proof: (4j+4-e)^2 >= (2j+4)^2 > 12(j+1))')
if FULL:
    for name in E_RANGE:
        Nv = norm_c4(det(blocks(J, E)[name]), J)
        report(S.cancel(Nv - N_pred(name, J, E)) == 0, f'tier 2, block {name}: N(j,e) equals the closed form symbolically in j and e')

# ============================================================ P5: elimination and (Res_j)
print(f'[{round(time.time()-T0,1)} s]'); print('== P5: own graded elimination, residue decision, the contradiction ==')
FORMS57 = {Q(1, 5): {(2, -2): 16 * S.Symbol('c6') ** 3 * (539 * S.Symbol('c4') - 338 * S.Symbol('c6') ** 3) / 84035,
                     (3, -1): -32 * S.Symbol('c6') ** 4 * (343 * S.Symbol('c4') - 230 * S.Symbol('c6') ** 3) / 117649}}
JS = (2, 3, 4) if FULL else (2, 3)
for j in JS:
    B = BUILT.get(j) or build(j)
    xr, disc = roots_c4(j)
    for xv in xr:
        t1 = time.time()
        el = Elim(j, xv, disc, B).run()
        free_pred = [f'c{k}' for k in list(range(3 * j, 2 * j + 1, -1)) + [2 * j]]
        report(el.lead_ok and el.linear_ok and el.free == free_pred,
               f'j={j}, x={xv}: linear pivots only, free modes = {free_pred} [{round(time.time()-t1,1)} s]')
        keys = [k for k, _ in el.cons]
        degs = sorted(el.eqdeg(k) for k in keys)
        report(degs == sorted(list(range(2 * j + 1, 4 * j + 2)) + [3 * j + 1]) and (1, -3) in keys and (1, -1) in keys and (1, -2) in keys,
               f'  constraints: one per degree 2j+1..4j+1 plus [v^-2] I_1 (rows {sorted(keys)})')
        if j == 2 and xv == Q(1, 5):
            cd = dict(el.cons)
            report(all(S.expand(el.expr(cd[k]) - f) == 0 for k, f in FORMS57[xv].items()), '  (5,7), x=1/5: the reviewed residue forms [v^-2] I_2, [v^-1] I_3 reproduced exactly')
        if j == 4 and '--decide4' not in sys.argv:
            print('INFO  (Res_4) decision skipped: pass --decide4 (the resultant chain exceeded 10 minutes in the author\'s runs; evidence only)', flush=True)
            continue
        t1 = time.time()
        ok, log, surv = decide(el)
        report(ok, f'  (Res_{j}) decision: ' + '; '.join(log) + f' [{round(time.time()-t1,1)} s]')
        e13 = el.expr(dict(el.cons)[(1, -3)])
        loci = surv + [el.free]
        okl = all(S.simplify(e13.subs({S.Symbol(z): 0 for z in loc}) + el.kap / 3) == 0 for loc in loci)
        report(okl, f'  [v^-3] I_1 - kappa/3 = -kappa/3 on every surviving locus {loci}: contradiction with kappa != 0')

# ============================================================ P6: controls
print(f'[{round(time.time()-T0,1)} s]'); print('== P6: controls ==')
x_, y_ = S.symbols('x y')
C_, D_ = x_ ** 2 * y_ * (y_ + 1) ** 3, x_ * y_ * (y_ + 1)
report(S.expand(S.diff(C_, x_) * S.diff(D_, y_) - S.diff(C_, y_) * S.diff(D_, x_) - C_) == 0,
       'Abhyankar (1,0): J(C,D) = C; the only power step upstream (Key Lemma) uses J = -kappa(r+w), F_m = M^m, gcd(m,n) = 1')
for j in (2, 3):
    B = BUILT[j]
    for xv in roots_c4(j)[0]:
        e25 = S.radsimp(S.expand(B['eqs'][(2, -5)].as_expr().subs({S.Symbol(f'd{j+1}_m1'): dl, S.Symbol('d1_m2'): xv * dl ** 2, S.Symbol('kappa'): 0})))
        report(e25 != 0 and S.solve(e25, dl) == [0], f'kappa = 0 control, j={j}, x={xv}: the leading row forces delta = 0, no tied configuration')
B = BUILT[2]
zero_all = {S.Symbol(nm): 0 for nm in B['dn'] + B['cn'] + B['an'] + ['alpha', 'H']}
ka = S.Symbol('kappa')
report(S.expand(B['eqs'][(1, -3)].as_expr().subs(zero_all) + ka / 3) == 0 and S.expand(B['eqs'][(1, -1)].as_expr().subs(zero_all) - ka) == 0
       and S.expand(B['eqs'][(1, -2)].as_expr().subs(zero_all)) == 0 and S.expand(B['eqs'][(1, -2)].as_expr().diff(S.Symbol('alpha')).subs(zero_all) - ka / 2) == 0,
       'the three source terms of I_1: kappa/3 at v^-3, -alpha kappa/2 at v^-2 (vanishes at alpha = 0), -kappa at v^-1')
print(f'== {COUNT} checks, {FAILS} failures, {round(time.time() - T0, 1)} s ==')
sys.exit(1 if FAILS else 0)
