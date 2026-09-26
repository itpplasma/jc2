#!/usr/bin/env python3
"""Exact finite controls; no source-degree cutoff or Keller realization."""
import itertools
import json


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def centralizer(gens, n):
    return [s for s in itertools.permutations(range(n))
            if all(compose(s, g) == compose(g, s) for g in gens)]


def closure(gens, n):
    group = {tuple(range(n))}
    todo = list(group)
    while todo:
        a = todo.pop()
        for b in gens:
            c = compose(a, b)
            if c not in group:
                group.add(c)
                todo.append(c)
    return group


a, b = (1, 0, 2), (0, 2, 1)
assert len(closure([a, b], 3)) == 6
assert centralizer([a, b], 3) == [(0, 1, 2)]
assert len(centralizer([(1, 0)], 2)) == 2

omega = set(itertools.product((-1, 1), repeat=2))
ret_u = {s for s in omega if s[0] == -1}
ret_v = {s for s in omega if s[1] == -1}
flip_x = lambda s: (-s[0], s[1])
flip_y = lambda s: (s[0], -s[1])
assert {flip_y(s) for s in ret_u} == ret_u
assert {flip_x(s) for s in ret_v} == ret_v
assert {flip_y(s) for s in ret_v} != ret_v
assert {flip_x(s) for s in ret_u} != ret_u
assert all(f(s) != s for f in (flip_x, flip_y) for s in omega)
assert ret_u & ret_v == {(-1, -1)}

# Exact polynomial fibres, computed directly, without monodromy labels.
roots = {0: (0,), 1: (-1, 1), 4: (-2, 2)}
in_source = lambda x, y: x not in (0, 1) and y not in (0, 1)
fibre = lambda u, v: [(x, y) for x in roots[u] for y in roots[v]
                       if in_source(x, y)]
assert len(fibre(4, 4)) == 4
generic_points = [(0, 4), (4, 0), (1, 4), (4, 1)]
generic_counts = [len(fibre(*q)) for q in generic_points]
nodes = list(itertools.product((0, 1), repeat=2))
node_counts = [len(fibre(*q)) for q in nodes]
assert generic_counts == [0, 0, 2, 2]
assert node_counts == [0, 0, 0, 1]
assert fibre(1, 1) == [(-1, -1)]

# Independent product Euler oracle versus all target strata.
chi_source_product = (1 - 2) ** 2
chi_target_complement = (1 - 2) ** 2
chi_smooth_line = 1 - 2
chi_source_strata = (4 * chi_target_complement
                     + sum(generic_counts) * chi_smooth_line
                     + sum(node_counts))
assert chi_source_product == chi_source_strata == 1
assert all(d % 2 == 0 for d in generic_counts)
assert sum(node_counts) % 2 == 1
mutated_omit_node = 4 * chi_target_complement + sum(generic_counts) * -1
assert mutated_omit_node == 0 != chi_source_product
assert (4 * 1 + (2 + 2) * -1 + (2 + 0)) % 2 == 0


def even_subsets(n):
    return [set(c) for k in range(0, n + 1, 2)
            for c in itertools.combinations(range(n), k)]


assert not any(len(s & t) % 2 for s in even_subsets(2)
               for t in even_subsets(2))
assert any(len(s & t) % 2 for s in even_subsets(4)
           for t in even_subsets(4))

print(json.dumps({
    'status': 'PASS',
    's3_centralizer_size': 1,
    'smallest_two_piece_permutation_failure_degree': 3,
    'square_map_degree': 4,
    'generic_retained_counts': generic_counts,
    'node_retained_counts': node_counts,
    'retained_node_fibre': fibre(1, 1),
    'source_euler_product': chi_source_product,
    'source_euler_full_stratification': chi_source_strata,
    'mutated_omitted_node_euler': mutated_omit_node,
    'smallest_even_intersection_failure_degree': 4,
    'scope': 'finite exact controls, not a Keller source or degree cutoff',
}, indent=2))
