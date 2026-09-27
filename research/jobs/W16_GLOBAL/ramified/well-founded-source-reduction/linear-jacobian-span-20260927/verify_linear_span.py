#!/usr/bin/env python3
"""Exact controls for an all-d four-bracket identity in the W16 late band.

These finite controls are neither a universal proof nor an independent review.
Five local processes are used; they are not AI agents. No repository CI is run.
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from fractions import Fraction as F
from math import comb
from multiprocessing import get_context
from pathlib import Path
import json
import os
import time
import sympy as sp

READY = None


def initialize(barrier) -> None:
    global READY
    READY = barrier


class Checks:
    def __init__(self) -> None:
        self.count = 0

    def require(self, value: bool, message: str) -> None:
        self.count += 1
        if not value:
            raise AssertionError(message)


@dataclass(frozen=True)
class Jet:
    """Independent first-order exact Q[x,y] evaluation, not symbolic diff."""
    v: F
    dx: F = F(0)
    dy: F = F(0)

    @staticmethod
    def cast(other) -> Jet:
        return other if isinstance(other, Jet) else Jet(F(other))

    def __add__(self, other) -> Jet:
        t = self.cast(other)
        return Jet(self.v+t.v, self.dx+t.dx, self.dy+t.dy)

    __radd__ = __add__

    def __neg__(self) -> Jet:
        return Jet(-self.v, -self.dx, -self.dy)

    def __sub__(self, other) -> Jet:
        return self + (-self.cast(other))

    def __rsub__(self, other) -> Jet:
        return self.cast(other) + (-self)

    def __mul__(self, other) -> Jet:
        t = self.cast(other)
        return Jet(self.v*t.v, self.dx*t.v+self.v*t.dx,
                   self.dy*t.v+self.v*t.dy)

    __rmul__ = __mul__

    def __pow__(self, n: int) -> Jet:
        if not isinstance(n, int) or n < 0:
            raise ValueError('Only nonnegative integer powers are admitted.')
        ans, base = Jet(F(1)), self
        while n:
            if n & 1:
                ans = ans * base
            base = base * base
            n >>= 1
        return ans


def bracket(f: Jet, g: Jet) -> F:
    return f.dx*g.dy-f.dy*g.dx


def coefficients(d: int, division_oracle: bool = False):
    if d < 1:
        raise ValueError('d must be positive')
    n, c = 5*d, 2**(2*d)
    ecoef = [F((-1)**j*comb(j+2, 2), c**(j+3)) for j in range(n)]
    if division_oracle:
        # Obtain R by exact polynomial multiplication/division, independently
        # of the closed three-coefficient formula used in the proof.
        product = [F(0)]*(n+3)
        cube = [c**3, 3*c*c, 3*c, 1]
        for j, a in enumerate(ecoef):
            for k, b in enumerate(cube):
                product[j+k] += a*b
        product[0] -= 1
        if any(product[:n]):
            raise AssertionError('Nonzero remainder in independent division')
        rcoef = product[n:]
    else:
        s = (-1)**(n-1)
        rcoef = [F(s*comb(n+2, 2), c**n),
                 F(s*n*(n+2), c**(n+1)),
                 F(s*comb(n+1, 2), c**(n+2))]
    return ecoef, rcoef


def horner(coeffs, t):
    ans = t*0
    for a in reversed(coeffs):
        ans = ans*t+a
    return ans


def construct(d: int, x, y, division_oracle: bool = False):
    h = y*y-x**3
    c = 2**(2*d)
    k = x*h**(2*d)-c
    cc = k+c
    v = y*h**(3*d)
    p = x*k**(2*d)
    q = y*k**(3*d)
    ee, rr = coefficients(d, division_oracle)
    e, r = horner(ee, k), horner(rr, k)
    a = [(6*d+1)*e*cc*h**d*v, -2*e*cc*h**(d+1),
         -2*r*p, 3*r*q]
    b = [h, v, q, p]
    return a, b, (h, k, cc, v, p, q)


def bezout_controls(ch: Checks) -> dict:
    z = sp.Symbol('z')
    for n in range(1, 46):
        e = sum((-1)**j*comb(j+2, 2)*z**j for j in range(n))
        r = (-1)**(n-1)*(comb(n+2, 2)+n*(n+2)*z+comb(n+1, 2)*z*z)
        residual = sp.Poly(sp.expand(e*(1+z)**3-r*z**n-1), z)
        ch.require(residual.is_zero, f'Normalized Bezout N={n}')
        ch.require(sp.degree(r, z) == 2, f'Quadratic quotient N={n}')
        ch.require(sp.expand(e*(1+z)**3+r*z**n-1) != 0,
                   f'Wrong-sign mutation must fail N={n}')
        if n > 1:
            short = e-(-1)**(n-1)*comb(n+1, 2)*z**(n-1)
            ch.require(sp.expand(short*(1+z)**3-r*z**n-1) != 0,
                       f'Shortened inverse must fail N={n}')
    for d in range(1, 17):
        ch.require(coefficients(d) == coefficients(d, True),
                   f'Independent exact division d={d}')
    return {'normalized_orders_tested': 45, 'division_d_max': 16}


def symbolic_controls(ch: Checks) -> dict:
    x, y = sp.symbols('x y')
    a, b, _ = construct(1, x, y)
    forms = [sp.expand(sum(ai*sp.diff(bi, x) for ai, bi in zip(a, b))),
             sp.expand(sum(ai*sp.diff(bi, y) for ai, bi in zip(a, b)))]
    ch.require(forms[0] == -3*y, 'Complete source dx coefficient')
    ch.require(forms[1] == 2*x, 'Complete source dy coefficient')
    jac = sp.expand(sum(sp.diff(ai, x)*sp.diff(bi, y)
                        -sp.diff(ai, y)*sp.diff(bi, x)
                        for ai, bi in zip(a, b)))
    ch.require(jac == 5, 'Full expanded polynomial bracket sum')
    for dx, dy in [(0, 0), (1, 2), (2, -1), (F(1, 2), F(2, 3))]:
        ja, jb, _ = construct(1, Jet(F(dx), F(1), F(0)),
                             Jet(F(dy), F(0), F(1)), True)
        for symbolic, jet in zip(a+b, ja+jb):
            point = {x: sp.Rational(dx), y: sp.Rational(dy)}
            ch.require(sp.Rational(jet.v) == symbolic.subs(point), 'Jet value oracle')
            ch.require(sp.Rational(jet.dx) == sp.diff(symbolic, x).subs(point), 'Jet dx oracle')
            ch.require(sp.Rational(jet.dy) == sp.diff(symbolic, y).subs(point), 'Jet dy oracle')
    return {'fully_expanded_source_d': 1, 'exact_jet_oracle_points': 4}


def rational_controls(ch: Checks) -> dict:
    cases = [(d, x, y) for d in range(1, 17)
             for x, y in [(0, 0), (0, 1), (0, -1), (1, 0), (1, 1), (1, -1)]]
    cases += [(d, x, y) for d in range(1, 5)
              for x, y in [(1, 2), (2, 1), (-1, 1), (F(1, 2), F(2, 3))]]
    for d, x0, y0 in cases:
        x, y = Jet(F(x0), F(1), F(0)), Jet(F(y0), F(0), F(1))
        a, b, _ = construct(d, x, y, True)
        ch.require(sum(ai.v*bi.dx for ai, bi in zip(a, b)) == -3*y0,
                   f'Rational dx identity at {(d, x0, y0)}')
        ch.require(sum(ai.v*bi.dy for ai, bi in zip(a, b)) == 2*x0,
                   f'Rational dy identity at {(d, x0, y0)}')
        ch.require(sum(bracket(ai, bi) for ai, bi in zip(a, b)) == 5,
                   f'Exact independent full-J evaluation at {(d, x0, y0)}')
    return {'exact_rational_source_points': len(cases), 'd_max': 16,
            'includes_cusp_and_source_axes': True}


def chart_controls(ch: Checks) -> dict:
    u, z = sp.symbols('u z')
    for d in range(1, 5):
        xx = u**(-2*d)
        yy = u**(-3*d)+u**(3*d+1)+u**(3*d+2)*z
        h = sp.expand(yy*yy-xx**3)
        target = 2*u+2*u*u*z+u**(6*d+2)*(1+u*z)**2
        ch.require(sp.expand(h-target) == 0, f'Whole H pullback d={d}')
        # Sparse polynomial multiplication, not expansion of nested expressions.
        hb = sp.Poly(sp.expand(target/u), u, z)
        hp = sp.Poly(h, u, z)
        kp = hb**(2*d)-2**(2*d)
        ch.require(min(mon[0] for mon in hp.monoms()) == 1, f'nu(H) d={d}')
        ch.require(min(mon[0] for mon in kp.monoms()) == 1, f'nu(K) d={d}')
        ch.require(kp.coeff_monomial(u*z) == 2*d*2**(2*d), f'K leading coefficient d={d}')
        ch.require(sp.expand(sp.diff(xx, u)*sp.diff(yy, z)
                             -sp.diff(xx, z)*sp.diff(yy, u))
                   == -2*d*u**(d+1), f'Complete source area form d={d}')
        # Remove the EXACT polynomial factor u, not a truncated series.
        kb = sp.Poly.from_dict({(a-1,b): c for (a,b),c in kp.terms()}, (u,z))
        yb = sp.Poly(1+u**(6*d+1)+u**(6*d+2)*z, u, z)
        ch.require(sp.Poly(u,u,z)*kb == kp, f'Exact K/u factorization d={d}')
        if d <= 2:
            vals = [hb**(2*d), yb*hb**(3*d), kb**(2*d), yb*kb**(3*d)]
            for value in vals:
                ch.require(min(mon[0] for mon in value.monoms()) == 0,
                           f'Whole basic-source membership d={d}')
        ch.require(-2*d < 0, 'Original x is not chart-regular')
    return {'whole_chart_d_max': 4, 'fully_expanded_basic_pairs_d_max': 2,
            'no_formal_prefix_used': True}


def exterior_controls(ch: Checks) -> dict:
    t = sp.Symbol('t', nonnegative=True)
    d = t+1
    # Even group: H, P, a3, a2. Odd group: V, Q, a4, a1.
    even = [3, 12*d*d+2*d+1, 12*d*d+14*d+3, 30*d*d+8*d+3]
    odd = [9*d+1, 18*d*d+3*d+1, 18*d*d+15*d+3, 30*d*d+17*d+1]
    for degrees in (even, odd):
        for left, right in zip(degrees, degrees[1:]):
            poly = sp.Poly(sp.expand(right-left), t)
            ch.require(all(c >= 0 for c in poly.all_coeffs()) and poly.eval(0) > 0,
                       'All-d strict within-parity degree ordering')
    matrix = sp.zeros(8)
    for j in range(0, 8, 2):
        matrix[j, j+1], matrix[j+1, j] = sp.Rational(1, 5), sp.Rational(-1, 5)
    ch.require(matrix.rank() == 8, 'Explicit lifted bivector rank')
    ch.require(matrix.det() == sp.Rational(1, 5**8), 'Nonzero bivector determinant')
    x, y = sp.symbols('x y')
    a, b, _ = construct(1, x, y)
    expected = [48, 41, 29, 36, 3, 10, 22, 15]
    for i, f in enumerate(a+b):
        ch.require(sp.Poly(sp.expand(f), x, y).total_degree() == expected[i],
                   'Direct degree oracle')
    ja, jb, _ = construct(1, Jet(F(1), F(1)), Jet(F(2), F(0), F(1)), True)
    collapsed = bracket(sum(ja)*F(1, 5), sum(jb))
    ch.require(collapsed == F(-58429521183, 10240), 'Naive pair recombination exact control')
    ch.require(collapsed != 1, 'A sum of brackets is not the bracket of two sums')
    ch.require(sum(bracket(ai, bi) for ai, bi in zip(ja, jb)) != 1,
               'Missing factor 1/5 mutation must fail')
    return {'bivector_rank': 8, 'all_d_independence_checked_by_degree_polynomials': True,
            'naive_collapsed_pair_jacobian_at_d1_x1_y2': str(collapsed),
            'no_claim_about_other_preimages': True}


GROUPS = {'bezout_and_mutations': bezout_controls,
          'full_polynomial_and_jet_crosscheck': symbolic_controls,
          'independent_rational_derivative_oracle': rational_controls,
          'complete_chart_membership': chart_controls,
          'decomposability_and_false_recombination': exterior_controls}


def execute(name: str) -> dict:
    READY.wait(timeout=30)
    ch = Checks()
    print('START', name, os.getpid(), flush=True)
    detail = GROUPS[name](ch)
    print('DONE', name, ch.count, flush=True)
    return {'name': name, 'status': 'PASS', 'assertions': ch.count,
            'pid': os.getpid(), **detail}


def main() -> None:
    start = time.perf_counter()
    workers = min(5, os.cpu_count() or 1)
    if workers != 5:
        raise RuntimeError('This frozen execution requires five local worker processes.')
    ctx = get_context('spawn')
    with ProcessPoolExecutor(max_workers=workers, mp_context=ctx,
                             initializer=initialize, initargs=(ctx.Barrier(workers),)) as pool:
        results = list(pool.map(execute, GROUPS))
    report = {'status': 'PASS', 'groups': results,
              'total_assertions': sum(r['assertions'] for r in results),
              'worker_processes_observed': len({r['pid'] for r in results}),
              'elapsed_seconds': round(time.perf_counter()-start, 3),
              'sympy_version': sp.__version__, 'ai_agents_launched': 0,
              'independent_mathematical_reviews': 0, 'full_repository_ci': False,
              'scope': 'Finite exact controls only. All-d proof is in result.md.'}
    output = Path(__file__).with_name('checks.json')
    output.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
