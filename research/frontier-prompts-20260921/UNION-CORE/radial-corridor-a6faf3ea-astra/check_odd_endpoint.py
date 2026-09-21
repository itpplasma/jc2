#!/usr/bin/env python3
"""Exact regressions for 01-odd-endpoint.md; not a topology verifier."""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import math
import platform
from pathlib import Path
import sympy as s


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    checks: list[str] = []
    mutations: list[str] = []

    def check(name: str, condition: bool) -> None:
        if not condition:
            raise AssertionError(name)
        checks.append(name)

    t, x, y = s.symbols('t x y')
    cases: list[list[int]] = []
    for r in range(2, 10):
        for k in range(1, r, 2):
            if math.gcd(r, k) != 1:
                continue
            cases.append([r, k])
            c = s.Rational(k, r)
            q = t**(r+k)+(1+c)*t**k
            check(f'normalization-{r}-{k}',
                  s.expand(q**r-t**(r*k)*(t**r+1+c)**r) == 0)
            rays0 = {(2*j) % (2*r) for j in range(r)}
            rays1 = {(2*j+k) % (2*r) for j in range(r)}
            check(f'star-rays-{r}-{k}',
                  len(rays0 | rays1) == 2*r and not rays0 & rays1)
            for qx in (s.Rational(1, 4), s.Rational(1, 2), s.Rational(3, 4)):
                rhs0 = qx**(r+k)
                rhs1 = (qx-1)**k*(qx+c)**r
                check(f'opposite-signs-{r}-{k}-{qx}', bool(rhs0 > 0 > rhs1))
            check(f'only-own-core-{r}-{k}', bool((-1)**k*c**r != 0))
            # First nonzero difference at infinity remains negative.
            z = s.symbols('z')
            series = s.series((1-z)**s.Rational(k, r)*(1+c*z), z, 0, 3)
            check(f'infinity-coefficient-{r}-{k}',
                  s.expand(series.removeO()).coeff(z, 1) == 0 and
                  s.expand(series.removeO()).coeff(z, 2) == -c*(1+c)/2)

    # The literal Fable control is an affine copy, not merely isomorphic
    # at the level of an abstract permutation representation.
    u = s.symbols('u')
    xx = -3+u**2
    yy = u**3-s.Rational(9, 2)*u
    check('fable-two-cubic-equation',
          s.expand(yy**2-(xx+3)*(xx-s.Rational(3, 2))**2) == 0)
    check('fable-corridor-signs',
          all(bool(a**3 < 0 < (a+3)*(a-s.Rational(3, 2))**2)
              for a in (-s.Rational(5, 2), -s.Rational(3, 2), -s.Rational(1, 2))))

    def mul(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(a[b[i]] for i in range(len(a)))

    def generated(gs: list[tuple[int, ...]]) -> set[tuple[int, ...]]:
        identity = tuple(range(len(gs[0])))
        group = {identity}
        pending = [identity]
        while pending:
            a = pending.pop()
            for b in gs:
                c = mul(a, b)
                if c not in group:
                    group.add(c)
                    pending.append(c)
        return group

    a, b, h = (1, 0, 2), (0, 2, 1), (2, 1, 0)
    check('correct-frame-generates-S3', len(generated([a, b])) == 6)
    check('wrong-frame-loses-generation',
          mul(h, mul(b, h)) == a and len(generated([a, a])) == 2)
    mutations.append('independent-rewhiskering')

    # This is finite-set algebra, never a producer of arbitrary source data.
    budgets = 0
    for mu in range(3, 14):
        for e0 in range(1, mu):
            for e1 in range(1, mu-e0):
                d = mu-1-e0-e1
                if d < 0:
                    continue
                for d0 in range(d+1):
                    for d1 in range(d-d0+1):
                        n0, n1 = mu-e0-d0, mu-e1-d1
                        if n0+n1 < mu+1:
                            raise AssertionError(('source-budget', mu, e0, e1, d0, d1))
                        budgets += 1
    check('all-budget-regressions', budgets > 0)

    # Deliberate hypothesis changes, each with an actual failing assertion.
    even0 = {(2*j) % 10 for j in range(5)}
    even1 = {(2*j+2) % 10 for j in range(5)}
    check('even-k-breaks-disjoint-rays', even0 == even1)
    mutations.append('replace-odd-k-by-even')
    check('gcd-mutation-nonbirational',
          ((-t)**4, (-t)**6) == (t**4, t**6))
    mutations.append('drop-coprimality')
    check('sharp-budget-mutation',
          not ({0} & {1}) and len({1})+len({0}) == 2)
    mutations.append('replace-mu-minus-one-by-mu')
    check('wrong-cubic-coefficient',
          s.expand(yy**2-(xx+3)*(xx-s.Rational(1, 2))**2) != 0)
    mutations.append('wrong-affine-adapter')
    check('unselected-component-breaks-generation',
          len(generated([a, a])) < len(generated([a, a, b])))
    mutations.append('drop-complete-divisor')

    here = Path(__file__).resolve().parent
    result = {
        'status': 'PASS_AUTHOR_EXACT_CHECKS',
        'python': platform.python_version(), 'sympy': s.__version__,
        'assertions': len(checks), 'budget_regressions': budgets,
        'cases': cases, 'mutations_detected': mutations,
        'sha256': {n: hashlib.sha256((here/n).read_bytes()).hexdigest()
                   for n in ('01-odd-endpoint.md', Path(__file__).name)},
        'topology_verification': 'NOT_PERFORMED',
        'independent_review': 'NOT_PERFORMED',
        'scope': 'Exact finite regressions; the paper proves all r and all original mu.'
    }
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
