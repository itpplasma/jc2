#!/usr/bin/env python3
"""Exact falsifiers for the U1 gap theorem and source-open countercontrol.

Finite checks corroborate stated identities; they are not a universal proof,
an independent mathematical review, an agent launch, or repository-wide CI.
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from math import gcd, ceil
from pathlib import Path
import json
import os
import random
import time
import sympy as sp


def sigma_gcd(q: int, n: int, support: list[int]) -> tuple[int, int]:
    h, total = q, 0
    for exponent in sorted(set(support)):
        new = gcd(h, exponent)
        total += (h - new) * exponent
        h = new
    return h * n + total, h


def sigma_root_oracle(q: int, n: int, support: list[int]) -> tuple[int, int]:
    # Count the first separating exponent for each q-th root of unity.
    # This does not use a gcd-chain recurrence.
    same, total = 0, 0
    for root_index in range(q):
        first = next((v for v in sorted(set(support))
                      if (root_index * v) % q), None)
        if first is None:
            same += 1
        else:
            total += first
    return same * n + total, same


def group_gap() -> dict:
    rng = random.Random(27092026)
    assertions, positives = 0, 0
    for _ in range(2400):
        d = rng.randint(1, 18)
        a = rng.randint(2, 8)
        b = rng.choice([b for b in range(a + 1, a + 12) if gcd(a, b) == 1])
        margin = rng.randint(1, 10)
        q, r = d * a, d * b
        n0 = (a - 1) * r
        n = n0 + margin
        support = {-r}
        candidates = list(range(max(-r + 1, n0 - 2 * margin - 2), n))
        support.update(rng.sample(candidates, min(len(candidates), rng.randint(0, 9))))
        if rng.randrange(2):
            support.add(rng.randint(-r + 1, n - 1))
        support = sorted(support)
        sigma, g = sigma_gcd(q, n, support)
        assert (sigma, g) == sigma_root_oracle(q, n, support)
        assertions += 1
        h, cost = d, 0
        for exponent in support[1:]:
            new = gcd(h, exponent)
            cost += (h - new) * (n - exponent)
            h = new
        assert sigma == d * margin - cost and h == g
        assertions += 1
        if sigma > 0:
            positives += 1
            off = [s for s in support if s % d]
            assert all(n0 - margin + 1 <= s <= n0 + margin - 1 for s in off)
            assertions += 1
            if off and d >= 2 * margin - 1:
                assert margin >= 2 and min(off) > n0 and g <= margin - 1
                assertions += 1
    return {'name': 'root_oracle_and_gap', 'assertions': assertions,
            'positive_sigma_samples': positives}


def group_mutations() -> dict:
    count = 0
    # The high-d hypothesis is necessary: d=2, margin=2 permits an early break.
    assert sigma_root_oracle(4, 8, [-6, 5]) == (1, 1)
    count += 1
    # Arbitrarily large d permits the late-tail residual, not its exclusion.
    for d in range(1, 81):
        assert sigma_root_oracle(2 * d, 3 * d + 2, [-3 * d, 3 * d + 1]) == (d + 1, 1)
        count += 1
    for d in range(2, 31):
        n0, n = 3 * d, 3 * d + 1
        for s in range(-3 * d + 1, n):
            if s % d:
                assert sigma_gcd(2 * d, n, [-3 * d, s])[0] <= 0
                count += 1
    # Unit ideal of two brackets does not make either bracket a nonzero constant.
    z = sp.symbols('z')
    for d in range(1, 11):
        c = 2 ** (2 * d)
        m = 12 * d * d + 2 * d
        jk = (z - c) ** (5 * d - 1) * ((m + 1) * z - c)
        assert sp.degree(jk, z) == 5 * d and jk.subs(z, 0) == (-c) ** (5 * d)
        count += 1
    return {'name': 'strict_boundary_and_mutations', 'assertions': count}


def lowest_u(expr: sp.Expr, u: sp.Symbol) -> tuple[int, sp.Expr]:
    parts: dict[int, sp.Expr] = {}
    for term in sp.expand(expr).as_ordered_terms():
        k = int(term.as_powers_dict().get(u, 0))
        parts[k] = parts.get(k, 0) + term / u ** k
    parts = {k: sp.expand(v) for k, v in parts.items() if sp.expand(v) != 0}
    k = min(parts)
    return k, parts[k]


def group_contraction() -> dict:
    u, z = sp.symbols('u z')
    a, b, c, f = sp.symbols('a b c f', nonzero=True)
    count = 0
    for d in range(1, 9):
        for margin in range(1, d + 1):
            x = u ** (-2 * d)
            y = a*u**(-3*d) + b*u**(-d) + c*u**d + f*u**(3*d) + u**(3*d+margin)*z
            h = sp.expand(y*y - (a*a*x**3 + 2*a*b*x*x + (b*b+2*a*c)*x + 2*a*f+2*b*c))
            assert lowest_u(h, u) == (margin, 2*a*z)
            count += 1
    # Complete pullbacks of selected basis monomials, not truncated jets.
    for d, margin in [(1, 1), (2, 1), (2, 2), (3, 2), (4, 3)]:
        x, y = u**(-2*d), u**(-3*d) + u**(3*d+margin)*z
        h = sp.expand(y*y - x**3)
        for i, j in [(0, 1), (1, 0), (1, 1)]:
            k = ceil((2*d*i + 3*d*j)/margin)
            order, coefficient = lowest_u(x**i * y**j * h**k, u)
            assert order == -2*d*i-3*d*j+margin*k and coefficient == 2**k*z**k
            count += 1
    return {'name': 'phase_preserving_full_pullbacks', 'assertions': count}


def group_source() -> dict:
    x, y, h, u, z = sp.symbols('x y h u z')
    count = 0
    for d in range(1, 9):
        c = 2**(2*d)
        # Differentiation on S with h=y^2-x^3, before imposing the relation.
        def dx(f): return sp.diff(f, x)-3*x*x*sp.diff(f, h)
        def dy(f): return sp.diff(f, y)+2*y*sp.diff(f, h)
        def jac(f, g):
            out = sp.expand(dx(f)*dy(g)-dy(f)*dx(g))
            return sp.expand(out.subs(y**2, x**3+h))
        k = x*h**(2*d)-c
        p0, q0 = x*h**(2*d), y*h**(3*d)
        p1, q1 = x*k**(2*d), y*k**(3*d)
        j0 = jac(p0, q0)
        j1 = jac(p1, q1)
        m = 12*d*d + 2*d
        assert sp.expand(j0-(6*d+1)*h**(5*d)) == 0
        assert sp.expand(j1-k**(5*d-1)*((m+1)*k+m*c)) == 0
        assert j1.subs(h, 0) == (-c)**(5*d)
        assert sp.expand(k-x*h**(2*d)+c) == 0
        count += 4
        xp = u**(-2*d)
        yp = u**(-3*d)+u**(3*d+1)+u**(3*d+2)*z
        hp = sp.expand(yp*yp-xp**3)
        assert lowest_u(hp, u) == (1, sp.Integer(2))
        # Enough exact coefficients for the stated leading order of K;
        # full H formula, with higher terms controlled by a proved positive order.
        assert sp.expand(hp-(2*u+2*u*u*z+u**(6*d+2)*(1+u*z)**2)) == 0
        assert sp.expand(sp.diff(xp,u)*sp.diff(yp,z)-sp.diff(xp,z)*sp.diff(yp,u)) == -2*d*u**(d+1)
        count += 3
        if d <= 4:
            kp = sp.expand(xp*hp**(2*d)-c)
            assert lowest_u(kp, u) == (1, 2*d*c*z)
            tp = sp.expand(xp*hp**(2*d-1)*kp)
            assert lowest_u(tp, u) == (0, 2*d*2**(4*d-1)*z)
            count += 2
    return {'name': 'source_jacobians_and_chart_identity', 'assertions': count}


def group_bezout() -> dict:
    z = sp.symbols('z')
    count = 0
    for d in range(1, 41):
        n = 5*d
        a = 12*d*d+2*d+1
        inv = 1+(n-1+a)*z+(sp.Rational(n*(n-1),2)+(n-1)*a+a*a)*z*z
        f = (1-z)**(n-1)*(1-a*z)
        rem = sp.Poly(sp.expand(inv*f-1), z)
        assert all(rem.nth(i) == 0 for i in range(3))
        quotient, remainder = sp.div(rem, sp.Poly(z**3, z))
        assert remainder.is_zero
        assert sp.expand(inv*f-z**3*quotient.as_expr()) == 1
        # z=x H^(2d)/c: z^3 has H order 6d, exceeding 5d.
        assert 6*d >= 5*d and n-1+a == 12*d*d+7*d
        count += 4
    return {'name': 'uniform_quadratic_bezout_certificate', 'assertions': count}


def run_group(fn):
    result = fn()
    result['pid'] = os.getpid()
    result['status'] = 'PASS'
    return result


if __name__ == '__main__':
    started = time.monotonic()
    groups = [group_gap, group_mutations, group_contraction, group_source, group_bezout]
    with ProcessPoolExecutor(max_workers=5) as pool:
        results = list(pool.map(run_group, groups))
    report = {'status': 'PASS', 'groups': results,
              'worker_processes_observed': len({r['pid'] for r in results}),
              'elapsed_seconds': round(time.monotonic()-started, 3),
              'sympy_version': sp.__version__, 'ai_agents_launched': 0,
              'independent_mathematical_reviews': 0,
              'full_repository_ci': False,
              'scope': 'Finite exact controls only; universal claims reside in result.md.'}
    Path(__file__).with_name('checks.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))
