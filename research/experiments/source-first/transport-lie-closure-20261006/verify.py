#!/usr/bin/env python3
"""Exact support checks for result.md; not an independent mathematical review.

Run: python verify.py --output verification.json
Requires Python 3 and SymPy. No network, external solver, or floating arithmetic.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path

import sympy as s

x, y, t, u, v, q = s.symbols('x y t u v q')
Z = s.Matrix([x, y])
counts: Counter[str] = Counter()


def eq(group: str, expr: s.Expr, expected: s.Expr = s.Integer(0)) -> None:
    delta = s.cancel(s.expand(expr - expected))
    if delta != 0:
        raise AssertionError(f'{group}: nonzero difference {delta}')
    counts[group] += 1


def require(group: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(group)
    counts[group] += 1


def compose(f: s.Matrix, g: s.Matrix) -> s.Matrix:
    return f.subs({x: g[0], y: g[1]}, simultaneous=True).applyfunc(s.expand)


def apply(field: s.Matrix, h: s.Expr) -> s.Expr:
    return s.expand(field[0]*s.diff(h, x) + field[1]*s.diff(h, y))


def bracket(a: s.Matrix, b: s.Matrix) -> s.Matrix:
    return s.Matrix([apply(a, b[i])-apply(b, a[i]) for i in range(2)])


def ham(h: s.Expr) -> s.Matrix:
    return s.Matrix([s.diff(h, y), -s.diff(h, x)])


def generator(f: s.Matrix) -> tuple[s.Matrix, list[s.Matrix]]:
    ft = f.subs({x: t*x, y: t*y}, simultaneous=True).applyfunc(lambda e: s.cancel(e/t))
    jac = ft.jacobian(Z)
    eq('exact_keller_family', jac.det(), s.Integer(1))
    field = (-jac.adjugate()*ft.diff(t)).applyfunc(s.expand)
    eq('hamiltonian_divergence', s.diff(field[0], x)+s.diff(field[1], y))
    deg = max((s.Poly(e, t).degree() for e in field if e != 0), default=-1)
    coefficients = [s.Matrix([s.expand(e).coeff(t, j) for e in field])
                    for j in range(int(deg)+1)]
    for j, row in enumerate(coefficients):
        for e in row:
            if e != 0:
                require('positive_homogeneous_weight',
                        all(sum(mon) == j+2 for mon, _ in s.Poly(e, x, y).terms()))
    return ft, coefficients


def check_shears() -> None:
    matrices = [s.eye(2), s.Matrix([[1, 2], [1, 3]]),
                s.Matrix([[2, 1], [-1, 1]])]
    polys = [v**2, v**2+2*v**3, 3*v**2-v**4]
    for c in matrices:
        for b in polys:
            lin = c*Z
            f = (c.inv()*s.Matrix([lin[0]+b.subs(v, lin[1]), lin[1]])).applyfunc(s.expand)
            g = (c.inv()*s.Matrix([lin[0]-b.subs(v, lin[1]), lin[1]])).applyfunc(s.expand)
            for image in (compose(f, g), compose(g, f)):
                for i in range(2):
                    eq('both_polynomial_inverse_compositions', image[i], Z[i])
            ft, coeffs = generator(f)
            eq('fixed_linear_form', (c*ft)[1], lin[1])
            for a in coeffs:
                eq('common_linear_first_integral', apply(a, lin[1]))
                for bb in coeffs:
                    for value in bracket(a, bb):
                        eq('commuting_coefficients', value)

    # Root-of-unity filter checked exactly modulo each cyclotomic polynomial.
    for n in range(2, 9):
        cyclo = s.Poly(s.cyclotomic_poly(n, q), q)
        for power in range(1, n):
            total = s.Poly(sum(q**(k*power) for k in range(n)), q)
            eq('cyclotomic_filter', s.rem(total, cyclo).as_expr())
        require('filter_scope_mutation',
                s.rem(s.Poly(sum(q**(k*n) for k in range(n)), q), cyclo).as_expr() == n)

    # Actual four-factor composition, not just a scalar filter identity.
    f = s.Matrix([x + y**2 + 2*y**3 + 3*y**4, y])
    ft, _ = generator(f)
    word = Z
    inverse_word = Z
    for k in range(4):
        word = compose(ft.subs(t, s.I**k*t), word)
        if k:
            inverse_word = compose(ft.subs(t, s.I**k*t), inverse_word)
    for i in range(2):
        eq('root_product_on_coordinates', word[i], Z[i])
    for image in (compose(ft, inverse_word), compose(inverse_word, ft)):
        for i in range(2):
            eq('root_product_both_inverses', image[i], Z[i])


def check_infinite_closure() -> None:
    f = s.Matrix([x+y**2, y+(x+y**2)**2])
    g = s.Matrix([x-(y-x**2)**2, y-x**2])
    for image in (compose(f, g), compose(g, f)):
        for i in range(2):
            eq('nonshear_both_inverses', image[i], Z[i])
    ft, coefficients = generator(f)
    a = coefficients[1]
    b = coefficients[3]
    for i in range(2):
        eq('identified_coefficient_hamiltonian', a[i], ham(x**2*y**2)[i])
        eq('identified_coefficient_hamiltonian', b[i], ham(y**6/3)[i])
    w = b
    for n in range(13):
        h = s.Rational((-12)**n, 3)*x**n*y**(n+6)
        for i in range(2):
            eq('all_order_bracket_formula_samples', w[i], ham(h)[i])
        require('bracket_nonzero', any(e != 0 for e in w))
        require('bracket_degree', max(s.Poly(e, x, y).total_degree() for e in w) == 2*n+5)
        w = bracket(a, w).applyfunc(s.expand)

    # Full compositions for length 1 and 2; induction in result.md handles all N.
    for params in ((s.Integer(1),), (s.Integer(-1),),
                   (s.Integer(1), s.Integer(-1)),
                   (s.Rational(2, 3), s.Rational(-5, 2))):
        word = Z
        for aa in params:
            word = compose(ft.subs(t, aa), word)
        n = len(params)
        predicted = s.prod(aa**(3*4**(n-1-j)) for j, aa in enumerate(params))
        require('word_first_degree', s.Poly(word[0], x, y).total_degree() == 2*4**(n-1))
        require('word_second_degree', s.Poly(word[1], x, y).total_degree() == 4**n)
        eq('word_leading_coefficient', s.Poly(word[1], x, y).coeff_monomial(y**(4**n)), predicted)
        require('word_not_inverse', s.Poly(word[1], x, y).total_degree() != 2)


def check_scope_mutation() -> None:
    ft = s.Matrix([x/(1+t*x), y*(1+t*x)**2])
    gt = s.Matrix([x/(1-t*x), y*(1-t*x)**2])
    jac = ft.jacobian(Z)
    eq('rational_mutation_jacobian', jac.det(), s.Integer(1))
    field = (-jac.adjugate()*ft.diff(t)).applyfunc(s.cancel)
    for i in range(2):
        eq('rational_mutation_polynomial_generator', field[i], ham(x**2*y)[i])
    eq('rational_mutation_homogeneous_invariant', ft[0]**2*ft[1], x**2*y)
    require('rational_mutation_not_polynomial', s.denom(s.cancel(ft[0])).has(x))
    for image in (compose(ft, gt), compose(gt, ft)):
        for i in range(2):
            eq('rational_mutation_both_compositions', image[i], Z[i])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    check_shears()
    check_infinite_closure()
    check_scope_mutation()
    report = {
        'status': 'PASS', 'sympy_version': s.__version__,
        'read_base': '19bfd38753a24e31e3db7d84091c9644c451c92b',
        'arithmetic': 'exact characteristic-zero rational-polynomial identities',
        'checks': dict(sorted(counts.items())), 'total_checks': sum(counts.values()),
        'scope': 'Finite support checks only; result.md proves the all-degree finite-closure classification, not unrestricted JC2.',
        'jc2_proved': False, 'independent_review': 'NOT RUN',
        'formal_kernel': 'NOT RUN', 'repository_ci': 'NOT RUN',
    }
    output = json.dumps(report, indent=2)+'\n'
    if args.output:
        args.output.write_text(output, encoding='utf-8')
    print(output, end='')


if __name__ == '__main__':
    main()
