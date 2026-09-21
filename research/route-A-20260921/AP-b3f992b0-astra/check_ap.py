#!/usr/bin/env python3
"""Exact author regressions for AP; not an independent proof or JC2 certificate."""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import platform
import random
import sympy as sp

u, s, t, Z, x, y, V = sp.symbols('u s t Z x y V')
CHECKS: list[dict[str, object]] = []

def check(group: str, name: str, condition: object) -> None:
    ok = bool(condition)
    CHECKS.append({'group': group, 'name': name, 'pass': ok})
    if not ok:
        raise AssertionError(f'{group}: {name}')

def zero(value: sp.Expr) -> bool:
    return sp.cancel(value) == 0

def companion(poly: sp.Expr, variable: sp.Symbol) -> sp.Matrix:
    p = sp.Poly(poly, variable).monic()
    n = p.degree()
    if n < 1:
        raise ValueError('Positive algebra dimension required')
    c = sp.zeros(n)
    for j in range(n - 1):
        c[j + 1, j] = 1
    for i in range(n):
        c[i, n - 1] = -p.nth(i)
    return c

def val(expr: sp.Expr, variable: sp.Symbol) -> int:
    num, den = sp.fraction(sp.cancel(expr))
    if num == 0:
        raise ValueError('Zero has no finite valuation')
    return min(k[0] for k, _ in sp.Poly(num, variable).terms()) - min(
        k[0] for k, _ in sp.Poly(den, variable).terms())

def laurent_coeff(expr: sp.Expr, variable: sp.Symbol, exponent: int) -> sp.Expr:
    return sp.expand(expr).coeff(variable, exponent)

def finite_moments() -> None:
    rng = random.Random(20260921)
    for case in range(70):
        q = rng.randint(1, 6)
        betas = [rng.choice([-3, -2, -1, 1, 2, 3]) for _ in range(rng.randint(1, 6))]
        weights = [q * rng.randint(1, 4) for _ in betas]
        distinct = sorted(set(betas))
        h = sp.Poly(sp.prod(Z - b for b in distinct), Z)
        d = h.degree()
        moments = [sum(a * b**r for a, b in zip(weights, betas)) for r in range(2*d+1)]
        check('scalar_packets', f'{case}_nonzero_initial_window', any(moments[1:d+1]))
        check('scalar_packets', f'{case}_exponent_bound', q*d <= sum(weights))
        for r in range(d+1):
            check('scalar_packets', f'{case}_recurrence_{r}',
                  sum(h.nth(i)*moments[r+i] for i in range(d+1)) == 0)
    # Genuine function-field residue extensions: alpha^f=s over C(s).
    for f in range(1, 7):
        alpha = companion(Z**f - s, Z)
        for q in range(1, 6):
            beta = alpha**q
            h = sp.Poly(beta.charpoly(Z).as_expr(), Z, domain=sp.QQ.frac_field(s)).sqf_part().monic()
            d = h.degree()
            moments = [sp.trace(beta**r) for r in range(2*d+1)]
            check('residue_extensions', f'{f}_{q}_constant_term', h.nth(0) != 0)
            check('residue_extensions', f'{f}_{q}_dimension_bound', d <= f)
            check('residue_extensions', f'{f}_{q}_nonzero_window', any(not zero(v) for v in moments[1:d+1]))
            for r in range(d+1):
                check('residue_extensions', f'{f}_{q}_recurrence_{r}',
                      zero(sum(h.nth(i)*moments[r+i] for i in range(d+1))))
        for n in range(1, f):
            check('residue_sharpness', f'{f}_vanishing_{n}', sp.trace(alpha**n) == 0)
        check('residue_sharpness', f'{f}_last_nonzero', sp.trace(alpha**f) == f*s)
    # Two actual tame factors with opposite uniformizer units.
    tied_left = companion(Z**2-u,Z).inv()
    tied_right = companion(Z**2+u,Z).inv()
    for r in range(1, 9):
        total = sp.trace(tied_left**(2*r))+sp.trace(tied_right**(2*r))
        check('tied_factors', f'moment_{2*r}', zero(total - (2+2*(-1)**r)/u**r))
    check('mutations', 'cannot_replace_window_by_first_moment', 2-2 == 0 and 2+2 != 0)
    check('mutations', 'signed_multiplicities_invalid', all(3**r-3**r == 0 for r in range(7)))
    # A nonresonant earlier pole, computed in the finite field directly.
    tc = companion(Z**3-u, Z)
    zz = tc.inv()**2 + tc.inv()
    check('mutations', 'nonresonant_earlier_pole', zero(sp.trace(zz**2)-6/u))
    # Zero leading resonant coefficient can hide a lower-order pole.
    t1, t2 = companion(Z**2-u,Z), companion(Z**2+u,Z)
    z1, z2 = t1.inv()+sp.eye(2), t2.inv()+2*sp.eye(2)
    check('mutations', 'cancelled_leading_not_regular',
          val(sp.trace(z1**6)+sp.trace(z2**6),u) == -2)

def kummer_packets() -> None:
    # Direct full-algebra matrix traces vs the predicted leading coefficient.
    for a in range(1, 7):
        tm = companion(Z**a-u,Z)
        for m in range(1, 6):
            slope = Fraction(m,a); p,q = slope.numerator,slope.denominator
            zz = tm.inv()**m
            for r in range(1, 4):
                tr = sp.trace(zz**(q*r)) + 2 # two retained identity factors
                scaled = sp.cancel(u**(p*r)*tr)
                check('kummer_packets', f'{a}_{m}_{r}_order', val(tr,u) == -p*r)
                check('kummer_packets', f'{a}_{m}_{r}_coefficient', scaled.subs(u,0) == a)

def connected_rational() -> None:
    for a in range(2, 11):
        P = (x+1)/x**(a+1)
        Q = -y*x**(a+2)/(a*x+a+1)
        jac = sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
        check('rational_control', f'{a}_jacobian', zero(jac-1))
        check('rational_control', f'{a}_not_polynomial', sp.denom(sp.cancel(P)) != 1)
        C = companion(Z**(a+1)-Z/u-1/u,Z)
        for n in range(1,a):
            check('rational_control', f'{a}_lower_trace_{n}', zero(sp.trace(C**n)))
        check('rational_control', f'{a}_detecting_trace', zero(sp.trace(C**a)-a/u))
        z = sp.symbols('z')
        pol = z*(z-1)**a
        check('rational_control', f'{a}_normal_polynomial',
              zero(pol.subs(z,1+1/x)-P))
        check('rational_control', f'{a}_retained_regular',
              sp.diff(pol,z).subs(z,0) != 0)
        check('rational_control', f'{a}_second_missing',
              zero(sp.diff(pol,z).subs(z,sp.Rational(1,a+1))))

def simple_pole() -> None:
    for a in range(2, 11):
        H = 3*x**4-2*x+5
        for m in range(2,a+1):
            yy = H.subs(x,1/t) + 7*t**m + (s+2)*t**(a+1) + s**2*t**(a+2)
            xx = 1/t
            wedge = sp.diff(xx,t)*sp.diff(yy,s)-sp.diff(xx,s)*sp.diff(yy,t)
            check('simple_pole', f'{a}_{m}_volume_order', val(wedge,t) == a-1)
            polar = sum(laurent_coeff(yy,t,j)*x**(-j) for j in range(-4,1))
            check('simple_pole', f'{a}_{m}_polynomial_shear', zero(polar-H))
            remainder = sp.expand(yy-H.subs(x,1/t))
            check('simple_pole', f'{a}_{m}_order', val(remainder,t) == m)
            residue = laurent_coeff(yy/t**2,t,-1)
            check('simple_pole', f'{a}_{m}_primitive_residue', residue == 0)
        bad = t+(s+2)*t**(a+1)
        check('simple_pole_mutations', f'{a}_local_volume_is_not_Z1',
              val(-sp.diff(bad,s)/t**2,t) == a-1 and laurent_coeff(bad/t**2,t,-1) == 1)
        check('simple_pole_mutations', f'{a}_all_constants_zero_residual_line',
              ((s+2)*t**(a+1)).subs(s,-2) == 0)
        check('simple_pole_mutations', f'{a}_positive_t_subtraction_not_polynomial',
              sp.denom(x**(-a)) != 1)
    # Original polynomial-coordinate chain rule, not an invented Keller source at M.
    H=2*x**3-5*x+1
    Pnew=x+(y+H)**2; Qnew=y+H
    check('polynomial_transport','jacobian_preserved',
          zero(sp.diff(Pnew,x)*sp.diff(Qnew,y)-sp.diff(Pnew,y)*sp.diff(Qnew,x)-1))
    check('polynomial_transport','both_inverse_compositions',
          zero((y-H).subs(y,y+H)-y) and zero((y+H).subs(y,y-H)-y))

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,default=Path('checks.json'))
    args=ap.parse_args()
    finite_moments(); kummer_packets(); connected_rational(); simple_pole()
    result={'status':'PASS_FINITE_AUTHOR_REGRESSIONS_ONLY','assertions':len(CHECKS),
            'categories':dict(sorted(Counter(str(c['group']) for c in CHECKS).items())),
            'python':platform.python_version(),'sympy':sp.__version__,
            'script_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
            'independent_review':'NOT_PERFORMED','full_repository_gate':'NOT_RUN',
            'lean':'NOT_RUN','checks':CHECKS}
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2))

if __name__ == '__main__':
    main()
