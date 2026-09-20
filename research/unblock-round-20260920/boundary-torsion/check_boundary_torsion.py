#!/usr/bin/env python3
"""Exact checks for PB/LF and the nodal-cubic pilot; not a JC2 verifier.

Requires Python >=3.10 and SymPy. Run with --output receipt.json.
Finite covers are computed from lifted cells, independently of the small
Alexander-module formula used as the reference. No numerical algebra is used.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import platform
from collections import deque
from pathlib import Path
from typing import Callable, Sequence
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

Word = tuple[int, ...]
Permutation = tuple[int, ...]
t = sp.Symbol('t')
WEIGHTS = (2, -1, -2, -2, -2, -1)
EDGES = ((0, 1), (0, 1), (0, 5), (2, 5), (3, 4), (4, 5))
HEIGHTS = (1, 2, -3, -2, -4, -6, 0)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def inverse(word: Word) -> Word:
    return tuple(-a for a in reversed(word))


def commutator(a: Word, b: Word) -> Word:
    return a + b + inverse(a) + inverse(b)


def cubic_relators() -> tuple[Word, ...]:
    tree = ((1, 2), (1, 6), (3, 6), (4, 5), (5, 6))
    rels = [commutator((i,), (j,)) for i, j in tree]
    rels += [commutator((1,), (7, 2, -7))]
    rels += [(1, 1, 2, 7, 2, -7, 6), (-2, 1, -7, 1, 7),
             (-3, -3, 6), (-4, -4, 5), (-5, -5, 4, 6), (-6, 1, 3, 5)]
    return tuple(rels)


def inverse_permutation(p: Permutation) -> Permutation:
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def word_action(word: Word, perms: Sequence[Permutation], start: int) -> int:
    p = start
    for letter in word:
        j = abs(letter) - 1
        require(0 <= j < len(perms), 'invalid generator index')
        q = perms[j] if letter > 0 else inverse_permutation(perms[j])
        p = q[p]
    return p


def abelian_invariants(matrix: sp.Matrix, generators: int | None = None) -> dict:
    n = matrix.cols if generators is None else generators
    if matrix.rows == 0:
        return {'rank': n, 'torsion': []}
    snf = smith_normal_form(matrix, domain=sp.ZZ)
    diag = [abs(int(snf[i, i])) for i in range(min(snf.shape)) if snf[i, i]]
    return {'rank': n - len(diag), 'torsion': [a for a in diag if a > 1]}


def covering_h1(perms: Sequence[Permutation], rels: Sequence[Word],
                fillings: Sequence[tuple[int, Word]] = ()) -> dict:
    """Abelianize the actual lifted presentation after contracting a tree."""
    require(bool(perms) and bool(perms[0]), 'empty action')
    n, r = len(perms[0]), len(perms)
    for q in perms:
        require(len(q) == n and sorted(q) == list(range(n)), 'not a permutation')
    for w in rels:
        for p in range(n):
            require(word_action(w, perms, p) == p, 'relator does not close')
    seen, queue, tree = {0}, deque([0]), set()
    while queue:
        v = queue.popleft()
        for j, q in enumerate(perms):
            w = q[v]
            if w not in seen:
                seen.add(w)
                queue.append(w)
                tree.add((v, j))
    require(len(seen) == n, 'action is not transitive')
    chords = {(v, j): 0 for v in range(n) for j in range(r) if (v, j) not in tree}
    chords = {edge: i for i, edge in enumerate(chords)}
    pinv = [inverse_permutation(q) for q in perms]

    def lift(start: int, word: Word) -> list[int]:
        require(0 <= start < n, 'invalid start sheet')
        row, p = [0] * len(chords), start
        for a in word:
            j = abs(a) - 1
            require(0 <= j < r, 'invalid letter')
            if a > 0:
                edge, p, sign = (p, j), perms[j][p], 1
            else:
                p = pinv[j][p]
                edge, sign = (p, j), -1
            if edge in chords:
                row[chords[edge]] += sign
        require(p == start, 'filling slope does not close')
        return row

    rows = [lift(p, w) for p in range(n) for w in rels]
    rows += [lift(p, w) for p, w in fillings]
    mat = sp.Matrix(rows) if rows else sp.zeros(0, len(chords))
    return abelian_invariants(mat)


def cubic_cover(n: int) -> dict:
    require(n >= 1, 'cover degree must be positive')
    perms = tuple(tuple((v + h) % n for v in range(n)) for h in HEIGHTS)
    return covering_h1(perms, cubic_relators())


def module_reference(n: int) -> dict:
    """Z^2 plus Z/n plus coker(B^n-I), not the covering presentation."""
    B = sp.Matrix([[0, -1], [1, 1]])
    mat = sp.diag(n, B**n - sp.eye(2))
    inv = abelian_invariants(mat)
    return {'rank': inv['rank'] + 2, 'torsion': inv['torsion']}


def is_laurent_integer(expr: sp.Expr) -> bool:
    num, den = sp.fraction(sp.cancel(expr))
    d = sp.Poly(den, t)
    return len(d.terms()) == 1 and abs(d.LC()) == 1 and sp.Poly(num, t).domain.is_ZZ


def fox_module_certificate() -> dict:
    rows = []
    for word in cubic_relators():
        height, row = 0, [sp.S.Zero] * 7
        for a in word:
            j = abs(a) - 1
            if a > 0:
                row[j] += t**height
                height += HEIGHTS[j]
            else:
                height -= HEIGHTS[j]
                row[j] -= t**height
        require(height == 0, 'nonzero relator height')
        fundamental = sum(row[j] * (t**HEIGHTS[j] - 1) for j in range(7))
        require(sp.cancel(fundamental) == 0, 'Fox chain identity failed')
        rows.append(row[1:])  # c has height one: other coordinates form ker d1.
    F = sp.Matrix(rows)
    pivots = ((6, 4), (6, 0), (7, 2), (8, 0))
    values = []
    for i, j in pivots:
        p = sp.cancel(F[i, j])
        require(is_laurent_integer(p) and is_laurent_integer(1/p), 'nonunit pivot')
        values.append(str(p))
        rr = [a for a in range(F.rows) if a != i]
        cc = [b for b in range(F.cols) if b != j]
        F = sp.Matrix([[sp.cancel(F[a, b] - F[a, j]*F[i, b]/p)
                        for b in cc] for a in rr])
    require(F.shape == (8, 2), 'unexpected reduced shape')
    u2, delta = (t-1)**2, t**2-t+1
    for i in range(F.rows):
        require(is_laurent_integer(F[i, 0]/delta), 'first ideal not in Delta')
        require(is_laurent_integer(F[i, 1]/u2), 'second ideal not in (t-1)^2')
    require(F[5, 0] == 0 and sp.cancel(F[5, 1] + u2) == 0, 'missing pure relation')
    A, B = (t+1)*(t**2+1), t**2+t+1
    require(sp.cancel(t**2*F[6, 0] - delta*A) == 0, 'A certificate failed')
    require(sp.cancel(-t**(-2)*F[7, 0] - delta*B) == 0, 'B certificate failed')
    require(sp.expand(A-t*B) == 1, 'Bezout certificate failed')
    return {'pivots': values, 'module': 'Lambda/(t-1)^2 + Lambda/(t^2-t+1)',
            'reduced_rows': [[str(sp.factor(z)) for z in F.row(i)] for i in range(8)]}


def partitions(n: int, minimum: int = 1):
    if n == 0:
        yield ()
    for k in range(minimum, n+1):
        for tail in partitions(n-k, k):
            yield (k,) + tail


def cycle_representative(parts: tuple[int, ...]) -> Permutation:
    q, start = list(range(sum(parts))), 0
    for length in parts:
        for i in range(length):
            q[start+i] = start+(i+1) % length
        start += length
    return tuple(q)


def orbits(perms: Sequence[Permutation]) -> list[set[int]]:
    unseen, answer = set(range(len(perms[0]))), []
    while unseen:
        root = min(unseen)
        orbit, todo = {root}, [root]
        while todo:
            v = todo.pop()
            for q in perms:
                w = q[v]
                if w not in orbit:
                    orbit.add(w)
                    todo.append(w)
        unseen -= orbit
        answer.append(orbit)
    return answer


def trefoil_checks(max_degree: int) -> list[dict]:
    rel = (1, 2, 1, -2, -1, -2)
    answer = []
    for n in range(2, max_degree+1):
        tested, with_fixed = 0, 0
        minimum_surplus = None
        for part in partitions(n):
            a = cycle_representative(part)
            for b in itertools.permutations(range(n)):
                perms = (a, b)
                if any(word_action(rel, perms, v) != v for v in range(n)):
                    continue
                if len(orbits(perms)) != 1:
                    continue
                z = tuple(word_action((1, 2)*3, perms, v) for v in range(n))
                require(all(a[z[v]] == z[a[v]] for v in range(n)), 'peripheral commutation')
                peripheral = orbits((a, z))
                unfilled = sum(any(a[v] != v for v in orbit) for orbit in peripheral)
                require(unfilled >= 1, 'nontrivial action without unfilled torus')
                fixed = [v for v in range(n) if a[v] == v]
                result = covering_h1(perms, (rel,), [(v, (1,)) for v in fixed])
                require(result['rank'] >= unfilled, 'LF rank bound failed')
                tested += 1
                with_fixed += bool(fixed)
                surplus = result['rank'] - unfilled
                minimum_surplus = surplus if minimum_surplus is None else min(minimum_surplus, surplus)
        answer.append({'degree': n, 'actions_tested': tested, 'with_fixed_meridian': with_fixed,
                       'minimum_rank_surplus_over_unfilled_tori': minimum_surplus})
    return answer


def expect_failure(fn: Callable[[], object]) -> bool:
    try:
        fn()
    except ValueError:
        return True
    raise ValueError('mutation was not rejected')


def run(max_degree: int, monodromy_degree: int) -> dict:
    x, y, z, u, v = sp.symbols('x y z u v')
    f = y**2-x**2*(x+1)
    require(sp.expand(f.subs({x: z**2-1, y: z*(z**2-1)})) == 0, 'parametrization')
    require(list(sp.groebner([f, sp.diff(f, x), sp.diff(f, y)], x, y)) == [x, y], 'node')
    require(sp.cancel((v*(1-u**2)-u**3).subs(v, u**3/(1-u**2))) == 0, 'infinity')
    A = sp.diag(*WEIGHTS)
    for i, j in EDGES:
        A[i, j] += 1
        A[j, i] += 1
    require(A*sp.Matrix(HEIGHTS[:6]) == sp.zeros(6, 1), 'divisor height kernel')
    require(abelian_invariants(A) == {'rank': 1, 'torsion': []}, 'base plumbing')
    fox = fox_module_certificate()
    covers = []
    for n in range(1, max_degree+1):
        actual, expected = cubic_cover(n), module_reference(n)
        require(actual == expected, f'cyclic cover mismatch at degree {n}')
        require(n == 1 or bool(actual['torsion']), 'nontrivial cover with no torsion')
        covers.append({'degree': n, **actual})
    family_controls = []
    for d in (3, 5, 7):
        for k in (1, 2):
            X, Y = z**2, z**d*(z**2-1)**(d*k)
            require(sp.expand(Y**2-X**d*(X-1)**(2*d*k)) == 0, 'nonabelian curve map')
            require(sp.cancel(Y/(X**((d-1)//2)*(X-1)**(d*k))) == z, 'normalization inverse')
            family_controls.append([d, k])
    # By-hand controls: unlink/free group, identity cover, and illegal branched filling.
    require(covering_h1(((1, 0), (0, 1)), (), [(0, (2,)), (1, (2,))]) ==
            {'rank': 1, 'torsion': []}, 'free group control')
    rel = (1, 2, 1, -2, -1, -2)
    require(covering_h1(((0,), (0,)), (rel,), [(0, (1,))]) ==
            {'rank': 0, 'torsion': []}, 'degree-one control')
    s3 = ((1, 0, 2), (0, 2, 1))
    legal = covering_h1(s3, (rel,), [(2, (1,))])
    illegal = covering_h1(s3, (rel,), [(2, (1,)), (0, (1, 1))])
    require(legal['rank'] > 0 and illegal['rank'] == 0, 'branched-filling mutation')
    B = sp.Matrix([[0, -1], [1, 1]])
    require(B**6 == sp.eye(2), 'order-six reference')
    require(abelian_invariants(B**7-sp.eye(2))['torsion'] == [], 'non-growth control')
    mutations = {
        'invalid_permutation': expect_failure(lambda: covering_h1(((0, 0),), ())),
        'intransitive_action': expect_failure(lambda: covering_h1(((0, 1),), ())),
        'wrong_relator': expect_failure(lambda: covering_h1(s3, ((1,),))),
        'nonclosed_filling': expect_failure(lambda: covering_h1(s3, (rel,), [(0, (1,))])),
        'incorrect_expected_torsion': expect_failure(lambda: require(cubic_cover(2) ==
                                            {'rank': 2, 'torsion': []}, 'wrong torsion')),
        'omitted_graph_cycle': expect_failure(lambda: require(abelian_invariants(A)['rank'] ==
                                                       cubic_cover(1)['rank'], 'missing cycle')),
        'illegal_branched_filling_changes_answer': True,
    }
    return {'status': 'EXACT-COMPUTATION-SCOPED', 'python': platform.python_version(),
            'sympy': sp.__version__, 'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'cyclic_covers': covers, 'fox_certificate': fox, 'nonabelian_curve_controls': family_controls,
            'trefoil_filling_checks': trefoil_checks(monodromy_degree),
            'enumeration_scope': 'First-generator conjugacy representatives; duplicates under its centralizer retained.',
            's3_filling_control': {'legal': legal, 'illegal_all_cycles': illegal},
            'mutations': mutations, 'independent_review': False, 'unrestricted_JC2_certificate': False}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-degree', type=int, default=12)
    parser.add_argument('--monodromy-degree', type=int, default=5)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    require(1 <= args.max_degree <= 40, 'max-degree must be 1..40')
    require(2 <= args.monodromy_degree <= 6, 'monodromy-degree must be 2..6')
    report = run(args.max_degree, args.monodromy_degree)
    text = json.dumps(report, indent=2, sort_keys=True) + '\n'
    if args.output:
        args.output.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
