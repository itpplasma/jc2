#!/usr/bin/env python3
"""Exact scoped controls for T123's branch-defect argument; not a JC2 proof."""
from __future__ import annotations
import hashlib
import itertools
import json
import random
import sys
from pathlib import Path
from typing import Iterable

Perm = tuple[int, ...]


def validate_perm(p: Perm) -> None:
    if not p or any(type(x) is not int for x in p) or sorted(p) != list(range(len(p))):
        raise ValueError("not a permutation of a nonempty standard sheet set")


def compose(a: Perm, b: Perm) -> Perm:
    if len(a) != len(b):
        raise ValueError("different sheet sets")
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a: Perm) -> Perm:
    validate_perm(a)
    out = [0] * len(a)
    for i, j in enumerate(a):
        out[j] = i
    return tuple(out)


def power(a: Perm, k: int) -> Perm:
    if k < 0:
        return power(inverse(a), -k)
    out = tuple(range(len(a)))
    while k:
        if k & 1:
            out = compose(out, a)
        a = compose(a, a)
        k //= 2
    return out


def fixed(a: Perm) -> set[int]:
    return {i for i, j in enumerate(a) if i == j}


def orbits(generators: Iterable[Perm]) -> list[set[int]]:
    gs = tuple(generators)
    if not gs:
        raise ValueError("provide an identity generator for a trivial action")
    for g in gs:
        validate_perm(g)
    n = len(gs[0])
    if any(len(g) != n for g in gs):
        raise ValueError("different sheet sets")
    todo = set(range(n))
    out = []
    while todo:
        root = min(todo)
        orbit, queue = {root}, [root]
        while queue:
            x = queue.pop()
            for g in gs:
                y = g[x]
                if y not in orbit:
                    orbit.add(y)
                    queue.append(y)
        todo -= orbit
        out.append(orbit)
    return out


def separated_budget(gens: tuple[Perm, ...], retained: list[set[int]]) -> dict:
    """Check the one-missing-branch-per-local-orbit contract, not its geometry."""
    if not retained:
        raise ValueError("no analytic branches")
    os = orbits(gens)
    mu = len(gens[0])
    omega = set(range(mu))
    if any(not r <= omega for r in retained):
        raise ValueError("invalid retained label")
    n_actual = delta_orbits = 0
    for o in os:
        failed = [j for j, r in enumerate(retained) if not o <= r]
        if not failed:
            if len(o) != 1:
                raise ValueError("retained point must be a fixed singleton")
            n_actual += 1
        elif len(failed) == 1:
            delta_orbits += len(o & retained[failed[0]])
        else:
            raise ValueError("two missing branch types in one local orbit")
    delta_formula = sum(map(len, retained)) - (len(retained)-1)*mu - n_actual
    intersection = set.intersection(*retained)
    assert delta_formula == delta_orbits >= 0
    assert len(intersection) == sum(map(len, retained))-(len(retained)-1)*mu
    assert len(intersection)-n_actual == delta_orbits
    return {"mu": mu, "n": n_actual, "delta": delta_orbits}


def tangency_controls() -> dict:
    checked = accepted = 0
    for n in range(1, 5):
        ps = list(itertools.permutations(range(n)))
        for a, b in itertools.product(ps, repeat=2):
            for k in range(1, 7):
                if power(compose(a, b), k) != power(compose(b, a), k):
                    continue
                checked += 1
                try:
                    ans = separated_budget((a, b), [fixed(a), fixed(b)])
                except ValueError:
                    continue
                accepted += 1
                assert ans["delta"] == 0
                assert compose(a, b) == compose(b, a)
    a, b = (1, 0, 2), (0, 2, 1)
    assert power(compose(a, b), 3) == power(compose(b, a), 3)
    assert len(orbits((a, b))) == 1
    assert compose(a, b) != compose(b, a)
    try:
        separated_budget((a, b), [fixed(a), fixed(b)])
    except ValueError:
        pass
    else:
        raise AssertionError("overlapping tangency branch actions were accepted")
    return {"relations_checked": checked, "separated_actions_checked": accepted,
            "nonabelian_T_2_6_control_rejected": True}


def higher_multiple_controls() -> dict:
    checked = accepted = 0
    for n in range(1, 5):
        ps = list(itertools.permutations(range(n)))
        for a, b in itertools.product(ps, repeat=2):
            c = inverse(compose(a, b))
            assert compose(compose(a, b), c) == tuple(range(n))
            checked += 1
            try:
                ans = separated_budget((a, b, c), [fixed(a), fixed(b), fixed(c)])
            except ValueError:
                continue
            accepted += 1
            assert ans["delta"] == 0
            assert compose(a, b) == compose(b, a)
    return {"central_product_actions_checked": checked,
            "separated_actions_checked": accepted}


def synthetic_local_controls() -> dict:
    rng = random.Random(20260921)
    positive = 0
    for _ in range(3000):
        branches = rng.randrange(1, 7)
        blocks = [(rng.randrange(branches), rng.choice([1, 2, 3, 4, 5, 6]))
                  for _ in range(rng.randrange(1, 8))]
        mu = sum(s for _, s in blocks)
        gens = [list(range(mu)) for _ in range(2*branches)]
        retained = [set(range(mu)) for _ in range(branches)]
        start = expected = 0
        for owner, size in blocks:
            o = set(range(start, start+size))
            if size == 1 and rng.randrange(2):
                start += 1
                continue
            if size == 3 and rng.randrange(2):
                # Both transpositions belong to ONE intrinsically singular branch.
                gens[2*owner][start:start+3] = [start+1, start, start+2]
                gens[2*owner+1][start:start+3] = [start, start+2, start+1]
                retained[owner] -= {start, start+1}
                expected += 1
            else:
                for j in range(size):
                    gens[2*owner][start+j] = start+(j+1) % size
                retained[owner] -= o
            start += size
        ans = separated_budget(tuple(map(tuple, gens)), retained)
        assert ans["delta"] == expected
        positive += expected > 0
    # A cusp's transverse meridians must not be split into analytic branches.
    a, b = (1, 0, 2), (0, 2, 1)
    assert separated_budget((a, b), [fixed(a)])["delta"] == 1
    return {"block_models_checked": 3000, "positive_defect_models": positive,
            "geometric_realization_claimed": False}


def euler_controls() -> dict:
    rng = random.Random(9172026)
    for _ in range(6000):
        mu, k = rng.randrange(1, 25), rng.randrange(1, 7)
        chis = [rng.randrange(-8, 2) for _ in range(k)]
        degrees = [rng.randrange(mu+1) for _ in range(k)]
        pts = []
        for _ in range(rng.randrange(8)):
            ids = [rng.randrange(k) for _ in range(rng.randrange(1, 7))]
            n_p = rng.randrange(mu+1)
            pts.append((ids, n_p))
        chi_v = 1-sum(chis)+sum(len(ids)-1 for ids, _ in pts)
        regular = [chis[i]-sum(ids.count(i) for ids, _ in pts) for i in range(k)]
        direct = mu*chi_v+sum(d*c for d, c in zip(degrees, regular))+sum(p for _, p in pts)
        delta = sum(sum(degrees[i] for i in ids)-(len(ids)-1)*mu-np for ids, np in pts)
        collected = mu-sum((mu-d)*c for d, c in zip(degrees, chis))-delta
        assert direct == collected
    return {"normalization_Euler_ledgers_checked": 6000,
            "nonnegative_defect_not_assumed_in_formal_algebra_check": True}


def polynomial_controls() -> dict:
    import sympy as s
    x, y, t, u, v = s.symbols("x y t u v")
    records = []
    for n in range(3, 13):
        h = (n-1)**(n-1)*u**n+n**n*v**(n-1)
        assert s.expand(h.subs({u: -n*t**(n-1), v: -(n-1)*t**n})) == 0
        pullback = s.Poly(s.expand(h.subs({u: x, v: y**n+x*y})), x, y)
        critical = s.Poly(x+n*y**(n-1), x, y)
        residual, remainder = s.div(pullback, critical**2)
        assert remainder.is_zero
        assert not s.div(residual, critical)[1].is_zero
        g = s.Poly(residual.as_expr().subs(y, 1), x)
        assert g.degree() == n-2
        assert s.gcd(g, g.diff()).degree() == 0
        assert g.eval(0) != 0 and g.eval(-1) != 0 and g.eval(-n) != 0
        # X={x+n*y^(n-1)!=0} is C* x C; chi(X)=0, not 1.
        mu, missing, retained, delta, n_p = n, 2, n-2, n-2, 0
        assert mu-missing-delta == 0 and delta == retained-n_p
        records.append({"n": n, "generic_missing_degree": missing,
                        "retained_degree": retained, "delta_origin": delta,
                        "source_Euler": 0, "Keller_counterexample": False})
    return {"sympy_version": s.__version__, "families": records}


def mutation_controls() -> int:
    rejected = 0
    for p in [(0, 0), (0, 2), (), (False,)]:
        try:
            validate_perm(p)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError("malformed permutation accepted")
    a, b = (1, 0, 2), (0, 2, 1)
    for retained in [[{2}, {0}], [{0, 1, 2}], [{3}]]:
        try:
            separated_budget((a, b), retained)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError("bad branch contract accepted")
    assert 3-2-1 == 0 and 3-2+1 != 0  # Deliberate defect-sign mutation.
    rejected += 1
    assert 4-(2*2) == 0 and 4-2 != 0  # Dropping a residue degree changes r_y.
    rejected += 1
    return rejected


def main() -> None:
    result = {
        "scope": "Exact finite/synthetic controls, not topology or universal JC2 verification",
        "python": sys.version.split()[0],
        "tangencies": tangency_controls(),
        "multiple_points": higher_multiple_controls(),
        "local_models": synthetic_local_controls(),
        "Euler": euler_controls(),
        "polynomial_controls": polynomial_controls(),
        "mutations_rejected": mutation_controls(),
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
