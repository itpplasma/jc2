#!/usr/bin/env python3
"""Exact p=3,5 residual control for the affine B4 actions in C/24.

The two H1 calculations are independent presentations of the same finite
cover: Reidemeister--Schreier rewriting, and the cellular boundary matrix of
the lifted three-generator/three-relator presentation complex.  Fixed lifts
of a,b,c are filled by unit boundary columns.  No subgroup enumeration or
growth scan is used.
"""

from collections import deque
from itertools import product

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


GENS = (1, 2, 3)  # a,b,c
RELATORS = (
    (1, 2, 1, -2, -1, -2),       # aba(bab)^-1
    (2, 3, 2, -3, -2, -3),       # bcb(cbc)^-1
    (1, 3, -1, -3),              # ac(ca)^-1
)


def free_reduce(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def affine_matrix(letter):
    A = sp.Matrix([[1, 0, 0], [1, 1, 0], [0, 0, 1]])
    B = sp.Matrix([[1, -1, 0], [0, 1, 0], [0, 0, 1]])
    C = sp.Matrix([[1, 0, 0], [1, 1, -1], [0, 0, 1]])
    base = {1: A, 2: B, 3: C}[abs(letter)]
    return base if letter > 0 else base.inv()


def word_matrix(word):
    result = sp.eye(3)
    for letter in word:
        result = result * affine_matrix(letter)
    return result


def act(letter, state, p):
    x, y = state
    if letter == 1:       # a
        return (x, y + x)
    if letter == -1:
        return (x, y - x)
    if letter == 2:       # b
        return (x - y, y)
    if letter == -2:
        return (x + y, y)
    if letter == 3:       # c
        return (x, y + x - 1)
    if letter == -3:
        return (x, y - x + 1)
    raise ValueError(letter)


def mod_state(state, p):
    return tuple(value % p for value in state)


def transition(letter, state, p):
    # A right-coset state H t is rho(t^-1)(0,0).  Appending letter l applies
    # rho(l^-1), hence this inverse-letter transition.
    return mod_state(act(-letter, state, p), p)


def apply_left_word(word, state, p):
    # rho(l1...lk) acts on columns right-to-left.
    result = state
    for letter in reversed(word):
        result = mod_state(act(letter, result, p), p)
    return result


def pure_orbit(p):
    # pi(a c^-1)=(12)(34), so its square is pure; b^2 is pure as well.
    # These two pure words suffice for the orbit test below.
    words = ((1, -3, 1, -3), (2, 2))
    moves = words + tuple(tuple(-letter for letter in reversed(word))
                          for word in words)
    seen = {(0, 0)}
    queue = deque(seen)
    while queue:
        state = queue.popleft()
        for word in moves:
            target = apply_left_word(word, state, p)
            if target not in seen:
                seen.add(target)
                queue.append(target)
    return seen


def exact_relation_check(p):
    identity = sp.eye(3)
    assert word_matrix(RELATORS[0]) == identity
    assert word_matrix(RELATORS[1]) == identity
    assert word_matrix(RELATORS[2]) == identity
    states = list(product(range(p), repeat=2))
    for state in states:
        for relator in RELATORS:
            assert apply_left_word(relator, state, p) == state

    # The symbolic identities also show the elementary transitivity proof:
    # (a c^-1)^2 is (x,y)->(x,y+2), while b shifts x by -y.
    for state in states:
        assert mod_state(act(1, act(-3, state, p), p), p) == (
            state[0], (state[1] + 1) % p
        )
    assert p % 2 == 1
    assert pure_orbit(p) == set(states)


def orbit_and_reps(p):
    base = (0, 0)
    letters = (1, 2, 3, -1, -2, -3)
    reps = {base: ()}
    queue = deque([base])
    while queue:
        state = queue.popleft()
        for letter in letters:
            target = transition(letter, state, p)
            if target not in reps:
                reps[target] = free_reduce(reps[state] + (letter,))
                queue.append(target)
    assert len(reps) == p * p
    for state, word in reps.items():
        current = base
        for letter in word:
            current = transition(letter, current, p)
        assert current == state
    return tuple(sorted(reps)), reps


def generator_keys(states, reps, p):
    keys = []
    for state in states:
        for gen in GENS:
            target = transition(gen, state, p)
            # This positive Schreier generator is the identity precisely when
            # its representative word freely follows the chosen tree edge.
            tree_word = free_reduce(reps[state] + (gen,))
            if tree_word != reps[target]:
                keys.append((state, gen))
    return keys


def rewrite(word, states, reps, index, p):
    del states, reps  # retained in the call signature for audit readability
    row = [0] * len(index)
    state = (0, 0)
    for letter in word:
        if letter > 0:
            key = (state, letter)
            state = transition(letter, state, p)
            sign = 1
        else:
            gen = -letter
            state = transition(letter, state, p)
            key = (state, gen)
            sign = -1
        if key in index:
            row[index[key]] += sign
    assert state == (0, 0)
    return row


def invariant_factors(rows, columns):
    matrix = sp.Matrix(rows) if rows else sp.zeros(0, columns)
    diagonal = smith_normal_form(matrix, domain=sp.ZZ)
    values = []
    rank = 0
    for i in range(min(diagonal.rows, diagonal.cols)):
        value = abs(int(diagonal[i, i]))
        if value:
            rank += 1
            if value > 1:
                values.append(value)
    return (columns - rank, tuple(values))


def schreier_h1(p):
    states, reps = orbit_and_reps(p)
    keys = generator_keys(states, reps, p)
    index = {key: i for i, key in enumerate(keys)}
    rows = []
    for state in states:
        rep = reps[state]
        inverse_rep = tuple(-letter for letter in reversed(rep))
        for relator in RELATORS:
            rows.append(rewrite(rep + relator + inverse_rep,
                                states, reps, index, p))
        for gen in GENS:
            if mod_state(act(gen, state, p), p) == state:
                rows.append(rewrite(rep + (gen,) + inverse_rep,
                                    states, reps, index, p))
    return invariant_factors(rows, len(keys)), len(states), len(keys), rows


def edge_data(states, p):
    edges = [(state, gen) for state in states for gen in GENS]
    edge_index = {edge: i for i, edge in enumerate(edges)}
    return edges, edge_index


def boundary_vector(word, start, edge_index, p):
    vector = [0] * len(edge_index)
    state = start
    for letter in word:
        if letter > 0:
            edge = (state, letter)
            vector[edge_index[edge]] += 1
            state = transition(letter, state, p)
        else:
            gen = -letter
            previous = transition(letter, state, p)
            edge = (previous, gen)
            vector[edge_index[edge]] -= 1
            state = previous
    assert state == start
    return vector


def cover_h1(p):
    states, _ = orbit_and_reps(p)
    state_index = {state: i for i, state in enumerate(states)}
    edges, edge_index = edge_data(states, p)
    edge_count = len(edges)

    # ∂1 is used to certify every lifted relator/filling vector is a cycle.
    d1 = sp.zeros(len(states), edge_count)
    for edge_number, (state, gen) in enumerate(edges):
        target = transition(gen, state, p)
        d1[state_index[state], edge_number] -= 1
        d1[state_index[target], edge_number] += 1

    # Choose a spanning tree in the undirected lifted 1-skeleton.
    adjacency = {state: [] for state in states}
    for edge_number, (state, gen) in enumerate(edges):
        target = transition(gen, state, p)
        adjacency[state].append((target, edge_number, 1))
        adjacency[target].append((state, edge_number, -1))
    paths = {(0, 0): [0] * edge_count}
    tree_edges = set()
    queue = deque([(0, 0)])
    while queue:
        state = queue.popleft()
        for target, edge_number, sign in adjacency[state]:
            if target not in paths:
                path = paths[state].copy()
                path[edge_number] += sign
                paths[target] = path
                tree_edges.add(edge_number)
                queue.append(target)
    assert len(paths) == len(states)
    chords = [i for i in range(edge_count) if i not in tree_edges]

    # Fundamental cycle columns give an integral basis of ker(∂1).
    cycles = sp.zeros(edge_count, len(chords))
    for column, edge_number in enumerate(chords):
        tail, gen = edges[edge_number]
        head = transition(gen, tail, p)
        vector = [paths[tail][i] - paths[head][i]
                  for i in range(edge_count)]
        vector[edge_number] += 1
        for row, value in enumerate(vector):
            cycles[row, column] = value
    assert d1 * cycles == sp.zeros(len(states), len(chords))

    relation_rows = []
    for state in states:
        for relator in RELATORS:
            vector = boundary_vector(relator, state, edge_index, p)
            assert d1 * sp.Matrix(vector) == sp.zeros(len(states), 1)
            coordinates = [vector[i] for i in chords]
            assert cycles * sp.Matrix(coordinates) == sp.Matrix(vector)
            relation_rows.append(coordinates)
        for gen in GENS:
            if mod_state(act(gen, state, p), p) == state:
                edge_number = edge_index[(state, gen)]
                vector = [0] * edge_count
                vector[edge_number] = 1
                assert d1 * sp.Matrix(vector) == sp.zeros(len(states), 1)
                coordinates = [vector[i] for i in chords]
                assert cycles * sp.Matrix(coordinates) == sp.Matrix(vector)
                relation_rows.append(coordinates)
    return invariant_factors(relation_rows, len(chords)), len(states), len(chords)


def run(p):
    assert p in (3, 5) and p % 2 == 1
    exact_relation_check(p)
    sch = schreier_h1(p)
    cov = cover_h1(p)
    assert sch[0] == cov[0]
    assert sch[1] == p * p and cov[1] == p * p
    assert sch[2] == cov[2]
    return sch[0], sch[1], sch[2]


if __name__ == "__main__":
    outputs = {p: run(p) for p in (3, 5)}
    for p, (h1, vertices, generators) in outputs.items():
        print(f"p={p}: vertices={vertices}, cycle/Schreier generators="
              f"{generators}, H1(H/N_allfixed) = free_rank {h1[0]}, "
              f"torsion {h1[1]}")
    print("PASS: affine B4 relations and transitivity for p=3,5; independent "
          "Schreier and cover-cell H1 matrices agree.")
    print("Scope: canonical B4 presentation and all fixed-lift fillings only; "
          "no subgroup enumeration, prime scan, or C4/C5 universal claim.")
