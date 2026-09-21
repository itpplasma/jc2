#!/usr/bin/env python3
"""Exact finite controls, not a numerical proof of the all-degree topology.

Run: python check_real_chamber_tree.py --output checks.json
Dependencies: Python >=3.10 and SymPy.  All arithmetic is exact.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import platform
import random
from pathlib import Path
import sympy as sp

Perm = tuple[int, ...]
Word = tuple[int, ...]

def compose(p: Perm, q: Perm) -> Perm:
    return tuple(p[q[i]] for i in range(len(p)))

def inverse(p: Perm) -> Perm:
    return tuple(p.index(i) for i in range(len(p)))

def cycle(n: int, *cycles: tuple[int, ...]) -> Perm:
    p = list(range(n))
    for c in cycles:
        for a, b in zip(c, c[1:] + c[:1]):
            p[a - 1] = b - 1
    return tuple(p)

def generated(gens: list[Perm], n: int) -> set[Perm]:
    identity = tuple(range(n))
    seen, todo = {identity}, [identity]
    while todo:
        a = todo.pop()
        for b in gens:
            c = compose(a, b)
            if c not in seen:
                seen.add(c)
                todo.append(c)
    return seen

def conjugate(g: Perm, h: Perm) -> Perm:
    return compose(compose(g, h), inverse(g))

def act(g: Perm, subset: frozenset[int]) -> frozenset[int]:
    return frozenset(g[i] for i in subset)

def reduce_word(w: Word) -> Word:
    out: list[int] = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)

def inv_word(w: Word) -> Word:
    return tuple(-a for a in reversed(w))

def subst(auto: tuple[Word, ...], w: Word) -> Word:
    out: Word = ()
    for a in w:
        out += auto[a - 1] if a > 0 else inv_word(auto[-a - 1])
    return reduce_word(out)

def auto_comp(a: tuple[Word, ...], b: tuple[Word, ...]) -> tuple[Word, ...]:
    return tuple(subst(a, w) for w in b)

def sigma(n: int, i: int, sign: int = 1) -> tuple[Word, ...]:
    out = [(j,) for j in range(1, n + 1)]
    if sign == 1:
        out[i - 1], out[i] = (i, i + 1, -i), (i,)
    else:
        out[i - 1], out[i] = (i + 1,), (-(i + 1), i, i + 1)
    return tuple(out)

def evaluate(gens: list[Perm], w: Word) -> Perm:
    p = tuple(range(len(gens[0])))
    for a in w:
        p = compose(p, gens[a - 1] if a > 0 else inverse(gens[-a - 1]))
    return p

def node_control() -> dict:
    s1, s2, s2i = sigma(4, 1), sigma(4, 2), sigma(4, 2, -1)
    W, Wi = auto_comp(s2, s2), auto_comp(s2i, s2i)
    beta = auto_comp(auto_comp(W, s1), Wi)
    beta2 = auto_comp(beta, beta)
    generators = [cycle(5, (1, 2)), cycle(5, (3, 4)),
                  cycle(5, (4, 5)), cycle(5, (2, 3))]
    assert all(evaluate(generators, w) == g for w, g in zip(beta2, generators))
    old = generated([generators[i] for i in (0, 1, 3)], 5)
    new = generated([evaluate(generators, beta[i]) for i in (0, 1, 3)], 5)
    whole = generated(generators, 5)
    assert (len(old), len(new), len(whole)) == (24, 12, 120)
    assert any(p[4] != 4 for p in new) and all(p[4] == 4 for p in old)
    # The locally based node meridians have disjoint moving supports.
    a, b = evaluate(generators, W[0]), evaluate(generators, W[1])
    assert compose(a, b) == compose(b, a)
    Ra = frozenset(i for i in range(5) if a[i] == i)
    Rb = frozenset(i for i in range(5) if b[i] == i)
    assert len(Ra) == len(Rb) == 3 and len(Ra & Rb) == 1
    assert Ra | Rb == frozenset(range(5))
    # Removing the winding changes the asserted subgroup obstruction.
    unwound = generated([evaluate(generators, s1[i]) for i in (0, 1, 3)], 5)
    assert unwound == old
    return {"seed_order": len(old), "transported_order": len(new),
            "global_order": len(whole), "node_relators_checked": 4,
            "local_retained_counts": [len(Ra), len(Rb), len(Ra & Rb)],
            "beta_words": beta, "beta_square_words": beta2}

def tree_checks() -> dict:
    rng = random.Random(20260921)
    cases = 0
    for n in (3, 4):
        permutations = list(itertools.permutations(range(n)))
        identity = tuple(range(n))
        for _ in range(150):
            vertices = rng.randrange(2, 7)
            R = [frozenset(rng.sample(range(n), rng.randrange(1, n + 1)))]
            gauges = [identity]
            original: list[Perm] = []
            aligned: list[Perm] = []
            for v in range(1, vertices):
                parent = rng.randrange(v)
                edge = rng.sample(permutations, rng.randrange(1, 4))
                K = generated(edge, n)
                gamma = rng.choice(sorted(K))
                R.append(act(gamma, R[parent]))
                gauges.append(compose(gauges[parent], inverse(gamma)))
                transformed = [conjugate(gauges[parent], h) for h in edge]
                assert act(gauges[v], R[v]) == R[0]
                original += edge
                aligned += transformed
                # A fresh child gauge belongs to the groups already inserted.
                assert gauges[v] in generated(aligned, n)
                assert generated(original, n) == generated(aligned, n)
            cases += 1
    capacity = 0
    for d in range(1, 6):
        subsets = [frozenset(j for j in range(d) if mask & (1 << j))
                   for mask in range(1 << d)]
        for k in range(1, 4):
            for Ts in itertools.product(subsets, repeat=k):
                if sum(map(len, Ts)) == (k - 1) * d + 1:
                    assert set.intersection(*(set(T) for T in Ts))
                    capacity += 1
    # Budget mutation: replacing +1 by +0 admits disjoint fixed tests.
    assert len({0}) + len({1}) == (2 - 1) * 2
    assert not ({0} & {1})
    # Independent rewhiskering mutation: old C/285 obstruction persists.
    a, b, g = cycle(3, (1, 2)), cycle(3, (2, 3)), cycle(3, (1, 3))
    assert len(generated([a, b], 3)) == 6
    assert len(generated([a, conjugate(g, b)], 3)) == 2
    assert g not in generated([a], 3)
    return {"random_exact_trees": cases, "Euler_budget_configurations": capacity}

def calibration() -> dict:
    t, u, z = sp.symbols("t u z")
    p = t**4 - 2*t**2
    q = t**5 + 8*t**3 - 16*t**2 + 3*t
    P = sp.div(p-p.subs(t, u), t-u, t)[0]
    Q = sp.div(q-q.subs(t, u), t-u, t)[0]
    residual = (t**2+6*t+17)*(t**4+8*t**2+3)
    resultant = sp.resultant(P, Q, u)
    assert sp.expand(resultant-(t-1)**6*residual) == 0
    assert sp.gcd(residual, sp.diff(residual, t)) == 1
    assert sp.gcd(sp.diff(p, t), sp.diff(q, t)) == t-1
    assert [residual.subs(t, a) for a in (0, -1, 1)] == [51, 144, 288]
    local = sp.series(q.subs(t, sp.sqrt(1+z)), z, 0, 8).removeO().expand()
    assert [local.coeff(z, j) for j in (1, 3, 5)] == [0, 0, 0]
    assert local.coeff(z, 7) == sp.Rational(1, 64)
    M = sp.Matrix([[sp.binomial(sp.Rational(j, 2), k)
                    for j in range(5)] for k in (1, 3, 5)])
    assert M.rank() == 3
    basis = sp.Matrix.hstack(sp.Matrix([1, 0, 0, 0, 0]),
                            sp.Matrix([0, 0, -2, 0, 1]))
    assert M*basis == sp.zeros(3, 2) and len(M.nullspace()) == 2
    # Explicit exact mutations of the load-bearing data.
    assert sp.expand(resultant-(t-1)**6*(residual+1)) != 0
    assert M[:2, :].rank() == 2  # Dropping the conductor z^5 row admits a false direction.
    assert M*sp.Matrix([0, 0, 1, 0, 0]) != sp.zeros(3, 1)
    altered = sp.series((q+t).subs(t, sp.sqrt(1+z)), z, 0, 2).removeO().expand()
    assert altered.coeff(z, 1) != 0
    assert sp.simplify((sp.chebyshevt(4, t/sp.sqrt(2))-1)/2-p) == 0
    # Recurrence and simple critical-point identities, bounded sanity only.
    for r in range(2, 13):
        T = sp.chebyshevt(r, t)
        assert sp.expand(sp.diff(T, t)-r*sp.chebyshevu(r-1, t)) == 0
        assert sp.degree(sp.gcd(sp.diff(T, t), sp.diff(T, t, 2)), t) == 0
    return {"p": str(p), "q": str(q), "resultant": str(sp.factor(resultant)),
            "bad_type": "A6", "nodes": 3, "canonical_kernel_dimension": 2,
            "local_first_odd_coefficient": "1/64", "critical_residual_values": [51,144,288],
            "Chebyshev_identity_test_degrees": [2,12]}

def endpoint_node() -> dict:
    t, u = sp.symbols("t u")
    p, q = t**3-3*t, t**4+5*t
    P = sp.div(p-p.subs(t, u), t-u, t)[0]
    Q = sp.div(q-q.subs(t, u), t-u, t)[0]
    R = sp.resultant(P, Q, u)
    expected = (t-1)*(t+2)*(t**4-t**3+8*t+1)
    assert sp.expand(R-expected) == 0
    assert sp.gcd(R, sp.diff(R, t)) == 1
    assert sp.gcd(sp.diff(p, t), sp.diff(q, t)) == 1
    assert p.subs(t, 1) == p.subs(t, -2) == -2
    assert q.subs(t, 1) == q.subs(t, -2) == 6
    determinant = (sp.diff(p, t).subs(t, 1)*sp.diff(q, t).subs(t, -2)
                   -sp.diff(q, t).subs(t, 1)*sp.diff(p, t).subs(t, -2))
    assert determinant == -81
    assert sp.degree(sp.gcd(R, sp.diff(p, t)), t) == 1
    return {"p": str(p), "q": str(q), "resultant": str(sp.factor(R)),
            "node_parameters": [1,-2], "tangent_determinant": -81,
            "discarding_critical_nodes_is_invalid": True}

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {"status": "PASS", "python": platform.python_version(),
              "sympy": sp.__version__,
              "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "node_control": node_control(), "tree_controls": tree_checks(),
              "calibration": calibration(), "endpoint_node": endpoint_node(),
              "negative_controls": ["removed winding", "Euler surplus removed",
                 "unrestricted independent rewhiskering", "changed resultant",
                 "dropped conductor row", "spurious canonical direction", "changed cusp jet",
                 "discard projection-critical node"],
              "not_certified": ["ambient isotopy", "all-degree geometric tree",
                                "Keller realization", "universal R1 coverage", "JC2"]}
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text)

if __name__ == "__main__":
    main()
