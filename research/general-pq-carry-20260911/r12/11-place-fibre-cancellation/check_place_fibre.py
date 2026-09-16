#!/usr/bin/env python3
"""Exact regressions for R12-11. Finite tests are not a universal H9/H10 proof."""
from __future__ import annotations

import json
from pathlib import Path
import sympy as S

z, t, delta, x, y, q, u, lam = S.symbols('z t delta x y q u lam')
INF = 'infinity'
checks: list[str] = []


def check(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)
    checks.append(label)


def eq(left: S.Expr, right: S.Expr, label: str) -> None:
    check(S.cancel(left - right) == 0, label)


def jac(f: S.Expr, g: S.Expr, a: S.Symbol, b: S.Symbol) -> S.Expr:
    return S.expand(S.diff(f, a)*S.diff(g, b)-S.diff(f, b)*S.diff(g, a))


def divisor(f: S.Expr) -> dict:
    """Closed points over Q, with irreducible polynomial keys and residue degrees."""
    f = S.cancel(f)
    if f == 0:
        raise ValueError('The zero function has no principal divisor.')
    num, den = S.fraction(f)
    result = {}
    for poly, sign in ((num, 1), (den, -1)):
        for factor, power in S.factor_list(poly, z)[1]:
            key = S.Poly(factor, z, domain=S.QQ).monic().as_expr()
            result[key] = result.get(key, 0) + sign*power
    result[INF] = S.degree(den, z)-S.degree(num, z)
    return {key: S.Rational(value) for key, value in result.items() if value}


def add(*terms: tuple[S.Expr, dict]) -> dict:
    result = {}
    for scale, part in terms:
        for key, value in part.items():
            result[key] = result.get(key, 0)+scale*value
    return {key: S.simplify(value) for key, value in result.items() if value != 0}


def degree(div: dict) -> S.Expr:
    return sum(value*(1 if key == INF else S.degree(key, z))
               for key, value in div.items())


def form(f: S.Expr) -> dict:
    return add((1, divisor(S.diff(f, z))), (1, {INF: -2}))


def poles(f: S.Expr) -> dict:
    return {key: -value for key, value in divisor(f).items() if value < 0}


def ramification(f: S.Expr) -> dict:
    return add((1, form(f)), (2, poles(f)))


def finite_part(div: dict, f: S.Expr) -> dict:
    removed = poles(f)
    return {key: val for key, val in div.items() if key not in removed}


def source_divisors(tv: S.Expr, gv: S.Expr, fdelta: S.Expr,
                    p: int, E: int, W: int, label: str) -> dict:
    correction = add((S.Rational(W, E), divisor(tv)), (-1, divisor(fdelta)))
    principal = divisor(S.cancel(tv**W/fdelta**E))
    check(add((E, correction)) == principal, label+': principal identity')
    check(degree(correction) == 0, label+': weighted degree zero')
    differential = add((1, correction), (p-S.Rational(W, E), divisor(tv)),
                       (1, form(tv)))
    check(differential == form(gv), label+': differential independent oracle')
    rg = ramification(gv)
    check(all(value >= 0 for value in rg.values()), label+': effective ramification')
    d = degree(poles(gv))
    ninf = sum(1 if key == INF else S.degree(key, z) for key in poles(gv))
    check(degree(rg) == 2*d-2, label+': projective Riemann-Hurwitz')
    finite = finite_part(rg, gv)
    check(degree(finite) == d+ninf-2, label+': finite different total')
    return correction


def nil(f: S.Expr) -> S.Expr:
    return S.rem(S.expand(f), lam**2, lam)


# Symbolic identity before specialization; this is algebra, not place existence.
a, b, m, E, W, p, vfd = S.symbols('a b m E W p vfd', nonzero=True)
D = b*W-a*E
eps = vfd-a*(m*E-1)+b*m*W
C = (m-1/E)*D-eps
eq(C, -b*W/E-vfd, 'symbolic cancellation expression')
eq(-b*((p+1)*E-W)/E+C, -vfd-b*(p+1), 'symbolic source index')

# Rational conic parameterization. Factor degrees count every geometric place.
tv = 2*z/(1+z*z)
av = (1-z*z)/(1+z*z)
eq(av**2+tv**2, 1, 'conic equation')
for aa in range(1, 5):
    label = f'Astra a={aa}'
    f = delta**2*t**(2*aa+2)+t**2
    g = delta**3*t**(3*aa+3)+S.Rational(3, 2)*delta*t**(aa+3)
    eq(jac(f, g, delta, t), -3*t**(aa+4), label+': entire source')
    dv = av/tv**(aa+1)
    gv = av**3+S.Rational(3, 2)*av*tv**2
    fd = 2*av*tv**(aa+1)
    eq(f.subs({delta: dv, t: tv}, simultaneous=True), 1, label+': entire fibre')
    eq(S.diff(gv, z), -3*tv**(aa+4)/fd*S.diff(tv, z), label+': source differential')
    corr = source_divisors(tv, gv, fd, aa+4, 1, aa+1, label)
    check(corr == {z-1: S.Integer(-1), z+1: S.Integer(-1), z*z+1: S.Integer(1)},
          label+': every correction place')
    check(divisor(dv)[z*z+1] == aa, label+': actual delta order at t poles')
    check(corr[z*z+1] == 1, label+': nonzero correction retained')
    check(form(gv)[z*z+1]+1 == -3, label+': actual pole index')
    check(degree(finite_part(ramification(gv), gv)) == 6, label+': finite different six')
    check(finite_part(ramification(gv), gv) == {z: S.Integer(3), INF: S.Integer(3)},
          label+': different is at t zeros, not the negative correction points')

# Genuine polynomial automorphism, with a ramified quadratic chart.
for nn, RR in ((1, 5), (2, 7)):
    label = f'automorphism n={nn}, R={RR}'
    P = (x+y**nn)**2+y
    Q = x+y**nn
    eq(jac(P, Q, x, y), -1, label+': original polynomial Keller equation')
    F = P.subs({x: delta*t**RR, y: t**2}, simultaneous=True)
    G = Q.subs({x: delta*t**RR, y: t**2}, simultaneous=True)
    eq(jac(F, G, delta, t), -2*t**(RR+1), label+': entire chart source')
    fd = 2*av*tv**RR
    eq(S.diff(av, z), -2*tv**(RR+1)/fd*S.diff(tv, z), label+': chart source differential')
    corr = source_divisors(tv, av, fd, RR+1, 1, RR, label)
    rpi = ramification(av)  # Explicit quadratic cover onto original parameter Q.
    excess = finite_part(add((1, corr), (1, divisor(tv)), (1, form(tv)), (-1, rpi)), av)
    check(excess == {}, label+': original finite different is zero')
    wrong = finite_part(add((1, corr), (1, divisor(tv)), (1, form(tv))), av)
    check(degree(wrong) == 2, label+': omitted chart correction is detected')
    dv = S.cancel((av-tv**(2*nn))/tv**RR)
    check(divisor(dv)[z*z+1] == RR-2*nn, label+': actual cancellation place')
    check(corr[z*z+1] == 1, label+': genuine polynomiality does not force C=0')

# Actual negative-power source chart y=t^{-H}; conic gives H=2 explicitly.
for HH in (1, 2):
    label = f'negative source chart H={HH}'
    if HH == 1:
        qv, yy = z, 1-z*z
        tt = 1/yy
    else:
        qv, yy = av, tv**2
        tt = 1/tv
    RR = 5
    fd = 2*qv*tt**RR  # P=x^2+y, Q=x, kappa=-1.
    eq(qv*qv+yy, 1, label+': original fibre')
    eq(yy, tt**(-HH), label+': source coordinate')
    eq(S.diff(qv, z), HH*tt**(RR-HH-1)/fd*S.diff(tt, z), label+': entire differential')
    corr = source_divisors(tt, qv, fd, RR-HH-1, 1, RR, label)
    rpi = ramification(qv)
    excess = finite_part(add((1, corr), (-HH-1, divisor(tt)), (1, form(tt)), (-1, rpi)), qv)
    check(excess == {}, label+': finite different after descent')
    # Arbitrary E,W test the descent identity independently of a top-row label.
    for ee, ww in ((1, RR), (2, 3), (3, 2)):
        theta = tt**ww/fd**ee
        xi = yy**(ee*RR-ww)/(2*qv)**(ee*HH)
        eq(theta**HH, xi, label+f': literal descent E={ee},W={ww}')

# Rational-mate calibration: Q=3P+u^3 on the normalized generic fibre.
gv = 3+z**3
check(finite_part(ramification(gv), gv) == {z: S.Integer(2)}, 'rational mate: different length two')
check(degree(poles(gv)) == 3, 'rational mate: degree three')
check(degree(finite_part(ramification(gv), gv)) == 3+1-2, 'rational mate: global different total')

# Local finite-normalization source rows and all-depth valuation coefficients.
for ee in range(2, 8):
    hpoly = u**ee-q
    disc = S.discriminant(hpoly, u)
    gamma_trace = S.Rational(ee-1, 2)/q
    eq(S.diff(disc, q), 2*gamma_trace*disc, f'e={ee}: trace/discriminant row')
    check(S.rem(S.diff(disc, q), disc, q) != 0, f'e={ee}: no polynomial stable connection')
    coeff = S.Integer(1)
    power = 1
    for k in range(1, 7):
        coeff *= S.Rational(power, ee)
        power -= ee
        eq((S.diff(u**(power+ee), u)/(ee*u**(ee-1))),
           S.Rational(power+ee, ee)*u**power, f'e={ee},k={k}: derivative valuation oracle')
        check(coeff != 0 and power == 1-k*ee, f'e={ee},k={k}: unbounded pole sequence')
    check(S.rem(ee*u**(ee-1)*S.symbols('v')-1, u, u) == -1,
          f'e={ee}: regular normalization source row impossible')

# Nilpotent-safe discriminant theorem: stable does NOT mean coefficientwise constant.
hpoly = u*u-(1+lam*q)
Du = lam*u/2
source = S.diff(hpoly, q)+S.diff(hpoly, u)*Du
eq(nil(S.rem(source, hpoly, u)), 0, 'dual numbers: stable algebra derivation')
disc = S.discriminant(hpoly, u)
eq(nil(S.diff(disc, q)-lam*disc), 0, 'dual numbers: trace/discriminant identity')
eq(nil(disc*(1-lam*q)/4), 1, 'dual numbers: discriminant ideal is unit')
check(S.diff(disc, q) == 4*lam, 'dual numbers: discriminant is not constant')
eq(S.discriminant(u*u-lam, u), 4*lam, 'nonunit constant discriminant is retained')

# Negative controls for excluded principal-divisor and source-row shortcuts.
check(divisor(z) != {} and degree(divisor(z)) == 0, 'principal degree zero is not divisor zero')
check(degree({z*z+1: S.Integer(1)}) == 2, 'residue-degree weighting is mandatory')

report = {
    'status': 'PASS', 'assertions': len(checks), 'arithmetic': 'exact SymPy rational arithmetic',
    'scope': 'finite regression checks of separately written author proofs; not H9/H10 closure',
    'controls': {
        'astra_full_source': {'a_values': [1, 2, 3, 4], 'correction_at_each_t_pole': 1,
                             'generic_G_degree': 6, 'finite_different_degree': 6},
        'polynomial_automorphism_quadratic_chart': {'original_degree': 1,
                                                   'chart_finite_ramification_degree': 2,
                                                   'original_finite_different_degree': 0},
        'rational_mate': {'degree': 3, 'finite_different_degree': 2},
        'nonreduced': 'Delta=4(1+lambda*q), lambda^2=0: nonconstant polynomial, unit ideal'},
    'checks': checks,
    'not_run': ['repository-wide gate.py', 'Lean verification', 'independent mathematical review']}
output = Path(__file__).with_name('03-exact-regressions.json')
output.write_text(json.dumps(report, indent=2)+'\n')
print(f'PASS: {len(checks)} exact assertions')
print('Astra finite different: 6; covered automorphism original finite different: 0')
print('Repository-wide gate and independent review: NOT RUN')
