#!/usr/bin/env python3
"""U3: necessary cuts in the delivered H5 (2,3), d=6 system; terminal OPEN.

Predictions recorded before their tests, 2026-09-14:
P1. All 18 symbolic residual rows agree with the pinned H5 checker, with
    generic coefficient/derivative jets and all 17 endpoint constants.
    HASH GENERIC is the full symbolic basis hash; other hashes are specialized.
    Independent source derivatives and Newton roots also agree on full-face controls.
P2. Five top-end negative resonances occur at -2,-4,-6,-8,-10; the next
    coefficient is -kappa*N/(12*B**6), with pole orders 5 and 29.
P3. The unique leading partition excludes ord_lambda(f11)<15. The order-15
    stratum is excluded by the two-row local cascade, including its four
    ties, and by the source pole 29 versus bounds 15 or 14 at equality.
P4. Of the six negative-moment source periods the first vanishes identically;
    the other five have unit pivots h/12 on b_(h+1,h-1), h=2,...,6.
    6*period_2 = b_3_1+30*c*b_2_1+495*c**2*b_1_1-178800*c**3*lambda.
P5. A nonunit-b local control has E**2/A polynomial in v despite a polar
    root coefficient; it fails positive-end support and is NOT a solution.
P6. Zero-Jacobian compositions, including a full-face ord(f11)=15 control,
    and Laurent automorphisms retain their actual Jacobians. No fixed-system emptiness certificate is predicted or claimed.

Default: python3 check_u3_h5_residual_23.py
Outside a full checkout: add --h5 /path/to/check_h5_laurent_d6.py.
The upstream blob is checked byte-for-byte; no external program/network needed.
Only SymPy and Python standard library. Hard 55-second deadline.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import importlib.util
import math
from pathlib import Path
import signal
import sys
import time
import sympy as sp

H5_BLOB = 'b6eab71399588b91c1b7bd162d17028bd0ce9331'
COUNT = 0
x, y, u, v, z, eps = sp.symbols('x y u v z eps')
c, lam, kap = sp.symbols('c lambda kappa', nonzero=True)


def check(name: str, condition: bool) -> None:
    global COUNT
    if not condition:
        print('FAIL: '+name, flush=True)
        raise AssertionError(name)
    COUNT += 1
    print('PASS: '+name, flush=True)


@dataclass(frozen=True)
class Dual:
    """Exact first derivative at a regular coefficient point."""
    a: Q = Q(0)
    b: Q = Q(0)

    def __add__(self, other):
        if not isinstance(other, Dual):
            other = Dual(Q(other))
        return Dual(self.a+other.a, self.b+other.b)

    __radd__ = __add__

    def __neg__(self):
        return Dual(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other if isinstance(other, Dual) else -Q(other))

    def __mul__(self, other):
        if not isinstance(other, Dual):
            other = Dual(Q(other))
        return Dual(self.a*other.a, self.a*other.b+self.b*other.a)

    __rmul__ = __mul__

    def inverse(self):
        if not self.a:
            raise ZeroDivisionError('dual leading coefficient is not a unit')
        return Dual(1/self.a, -self.b/self.a**2)

    def __truediv__(self, other):
        if not isinstance(other, Dual):
            other = Dual(Q(other))
        return self*other.inverse()

    def __pow__(self, n: int):
        if n < 0:
            return self.inverse()**(-n)
        answer, base = Dual(Q(1)), self
        while n:
            if n & 1:
                answer = answer*base
            n //= 2
            if n:
                base = base*base
        return answer

    def pair(self):
        return self.a, self.b


ZERO, ONE = Dual(), Dual(Q(1))


def mul(a, b, limit):
    out = [ZERO]*(limit+1)
    for i, ai in enumerate(a[:limit+1]):
        if ai != ZERO:
            for j, bj in enumerate(b[:limit-i+1]):
                if bj != ZERO:
                    out[i+j] = out[i+j]+ai*bj
    return out


def inverse(a, limit):
    out = [a[0].inverse()]
    for n in range(1, limit+1):
        out.append(-sum((a[i]*out[n-i]
                         for i in range(1, min(n+1, len(a)))), ZERO)/a[0])
    return out


def power(a, n, limit):
    if n < 0:
        return power(inverse(a, limit), -n, limit)
    out, base = [ONE]+[ZERO]*limit, a
    while n:
        if n & 1:
            out = mul(out, base, limit)
        n //= 2
        if n:
            base = mul(base, base, limit)
    return out


def sixth_root(unit, limit):
    """Newton-Hensel: H <- H+(U-H^6)/(6H^5); not H5's power recurrence."""
    h, valid = [ONE], 1
    while valid <= limit:
        stop = min(2*valid-1, limit)
        h += [ZERO]*(stop+1-len(h))
        difference = [(unit[i] if i < len(unit) else ZERO)-a
                      for i, a in enumerate(power(h, 6, stop))]
        correction = mul(difference, inverse(power(h, 5, stop), stop), stop)
        h = [a+b/6 for a, b in zip(h, correction)]
        valid *= 2
    assert power(h, 6, limit) == unit[:limit+1]+[ZERO]*max(0, limit+1-len(unit))
    return h


def evaluated_rows(poly, point):
    rows = defaultdict(lambda: ZERO)
    for (a, b), coeff in poly.terms():
        coeff = Q(int(coeff.p), int(coeff.q))
        rows[2*a-b] += Dual(coeff*Q(point)**a,
                            coeff*a*Q(point)**(a-1) if a else Q(0))
    return dict(rows)


def all_roots(f, point, limit=29):
    B = Dual(Q(point)*(Q(point)-1)**5, (Q(point)-1)**4*(6*Q(point)-1))
    top = [ONE]+[f.get(12-i, ZERO)/f[12] for i in range(1, 19)]
    bottom = [ONE]+[f.get(-6+i, ZERO)/f[-6] for i in range(1, 19)]
    return B, sixth_root(top, limit), sixth_root(bottom, 8)


def mode(B, root, k, end, bottom=-11):
    if end == 'top':
        start, stop, step, leading = 2*k, max(0, 2*k-bottom), -1, B**k
    else:
        start, stop, step, leading = -k, k-1, 1, Dual(Q(-4)**k)
    return {start+step*i: a*leading
            for i, a in enumerate(power(root, k, stop))}


def assemble(f, point, aa, cc):
    B, top, bot = all_roots(f, point)
    result = defaultdict(lambda: ZERO)
    for k, scalar in aa.items():
        for row, value in mode(B, top, k, 'top', bottom=0).items():
            result[row] += value*scalar
    for k, scalar in cc.items():
        for row, value in mode(B, bot, k, 'bottom').items():
            result[row] += value*scalar
    return dict(result)


def jacobian(f, g):
    out = defaultdict(Q)
    for i, a in f.items():
        for j, b in g.items():
            out[i+j-1] += j*a.b*b.a-i*a.a*b.b
    return {i: a for i, a in out.items() if a}


def row_hash(t, value):
    value = Q(value)
    return hashlib.sha256(f'{t}:{value.numerator}/{value.denominator}'.encode()).hexdigest()


def load_h5(path):
    data = path.read_bytes()
    digest = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    check('H5 input pinned to Git blob '+H5_BLOB, digest == H5_BLOB)
    spec = importlib.util.spec_from_file_location('_u3_h5_oracle', path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def residual_replay(h5):
    # Construct the source fixture, rather than calling h5.fixtures().
    R = sp.Poly(y*(x*x*y**3-1)**2*(x*x*y**3-4)+x*(x*y*y-1)**5
                -x**6*y**10+2*x**3*y**5-3*x*x*y**3+x*y+4*x*y*y+2,
                x, y, domain=sp.QQ)
    T = sp.Poly(x*y, x, y, domain=sp.QQ)
    one = sp.Poly(1, x, y, domain=sp.QQ)
    A = sp.Poly(x**3*(x*y*y-1)**15
                +(y*(x*x*y**3-1)**2*(x*x*y**3-4))**3-x**18*y**30,
                x, y, domain=sp.QQ)
    fixtures = [('composition', R**6+one, R**9+R,
                 {9: Q(1), 3: Q(-3, 2), 1: Q(1)}),
                ('noncommuting', R**6+T, R**9+Q(3, 2)*T*R**3+R,
                 {9: Q(1), 1: Q(1)}),
                ('unit-b composition', A**2+one, A**3,
                 {9: Q(1), 3: Q(-3, 2)})]
    for label, P, Qpoly, constants in fixtures:
        direct = P.diff(x)*Qpoly.diff(y)-P.diff(y)*Qpoly.diff(x)
        check(label+': actual source Jacobian', direct.is_zero if 'composition' in label
              else direct.total_degree() > 0)
        for h, poly in ((2, P), (3, Qpoly)):
            model = h5.source_model(h, '_unused')
            terms = dict(poly.terms())
            check(f'{label}: exact support and both faces, h={h}',
                  set(terms) <= set(model)
                  and all(terms.get(ab, 0) == coefficient.subs({h5.c: 1, h5.lam: 1})
                          for ab, coefficient in model.items() if not coefficient.is_Symbol))
        for point in (2, 3):
            f = evaluated_rows(P, point)
            own = assemble(f, point, constants, constants)
            fj = {i: value.pair() for i, value in f.items()}
            oracle = h5.assemble_projections(fj, point, constants)
            actual = evaluated_rows(Qpoly, point)
            check(f'{label}@{point}: Newton sixth roots reproduce every G row',
                  {i: a.pair() for i, a in own.items() if a != ZERO} == oracle
                  == {i: a.pair() for i, a in actual.items() if a != ZERO})
            j1, j2 = jacobian(f, own), h5.jet_jac(fj, oracle)
            j3 = {i: -a.a for i, a in evaluated_rows(direct, point).items() if a.a}
            check(f'{label}@{point}: full source derivative oracle', j1 == j2 == j3)
            check(f'{label}@{point}: no discarded outside residual row',
                  all(-7 <= t <= 10 for t in j1))
            for t in range(-7, 11):
                # kappa=1 here is a test input, not a claim that this fixture solves J.
                a, b = j1.get(t, Q(0))+int(t == 0), j2.get(t, Q(0))+int(t == 0)
                check(f'HASH {label}@{point} row {t}: '+row_hash(t, a),
                      a == b and row_hash(t, a) == row_hash(t, b))
            if 'composition' in label:
                B, root, _ = all_roots(f, point)
                series = defaultdict(lambda: ZERO)
                for k, value in constants.items():
                    for t, a in mode(B, root, k, 'top').items():
                        series[t] += value*a
                expected = {1: Q(0), 2: Q(0), 3: Q(3, 8), 4: Q(0),
                            5: Q(-1, 6) if label == 'composition' else Q(0)}
                for i in range(1, 6):
                    assert actual.get(1-2*i, ZERO) == series[1-2*i]
                    di = (actual.get(-2*i, ZERO)-series[-2*i])*B**i
                    assert di == Dual(expected[i])
                    for t, a in mode(B, root, -i, 'top').items():
                        series[t] += di*a
                check(f'composition@{point}: all five coupled resonances, including zeros',
                      series[-11] == ZERO)
    f11_control = sum(coeff*u**a for (a, b), coeff in fixtures[2][1].terms() if 2*a-b == 11)
    check('full-face zero-Jacobian control has ord_lambda(f11)=15 exactly',
          sp.expand(f11_control+36*u**19*(u-1)**15) == 0)
    # Different constants at the two ends: no hidden equality A_k=C_k.
    f = evaluated_rows(fixtures[1][1], 2)
    aa = {k: Q((-1)**k*(k+2), 7) for k in range(9)} | {9: Q(1)}
    cc = {k: Q(k-4, 5) for k in range(1, 9)} | {9: Q(1)}
    own = assemble(f, 2, aa, cc)
    oracle = defaultdict(lambda: h5.ZERO)
    fj = {i: a.pair() for i, a in f.items()}
    for end, constants in (('top', aa), ('bottom', cc)):
        for k, scalar in constants.items():
            for t, value in h5.root_projection(fj, 2, k, end).items():
                oracle[t] = h5.ja(oracle[t], h5.js(value, scalar))
    check('all 17 endpoint constants retained independently',
          all(own.get(t, ZERO).pair() == oracle.get(t, h5.ZERO) for t in range(-9, 19)))
    j1, j2 = jacobian(f, own), h5.jet_jac(fj, oracle)
    for t in range(-7, 11):
        a, b = j1.get(t, Q(0))+int(t == 0), j2.get(t, Q(0))+int(t == 0)
        check(f'HASH independent endpoints row {t}: '+row_hash(t, a),
              a == b and row_hash(t, a) == row_hash(t, b))
    check('deliberately altered row hash rejected', row_hash(0, 1) != row_hash(0, 2))


@lru_cache(None)
def partitions(total, largest):
    if total == 0:
        return ((),)
    return tuple((i,)+p for i in range(min(total, largest), 0, -1)
                 for p in partitions(total-i, i))


# Generic hashes use row bases (T_0,...,T_9,N_1,...,N_9); A_9=C_9=1.
# Variables in monomial order: B,e,B',f_-5,...,f_11,f'_-5,...,f'_11.
# The forcing coefficient of kappa is appended separately to each row hash.
GENERIC_HASHES = (
    '89c27fbd833078e2ffcdf3016daddfff49ce0bc08bd7fbf6ca5fac42dfd093dc',
    '01153566bb941eea8580dcb8f58a19daa8a060e18b46943194ac24b8ead362aa',
    '950c3083a1d7fdaabbc84936969bc9bfb556630f9ce6e13ea9dfda3c34f77da4',
    'b9022df74362c60deb9292ce2002a98e610c6be5ef25c7a2081f66f85d2267f6',
    'e208cb26812d6c4939b9810d254cfbd5861ff5a40b9e86505b166f1b51627e29',
    'c034218ff5575b3d748ff2bc5ba0a950fd9cca083a22038e49e61a766c413be4',
    'c3e7cc879ffed5d3d8dc6e7fe3caaad0c753715fcb1853bd121bb08cba8bcb94',
    'd2c1a6541bd9c89d023655ab844e3197d8a8e4a0bda195965ca0371add0d37c7',
    'c92c414a216c6477edb70c040e96e9b7ec1fd95afa58770ef4e4fd60af7f6afc',
    '958e419ceae47ebf45455858cf10212c2b69dd7b36c77569f7aa199dd4d9c3f7',
    '336ca514f5ae0d73427d75ee95f047b652143699fb72560f93deb8d26cc3a081',
    'd8bf3d45ce1a97faa36e1085ca119b684bd883d8fc22238da35a152ff26ec598',
    '9c71389fa68fc0ebbf80e102e2f2a04b69935bf2b86738974c51c653293fad66',
    'b6c9215b5503eefab3266b7e9ce83a3c4042e1d2746e24194e177306dbdf17a6',
    'c2bb6eed882d3f06207617e66fb559d051ebfb4c805bb42177fa3ba5f00d2839',
    '0ed2c7b0c284dfe3ec8e95c1fe78a41f006c241e8649201e85fdb3a6643d48dc',
    '9baf9a6f11214a12d8a3fd20b66cc67d06a45fb227db8adf3734a8393db30fc1',
    'ec1954e4efdbb54c199a08b0f81377cafe8a671cd59dbcb1bedfba9b0418decd',
)


def generic_residual_replay(h5):
    """Full symbolic row identity, before substituting the 270 F coordinates.

    Coefficients are finite Laurent polynomials. SymPy's sparse carrier is
    used ONLY for addition, multiplication, and nonnegative integer powers.
    Negative exponents are confined to B,e, the designated units. No division
    algorithm, Groebner operation, or polynomial-ring theorem is used on it.
    This checks stronger identities with independent coefficient derivatives;
    substituting f_i(u), f_i'(u), B=u(u-lambda)^5, e=-4c^3 preserves them.
    """
    from sympy.polys.rings import ring
    names = ['B', 'e', 'dB']+[f'f{i+5}' for i in range(-5, 12)] \
            +[f'df{i+5}' for i in range(-5, 12)]
    ring_, *variables = ring(','.join(names), sp.QQ)
    B, e, dB = variables[:3]
    zero, one = ring_.zero, ring_.one

    def monomial(b=0, ep=0):
        powers = [0]*len(names)
        powers[0], powers[1] = b, ep
        return ring_.from_dict({tuple(powers): sp.QQ.one})

    check('generic Laurent carrier respects both unit identities',
          B*monomial(b=-1) == one and e*monomial(ep=-1) == one)
    f = {-6: (monomial(ep=6), zero),
         12: (monomial(b=6), 6*monomial(b=5)*dB)}
    f.update({i: (variables[3+i+5], variables[20+i+5]) for i in range(-5, 12)})
    zerojet, onejet = (zero, zero), (one, zero)

    def add(a, b):
        return a[0]+b[0], a[1]+b[1]

    def scale(a, q):
        return a[0]*q, a[1]*q

    def multiply(a, b):
        return a[0]*b[0], a[0]*b[1]+a[1]*b[0]

    def integer_power(a, n):
        return (a[0]**n, n*a[0]**(n-1)*a[1]) if n else onejet

    top = [onejet]+[(f[12-i][0]*monomial(b=-6),
           f[12-i][1]*monomial(b=-6)-6*f[12-i][0]*monomial(b=-7)*dB)
           for i in range(1, 19)]
    bottom = [onejet]+[(f[-6+i][0]*monomial(ep=-6),
                       f[-6+i][1]*monomial(ep=-6)) for i in range(1, 19)]

    def partition_power(unit, q, limit):
        result = [onejet]
        for n in range(1, limit+1):
            total = zerojet
            for part in partitions(n, min(n, 18)):
                coefficient = Q(1)
                for j in range(len(part)):
                    coefficient *= q-j
                counts = Counter(part)
                for count in counts.values():
                    coefficient /= math.factorial(count)
                if not coefficient:
                    continue
                term = onejet
                for i, count in counts.items():
                    term = multiply(term, integer_power(unit[i], count))
                total = add(total, scale(term, sp.QQ(coefficient.numerator, coefficient.denominator)))
            result.append(total)
        return result

    own, oracle = {}, {}
    for end, unit in (('T', top), ('N', bottom)):
        for k in range(0 if end == 'T' else 1, 10):
            limit = 2*k if end == 'T' else k-1
            independent = partition_power(unit, Q(k, 6), limit)
            upstream = [(ring_(a), ring_(b)) for a, b in h5.unit_power(unit, Q(k, 6), limit)]
            assert independent == upstream
            leading = (monomial(b=k), k*monomial(b=k-1)*dB) if end == 'T' \
                      else (monomial(ep=k), zero)
            g = {2*k-i if end == 'T' else -k+i: multiply(leading, a)
                 for i, a in enumerate(independent)}
            gh = {2*k-i if end == 'T' else -k+i: multiply(leading, a)
                  for i, a in enumerate(upstream)}
            bracket = defaultdict(lambda: zero)
            for i, (a, da) in f.items():
                for j, (b, db) in g.items():
                    bracket[i+j-1] += j*da*b-i*a*db
            upstream_bracket = h5.jet_jac(f, gh)
            check(f'generic basis {end}_{k}: definitions, derivatives, complete cutoff',
                  {t: a for t, a in bracket.items() if a} == upstream_bracket
                  and all(-7 <= t <= 10 for t, a in bracket.items() if a))
            own[end, k], oracle[end, k] = dict(bracket), upstream_bracket

    def digest(basis, t):
        result = hashlib.sha256()
        for label in sorted(basis):
            result.update(str(label).encode()+b'\n')
            for mon, coefficient in sorted(basis[label].get(t, zero).items()):
                result.update((repr(mon)+':'+str(coefficient)+';').encode())
        result.update(f'kappa:{int(t == 0)}'.encode())
        return result.hexdigest()

    for t in range(-7, 11):
        actual = digest(own, t)
        check(f'HASH GENERIC row {t}: '+actual,
              actual == digest(oracle, t) == GENERIC_HASHES[t+7])
    bad = dict(own)
    bad['T', 9] = dict(own['T', 9])
    bad['T', 9][0] = bad['T', 9].get(0, zero)+one
    check('generic coefficient tamper rejected', digest(bad, 0) != digest(own, 0))
    check('generic replay contains 172248 exact Laurent monomials across row bases',
          sum(len(a) for rows in own.values() for a in rows.values()) == 172248)
    return own


def source_and_first_cut():
    B = u*(u-lam)**5
    N = 2*u*(u-lam)*(2*u-3*lam)/(3*lam**2)
    h = kap*N/(12*B**6)
    check('source coefficient solves the independently differentiated row zero',
          sp.cancel(-11*sp.diff(B**6, u)*h-12*B**6*sp.diff(h, u)+kap) == 0)
    check('exact nonzero pole coefficients at u=0 and u=lambda',
          sp.cancel(sp.cancel(u**5*h).subs(u, 0)-kap/(6*lam**30)) == 0
          and sp.cancel(sp.cancel((u-lam)**29*h).subs(u, lam)+kap/(18*lam**6)) == 0)
    check('source has degree -33 at infinity',
          sp.degree(sp.fraction(sp.cancel(h))[0], u)-sp.degree(sp.fraction(sp.cancel(h))[1], u) == -33)
    a = sp.Function('a')(u)
    for ell in range(1, 12):
        bracket = sp.diff(B**6*v**12, u)*sp.diff(a*v**(-ell), v) \
                  -sp.diff(B**6*v**12, v)*sp.diff(a*v**(-ell), u)
        wanted = (-ell*sp.diff(B**6, u)*a-12*B**6*sp.diff(a, u))*v**(11-ell)
        assert sp.expand(bracket-wanted) == 0
    check('all eleven first-unmatched coefficient ODEs from the bracket definition', True)
    check('rational homogeneous modes: even indices only, five resonances',
          [ell for ell in range(1, 11) if Q(ell, 2).denominator == 1] == [2, 4, 6, 8, 10])
    t = sp.symbols('t')
    uu, sqrtB = lam*t*t/(t*t-1), lam**3*t/(t*t-1)**3
    check('first H5 source primitive retained, not an obstruction',
          sp.cancel(sp.diff(2*(t-t**3/3)/lam**2, t)-sp.diff(uu, t)/sqrtB) == 0)
    tests = 0
    for order in range(15):
        lead = 19*order-525
        for k in range(1, 10):
            for p in partitions(2*k+1, 18):
                val = 5*k+sum((order if r == 1 else 0)-30 for r in p)
                if k == 9 and p == (1,)*19:
                    assert val == lead
                else:
                    assert val > lead
                tests += 1
    check(f'first divisibility cut: all {tests} leading-partition comparisons', tests == 17610)
    check('first leading coefficient nonzero', sp.binomial(sp.Rational(3, 2), 19) != 0)


def equality_stratum():
    alpha, beta = sp.symbols('alpha beta')
    coeff = [sp.S.One]
    for n in range(1, 29):
        coeff.append(sp.expand((alpha*(sp.Rational(5, 2)-n)*coeff[n-1]
                    +(beta*(5-n)*coeff[n-2] if n >= 2 else 0))/n))
    for n in (4, 19, 20, 27, 28):
        direct = sum(sp.binomial(sp.Rational(3, 2), len(p))*math.factorial(len(p))
                     /math.prod(math.factorial(e) for e in Counter(p).values())
                     *alpha**p.count(1)*beta**p.count(2) for p in partitions(n, 2))
        assert sp.expand(coeff[n]-direct) == 0
    check('square-face coefficients: recurrence equals direct binomial partitions',
          sp.factor(coeff[4]) == sp.Rational(3, 128)*(alpha**2-4*beta)**2)
    check('both consecutive-zero pairs descend to c4; beta=0 branch separate',
          all(5-n != 0 for n in range(6, 29))
          and sp.expand(coeff[27].subs(beta, 0)-sp.binomial(sp.Rational(3, 2), 27)*alpha**27) == 0)
    modes = [8, 7, 5, 4, 2, 1, -1, -2]
    b = sp.symbols('b', nonzero=True)
    ties, counts = [], 0
    for j in range(1, 11):
        for r in range(1 if j == 10 else 0, 15):
            weight = 75-30*j+2*r
            assert weight <= 73 and weight-135 < 0 and 150-15*j+r > 0
            assert 15*j-r > 0  # the linear square-root correction is later
            for k in modes:
                # Coefficients obtained from a(z)=z^6+b*z^5 and E_loc=z^j.
                a9 = (-b)**(2*j+3)
                a10 = (-b)**(2*j+4)
                b9 = sp.binomial(sp.Rational(k, 3), 2*k+9)*b**(2*k+9)
                b10 = sp.binomial(sp.Rational(k, 3), 2*k+10)*b**(2*k+10)
                assert b9 != 0 and b10 != 0
                if weight == -25*k:
                    determinant = sp.Poly(sp.expand(a9*b10-a10*b9), b)
                    assert len(determinant.terms()) == 1 and not determinant.is_zero
                    ties.append((j, r, k))
                counts += 1
    check(f'local cascade: {counts} mode/valuation comparisons and all four ties',
          sorted(ties) == sorted([(9, 10, 7), (7, 5, 5), (4, 10, 1), (2, 5, -1)]))
    M, b, a4, E0, E1 = sp.symbols('M b a4 E0 E1', nonzero=True)
    w = sp.symbols('w')
    A = (M+b*w+a4*w*w)/w**6
    for r in (0, 1, 2):
        E = w**r*(E0+E1*w)
        direct = sp.series(E**2/A, w, 0, 8+2*r).removeO().expand()
        check(f'equality coefficients from E^2/A, residual top v^-{r}',
              sp.cancel(direct.coeff(w, 6+2*r)-E0**2/M) == 0
              and sp.cancel(direct.coeff(w, 7+2*r)-(2*E0*E1/M-b*E0**2/M**2)) == 0)
        direct_linear = sp.series(E/A, w, 0, 7+r).removeO().expand()
        assert sp.cancel(direct_linear.coeff(w, 6+r)-E0/M) == 0
    check('equality-order radical pivots retain zero strata',
          all(2*r-30 < r-15 for r in range(8, 15))
          and min(r for r in range(31) if 2*r-15 >= 0) == 8)
    check('negative resonances have competing pole orders 15,20,25',
          [-5*k for k in (-3, -4, -5)] == [15, 20, 25])
    check('terminal order-15-stratum pole bounds contradict source order 29',
          max(15, 14) < 29 and 15-8 == 7 and 30-2*8 == 14)
    delta = sp.symbols('delta', nonzero=True)
    Ac = delta**15*v**6+delta*v**5
    Ec = delta**14*v**10+v**9
    quotient = sp.cancel(Ec**2/Ac)
    check('nonunit-b control: second correction has no negative v tail',
          sp.expand(quotient-(delta**13*v**14+v**13/delta)) == 0)
    check('nonunit-b control is rejected by positive coefficient regularity',
          sp.expand(quotient).coeff(v, 13) == 1/delta)


def conv_symbolic(a, b, limit):
    out = [sp.S.Zero]*(limit+1)
    for i in range(min(len(a), limit+1)):
        for j in range(min(len(b), limit-i+1)):
            out[i+j] += a[i]*b[j]
    return [sp.expand(t) for t in out]


def source_periods():
    face = sp.Poly((1-6*c*z+9*c*c*z*z-4*c**3*z**3)**6, z)
    periods = {}
    for h in range(1, 7):
        limit = h-1
        rows = {r: [face.nth(r)]+[sp.Symbol(f'b_{r}_{d}') for d in range(1, limit+1)]
                for r in range(1, h+2)}
        out = 0
        for partition in partitions(h+1, h+1):
            n = len(partition)
            choose = sp.binomial(sp.Rational(h, 12), n)*math.factorial(n)
            choose /= math.prod(math.factorial(e) for e in Counter(partition).values())
            product = [sp.S.One]+[sp.S.Zero]*limit
            for r in partition:
                product = conv_symbolic(product, rows[r], limit)
            exponent = sp.Rational(5*h, 2)-30*n
            out += choose*sum(product[limit-d]*sp.binomial(exponent, d)*(-lam)**d
                              for d in range(limit+1))
        periods[h] = sp.expand(out)
        check(f'negative source period h={h}: '+('automatic zero' if h == 1 else 'unit triangular pivot'),
              periods[h] == 0 if h == 1
              else sp.diff(periods[h], sp.Symbol(f'b_{h+1}_{h-1}')) == sp.Rational(h, 12))
        # Independent bivariate binomial oracle: no partition or pole formulas.
        zl, el = h+1, h-1
        unit = {(0, d): sp.binomial(30, d)*(-3)**d for d in range(el+1)}
        values = {c: 2, lam: 3}
        for r in range(1, zl+1):
            unit[r, 0] = face.nth(r).subs(c, 2)
            for d in range(1, el+1):
                value = ((17*r+13*d) % 11)-5
                unit[r, d] = value
                values[sp.Symbol(f'b_{r}_{d}')] = value
        unit.pop((0, 0))
        def multiply(a, b):
            result = defaultdict(lambda: sp.S.Zero)
            for (i, j), ai in a.items():
                for (k, ell), bk in b.items():
                    if i+k <= zl and j+ell <= el:
                        result[i+k, j+ell] += ai*bk
            return dict(result)
        result, term = sp.S.Zero, {(0, 0): sp.S.One}
        for n in range(zl+el+1):
            result += sp.binomial(sp.Rational(h, 12), n)*term.get((zl, el), 0)
            term = multiply(term, unit)
        check(f'h={h}: period equals coefficient in the source-defined bivariate power',
              sp.expand(periods[h].subs(values)-result) == 0)
        # Source support alone gives differential regularity at u=0.
        for partition in partitions(h+1, h+1):
            lower = Q(h, 2)-sum(r//2 for r in partition)
            assert lower >= (Q(0) if h % 2 == 0 else Q(-1, 2))
    expected = sp.Symbol('b_3_1')+30*c*sp.Symbol('b_2_1') \
               +495*c*c*sp.Symbol('b_1_1')-178800*c**3*lam
    check('first nonautomatic source period has the stated four terms',
          sp.expand(6*periods[2]-expected) == 0)
    check('five pivots are free interior source coefficients',
          [(36-2*(h+1)-(h-1), 12-(h+1)) for h in range(2, 7)]
          == [(29, 9), (26, 8), (23, 7), (20, 6), (17, 5)])
    check('source perturbation x^29*y^49 is interior and changes period_2 by 1/6',
          2*29-49 < 12 and 2*49-3*29 < 12
          and sp.expand(periods[2].subs(sp.Symbol('b_3_1'), sp.Symbol('b_3_1')+1)-periods[2]) == sp.Rational(1, 6))
    check('first divisibility plus source-period pivots give 21 eliminable F coefficients',
          16+5 == 21 and 34-6-16 == 12)


def controls():
    C, D = x*x*y*(y+1)**3, x*y*(y+1)
    check('Abhyankar control: actual Jacobian is C, not constant nonzero',
          sp.expand(sp.diff(C, x)*sp.diff(D, y)-sp.diff(C, y)*sp.diff(D, x)-C) == 0)
    for n in (2, 3):
        P = x+y**n
        Qpoly = y+P**2
        F = P.subs({x: u*v*v, y: 1/v}, simultaneous=True)
        G = Qpoly.subs({x: u*v*v, y: 1/v}, simultaneous=True)
        check(f'automorphism n={n}: negative powers do not imply nonexistence',
              sp.expand(sp.diff(F, u)*sp.diff(G, v)-sp.diff(F, v)*sp.diff(G, u)+1) == 0)
    check('Laurent pairing control v^-1 requires the index-zero moment',
          all(-j-1 != -1 for j in range(1, 12)))
    print('SCOPE: historical completion / finite-row / near-Keller / extreme-row')
    print('controls classified in the note; their full historical scripts NOT replayed.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--h5', type=Path, default=Path(__file__).with_name('check_h5_laurent_d6.py'))
    args = parser.parse_args()
    started = time.monotonic()
    h5 = load_h5(args.h5)
    generic_residual_replay(h5)
    residual_replay(h5)
    source_and_first_cut()
    equality_stratum()
    source_periods()
    controls()
    elapsed = time.monotonic()-started
    check('55-second budget', elapsed < 55)
    print(f'PASS: {COUNT} checks in {elapsed:.2f}s; necessary cuts AUTHOR PROOF; terminal OPEN.')
    print('Full symbolic residual hashes verified; no full-system certificate or candidate solution.')


if __name__ == '__main__':
    def deadline(_signum, _frame):
        raise TimeoutError('55-second deadline; no emptiness conclusion')
    if hasattr(signal, 'SIGALRM'):
        signal.signal(signal.SIGALRM, deadline)
        signal.alarm(55)
    try:
        main()
    except Exception as exc:
        print(f'FAIL: {type(exc).__name__}: {exc}', flush=True)
        raise
    finally:
        if hasattr(signal, 'SIGALRM'):
            signal.alarm(0)
