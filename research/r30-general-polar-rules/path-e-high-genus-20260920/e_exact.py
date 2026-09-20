#!/usr/bin/env python3
"""Exact path-E control/certificate consumer over QQ(r); not a JC2 solver.

The general geometric input (complete boundary, Riemann--Roch basis and jets)
MUST be certified separately. This module verifies only a supplied finite
linear system. The hyperelliptic controls have a basis proved in note 02.
Author execution is not independent Luna review or a full repository gate.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
from pathlib import Path
from typing import Any

import sympy as sp

R, T = sp.symbols('r T')
FIELD = sp.QQ.frac_field(R)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def rational_entry(value: Any) -> sp.Expr:
    value = sp.sympify(value)
    require(not value.has(sp.Float), 'Floating-point entries are not certificates')
    require(value.free_symbols <= {R}, 'Supported coefficient field is QQ(r)')
    value = sp.cancel(value)
    numerator, denominator = sp.fraction(value)
    sp.Poly(numerator, R, domain=sp.QQ)
    sp.Poly(denominator, R, domain=sp.QQ)
    require(denominator != 0, 'Zero denominator')
    return value


def zero_matrix(matrix: sp.MatrixBase) -> bool:
    return all(sp.cancel(entry) == 0 for entry in matrix)


def jet_certificate(matrix: sp.MatrixBase, rhs: sp.MatrixBase) -> dict[str, Any]:
    """Return an exact solution or a left-nullspace obstruction certificate.

    Completeness/source provenance of matrix and rhs is deliberately NOT
    inferred from their sizes or from compatibility.
    """
    matrix, rhs = sp.Matrix(matrix), sp.Matrix(rhs)
    require(rhs.cols == 1 and rhs.rows == matrix.rows, 'Incompatible dimensions')
    matrix = matrix.applyfunc(rational_entry)
    rhs = rhs.applyfunc(rational_entry)
    for witness in matrix.T.nullspace():
        pairing = sp.cancel((witness.T * rhs)[0])
        if pairing != 0:
            require(zero_matrix(witness.T * matrix), 'Invalid left witness')
            return {
                'status': 'OBSTRUCTION_FOR_SUPPLIED_SYSTEM',
                'witness': list(witness), 'pairing': pairing,
                'geometric_source_certified_by_this_code': False,
            }
    solution, parameters = matrix.gauss_jordan_solve(rhs)
    solution = solution.subs({p: 0 for p in parameters})
    require(zero_matrix(matrix * solution - rhs), 'Invalid solution')
    return {
        'status': 'COMPATIBLE_FOR_SUPPLIED_SYSTEM',
        'solution': list(solution),
        'unique': matrix.rank() == matrix.cols,
        'geometric_source_certified_by_this_code': False,
    }


def finite_value_velocity(delta: sp.Expr) -> dict[str, Any]:
    """Compute -Delta_r/Delta_T in QQ(r)[T]/Delta, with exceptional factors.

    Delta must represent ALL finite omitted values in the application, not
    merely a guessed branch locus or a nonmaximal-order discriminant.
    """
    require(not sp.sympify(delta).has(sp.Float), 'Exact coefficients required')
    poly = sp.Poly(delta, T, domain=FIELD)
    require(not poly.is_zero, 'Zero Delta')
    poly = poly.monic()
    if poly.degree() == 0:
        return {'velocity': sp.Integer(0), 'affine_compatible': True,
                'discriminant': sp.Integer(1), 'denominator': sp.Integer(1)}
    derivative = poly.diff()
    require(sp.gcd(poly, derivative).degree() == 0, 'Delta is not generically squarefree')
    inverse = sp.invert(derivative, poly)
    base_derivative = sp.Poly(sp.diff(poly.as_expr(), R), T, domain=FIELD)
    velocity_poly = (-base_derivative * inverse).rem(poly)
    require((base_derivative + velocity_poly * derivative).rem(poly).is_zero,
            'Invalid modular derivative identity')
    velocity = sp.factor(velocity_poly.as_expr())
    denominator = sp.lcm([sp.denom(sp.cancel(c)) for c in velocity_poly.all_coeffs()])
    return {
        'velocity': velocity,
        'affine_compatible': velocity_poly.is_zero or velocity_poly.degree() <= 1,
        'discriminant': sp.factor(sp.discriminant(poly.as_expr(), T)),
        'denominator': sp.factor(denominator),
    }


def hyperelliptic_jet_system(delta: sp.Expr) -> tuple[sp.Matrix, sp.Matrix]:
    """Full two-jet system for y^2=Delta(q), S_fin={y=0}, S_inf={infinity}.

    Restricted to monic squarefree odd degree >=5. L(2 infinity)=<1,q>.
    The finite jet algebra is (QQ(r)[q]/Delta)[y]/(y^2); all odd jets of
    both basis functions and of the datum vanish. No numerical root finding.
    """
    poly = sp.Poly(delta, T, domain=FIELD).monic()
    n = poly.degree()
    require(n >= 5 and n % 2 == 1, 'Odd hyperelliptic degree >=5 required')
    data = finite_value_velocity(poly.as_expr())
    velocity = sp.Poly(data['velocity'], T, domain=FIELD)
    matrix = sp.zeros(2*n, 2)
    matrix[0, 0], matrix[1, 1] = 1, 1
    rhs = sp.Matrix([velocity.nth(i) for i in range(n)] + [0]*n)
    return matrix, rhs


def boundary_dimension(g: int, finite_e: list[int], infinity_m: list[int], ell: int) -> int:
    """Check a supplied SPLIT curve profile; return jet-cokernel dimension."""
    require(g >= 0 and ell >= 0 and bool(infinity_m), 'Invalid curve data')
    require(all(e >= 1 for e in finite_e) and all(m >= 1 for m in infinity_m),
            'Positive ramification/pole orders required')
    mu, s = sum(infinity_m), len(finite_e) + len(infinity_m)
    require(sum(e-1 for e in finite_e)-sum(m+1 for m in infinity_m) == 2*g-2,
            'Incomplete or inconsistent differential divisor')
    require(sum(finite_e) == mu+2*g-2+s, 'Boundary degree identity failed')
    require(2*g-2+s > 0, 'Injectivity assertion needs hyperbolicity')
    dimension = sum(finite_e)-ell
    require(dimension >= 0, 'Invalid supplied Riemann--Roch dimension')
    return dimension


def infinity_order(m: int, polynomial_degree: int) -> int:
    require(m >= 1 and polynomial_degree >= 2, 'Use only the degree>=2 formula')
    return 1-m*(polynomial_degree-1)


def self_test() -> dict[str, Any]:
    results: dict[str, Any] = {}
    for n in (5, 7):
        delta = T**n + T + R
        velocity = finite_value_velocity(delta)
        matrix, rhs = hyperelliptic_jet_system(delta)
        obstruction = jet_certificate(matrix, rhs)
        require(not velocity['affine_compatible'], 'Non-affine control was accepted')
        require(obstruction['status'].startswith('OBSTRUCTION'), 'Missing jet obstruction')
        require(boundary_dimension((n-1)//2, [2]*n, [2], 2) == 2*n-2,
                'Wrong jet-cokernel dimension')
        iso = T**n + R
        iso_velocity = finite_value_velocity(iso)
        require(sp.cancel(iso_velocity['velocity'] - T/(n*R)) == 0, 'Wrong affine velocity')
        im, iv = hyperelliptic_jet_system(iso)
        compatible = jet_certificate(im, iv)
        require(compatible['status'].startswith('COMPATIBLE') and compatible['unique'],
                'Isotrivial control must have a unique generic lift')
        require(sp.cancel(compatible['solution'][1]-1/(n*R)) == 0, 'Base pole was lost')
        results[str(n)] = {'nonaffine': velocity, 'certificate': obstruction,
                           'isotrivial': iso_velocity, 'generic_solution': compatible}

    x, y = sp.symbols('x y')
    p, q = y*y-x**5, x
    determinant = sp.diff(p, x)*sp.diff(q, y)-sp.diff(p, y)*sp.diff(q, x)
    require(determinant == -2*y and determinant.free_symbols != set(),
            'Localized control was mistaken for a polynomial Keller pair')
    vx, vy = x/(5*p), y/(2*p)
    require(sp.cancel(vx*sp.diff(p, x)+vy*sp.diff(p, y)-1) == 0, 'V(P) != 1')
    require(sp.rem(x, p, y) != 0, 'Base pole unexpectedly removable')
    require(infinity_order(1, 2) == 0 and infinity_order(2, 2) == -1,
            'Regular versus boundary-tangent distinction was lost')

    # Symplectic transvections with no common invariant vector.
    g = 2
    form = sp.zeros(2*g)
    for i in range(g):
        form[i, g+i], form[g+i, i] = 1, -1
    identity = sp.eye(2*g)
    differences = []
    product = identity
    for i in range(2*g):
        v = identity[:, i]
        transvection = identity + v*(form*v).T
        diff = transvection-identity
        require(zero_matrix(transvection.T*form*transvection-form), 'Not symplectic')
        require(diff.rank() == 1 and zero_matrix(diff*diff), 'Not a transvection')
        differences.append(diff)
        product = product*transvection
    require(sp.Matrix.vstack(*differences).rank() == 2*g, 'Common invariants remain')
    results['monodromy'] = {'dimension': 2*g, 'common_invariants': 0,
                            'product_minus_identity_determinant': (product-identity).det(),
                            'scope': 'representation control, not a polynomial-source realization'}

    # A triangular polynomial automorphism is a positive control, never excluded by genus alone.
    p0, q0 = x+y*y, y
    require(sp.diff(p0,x)*sp.diff(q0,y)-sp.diff(p0,y)*sp.diff(q0,x) == 1,
            'Positive Keller control failed')
    require(finite_value_velocity(sp.Integer(1))['affine_compatible'], 'Empty boundary mishandled')
    for bad in (T*T, (T+1)**3):
        try:
            finite_value_velocity(bad)
        except ValueError:
            pass
        else:
            raise AssertionError('Non-squarefree mutation was accepted')
    try:
        jet_certificate(sp.Matrix([[1.0]]), sp.Matrix([1]))
    except ValueError:
        pass
    else:
        raise AssertionError('Floating-point mutation was accepted')
    try:
        boundary_dimension(2, [2]*4, [2], 2)
    except ValueError:
        pass
    else:
        raise AssertionError('Incomplete boundary mutation was accepted')
    results['mutations'] = 'non-squarefree, floating-point and incomplete-boundary inputs rejected'
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true', help='Run exact scoped controls')
    parser.add_argument('--receipt', type=Path, help='Write an AUTHOR-EXECUTED receipt, never a review PASS')
    args = parser.parse_args()
    require(args.self_test, 'Use --self-test; no arbitrary-source geometry backend is implemented')
    results = self_test()
    receipt = {
        'schema': 'jc2.e.author-controls.v1',
        'status': 'AUTHOR_EXECUTED_EXACT_CONTROLS',
        'independent_review': 'PENDING', 'full_repository_gate': 'NOT_RUN',
        'python': platform.python_version(), 'sympy': sp.__version__,
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'source_scope': 'Theorem/control notes 01 and 02; not universal Keller-source coverage',
        'results': results,
    }
    serialized = json.dumps(receipt, indent=2, sort_keys=True, default=str)+'\n'
    if args.receipt:
        args.receipt.write_text(serialized, encoding='utf-8')
    print(serialized)


if __name__ == '__main__':
    main()
