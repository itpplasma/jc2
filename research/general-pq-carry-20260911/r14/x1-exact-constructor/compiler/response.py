"""R12-10 capped response and exact rational-pivot substitution.

This is the implemented row block, not an assertion that an unprovided H6
record or its original marks have been constructed. All supplied generators
are transported. Only fixed nonzero rational pivots may be eliminated.
"""
from __future__ import annotations
import sympy as s
z = s.Symbol('z')


def coefficient_power(c, exponent, N):
    A = [s.Integer(1)]
    for r in range(1, N+1):
        A.append(s.expand(sum(((exponent+1)*i-r)*c[i-1]*A[r-i]
                              for i in range(1, min(r, len(c))+1))/r))
    return A


def toeplitz(B, theta):
    theta = s.sympify(theta)
    poly = s.Poly(B, z)
    d = poly.degree()
    if d < 2:
        raise ValueError('Contact defect degree must be at least two')
    coefficients = [poly.nth(d-i)/poly.LC() for i in range(1, d+1)]
    positive = coefficient_power(coefficients, theta/d, d-2)
    negative = coefficient_power(coefficients, -theta/d, d-2)
    P = s.Matrix(d-1, d-1, lambda i, k: positive[k-i] if k >= i else 0)
    W = s.Matrix(d-1, d-1, lambda i, k: negative[k-i] if k >= i else 0)
    return P, W


def H(B, theta, U):
    theta = s.sympify(theta)
    d = s.degree(B, z)
    quotient = s.div(s.diff(B, z)*U, B, z)[0]
    return s.expand(s.diff(U, z)-theta*quotient/d)


def capped_coordinates(B, e, inverse_Bprime):
    if s.rem(s.diff(B, z)*inverse_Bprime-1, B, z) != 0:
        raise ValueError('Incorrect Bezout inverse')
    u = s.rem(inverse_Bprime*e, B, z)
    r = s.rem(s.diff(B, z)*u, B, z)
    q, residual = s.div(e-r, B, z)
    if s.expand(residual) != 0:
        raise AssertionError('Exact coordinate division failed')
    return s.expand(q), s.expand(u)


def reconstruct_defect(B, q, u):
    return s.expand(B*q+s.rem(s.diff(B, z)*u, B, z))


def cap_equations(expression, cap):
    """No generic leading coefficient is inverted or erased."""
    return [c for (i,), c in s.Poly(expression, z).terms() if i > cap]


def rational_pivot_transport(generators, pivots):
    """Each pivot is (variable, rational_nonzero_factor, variable_free_tail).

    All generators, including caps/endpoints/native-image residuals, are
    substituted sequentially. The inverse is the returned polynomial graph.
    Caller supplies the actual complete generator list; none are invented.
    """
    remaining = list(map(s.sympify, generators))
    graph = {}
    for variable, factor, tail in pivots:
        factor, tail = s.sympify(factor), s.sympify(tail)
        if not factor.is_Rational or factor == 0:
            raise ValueError('Only fixed nonzero rational pivots are legal')
        tail = s.expand(tail.subs(graph, simultaneous=True))
        if tail.has(variable):
            raise ValueError('Self-dependent pivot')
        if s.expand(factor*variable+tail) not in remaining:
            raise ValueError("Pivot equation is not in the supplied generator list")
        replacement = s.expand(-tail/factor)
        remaining = [s.expand(e.subs(variable, replacement)) for e in remaining]
        graph = {v: s.expand(e.subs(variable, replacement)) for v, e in graph.items()}
        graph[variable] = replacement
    return remaining, graph


def resonance_list(M, S, d, N):
    return [(j, k) for j in range(1, N+1) for k in range(1, d)
            if s.Rational(d*(S-j), M) == k]
