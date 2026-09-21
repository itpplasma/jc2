#!/usr/bin/env python3
"""Exact regression checks for the support-recovery author packet.

Only Python's standard library is used. These finite checks are NOT a proof
of the universal theorems and are NOT an independent review. Permutations
are tuples, with RIGHT actions for word traversal: x.(g h)=(x.g).h.
"""
from __future__ import annotations
from collections import deque
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib
import json

Perm = tuple[int, ...]
Word = tuple[tuple[str, int], ...]


def require(test: bool, message: str) -> None:
    if not test:
        raise AssertionError(message)


def identity(n: int) -> Perm:
    return tuple(range(n))


def inverse(p: Perm) -> Perm:
    require(sorted(p) == list(range(len(p))), "invalid permutation")
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def multiply(a: Perm, b: Perm) -> Perm:
    """Right-action product a*b; first a, then b."""
    require(len(a) == len(b), "different degrees")
    return tuple(b[a[i]] for i in range(len(a)))


def cycles(n: int, *cs: tuple[int, ...]) -> Perm:
    out = list(range(n))
    used: set[int] = set()
    for c in cs:
        require(len(set(c)) == len(c), "repeated cycle point")
        require(not (used & set(c)), "overlapping cycles")
        require(all(0 <= x < n for x in c), "cycle point out of range")
        used.update(c)
        for x, y in zip(c, c[1:] + c[:1]):
            out[x] = y
    return tuple(out)


def support(p: Perm) -> frozenset[int]:
    return frozenset(i for i, j in enumerate(p) if i != j)


def conjugate(a: Perm, by: Perm) -> Perm:
    return multiply(multiply(inverse(by), a), by)


def image(p: Perm, subset: set[int] | frozenset[int]) -> frozenset[int]:
    return frozenset(p[i] for i in subset)


def orbit(gens: list[Perm], start: int = 0) -> set[int]:
    seen = {start}
    todo = [start]
    while todo:
        x = todo.pop()
        for g in gens:
            y = g[x]
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def subgroup(gens: list[Perm]) -> set[Perm]:
    n = len(gens[0])
    seen = {identity(n)}
    todo = [identity(n)]
    while todo:
        p = todo.pop()
        for g in gens:
            q = multiply(p, g)
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


def relators(handle: int) -> list[Word]:
    a, b = f'a{handle}', f'b{handle}'
    return [
        (('s', 1), (a, 1), ('s', -1), (a, -1)),
        (('s', 1), (b, 1), ('s', -1), (a, -1), (b, -1)),
        (('t', 1), (b, 1), ('t', -1), (b, -1)),
        (('t', 1), (a, 1), ('t', -1), (b, 1), (a, -1)),
    ]


def follow(word: Word, x: int, rho: dict[str, Perm],
           weights: dict[str, tuple[int, ...]] | None = None) -> tuple[int, int]:
    total = 0
    for name, sign in word:
        require(sign in (-1, 1), "invalid exponent")
        if sign == 1:
            if weights is not None:
                total += weights[name][x]
            x = rho[name][x]
        else:
            y = inverse(rho[name])[x]
            if weights is not None:
                total -= weights[name][y]
            x = y
    return x, total


def cycle_length(p: Perm, x: int) -> int:
    y, length = p[x], 1
    while y != x:
        y = p[y]
        length += 1
        require(length <= len(p), "not a permutation orbit")
    return length


def cocycle(rho: dict[str, Perm], handles: int) -> dict[str, tuple[int, ...]]:
    n = len(rho['s'])
    A, B = support(rho['s']), support(rho['t'])
    I, J, K = A & B, A - B, B - A
    out = {
        's': tuple(int(x in I) for x in range(n)),
        't': tuple(int(x in K) for x in range(n)),
    }
    for i in range(handles):
        D = support(rho[f'a{i}'])
        T = D - (A | B)
        out[f'a{i}'] = tuple(int(x in T) - int(x in J) for x in range(n))
        out[f'b{i}'] = tuple(int(x in K) - int(x in J) for x in range(n))
    return out


def check_split_action(rho: dict[str, Perm], handles: int) -> dict:
    n = len(rho['s'])
    weights = cocycle(rho, handles)
    require(len(orbit(list(rho.values()))) == n, "action is not transitive")
    relator_checks = 0
    region_sizes = []
    for i in range(handles):
        a, b = rho[f'a{i}'], rho[f'b{i}']
        require(not (support(rho['s']) & support(multiply(a, rho['s']))),
                "first node supports overlap")
        require(not (support(rho['t']) & support(multiply(inverse(b), rho['t']))),
                "second node supports overlap")
        A, B = support(rho['s']), support(rho['t'])
        D = support(a)
        require(D == support(b), 'handle carriers differ')
        blocks = [A & B, A - B, B - A, D - (A | B)]
        require(len({len(z) for z in blocks}) == 1 and bool(blocks[0]),
                'four regions not equal and nonempty')
        region_sizes.append(len(blocks[0]))
        expected = {'s': (1, 0, 2, 3), 't': (2, 1, 0, 3),
                    f'a{i}': (1, 0, 3, 2), f'b{i}': (2, 3, 0, 1)}
        for name, block_map in expected.items():
            for k in range(4):
                require(image(rho[name], blocks[k]) == blocks[block_map[k]],
                        'four-region action differs from the proof')
        for relator in relators(i):
            for x in range(n):
                endpoint, total = follow(relator, x, rho, weights)
                require(endpoint == x, "presentation relation fails")
                require(total == 0, "cocycle fails on a relation")
                relator_checks += 1
    filled_loops = 0
    for name in ('s', 't'):
        for x in range(n):
            if rho[name][x] == x:
                require(weights[name][x] == 0, "fixed-meridian filling not annihilated")
                filled_loops += 1
    I = support(rho['s']) & support(rho['t'])
    require(bool(I), "nontrivial test must have a nonempty intersection")
    x = min(I)
    length = cycle_length(rho['s'], x)
    end, period = follow(tuple(('s', 1) for _ in range(length)), x, rho, weights)
    require(end == x and period == length // 2 and period > 0,
            "nonzero closed period missing")
    return dict(degree=n, handles=handles, relator_lift_checks=relator_checks,
                fixed_meridian_loops=filled_loops, witness_start=x,
                witness_word=f's^{length}', witness_period=period,
                four_region_sizes=region_sizes)


def standard_handle_family(handles: int) -> dict[str, Perm]:
    """C211's example extended to arbitrarily many separate reservoir points."""
    n = handles + 3
    rho = {'s': cycles(n, (0, 1)), 't': cycles(n, (1, 2))}
    for i in range(handles):
        j = 3 + i
        rho[f'a{i}'] = cycles(n, (0, 1), (2, j))
        rho[f'b{i}'] = cycles(n, (0, j), (1, 2))
    return rho


def higher_degree_one_handle(n: int) -> dict[str, Perm]:
    """Bounded exact search for a transitive standard G_1 test, not a theorem."""
    h = n // 2
    s = cycles(n, tuple(range(h)))
    c = cycles(n, tuple(range(h, n)))
    # In right-action notation c=a*s and hence a=c*s^{-1}.
    a = multiply(c, inverse(s))
    for sub in combinations(range(n), h):
        if set(sub) & set(image(a, set(sub))):
            continue
        for rest in permutations(sub[1:]):
            t = cycles(n, (sub[0],) + rest)
            # t*a*t^{-1}=a*b^{-1} determines b.
            b_inverse = multiply(inverse(a), conjugate(a, inverse(t)))
            b = inverse(b_inverse)
            rho = dict(s=s, t=t, a0=a, b0=b)
            try:
                check_split_action(rho, 1)
            except AssertionError:
                continue
            return rho
    raise AssertionError(f'no bounded positive control found at degree {n}')


def prune_edges(n: int, edges: set[tuple[int, int]],
                protected: set[int]) -> tuple[list[tuple[int, int]], set[tuple[int, int]]]:
    remaining = {tuple(sorted(e)) for e in edges}
    steps: list[tuple[int, int]] = []
    while True:
        neighbors = [set() for _ in range(n)]
        for x, y in remaining:
            neighbors[x].add(y)
            neighbors[y].add(x)
        choices = [v for v in range(n) if v not in protected and len(neighbors[v]) == 1]
        if not choices:
            break
        v = choices[0]
        w = next(iter(neighbors[v]))
        remaining.remove(tuple(sorted((v, w))))
        steps.append((v, w))
    return steps, remaining


def prufer_tree(word: tuple[int, ...], n: int) -> set[tuple[int, int]]:
    degree = [1] * n
    for x in word:
        degree[x] += 1
    edges = set()
    for x in word:
        leaf = next(v for v in range(n) if degree[v] == 1)
        edges.add(tuple(sorted((leaf, x))))
        degree[leaf] -= 1
        degree[x] -= 1
    a, b = [v for v in range(n) if degree[v] == 1]
    edges.add(tuple(sorted((a, b))))
    return edges


def graph_regressions() -> dict:
    trees = roots = 0
    for n in range(2, 7):
        for word in product(range(n), repeat=n - 2):
            es = prufer_tree(word, n)
            trees += 1
            for root in range(n):
                steps, core = prune_edges(n, es, {root})
                require(not core and len(steps) == n - 1,
                        "one-protected-root tree did not prune")
                roots += 1
    # A two-protected double star: only the bridge between its roots remains.
    es = {(0, 1), (0, 2), (0, 3), (1, 4), (1, 5)}
    _, core = prune_edges(6, es, {0, 1})
    require(core == {(0, 1)}, "two-protected boundary control wrong")
    # Four-cycle with one leaf of each colour. The cycle survives pruning.
    es2 = {(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (1, 5)}
    _, core2 = prune_edges(6, es2, set())
    require(core2 == {(0, 1), (1, 2), (2, 3), (0, 3)}, "cycle boundary wrong")
    return dict(labelled_trees=trees, protected_root_checks=roots,
                max_tree_vertices=6, two_protected_core=sorted(core),
                cyclic_core=sorted(core2))


def validate_marked_graph(rho: dict[str, Perm], q: list[Perm], color: list[int],
                          edges: set[tuple[int, int]], protected: set[int]) -> None:
    n = len(q)
    neighbors = [set() for _ in range(n)]
    for v, w in edges:
        require(color[v] != color[w], 'not bipartite')
        neighbors[v].add(w); neighbors[w].add(v)
    s = (rho['s'], rho['t'])
    leaves = [v for v in range(n) if len(neighbors[v]) == 1]
    require({color[v] for v in leaves} == {0, 1}, 'leaf colours not mixed')
    for v in range(n):
        c = multiply(inverse(q[v]), s[color[v]])
        require(not (support(c) & support(s[color[v]])), 'node support overlap')
        # In the controls both factors are transpositions, hence conjugate.
        require(len(support(c)) == 2 == len(support(s[color[v]])), 'control cycle type')
    for v in leaves:
        w = next(iter(neighbors[v]))
        c = multiply(inverse(q[w]), s[color[w]])
        require(any(c == conjugate(s[color[w]], q[v] if eta == 1 else inverse(q[v]))
                    for eta in (-1, 1)), 'leaf relation fails')
    for v in range(n):
        if v in protected or len(neighbors[v]) == 1:
            continue
        for w in neighbors[v]:
            gens = list(s) + [q[v]] + [q[z] for z in neighbors[v] if z != w]
            require(q[w] in subgroup(gens), 'recovery membership fails')
    require(len(orbit(list(s) + q)) == len(s[0]), 'control not transitive')


def exact_boundary_controls() -> dict:
    n = 5
    s, t = cycles(n, (0, 1)), cycles(n, (1, 2))
    a4, b4 = cycles(n, (0, 1), (2, 3)), cycles(n, (0, 3), (1, 2))
    a5, b5 = cycles(n, (0, 1), (2, 4)), cycles(n, (0, 4), (1, 2))
    rho = dict(s=s, t=t)
    double_star = {(0, 1), (0, 2), (0, 3), (1, 4), (1, 5)}
    validate_marked_graph(rho, [a4, b5, b4, b4, a5, a5], [0, 1, 1, 1, 0, 0],
                          double_star, {0, 1})
    cycle = {(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (1, 5)}
    validate_marked_graph(rho, [a4, b5, a4, b5, b4, a5], [0, 1, 0, 1, 1, 0],
                          cycle, set())
    require(2 * n - len(support(s)) - len(support(t)) == 6, 'wrong fixed sum')
    # One-colour-leaf star: mixed parity really cannot be dropped.
    n = 6
    r1, c1 = cycles(n, (0, 1, 2)), cycles(n, (3, 4, 5))
    q1 = multiply(r1, inverse(c1))
    r0 = cycles(n, (0, 3))
    c0 = conjugate(r0, q1)
    q0 = multiply(r0, inverse(c0))
    require(not (support(r0) & support(c0)), 'star leaf disjointness')
    require(len(orbit([r0, r1, q0, q1])) == n, 'star not transitive')
    require(len(support(r0)) == 2 and len(support(r1)) == 3, 'star sizes')
    # Weak membership on A4 is compatible with a nontrivial action;
    # the stronger literal degree-two word must therefore be checked separately.
    p4 = standard_handle_family(1)
    qa, qb = inverse(p4['a0']), p4['b0']
    validate_marked_graph(p4, [qa, qb, qa, qb], [0, 1, 0, 1],
                          {(0, 1), (1, 2), (2, 3)}, set())
    lhs = conjugate(qb, inverse(p4['s']))
    rhs = multiply(multiply(qa, qb), inverse(qa))
    require(lhs != rhs, 'strong Nielsen mutation was not detected')
    return dict(weak_A4_membership='passes, but full degree-two word fails',
                two_protected_tree='passes hypotheses except one-root limit',
                cyclic_graph='passes full local membership; nonempty cycle core',
                common_degree=5, common_fixed_sum=6,
                one_colour_leaf_star_degree=6, star_support_sizes=[2, 3])


def hurwitz_regressions() -> dict:
    checked = 0
    # Exhaustive degree-four retained pairs, not merely maximal fixed sets.
    n = 4
    for a in permutations(range(n)):
        fa = set(range(n)) - set(support(a))
        for b in permutations(range(n)):
            fb = set(range(n)) - set(support(b))
            for maska in range(1 << n):
                R = {i for i in range(n) if maska >> i & 1}
                if not R <= fa: continue
                for maskb in range(1 << n):
                    S = {i for i in range(n) if maskb >> i & 1}
                    if not S <= fb or R | S != set(range(n)): continue
                    require(multiply(a, b) == multiply(b, a), 'commutation conclusion')
                    require(image(b, R) == frozenset(R), 'retention not invariant')
                    require(image(a, S) == frozenset(S), 'other retention not invariant')
                    checked += 1
    a, b = cycles(4, (0, 1)), cycles(4, (2, 3))
    R, S = {2}, {0}
    require(multiply(a, b) == multiply(b, a), 'mutation does not commute')
    require(R <= set(range(4)) - set(support(a)), 'bad retained mutation')
    require(S <= set(range(4)) - set(support(b)), 'bad second mutation')
    require(image(b, R) != frozenset(R), 'union hypothesis mutation not detected')
    return dict(degree=4, exhaustive_admissible_decorated_pairs=checked,
                commuting_without_union_mutation='correctly fails label invariance')


def even_valence_regression() -> dict:
    # Four blocks I,J,K,T = 0,1,2,3. Check every insertion position and
    # every assignment of +/- exponents in an ordered-neighbour word.
    s, t = cycles(4, (0, 1)), cycles(4, (0, 2))
    qa, qb = cycles(4, (0, 1), (2, 3)), cycles(4, (0, 2), (1, 3))
    checks = 0
    for color in (0, 1):
        qv, neighbor, r = (qa, qb, t) if color == 0 else (qb, qa, s)
        lhs = conjugate(qv, inverse(r))
        for degree in range(1, 7):
            for position in range(degree + 1):
                factors = [neighbor] * degree
                factors.insert(position, qv)
                for signs in product((-1, 1), repeat=degree + 1):
                    rhs = identity(4)
                    for factor, sign in zip(factors, signs):
                        rhs = multiply(rhs, factor if sign == 1 else inverse(factor))
                    require((lhs == rhs) == (degree % 2 == 1),
                            'even-valence obstruction false')
                    checks += 1
    return dict(block_relation_checks=checks, checked_valences=list(range(1, 7)),
                signed_word_positions='exhaustive within these valences')


def main() -> None:
    result = {
        'status': 'EXACT-REGRESSIONS-PASS; AUTHOR-PROOFS, NOT INDEPENDENT REVIEW',
        'permutation_convention': 'right action, letters traversed left to right',
        'split_handle_actions': [],
    }
    for handles in range(1, 11):
        result['split_handle_actions'].append(check_split_action(standard_handle_family(handles), handles))
    for n in (8, 12):
        rho = higher_degree_one_handle(n)
        item = check_split_action(rho, 1)
        item['permutations'] = {k: list(v) for k, v in rho.items()}
        result['split_handle_actions'].append(item)
    # Mutation: change one weight in the four-sheet cocycle; a relation must detect it.
    rho = standard_handle_family(1)
    weights = cocycle(rho, 1)
    bad = list(weights['a0']); bad[0] += 1; weights['a0'] = tuple(bad)
    violations = sum(follow(rel, x, rho, weights)[1] != 0
                     for rel in relators(0) for x in range(4))
    require(violations > 0, 'altered cocycle escaped all relators')
    result['cocycle_mutation_nonzero_relators'] = violations
    # A quotient can retain the SAME permutation action while killing this
    # cocycle. This explicitly tests why an unchecked epimorphism is insufficient.
    clean_weights = cocycle(rho, 1)
    endpoint, period = follow((('s', 1), ('s', 1)), 1, rho, clean_weights)
    require(endpoint == 1 and period == 1, 'extra-relator control incorrect')
    result['extra_relation_mutation'] = {
        'relator': 's^2', 'permutation_relation_holds': True,
        'cocycle_period': period, 'verdict': 'extra relation destroys cocycle descent'}
    result['graph_pruning'] = graph_regressions()
    result['logical_boundary_controls'] = exact_boundary_controls()
    result['decorated_hurwitz'] = hurwitz_regressions()
    result['even_valence'] = even_valence_regression()
    result['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    path = Path(__file__).with_name('verification-results.json')
    path.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
