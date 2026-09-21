#!/usr/bin/env python3
"""Exact finite controls, not a geometric proof or a source-realization test."""
from __future__ import annotations

import itertools
import json
import math
import random
import sys
from fractions import Fraction as Q


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def capacity(mu: int, missing: tuple[int, ...], branches: tuple[tuple[int, ...], ...],
             intrinsic: frozenset[int]):
    require(type(mu) is int and mu >= 1, 'invalid degree')
    require(bool(missing) and all(type(m) is int and 0 <= m <= mu for m in missing),
            'invalid missing degrees')
    require(all(len(row) == len(missing) and sum(row) >= 1 and
                all(type(b) is int and b >= 0 for b in row) for row in branches),
            'invalid analytic branch matrix')
    require(all(type(p) is int and 0 <= p < len(branches) for p in intrinsic),
            'invalid intrinsic set')
    total = mu - 1 - sum(missing)
    caps = tuple(mu - sum(b*m for b, m in zip(row, missing)) for row in branches)
    feasible = total >= 0 and all(a >= 0 for a in caps) and total <= sum(caps[p] for p in intrinsic)
    if not feasible:
        return total, caps, None
    rest = total
    delta = [0]*len(branches)
    for p in sorted(intrinsic):
        delta[p] = min(caps[p], rest)
        rest -= delta[p]
    assert rest == 0
    return total, caps, tuple(delta)


def exhaustive_allocation(total, caps, intrinsic):
    if total < 0 or any(a < 0 for a in caps):
        return False
    slots = sorted(intrinsic)
    return any(sum(ds) == total for ds in itertools.product(*(range(caps[p]+1) for p in slots)))


def determinant(matrix):
    """Integer Bareiss elimination with row pivoting; no float arithmetic."""
    n = len(matrix)
    require(all(len(r) == n for r in matrix), 'nonsquare matrix')
    if n == 0:
        return 1
    a = [list(r) for r in matrix]
    sign, denominator = 1, 1
    for k in range(n-1):
        pivot = next((j for j in range(k, n) if a[j][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        p = a[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                numerator = a[i][j]*p - a[i][k]*a[k][j]
                assert numerator % denominator == 0
                a[i][j] = numerator // denominator
            a[i][k] = 0
        denominator = p
    return sign*a[-1][-1]


def determinant_by_permutations(a):
    out = 0
    for p in itertools.permutations(range(len(a))):
        inversions = sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))
        out += (-1 if inversions % 2 else 1)*math.prod(a[i][p[i]] for i in range(len(a)))
    return out


def filling_matrix(cones, epsilon, shifts, fillings):
    require(epsilon in (-1, 1), 'invalid common boundary orientation')
    require(len(shifts) == len(fillings) and len(fillings) > 0, 'boundary mismatch')
    require(all(A >= 2 and math.gcd(A, beta) == 1 for A, beta in cones), 'nonprimitive cone')
    require(all(a > 0 and math.gcd(a, alpha) == 1 for a, alpha in fillings), 'nonprimitive slope')
    t, b = len(cones), len(fillings)
    n = t+b+1
    rows = []
    for i, (A, beta) in enumerate(cones):
        row = [0]*n; row[i] = A; row[-1] = beta; rows.append(row)
    for j, ((a, alpha), v) in enumerate(zip(fillings, shifts)):
        row = [0]*n; row[t+j] = epsilon*a; row[-1] = a*v-alpha; rows.append(row)
    rows.append([1]*(n-1)+[0])
    kappa = epsilon*sum((Q(beta, A) for A, beta in cones), Q(0))+sum(shifts)
    scalar = math.prod(A for A, _ in cones)*math.prod(a for a, _ in fillings)
    scalar *= kappa-sum((Q(alpha, a) for a, alpha in fillings), Q(0))
    return rows, scalar, kappa


def cycles(p):
    require(sorted(p) == list(range(len(p))), 'malformed permutation')
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen:
            continue
        cycle, j = [], i
        while j not in seen:
            seen.add(j); cycle.append(j); j = p[j]
        out.append(tuple(cycle))
    return out


def transitive(*generators):
    n = len(generators[0]); seen = {0}; todo = [0]
    while todo:
        i = todo.pop()
        for g in generators:
            if g[i] not in seen:
                seen.add(g[i]); todo.append(g[i])
    return len(seen) == n


def main():
    rng = random.Random(20260921)
    counts = dict(capacity_relaxations=0, feasible_relaxations=0,
                  concentration_controls=0, general_determinants=0,
                  determinant_oracle_controls=0, canonical_euler_ledgers=0,
                  original_two_cone_exclusions=0, section_mutations=0,
                  retained_loss_models=0, curve_RH_ledgers=0)
    for _ in range(5000):
        mu = rng.randrange(1, 10); k = rng.randrange(1, 4); s = rng.randrange(0, 4)
        missing = tuple(rng.randrange(mu+1) for _ in range(k))
        branches = tuple(tuple(rng.randrange(3) for _ in range(k)) for _ in range(s))
        if any(sum(r) == 0 for r in branches):
            continue
        intrinsic = frozenset(p for p in range(s) if rng.randrange(2))
        total, caps, witness = capacity(mu, missing, branches, intrinsic)
        assert (witness is not None) == exhaustive_allocation(total, caps, intrinsic)
        counts['capacity_relaxations'] += 1
        if witness is not None:
            counts['feasible_relaxations'] += 1
            assert sum(witness) == total
            assert all(0 <= d <= a for d, a in zip(witness, caps))
            assert all(witness[p] == 0 for p in range(s) if p not in intrinsic)
        if intrinsic:
            rhs = sum((sum(branches[p][i] for p in intrinsic)-1)*missing[i] for i in range(k))-1
            assert (total <= sum(caps[p] for p in intrinsic)) == ((len(intrinsic)-1)*mu >= rhs)
    for mu in range(3, 61):
        for m in range(2, mu):
            for b in range(2, 8):
                assert capacity(mu, (m,), ((b,),), frozenset({0}))[2] is None
                counts['concentration_controls'] += 1
    # The exceptional numerical degree-two row is NOT a proof against purity.
    assert capacity(2, (1,), ((2,),), frozenset({0}))[2] == (0,)
    assert capacity(5, (2,), ((2,), (1,)), frozenset({1}))[2] == (0, 2)
    assert capacity(6, (2,), ((2,), (2,)), frozenset({0, 1}))[2] is not None
    for _ in range(3000):
        cones = []
        for _ in range(rng.randrange(4)):
            A = rng.randrange(2, 10)
            beta = rng.choice([z for z in range(-A, A+1) if math.gcd(z, A) == 1])
            cones.append((A, beta))
        b = rng.randrange(1, 5); eps = rng.choice([-1, 1])
        shifts = [rng.randrange(-3, 4) for _ in range(b)]
        fillings = []
        for _ in range(b):
            a = rng.randrange(1, 8)
            alpha = rng.choice([z for z in range(-7, 8) if math.gcd(z, a) == 1])
            fillings.append((a, alpha))
        matrix, scalar, _ = filling_matrix(cones, eps, shifts, fillings)
        assert scalar.denominator == 1 and abs(determinant(matrix)) == abs(scalar)
        counts['general_determinants'] += 1
        if len(matrix) <= 5 and counts['determinant_oracle_controls'] < 250:
            assert determinant(matrix) == determinant_by_permutations(matrix)
            counts['determinant_oracle_controls'] += 1
        # Change two boundary sections oppositely: shifts and cap h-terms move together.
        if b >= 2:
            v = shifts[:]; v[0] += 1; v[1] -= 1
            assert filling_matrix(cones, eps, v, fillings)[1] == scalar
            counts['section_mutations'] += 1
    for _ in range(12000):
        p = rng.randrange(2, 12); q = rng.randrange(p+1, 18)
        if math.gcd(p, q) != 1:
            continue
        s = p+q; c = rng.randrange(1, 4); g = rng.randrange(2)
        A = [rng.choice([d for d in range(2, p*q+1) if p % d == 0 or q % d == 0])
             for _ in range(rng.randrange(3))]
        caps = []
        for _ in range(c):
            alpha = rng.randrange(1, 5); value = alpha*s-1
            e = rng.choice([d for d in range(1, value+1) if value % d == 0])
            caps.append((e, value//e, alpha))
        E = sum(e for e, _, _ in caps)
        cone_defect = sum((1-Q(1, a) for a in A), Q(0))
        mu = (E+2-2*g-c-cone_defect)/Q(s, p*q)
        if mu.denominator != 1 or mu <= E:
            continue
        lhs = mu/Q(p*q)-sum((Q(alpha, a) for _, a, alpha in caps), Q(0))
        rhs = (2-2*g-c-cone_defect-sum((Q(1, a) for _, a, _ in caps), Q(0)))/s
        assert lhs == rhs
        counts['canonical_euler_ledgers'] += 1
    for p in range(2, 21):
        for q in range(p+1, 26):
            if math.gcd(p, q) != 1:
                continue
            for c in range(1, 11):
                assert c*p*q > p+q
                assert p+q != 2*c*p*q-p-q
                counts['original_two_cone_exclusions'] += 1
    x = (1,2,0,4,5,3,7,8,6,9)
    y = (5,9,8,0,3,4,2,6,7,1)
    xy = tuple(x[y[j]] for j in range(10))
    assert transitive(x,y)
    assert sorted(map(len, cycles(x))) == [1,3,3,3]
    assert sorted(map(len, cycles(y))) == [2,4,4]
    assert sorted(map(len, cycles(xy))) == [1,1,1,1,6]
    A = [3//len(c) for c in cycles(x) if len(c) < 3]
    A += [4//len(c) for c in cycles(y) if len(c) < 4]
    assert sorted(A) == [2,3]
    b = len(cycles(xy)); assert Q(2-b)-sum(1-Q(1,a) for a in A) == 10*(Q(1,3)+Q(1,4)-1)
    assert 6 == 1*(3+4)-1 and 6*abs(Q(10,12)-1) == 1
    # epsilon=-1, sum beta/A=1/6, sum shifts=1 => kappa=5/6.
    matrix, scalar, kappa = filling_matrix([(3,-1),(2,1)], -1, [0,0,0,0,1],
                                          [(1,0)]*4+[(1,1)])
    assert kappa == Q(5,6) and abs(determinant(matrix)) == abs(scalar) == 1
    assert 10-2*6 < 0  # finite collision capacity rejects this source application
    for _ in range(3000):
        branch_count = rng.randrange(1, 6); n_source = rng.randrange(5)
        local = [(rng.randrange(branch_count), rng.randrange(1, 8))
                 for _ in range(rng.randrange(1, 6))]
        local = [(owner, size, rng.randrange(size)) for owner, size in local]
        mu_local = n_source+sum(size for _, size, _ in local)
        retained = [n_source+sum(r if owner == j else size for owner, size, r in local)
                    for j in range(branch_count)]
        delta = sum(r for _, _, r in local)
        loss = sum(d-n_source for d in retained)
        assert loss == delta+(branch_count-1)*(mu_local-n_source)
        counts['retained_loss_models'] += 1
    for _ in range(1000):
        curve_count = rng.randrange(1, 6)
        degrees = [rng.randrange(1, 8) for _ in range(curve_count)]
        genera = [0 if f == 1 else rng.randrange(4) for f in degrees]
        ramification = [2*f+2*g-2 for f, g in zip(degrees, genera)]
        punctures = [rng.randrange(1, r+2) if r else rng.randrange(4)
                     for r in ramification]
        loss = sum(r+q for r, q in zip(ramification, punctures))
        chi = sum(2-2*g-f-q for f, g, q in zip(degrees, genera, punctures))
        assert chi == sum(degrees)-loss
        assert loss-sum(punctures) == 2*sum(degrees)+2*sum(genera)-2*curve_count
        counts['curve_RH_ledgers'] += 1
    # t+1/t: two simple poles, two simple finite ramification points.
    assert 4-2 == 2*2-2*1 and 2-4 == 2-2-2
    bad = [lambda: capacity(0,(1,),((1,),),frozenset()),
           lambda: capacity(3,(4,),((1,),),frozenset()),
           lambda: capacity(3,(1,),((1,2),),frozenset()),
           lambda: capacity(3,(1,),((1,),),frozenset({2})),
           lambda: cycles((0,0)),
           lambda: filling_matrix([(4,2)],1,[0],[(1,0)]),
           lambda: filling_matrix([],1,[0],[(2,2)]),
           lambda: filling_matrix([],0,[0],[(1,0)])]
    for f in bad:
        try:
            f()
        except ValueError:
            pass
        else:
            raise AssertionError('mutation was accepted')
    report = {'python': sys.version.split()[0], 'counts': counts,
              'invalid_inputs_rejected':len(bad),
              'degree_10_exterior_control': {'degree':10,'boundary_cycles':[1,1,1,1,6],
                  'existing_cones':[2,3], 'canonical_missing_data':{'e':6,'a':1,'alpha':1},
                  'filling_determinant_abs':1, 'finite_collision_capacity':-2,
                  'global_Keller_source_constructed':False},
              'two_pole_curve_control':{'degree':2,'simple_infinity_places':2,
                  'finite_deleted_points':2,'weighted_loss':4,'Euler':-2,
                  'plane_source':False},
              'nonclaims':['No independent mathematical review', 'No source-realization certificate',
                           'No universal JC2 proof', 'No repository-wide gate or Lean run']}
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
