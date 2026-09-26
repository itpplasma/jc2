#!/usr/bin/env python3
"""Exact controls for source-preserving-descent, not a topology proof.

Python >=3.10 and SymPy. No network, repository mutation, or hidden state.
The group oracle uses permutation closure, independently of the support
formula used by the manuscript. All combinatorial fixtures are controls,
not algebraic Keller realizations.
"""
from __future__ import annotations
from itertools import permutations, product
import json
from pathlib import Path
import sympy as sp


def compose(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a: tuple[int, ...]) -> tuple[int, ...]:
    ans = [0] * len(a)
    for i, j in enumerate(a):
        ans[j] = i
    return tuple(ans)


def cycle(n: int, labels: list[int]) -> tuple[int, ...]:
    p = list(range(n))
    for i, j in zip(labels, labels[1:] + labels[:1]):
        p[i] = j
    return tuple(p)


def closure(gens: list[tuple[int, ...]], n: int) -> set[tuple[int, ...]]:
    ident = tuple(range(n))
    seen = {ident}
    todo = [ident]
    while todo:
        x = todo.pop()
        for g in gens:
            y = compose(x, g)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def normal_closure(a: tuple[int, ...], group: set[tuple[int, ...]]) -> set[tuple[int, ...]]:
    return closure([compose(compose(g, a), inverse(g)) for g in group], len(a))


def support(group: set[tuple[int, ...]]) -> set[int]:
    n = len(next(iter(group)))
    return {i for i in range(n) if any(g[i] != i for g in group)}


def orbits(group: set[tuple[int, ...]]) -> list[set[int]]:
    n = len(next(iter(group)))
    remaining = set(range(n))
    out = []
    while remaining:
        i = min(remaining)
        o = {g[i] for g in group}
        remaining -= o
        out.append(o)
    return out


def check_saturation_orders() -> int:
    count = 0
    for u in range(7):
        for order in permutations(range(u)):
            filled: set[int] = set()
            for j in order:
                old = u - len(filled)
                filled.add(j)
                assert u - len(filled) == old - 1
                # Formal invariants of the theorem; not a Picard computation.
                euler, picard_rank = 1 + len(filled), len(filled)
                assert euler - picard_rank == 1
            assert filled == set(range(u))
            assert filled | set(range(u)) == filled  # idempotence
            count += 1
    return count


def check_branch_factors() -> int:
    count = 0
    # One S3 singular-branch factor, a cyclic smooth-branch factor,
    # and fixed etale points. Actual group closure is the oracle.
    for smooth_length in range(2, 6):
        for fixed in range(4):
            n = 3 + smooth_length + fixed
            a = cycle(n, [0, 1])
            a2 = cycle(n, [1, 2])
            b = cycle(n, list(range(3, 3 + smooth_length)))
            group = closure([a, a2, b], n)
            ha, hb = normal_closure(a, group), normal_closure(b, group)
            sa, sb = support(ha), support(hb)
            assert not sa & sb
            assert len(group) == len(ha) * len(hb)
            assert all(compose(g, h) == compose(h, g) for g in ha for h in hb)
            singleton_count = sum(len(o) == 1 for o in orbits(group))
            assert singleton_count == n - len(sa) - len(sb) == fixed
            # Extra local deficit for the S3 factor, but none for smooth beta.
            assert len(sa) - len(support({a})) == 1
            assert len(sb) - len(support({b})) == 0
            count += 1
    # Overlapping ramification mutation: C2 x C2 acts regularly on four sheets.
    a = (1, 0, 3, 2)
    b = (2, 3, 0, 1)
    group = closure([a, b], 4)
    ha, hb = normal_closure(a, group), normal_closure(b, group)
    assert support(ha) & support(hb) == set(range(4))
    assert sum(len(o) == 1 for o in orbits(group)) == 0
    assert 4 - len(support(ha)) - len(support(hb)) == -4  # wrong formula caught
    return count


def check_finite_set_consumer() -> tuple[int, int]:
    total, positive = 0, 0
    for d in range(6):
        full = (1 << d) - 1
        for k in range(1, 5 if d <= 4 else 4):
            for masks in product(range(1 << d), repeat=k):
                inter = full
                deficits = 0
                for t in masks:
                    inter &= t
                    deficits += d - t.bit_count()
                chi = d - deficits
                assert inter.bit_count() >= chi
                if chi > 0:
                    u = chi - 1
                    assert inter.bit_count() >= 1 + u
                    positive += 1
                total += 1
    # Same-frame mutation: two different singleton retained sets do not align.
    a, b = (1, 0, 2), (0, 2, 1)
    assert len(closure([a, b], 3)) == 6
    conj = (2, 1, 0)
    aligned_b = compose(compose(conj, b), inverse(conj))
    assert aligned_b == a
    assert len(closure([a, aligned_b], 3)) == 2
    return total, positive


def check_euler() -> int:
    mu, d, bp, delta = sp.symbols('mu d bp delta', integer=True)
    # One point contribution with b branches: nontrivial local support
    # sum = b*(mu-d)+Delta. Check cancellation independently.
    node_contribution = mu * (bp - 1) - d * bp + mu - bp*(mu-d) - delta
    assert sp.expand(node_contribution) == -delta
    count = 0
    for d0 in range(1, 10):
        for e0 in range(1, 5):
            m = d0 + e0
            for branch_numbers in product(range(1, 5), repeat=3):
                for costs in product(range(3), repeat=3):
                    counts = [m-b*e0-c for b, c in zip(branch_numbers, costs)]
                    if min(counts) < 0:
                        continue
                    direct = m*sum(b-1 for b in branch_numbers)
                    direct += d0*(1-sum(branch_numbers)) + sum(counts)
                    assert direct == d0-sum(costs)
                    count += 1
    return count


def check_polynomials() -> dict[str, str]:
    z, w, v, t, s = sp.symbols('z w v t s')
    # Finite fold-cusp map: smooth etale locus has chi=0, not 1.
    outputs = sp.Matrix([w, z**3+w*z])
    jac = sp.factor(outputs.jacobian([z, w]).det())
    assert jac == -w-3*z**2
    assert sp.expand((4*w**3+27*v**2).subs({w:-3*t**2, v:-2*t**3})) == 0
    # (x^2,y^2): intersecting critical components, not the required boundary.
    assert sp.det(sp.Matrix([z**2,w**2]).jacobian([z,w])) == 4*z*w
    # Recompute the C293 polynomial fixture without importing its checker.
    p, q = t**4+4*t, t**6+6*t**3+6*t**2
    pp, qq = p.subs(t,s), q.subs(t,s)
    dp = sp.div(p-pp, t-s, t)[0]
    dq = sp.div(q-qq, t-s, t)[0]
    resultant = sp.factor(sp.resultant(dp, dq, s))
    expected_R = 3*t**6-6*t**5+8*t**4+20*t**3-12*t**2-4*t+92
    assert sp.expand(resultant-8*(t+1)**2*expected_R) == 0
    assert sp.gcd(expected_R, sp.diff(expected_R,t)) == 1
    assert expected_R.subs(t,-1) != 0
    assert sp.gcd(expected_R, sp.diff(p,t)) == 1
    assert sp.monic(sp.gcd(sp.diff(p,t),sp.diff(q,t)),t) == t+1
    cusp_det = sp.diff(p,t,2)*sp.diff(q,t,3)-sp.diff(q,t,2)*sp.diff(p,t,3)
    assert cusp_det.subs(t,-1) == -864
    assert (p.subs(t,-1),q.subs(t,-1)) == (-3,1)
    return {'fold_cusp_jacobian': str(jac), 'C293_resultant': str(resultant)}


def main() -> None:
    report: dict[str, object] = {}
    report['filling_orders'] = check_saturation_orders()
    report['branch_factor_group_fixtures'] = check_branch_factors()
    total, positive = check_finite_set_consumer()
    report['set_families'] = total
    report['positive_euler_set_families'] = positive
    report['nonnegative_euler_stratifications'] = check_euler()
    report['polynomial_controls'] = check_polynomials()
    report['mutations_rejected'] = [
        'overlapping ramification supports',
        'generation retained after independent rewhiskering',
        'fold-cusp etale locus treated as Euler-one plane'
    ]
    # Mutation on chi, derived from the actual S3 cusp action.
    meridian = (1, 0, 2)
    cusp_group = closure([meridian, (0, 2, 1)], 3)
    generic_fixed = 3 - len(support({meridian}))
    local_fixed = sum(len(o) == 1 for o in orbits(cusp_group))
    deficit = len(support(cusp_group)) - len(support({meridian}))
    computed_chi = generic_fixed - deficit
    assert computed_chi == local_fixed == 0
    assert not (local_fixed >= computed_chi + 1)
    print(json.dumps(report, indent=2, sort_keys=True))
    print('PASS exact controls; NOT an independent topology/source review.')


if __name__ == '__main__':
    main()
