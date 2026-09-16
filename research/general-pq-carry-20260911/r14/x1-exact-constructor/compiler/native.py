"""Exact native coefficient systems and complete Laurent-chart image tests.

No chart prefix, numerical solve, modular result, or missing coefficient is
interpreted as a polynomial witness.  SymPy 1.14.0 is the pinned backend.
"""
from __future__ import annotations
from collections import Counter
from dataclasses import dataclass
from itertools import product
import sympy as s

x, y, z, t = s.symbols('x y z t')


def rectangle(nx: int, ny: int) -> tuple[tuple[int, int], ...]:
    if min(nx, ny) < 0:
        raise ValueError('Negative support bound')
    return tuple(product(range(nx + 1), range(ny + 1)))


def triangle(n: int) -> tuple[tuple[int, int], ...]:
    if n < 0:
        raise ValueError('Negative degree bound')
    return tuple((i, j) for i in range(n + 1) for j in range(n + 1 - i))


def laurent_coefficients(f, generators):
    """Coefficient dictionary; fail rather than accept non-Laurent input."""
    f = s.expand(f)
    out = {}
    for term in s.Add.make_args(f):
        if term == 0:
            continue
        powers = term.as_powers_dict()
        exponents = tuple(powers.get(v, s.Integer(0)) for v in generators)
        if any(e.is_Integer is not True for e in exponents):
            raise ValueError('Nonintegral exponent')
        coefficient = term / s.prod(v**e for v, e in zip(generators, exponents))
        if coefficient.has(*generators):
            raise ValueError('Not a finite Laurent polynomial')
        key = tuple(map(int, exponents))
        out[key] = s.expand(out.get(key, 0) + coefficient)
    return {key: value for key, value in out.items() if value != 0}


@dataclass(frozen=True)
class Chart:
    """Standard source adapter x=A(t)+zt^R, y=t^-H; no generic units."""
    centre: s.Expr
    R: int
    H: int

    def __post_init__(self):
        if self.H < 1:
            raise ValueError('H must be positive')
        if s.sympify(self.centre).has(x, y, z):
            raise ValueError('Centre is a Laurent polynomial in t only')
        laurent_coefficients(self.centre, (t,))

    def pullback(self, polynomial):
        # Reject Laurent native inputs before substitution.
        s.Poly(polynomial, x, y)
        return s.expand(polynomial.subs({x: self.centre + z*t**self.R,
                                         y: t**(-self.H)}, simultaneous=True))

    def inverse_image(self, expression, support=None):
        """Return reconstructed polynomial AND every forbidden coefficient.

        A nonempty residual list means no polynomial native inverse image.
        Keeping it is mandatory: reconstruction alone is not membership.
        """
        inverse = s.expand(expression.subs(z, (x-self.centre)*t**(-self.R)))
        coefficients = laurent_coefficients(inverse, (x, t))
        allowed = None if support is None else set(support)
        polynomial, forbidden = s.Integer(0), []
        for (i, k), coefficient in sorted(coefficients.items()):
            j = -k // self.H
            legal = i >= 0 and k <= 0 and k % self.H == 0
            if legal and (allowed is None or (i, j) in allowed):
                polynomial += coefficient*x**i*y**j
            else:
                forbidden.append({'x_power': i, 't_power': k,
                                  'coefficient': coefficient})
        return s.expand(polynomial), forbidden


def jacobian(P, Q):
    return s.expand(s.diff(P, x)*s.diff(Q, y)-s.diff(P, y)*s.diff(Q, x))


def collision_equations(P, Q):
    a1, a2, b1, b2, u, v = s.symbols('a1 a2 b1 b2 u v')
    a, b = {x: a1, y: a2}, {x: b1, y: b2}
    return (s.expand(P.subs(a, simultaneous=True)-P.subs(b, simultaneous=True)),
            s.expand(Q.subs(a, simultaneous=True)-Q.subs(b, simultaneous=True)),
            u*(a1-b1)+v*(a2-b2)-1)


@dataclass(frozen=True)
class RawSystem:
    """A COMPLETE raw bounded polynomial-and-collision system over Q.

    The compact specification generates all equations, not a relaxation.
    H6/contact routing coverage is deliberately not asserted.
    """
    p_support: tuple[tuple[int, int], ...]
    q_support: tuple[tuple[int, int], ...]
    leading_open: bool = False

    def __post_init__(self):
        for support in (self.p_support, self.q_support):
            if len(set(support)) != len(support):
                raise ValueError('Duplicate monomial')
            if any(min(a) < 0 for a in support):
                raise ValueError('Native support must be polynomial')

    def jacobian_row(self, row):
        """Sparse triples (P coefficient index,Q index,rational multiplier)."""
        q_index = {monomial: i for i, monomial in enumerate(self.q_support)}
        r, v = row
        result = []
        for pi, (i, j) in enumerate(self.p_support):
            k, ell = r+1-i, v+1-j
            qi = q_index.get((k, ell))
            if qi is not None and (factor := i*ell-j*k):
                result.append((pi, qi, factor))
        return result

    def measure(self):
        counts = Counter()
        for i, j in self.p_support:
            for k, ell in self.q_support:
                if i*ell-j*k:
                    counts[(i+k-1, j+ell-1)] += 1
        counts.setdefault((0, 0), 0)  # affine -1 source cannot be omitted
        dp = max(i+j for i, j in self.p_support)
        dq = max(i+j for i, j in self.q_support)
        return {'native_degree_caps': [dp, dq],
                'polynomial_coefficients': [len(self.p_support), len(self.q_support)],
                'after_chart_graph_elimination': len(self.p_support)+len(self.q_support),
                'after_R12_response_elimination': None,
                'jacobian_equations': len(counts),
                'jacobian_bilinear_terms': sum(counts.values()),
                'max_row_terms': max(counts.values()),
                'jacobian_coefficient_degree': 2,
                'collision_equations': 3,
                'collision_equation_degrees': [dp+1, dq+1, 2],
                'prescribed_leading_open_equations': int(self.leading_open),
                'leading_open_equation_degree': 3 if self.leading_open else None,
                'total_variables': len(self.p_support)+len(self.q_support)+6+int(self.leading_open),
                'total_equations': len(counts)+3+int(self.leading_open),
                'scope': 'exact raw bounded native system; not an H6 completeness claim'}

    def specification(self):
        return {'schema': 'r14-x1-raw-native-v1',
                'P': list(map(list, self.p_support)),
                'Q': list(map(list, self.q_support)),
                'jacobian': {'opcode': 'all_coefficients', 'expression': 'Px*Qy-Py*Qx-1'},
                'collision': ['P(a)-P(b)', 'Q(a)-Q(b)', 'u*(a1-b1)+v*(a2-b2)-1'],
                'leading_open': self.leading_open,
                'leading_open_semantics': 'w*p_last*q_last-1; supports ordered explicitly',
                'coefficient_field': 'Qbar allowed; never restrict solutions to Q',
                'omitted_native_coefficients': 'identically zero',
                'normalizations': 'none; source points are not fixed'}

    def native_pair(self):
        pc = s.symbols(f'p0:{len(self.p_support)}')
        qc = s.symbols(f'q0:{len(self.q_support)}')
        P = sum(c*x**i*y**j for c, (i, j) in zip(pc, self.p_support))
        Q = sum(c*x**i*y**j for c, (i, j) in zip(qc, self.q_support))
        return P, Q, pc, qc

    def small_equations(self):
        P, Q, pc, qc = self.native_pair()
        rows = laurent_coefficients(jacobian(P, Q)-1, (x, y))
        equations = list(rows.values())+list(collision_equations(P, Q))
        if self.leading_open:
            equations.append(s.Symbol('w')*pc[-1]*qc[-1]-1)
        return equations
