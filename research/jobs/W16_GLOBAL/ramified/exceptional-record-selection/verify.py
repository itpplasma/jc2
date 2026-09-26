#!/usr/bin/env python3
"""Exact controls for the ramified-boundary amplification proof.

These finite calculations test composition, ramification indices, translation,
and the necessity of hypotheses. They are NOT a Keller counterexample,
independent mathematical review, or a proof of the normalization lemmas.
"""
from __future__ import annotations
import json
from pathlib import Path
import sympy as s

x, y, X, Y, a, b, t, T = s.symbols('x y X Y a b t T')
checks: list[str] = []


def require(name: str, condition: object) -> None:
    if not bool(condition):
        raise AssertionError(name)
    checks.append(name)


def jac(pair: tuple[s.Expr, s.Expr]) -> s.Expr:
    p, q = pair
    return s.expand(s.diff(p, x)*s.diff(q, y)-s.diff(p, y)*s.diff(q, x))


def compose(h: tuple[s.Expr, s.Expr], g: tuple[s.Expr, s.Expr]) -> tuple[s.Expr, s.Expr]:
    return tuple(s.expand(v.subs({x: g[0], y: g[1]}, simultaneous=True)) for v in h)


def pull(expr: s.Expr, pair: tuple[s.Expr, s.Expr]) -> s.Expr:
    return s.expand(expr.subs({x: pair[0], y: pair[1]}, simultaneous=True))


def valuation_at(expr: s.Expr, factor: s.Expr) -> int:
    p, f = s.Poly(expr, x), s.Poly(factor, x)
    n = 0
    while not p.is_zero:
        quotient, remainder = p.div(f)
        if not remainder.is_zero:
            return n
        p = quotient
        n += 1
    raise ValueError('zero polynomial has no finite valuation')


def main() -> None:
    # Positive control: composing actual plane automorphisms preserves J=1.
    f = (x+y**2, y)
    h = (x, y+x**2)
    tau_f = (f[0]+a, f[1]+b)
    composite = compose(h, tau_f)
    require('keller-composition-jacobian', jac(composite) == 1)
    f_inv, h_inv = (x-y**2, y), (x, y-x**2)
    inverse = compose(f_inv, compose((x-a, y-b), h_inv))
    require('automorphism-left-inverse', compose(inverse, composite) == (x, y))
    require('automorphism-right-inverse', compose(composite, inverse) == (x, y))
    # This control has NO ramified missing prime; it is not an amplification seed.

    # General full Jacobian chain rule: no hypothesis changes hidden in composition.
    f_general = (x**2+y, x*y+y**3)
    h_general = (x+y**2, x**2*y+y)
    gf = (f_general[0]+a, f_general[1]+b)
    require('general-composition-chain-rule',
            s.expand(jac(compose(h_general, gf))-pull(jac(h_general), gf)*jac(f_general)) == 0)

    # Exact finite-cover controls for BOTH old and new ramification. These maps
    # are NOT Keller maps: their ramification lies INSIDE their plane sources.
    cover_reports = []
    for m, n in [(2, 3), (3, 2), (2, 2)]:
        z = (x**m+t)**n
        derivative = s.diff(z, x)
        require(f'cover-{m}-{n}-derivative',
                s.expand(derivative-m*n*x**(m-1)*(x**m+t)**(n-1)) == 0)
        require(f'cover-{m}-{n}-new-value', z.subs(x, 0) == t**n)
        # New branch: order m over T=t^n. Old branch: order n over T=0.
        require(f'cover-{m}-{n}-new-index', valuation_at(z-t**n, x) == m)
        require(f'cover-{m}-{n}-old-index', valuation_at(z, x**m+t) == n)
        resultant = s.resultant(z-T, derivative, x)
        expected = T**(m*(n-1))*(T-t**n)**(m-1)
        quotient = s.cancel(resultant/expected)
        require(f'cover-{m}-{n}-branch-resultant', quotient != 0 and not quotient.free_symbols)
        require(f'cover-{m}-{n}-field-degree', s.degree(z, x) == m*n)
        cover_reports.append({'m': m, 'n': n, 'branch_factors': str(expected),
                              'resultant_constant': str(quotient)})

    # Mutation: no translation -> the two branch values merge. Ordinary powers
    # are NOT asserted to increase branch-component count.
    z0 = x**6
    r0 = s.factor(s.resultant(z0-T, s.diff(z0, x), x))
    require('untwisted-iteration-single-branch',
            s.cancel(r0/T**5) != 0 and not s.cancel(r0/T**5).free_symbols)
    require('bad-translation-collision', s.expand(t**3).subs(t, 0) == 0)

    # Affine curve separation used by the geometric proof, checked at a named
    # point. H=(x,y+x^2), old curve Y=0, and C: (r,r^2+1).
    r = s.symbols('r')
    cparam = (r, r**2+1)
    image = compose(h, (cparam[0]+a, cparam[1]+b))
    separation = s.expand(image[1].subs(r, 0))
    require('translation-good-open-nonzero', separation == 1+b+a**2)
    require('translation-witness-outside-old-curve', separation.subs({a: 1, b: 0}) != 0)
    require('translated-image-is-a-curve', any(s.degree(v, r) > 0 for v in image))

    # Mutation: a map that contracts a curve defeats the fresh-prime argument.
    contraction = compose((x*y, y), (r+a, s.S.Zero))
    require('quasi-finiteness-is-essential', contraction == (0, 0))

    # Mutation: composition with an automorphism does not repair a nonconstant J.
    bad = (x+x**2*y, y)
    out = compose(h, bad)
    require('non-keller-input-stays-non-keller', jac(out) == 1+2*x*y)

    report = {
        'status': 'PASS', 'assertions': len(checks), 'sympy': s.__version__,
        'checks': checks, 'finite_cover_controls': cover_reports,
        'interpretation': 'Finite exact corroborations and hypothesis tests only.',
        'independent_review': False, 'universal_proof_certified_by_tests': False,
        'keller_counterexample_constructed': False, 'W16_closed': False,
    }
    Path(__file__).with_name('verification.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: v for k, v in report.items() if k not in {'checks', 'finite_cover_controls'}}, indent=2))


if __name__ == '__main__':
    main()
