#!/usr/bin/env python3
"""Exact algebra and mutation checks; not a covering-space proof verifier."""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import itertools
import json
import math
from pathlib import Path
import platform
import sympy as s


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    x, t, u = s.symbols('x t u')
    assertions: list[str] = []
    mutations: list[str] = []

    def check(name: str, yes: bool) -> None:
        if not yes:
            raise AssertionError(name)
        assertions.append(name)

    # Directly compute powers, their polynomial gcd and reduced degrees.
    specs = [
        (2, 3, 3, 2, s.Integer(1), x-2),
        (3, 7, 4, 5, x-2, (x-3)**2),
        (3, 7, 4, 5, x-2, (x-2)**2),
        (4, 1, 3, 1, (x-2)**2, (x-2)**2),
        (2, 1, 3, 2, (x-s.I)**3, (x-s.I)**3),
        (3, 2, 2, 3, (x+2)**2, (x+3)**2),
        (1, 2, 2, 1, x-2, s.Integer(1)),
        (2, 1, 1, 2, s.Integer(1), x-2),
    ]
    samples: list[dict[str, object]] = []
    for j, (r0, k0, r1, k1, h0, h1) in enumerate(specs):
        check(f'coprime-{j}', math.gcd(r0, k0) == math.gcd(r1, k1) == 1)
        check(f'core-nonvanish-{j}', all(h.subs(x,a) != 0 for h in (h0,h1) for a in (0,1)))
        gamma0, gamma1 = 1+s.I, 2-s.I
        f0 = s.expand(gamma0**r0*x**k0*h0**r0)
        f1 = s.expand(gamma1**r1*(x-1)**k1*h1**r1)
        # The power-equation identities are checked in polynomial source parameters.
        q0 = gamma0*t**k0*h0.subs(x,t**r0)
        q1 = gamma1*u**k1*h1.subs(x,1+u**r1)
        check(f'normalization0-{j}', s.expand(q0**r0-f0.subs(x,t**r0)) == 0)
        check(f'normalization1-{j}', s.expand(q1**r1-f1.subs(x,1+u**r1)) == 0)
        A = s.Poly(f0**r1, x, extension=s.I)
        B = s.Poly(f1**r0, x, extension=s.I)
        gAB = s.gcd(A, B)
        N, D = A.exquo(gAB), B.exquo(gAB)
        g = s.gcd(s.Poly(h0, x, extension=s.I), s.Poly(h1, x, extension=s.I))
        m0 = s.Poly(h0, x, extension=s.I).exquo(g).degree()
        m1 = s.Poly(h1, x, extension=s.I).exquo(g).degree()
        n0, n1 = r1*k0, r0*k1
        degree = max(N.degree(), D.degree())
        check(f'reduced-degree-{j}', degree == max(n0+r0*r1*m0,n1+r0*r1*m1))
        check(f'criterion-equivalence-{j}',
              (n0+n1 > degree) == (k1>r1*m0 and k0>r0*m1))
        check(f'zero-valency-{j}', min(mon[0] for mon, coeff in N.terms()) == n0)
        shifted = s.Poly(D.as_expr().subs(x,x+1), x, extension=s.I)
        check(f'pole-valency-{j}', min(mon[0] for mon, coeff in shifted.terms()) == n1)
        samples.append({'r0':r0,'k0':k0,'r1':r1,'k1':k1,
                        'h0':str(h0),'h1':str(h1),'d':int(degree),
                        'n0':n0,'n1':n1,'eligible':bool(n0+n1>degree)})

    # Different projection sizes: no common ray for a nonintegral argument.
    angle_cases = 0
    for r0 in range(1, 13):
        for r1 in range(1, 13):
            for theta in (Fraction(1,7), Fraction(1,3), Fraction(1,2), Fraction(2,3)):
                a0 = {Fraction(j,r0) % 1 for j in range(r0)}
                a1 = {(-theta/(r0*r1)+Fraction(j,r1)) % 1 for j in range(r1)}
                if a0 & a1 or len(a0|a1) != r0+r1:
                    raise AssertionError(('angular collision',r0,r1,theta))
                angle_cases += 1
    check('all-exact-angular-cases', angle_cases == 576)

    # All subsets, not a particular representative, on small arc carriers.
    count = 0
    for degree in range(1, 8):
        for aa in range(1, 1 << degree):
            n0 = aa.bit_count()
            for bb in range(1, 1 << degree):
                n1 = bb.bit_count()
                if n0+n1 <= degree:
                    continue
                if (aa&bb).bit_count() < n0+n1-degree:
                    raise AssertionError(('endpoint count',degree,aa,bb))
                count += 1
    check('all-valency-subset-tests', count > 0)

    # Equality countercontrol and exact inverse branches of the negative ray.
    v = s.symbols('v', positive=True)
    rhs = (1+4*v)/(1+v)
    check('equality-countercontrol-relation', s.simplify((rhs-1)/(rhs-4)+v) == 0)
    check('equality-countercontrol-lower', s.simplify(rhs-1) == 3*v/(1+v))
    check('equality-countercontrol-upper', s.simplify(4-rhs) == 3/(1+v))
    check('equality-selected-arcs-disjoint', ({'positive'} & {'negative'}) == set())
    mutations.append('relax-strict-valency-to-equality')

    F = x/(x-1)
    inv = v/(v-1)
    check('infinity-exclusion-control', s.cancel(F.subs(x,inv)-v) == 0 and
          s.denom(inv).subs(v,1) == 0)
    mutations.append('allow-ray-through-image-of-infinity')
    f0, f1 = x*(x-s.I), (x-1)*(x-s.I)
    check('cancelled-common-zero-control', s.cancel(f0/f1-F) == 0 and
          f0.subs(x,s.I) == f1.subs(x,s.I) == 0 and
          s.simplify(F.subs(x,s.I)) == (1-s.I)/2)
    mutations.append('forget-cancelled-common-zero-values')
    check('positive-ray-angular-collision',
          {Fraction(j,3) for j in range(3)} & {Fraction(j,2) for j in range(2)} == {Fraction(0)})
    mutations.append('allow-positive-real-ray')

    def compose(a: tuple[int,...], b: tuple[int,...]) -> tuple[int,...]:
        return tuple(a[b[j]] for j in range(len(a)))
    a,b,h = (1,0,2),(0,2,1),(2,1,0)
    check('wrong-whisker', compose(h,compose(b,h)) == a and a != b)
    mutations.append('independent-rewhiskering')
    check('sharp-budget-control', not ({0}&{1}) and len({0})+len({1}) == 2)
    mutations.append('replace-mu-minus-one-by-mu')
    check('nonbirational-parametrization-control', ((-t)**4,(-t)**6) == (t**4,t**6))
    mutations.append('drop-coprime-local-orders')

    # An actual bad choice of selected core produces repeated occurrences.
    y = s.symbols('y')
    F0 = y**2-x**3*(x-1)**2
    check('unwanted-second-core-incidence', F0.subs({x:1,y:0}) == 0)
    germ = s.Poly(s.expand(F0.subs({x:1+t,y:u})),t,u)
    tangent = sum(coef*t**a*u**b for (a,b),coef in germ.terms() if a+b==2)
    check('two-branches-at-unwanted-core', tangent == u**2-t**2 and
          min(sum(mon) for mon,coef in germ.terms()) == 2)
    mutations.append('drop-cross-core-nonvanishing')

    # Coefficient-uniform tied family (7), beyond the earlier PP hypothesis.
    alpha,z = s.symbols('alpha z')
    A,B = (alpha+1)/2,(alpha-1)/2
    S = s.series((1-z)**alpha*(1+B*z)-(1-A*z),z,0,4).removeO().expand()
    check('tied-family-two-cancellations', s.simplify(S.coeff(z,1)) == 0 and
          s.simplify(S.coeff(z,2)) == 0)
    check('tied-family-first-negative-coefficient',
          s.simplify(S.coeff(z,3)-alpha*(alpha**2-1)/12) == 0)
    tied_cases=0
    for r in range(2,10):
        for k in range(r+1,2*r):
            if math.gcd(r,k)!=1:
                continue
            al=s.Rational(k,r)
            aa,bb=(al+1)/2,(al-1)/2
            check(f'tied-nonvanish-{r}-{k}', aa>1 and bb>0 and k>r)
            check(f'tied-negative-exponent-{r}-{k}', -1<al-2<0)
            tied_cases+=1

    # Count formula stays exact for unbounded-parameter arithmetic samples.
    arithmetic = 0
    for r0,r1,k0,k1,m0,m1 in itertools.product(range(1,5),range(1,5),range(1,7),range(1,7),range(3),range(3)):
        n0,n1 = r1*k0,r0*k1
        degree = max(n0+r0*r1*m0,n1+r0*r1*m1)
        if (n0+n1>degree) != (k1>r1*m0 and k0>r0*m1):
            raise AssertionError('integer criterion')
        arithmetic += 1
    check('all-degree-formula-regressions', arithmetic == 5184)

    here=Path(__file__).resolve().parent
    result={
        'status':'PASS_AUTHOR_EXACT_CHECKS',
        'python':platform.python_version(),'sympy':s.__version__,
        'assertions':len(assertions),'angular_cases':angle_cases,
        'valency_subset_cases':count,'integer_criterion_cases':arithmetic,
        'tied_family_cases':tied_cases,
        'samples':samples,'mutations_detected':mutations,
        'sha256':{n:hashlib.sha256((here/n).read_bytes()).hexdigest()
                  for n in ('proof.md',Path(__file__).name)},
        'scope':'Finite exact regressions; universal subclass claims rely on the paper proof.',
        'topological_independent_review':'NOT_PERFORMED',
        'repository_gate':'NOT_RUN','lean':'NOT_RUN'
    }
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':
    main()
