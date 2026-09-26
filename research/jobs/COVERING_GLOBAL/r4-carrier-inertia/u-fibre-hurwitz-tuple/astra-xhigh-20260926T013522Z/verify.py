#!/usr/bin/env python3
"""Independent behavioral oracle for the finite permutation certificate.
No construction code is imported. Exact integer arithmetic; 1-based letters.
"""
from pathlib import Path
import copy
import json

HERE = Path(__file__).resolve().parent


def expand(cycles, n):
    image = list(range(1, n + 1))
    used = set()
    for cycle in cycles:
        assert cycle and len(set(cycle)) == len(cycle)
        assert not used.intersection(cycle)
        assert all(1 <= x <= n for x in cycle)
        used.update(cycle)
        for i, x in enumerate(cycle):
            image[x - 1] = cycle[(i + 1) % len(cycle)]
    assert sorted(image) == list(range(1, n + 1))
    return image


def apply_word(word, letter):
    for p in reversed(word):
        letter = p[letter - 1]
    return letter


def word_permutation(word, n):
    return [apply_word(word, i) for i in range(1, n + 1)]


def cycle_lengths(p):
    unseen = set(range(1, len(p) + 1))
    lengths = []
    while unseen:
        start = min(unseen)
        i, length = start, 0
        while i in unseen:
            unseen.remove(i)
            length += 1
            i = p[i - 1]
        assert i == start
        lengths.append(length)
    return sorted(lengths)


def orbit_sizes(generators, n):
    unseen = set(range(1, n + 1))
    sizes = []
    while unseen:
        todo = [min(unseen)]
        orbit = set(todo)
        while todo:
            i = todo.pop()
            for p in generators:
                j = p[i - 1]
                if j not in orbit:
                    orbit.add(j)
                    todo.append(j)
        assert orbit <= unseen
        unseen.difference_update(orbit)
        sizes.append(len(orbit))
    return sorted(sizes)


def check_row(certificate, row):
    n = certificate['degree']
    assert n == 11
    a = expand(certificate['A_cycles'], n)
    b = expand(certificate['B_cycles'], n)
    assert cycle_lengths(a) == cycle_lengths(b) == [1] * 5 + [3, 3]
    assert word_permutation([a, b, a], n) == word_permutation([b, a, b], n)
    assert cycle_lengths(word_permutation([a, b], n)) == [1, 1, 1, 2, 6]
    assert orbit_sizes([a, b], n) == [1, 1, 1, 8]
    assert len(row['transpositions']) == 4
    transpositions = [expand([t], n) for t in row['transpositions']]
    assert all(cycle_lengths(t) == [1] * 9 + [2] for t in transpositions)
    pole = expand(row['pole_cycles'], n)
    assert cycle_lengths(pole) == row['pole_partition']
    assert len(cycle_lengths(pole)) == 3
    word = [a, b] + transpositions + [pole]
    assert word_permutation(word, n) == list(range(1, n + 1))
    assert orbit_sizes(word[:-1], n) == [n]
    defect = sum(n - len(cycle_lengths(p)) for p in word)
    assert defect == 2 * n - 2 == 20


def rejected(action):
    try:
        action()
    except AssertionError:
        return
    raise AssertionError('Deliberately invalid control unexpectedly accepted')


def main():
    certificate = json.loads((HERE / 'certificate.json').read_text())
    expected = {(a, b, c) for a in range(1, 12) for b in range(a, 12)
                for c in range(b, 12) if a + b + c == 11}
    rows = certificate['rows']
    assert len(rows) == len(expected) == 10
    assert {tuple(row['pole_partition']) for row in rows} == expected
    for row in rows:
        check_row(certificate, row)
    # A correct cycle census does not suffice: a mutated sphere relation fails.
    broken = copy.deepcopy(rows[0])
    broken['pole_cycles'][0][0:2] = reversed(broken['pole_cycles'][0][0:2])
    rejected(lambda: check_row(certificate, broken))
    # Dropping a full-sheet label is rejected before any group conclusion.
    broken = copy.deepcopy(certificate)
    broken['degree'] = 10
    rejected(lambda: check_row(broken, rows[0]))
    # Types alone do not suffice: a transposition is replaced by identity.
    broken = copy.deepcopy(rows[0])
    broken['transpositions'][0] = [1]
    rejected(lambda: check_row(certificate, broken))
    # The cusp pair alone has exactly four orbits, so is not a degree-11 witness.
    a = expand(certificate['A_cycles'], 11)
    b = expand(certificate['B_cycles'], 11)
    assert orbit_sizes([a, b], 11) == [1, 1, 1, 8]
    print('PASS: all 10 pole partitions; full 11-letter products and transitivity;')
    print('cusp braid relation; (6,2,1,1,1) intermediate type; genus-zero defect.')
    print('PASS: wrong-product, dropped-sheet, and wrong-factor mutations rejected.')
    # Optional curve-model oracle is independent of the permutation generator.
    import sympy as s
    a, b, z = s.symbols('a b z')
    u = a*b
    v = -a*a/2 - a*b**3 + b**6/6
    jac = s.diff(u, a)*s.diff(v, b) - s.diff(u, b)*s.diff(v, a)
    assert s.expand(jac - (a-b**3)**2) == 0
    assert s.expand(v.subs(a, b**3) + s.Rational(4, 3)*b**6) == 0
    h = z**6/6-z**2-s.Rational(1, 2)/z**2
    assert s.factor(s.diff(h, z) - (z**4-1)**2/z**3) == 0
    assert s.expand(6*z*z*(h+s.Rational(4, 3))-(z*z-1)**3*(z*z+3)) == 0
    assert s.expand(6*z*z*(h-s.Rational(4, 3))-(z*z+1)**3*(z*z-3)) == 0
    print('PASS: exact local-model Jacobian and both triple-fibre factorizations.')


if __name__ == '__main__':
    main()
