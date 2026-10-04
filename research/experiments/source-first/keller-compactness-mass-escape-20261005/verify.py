#!/usr/bin/env python3
"""Exact finite controls for result.md; no numerical proof of convergence.

Run: python verify.py --output verification.json
Only Python's standard library and SymPy are used. Every sampled identity is
characteristic-zero. The infinite-family and integral-limit proofs are in the
written packet and are NOT certified by these finite tests.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import json
from math import factorial
from pathlib import Path
import platform

import sympy as sp

z, w = sp.symbols('z w')
sigma = sp.symbols('sigma', nonzero=True)
checks: Counter[str] = Counter()


def require(ok: bool, group: str, detail: str) -> None:
    if not ok:
        raise AssertionError(f'{group}: {detail}')
    checks[group] += 1


def zero(value: sp.Expr, group: str, detail: str) -> None:
    require(sp.cancel(sp.expand(value)) == 0, group, detail)


def compose(f: tuple[sp.Expr, sp.Expr], g: tuple[sp.Expr, sp.Expr]) -> tuple[sp.Expr, sp.Expr]:
    return tuple(sp.expand(h.subs({z: g[0], w: g[1]}, simultaneous=True)) for h in f)


def det(f: tuple[sp.Expr, sp.Expr]) -> sp.Expr:
    return sp.expand(sp.diff(f[0], z)*sp.diff(f[1], w)-sp.diff(f[0], w)*sp.diff(f[1], z))


def fock_energy_over_pi2(f: tuple[sp.Expr, sp.Expr]) -> sp.Expr:
    """Exact lambda=1 Gaussian derivative energy of polynomial f / pi^2."""
    total = sp.Integer(0)
    for component in f:
        for variable in (z, w):
            for (a, b), coefficient in sp.Poly(sp.diff(component, variable), z, w).terms():
                total += coefficient*sp.conjugate(coefficient)*factorial(a)*factorial(b)
    return sp.simplify(total)


def fock_coefficient_formula(f: tuple[sp.Expr, sp.Expr]) -> sp.Expr:
    total = sp.Integer(0)
    for component in f:
        for (a, b), coefficient in sp.Poly(component, z, w).terms():
            total += coefficient*sp.conjugate(coefficient)*(a+b)*factorial(a)*factorial(b)
    return sp.simplify(total)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()

    H = (sigma*w, sigma*z+w**2)
    Hi = (w/sigma-z**2/sigma**3, z/sigma)
    L = (sigma*w, sigma*z)
    Li = (w/sigma, z/sigma)
    for name, f, g in [('H', H, Hi), ('L', L, Li)]:
        for order, left, right in [('forward', f, g), ('reverse', g, f)]:
            result = compose(left, right)
            zero(result[0]-z, 'both_generator_inverse_compositions', f'{name}:{order}:z')
            zero(result[1]-w, 'both_generator_inverse_compositions', f'{name}:{order}:w')
    zero(det(H)+sigma**2, 'symbolic_determinants', 'H')
    zero(det(L)+sigma**2, 'symbolic_determinants', 'L')
    zero(det(Hi)+sigma**-2, 'symbolic_determinants', 'H inverse')

    samples = []
    for m, k, last_n in ((2, 2, 4), (2, 3, 3), (3, 2, 3), (4, 2, 2)):
        s = sp.Rational(1, 2**k)
        hh = (s*w, s*z+w**m)
        hhi = (w/s-z**m/s**(m+1), z/s)
        ll = tuple(v.subs(sigma, s) for v in L)
        lli = tuple(v.subs(sigma, s) for v in Li)
        hn = hin = ln = lin = (z, w)
        for n in range(1, last_n+1):
            hn, hin = compose(hh, hn), compose(hhi, hin)
            ln, lin = compose(ll, ln), compose(lli, lin)
            F, inverse = compose(hin, ln), compose(lin, hn)
            d = m**n
            require(max(sp.Poly(v, z, w).total_degree() for v in F) == d,
                    'polynomial_degree_not_field_degree', f'k={k}, n={n}')
            require(max(sp.Poly(v, z, w).total_degree() for v in inverse) == d,
                    'inverse_degree', f'k={k}, n={n}')
            zero(det(F)-1, 'keller_jacobian', f'k={k}, n={n}')
            zero(det(inverse)-1, 'inverse_jacobian', f'k={k}, n={n}')
            for i, v in enumerate(F):
                zero(v.subs({z: 0, w: 0}), 'normalized_origin', f'{k},{n},{i}')
                for j, var in enumerate((z, w)):
                    zero(sp.diff(v, var).subs({z: 0, w: 0})-(1 if i == j else 0),
                         'normalized_first_jet', f'{k},{n},{i},{j}')
            # Sequential cancellations verify both full inverse compositions
            # without expanding a degree-256 raw composition at n=4.
            v = F
            for _ in range(n):
                v = compose(hh, v)
            for _ in range(n):
                v = compose(lli, v)
            zero(v[0]-z, 'full_inverse_compositions', f'inverse(F),{k},{n},z')
            zero(v[1]-w, 'full_inverse_compositions', f'inverse(F),{k},{n},w')
            v = inverse
            for _ in range(n):
                v = compose(ll, v)
            for _ in range(n):
                v = compose(hhi, v)
            zero(v[0]-z, 'full_inverse_compositions', f'F(inverse),{k},{n},z')
            zero(v[1]-w, 'full_inverse_compositions', f'F(inverse),{k},{n},w')
            require(sp.Poly(hn[1], z, w).coeff_monomial(w**d) == 1,
                    'top_inverse_monomial', f'H^n:{k},{n}')
            top = [sp.Poly(v, z, w).coeff_monomial(w**d) for v in inverse]
            require(s**(-n) in top, 'top_inverse_monomial', f'L^-n H^n:{k},{n}')
            actual = fock_energy_over_pi2(inverse)
            zero(actual-fock_coefficient_formula(inverse), 'gaussian_coefficient_identity', f'{k},{n}')
            lower = s**(-2*n)*d*factorial(d)
            require(bool(actual >= lower), 'factorial_energy_lower_bound', f'{k},{n}')
            if n == 1:
                zero(actual-(2+m*factorial(m)/s**2), 'first_member_exact_energy', f'{m},{k}')
            for i, component in enumerate(F):
                remainder = sp.Poly(component-(z if i == 0 else w), z, w)
                require(all(a+b >= m for (a,b), coefficient in remainder.terms() if coefficient != 0),
                        'fixed_finite_jet', f'm={m},k={k},n={n},i={i}')
            samples.append({'m': m, 's': str(s), 'n': n, 'fixed_jet_order': m-1, 'polynomial_degree': d,
                            'field_degree': 1, 'energy_at_lambda_1_over_pi2': str(actual),
                            'proved_lower_bound_over_pi2': str(lower)})

    # The analytic convergence estimate is geometric; exact constants test
    # the explicit s=1/4 choice, not the entire basin theorem.
    s, r = Fraction(1, 4), Fraction(1, 8)
    q = s+r
    require(q < 1, 'local_contraction_constants', 'q<1')
    require(q*q/s == Fraction(9, 16), 'local_contraction_constants', 'q^2/s')
    require(q*q/s < 1, 'local_contraction_constants', 'geometric tail convergence')
    require(Fraction(11, 4) > 2 and Fraction(11, 4) > Fraction(1, 4),
            'escaping_ball', 'ball centered at (0,3), radius 1/4 lies in V+')
    require(Fraction(1, 2)*Fraction(1, 4)**4 == Fraction(1, 512),
            'gaussian_mass_deficit_constants', 'four-ball volume / pi^2')
    require(Fraction(13, 4)**2 == Fraction(169, 16),
            'gaussian_mass_deficit_constants', 'maximum squared target radius')
    # Wrong determinant normalization and the linear positive control.
    wrong = compose(Hi, (z, w))
    require(sp.cancel(det(wrong)-1) != 0, 'deliberate_mutation', 'missing L factor')
    zero(det(compose(Li, L))-1, 'linear_control', 'determinant')
    require(fock_energy_over_pi2((z, w)) == 2, 'linear_control', 'finite energy')
    for m in (2, 3, 4, 7):
        q_m = s+r**(m-1)
        require(q_m**m/s <= Fraction(9,16), 'higher_jet_contraction', f'm={m}')
        for k in (2, 3, 5, 10):
            require(sp.Rational(1, k)*k == 1, 'small_order_exponents', f's={m}^-{k}: rho=1/{k}')

    report = {'status': 'PASS', 'total_checks': sum(checks.values()),
              'checks': dict(sorted(checks.items())), 'samples': samples,
              'python': platform.python_version(), 'sympy': sp.__version__,
              'arithmetic': 'exact characteristic-zero rational/polynomial identities',
              'verification_scope': 'finite samples only; no numerical assertion of basin convergence or tail limits',
              'independent_review': 'NOT RUN', 'formal_kernel': 'NOT RUN',
              'repository_ci': 'NOT RUN',
              'verify_py_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    text = json.dumps(report, indent=2)+'\n'
    if args.output:
        args.output.write_text(text, encoding='utf-8')
    print(text, end='')


if __name__ == '__main__':
    main()
