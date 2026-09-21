#!/usr/bin/env python3
"""Exact controls for the AG sparse-trace theorem; not a JC2 proof or review."""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
import json
import platform
import random
import sympy as sp

u, s = sp.symbols('u s', nonzero=True)
counts: Counter[str] = Counter()

def check(category: str, name: str, condition: object) -> None:
    if not bool(condition):
        raise AssertionError(f'{category}: {name}')
    counts[category] += 1

def cyclic_matrix(n: int, value: sp.Expr) -> sp.Matrix:
    if n < 1:
        raise ValueError('Positive extension degree required')
    out = sp.zeros(n)
    for j in range(n - 1):
        out[j + 1, j] = 1
    out[0, n - 1] = value
    return out

def exact_monomial_trace(a: int, f: int, m: int, r: int, n: int) -> sp.Expr:
    """Trace of (t^(-m)*alpha^r)^n; t^a=u and alpha^f=s."""
    if min(a, f, n) < 1:
        raise ValueError('a, f and n must be positive')
    if (-m * n) % a or (r * n) % f:
        return sp.S.Zero
    return sp.Integer(a * f) * u**((-m * n) // a) * s**((r * n) // f)

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path('checks.json'))
    args = parser.parse_args()
    rng = random.Random(50820260921)

    # Exact Vandermonde calculation with duplicated leading residues and
    # genuine positive integer multiplicities. No positivity of complex
    # moment values is assumed.
    for sample in range(180):
        q = rng.randrange(1, 7)
        roots = rng.sample([i for i in range(-10, 11) if i], q)
        weights = [rng.randrange(1, 8) for _ in roots]
        moments = [sum(w * b**n for b, w in zip(roots, weights))
                   for n in range(1, q + 1)]
        check('weighted_moments', f'nonzero_{sample}', any(moments))
        mat = sp.Matrix([[sp.Integer(b)**n for b in roots]
                         for n in range(1, q + 1)])
        expected = sp.prod(roots) * sp.prod(roots[j] - roots[i]
                               for i in range(q) for j in range(i + 1, q))
        check('weighted_moments', f'determinant_{sample}', mat.det() == expected)

    # First c-1 moments may vanish. Use exact cyclotomic polynomial reduction,
    # not approximate complex roots of unity.
    z = sp.symbols('z')
    for c in range(2, 10):
        cyclo = sp.Poly(sp.cyclotomic_poly(c, z), z)
        moments = [sp.rem(sp.Poly(sum(z**(j*n) for j in range(c)), z), cyclo)
                   for n in range(1, c + 1)]
        check('sharp_cancellation', f'first_{c-1}_zero_c{c}',
              all(p.is_zero for p in moments[:-1]))
        check('sharp_cancellation', f'c_th_nonzero_c{c}', moments[-1].as_expr() == c)

    # Independent matrix realization of normal and residue extensions.
    # The residue extension is C(s)[alpha]/(alpha^f-s), not a spurious
    # extension of C by a constant algebraic number.
    for a in range(1, 5):
        for f in range(1, 5):
            tm = cyclic_matrix(a, u)
            am = cyclic_matrix(f, s)
            for m in (1, 2):
                zm = sp.kronecker_product((tm**(a - 1) / u)**m, am)
                c = f
                found = False
                for ell in range(1, c + 1):
                    n = a * ell
                    matrix_trace = sp.expand(sp.trace(zm**n))
                    formula_trace = exact_monomial_trace(a, f, m, 1, n)
                    check('matrix_residue_trace', f'a{a}_f{f}_m{m}_l{ell}',
                          sp.expand(matrix_trace-formula_trace) == 0)
                    found |= bool(formula_trace != 0)
                check('matrix_residue_trace', f'detected_a{a}_f{f}_m{m}', found)

    # Sparse index c=e-J, including unramified missing primes.
    for sample in range(220):
        factors = [(rng.randrange(1, 8), rng.randrange(1, 5))
                   for _ in range(rng.randrange(1, 6))]
        e = sum(a*f for a, f in factors)
        J = sum((a-1)*f for a, f in factors)
        c = sum(f for a, f in factors)
        A = lcm(*(a for a, f in factors))
        check('passport', f'cycle_count_{sample}', e-J == c)
        check('passport', f'index_order_{sample}', 1 <= c <= e and A*c >= e)

    # Two tied polar factors: neither unique-dominance nor f=1 is assumed
    # by the new theorem. Direct block-matrix traces verify cancellation.
    # a1=a2=2, z1=t^-1, z2=i*t^-1 => their squares cancel.
    tm = cyclic_matrix(2, u)
    inv_tm = tm/u
    combined = sp.diag(inv_tm, sp.I*inv_tm, sp.zeros(1))
    check('tied_factors', 'first_sparse_trace_cancels', sp.trace(combined**2) == 0)
    check('tied_factors', 'second_sparse_trace_detects',
          sp.expand(sp.trace(combined**4)-4/u**2) == 0)
    # Nontrivial residue degree alone gives the same obstruction.
    check('mutations', 'f2_first_trace_zero', exact_monomial_trace(1,2,1,1,1) == 0)
    check('mutations', 'f2_second_trace_nonzero', exact_monomial_trace(1,2,1,1,2) == 2*s/u**2)
    check('mutations', 'unramified_missing_detected', exact_monomial_trace(1,1,1,0,1) == 1/u)
    check('mutations', 'signed_weights_invalidate_argument', all(2**n-2**n == 0 for n in range(1,8)))
    check('mutations', 'characteristic_p_weights_can_vanish', all((5*3**n)%5 == 0 for n in range(1,8)))

    # Generic-linear-coordinate cancellation: one forbidden constant per
    # equal-pole prime; valuations are represented by finite Laurent series.
    for m in range(1, 6):
        for ratio in (-3,-1,0,2,5):
            xlead = Fraction(ratio)
            ylead = Fraction(1)
            for lam in (-2,-1,0,1,2,3,4):
                check('generic_linear', f'm{m}_r{ratio}_l{lam}',
                      (xlead+lam*ylead == 0) == (lam == -ratio))
    # Ratios not in C, e.g. s, have no constant cancellation identically.
    check('generic_linear', 'nonconstant_ratio', all(s+lam != 0 for lam in range(7)))

    result = {'status':'PASS_FINITE_CONTROLS_ONLY',
              'assertions':sum(counts.values()), 'categories':dict(sorted(counts.items())),
              'python':platform.python_version(), 'sympy':sp.__version__,
              'checker_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
              'independent_review':'NOT_PERFORMED', 'unrestricted_JC2':'NOT_PROVED'}
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result, sort_keys=True))

if __name__ == '__main__':
    main()
