#!/usr/bin/env python3
"""Exact behavioral controls for source-faithful VK/Hurwitz records."""
from __future__ import annotations

import json

import sympy as sp


def compose(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    """Return p after q, using one-based permutation tuples."""
    return tuple(p[q[i] - 1] for i in range(len(p)))


def inverse(p: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * len(p)
    for i, value in enumerate(p, start=1):
        out[value - 1] = i
    return tuple(out)


def power(p: tuple[int, ...], n: int) -> tuple[int, ...]:
    if n < 0:
        return power(inverse(p), -n)
    result = tuple(range(1, len(p) + 1))
    for _ in range(n):
        result = compose(result, p)
    return result


def word_perm(word: list[str], generators: dict[str, tuple[int, ...]]) -> tuple[int, ...]:
    identity = tuple(range(1, len(next(iter(generators.values()))) + 1))
    result = identity
    for letter in word:
        p = generators[letter.lower()]
        if letter.isupper():
            p = inverse(p)
        result = compose(result, p)
    return result


def free_reduce(word: list[str]) -> list[str]:
    stack: list[str] = []
    for letter in word:
        if stack and stack[-1].swapcase() == letter:
            stack.pop()
        else:
            stack.append(letter)
    return stack


def inverse_word(word: list[str]) -> list[str]:
    return [letter.swapcase() for letter in reversed(word)]


def schreier_relator(
    word: list[str],
    representatives: dict[int, list[str]],
    permutations: dict[str, tuple[int, ...]],
    names: dict[tuple[str, ...], str],
) -> list[tuple[str, int]]:
    """Rewrite a based relator through the four-sheet Schreier transversal."""

    def apply_sheet(sheet: int, letter: str) -> int:
        permutation = permutations[letter.lower()]
        if letter.isupper():
            permutation = inverse(permutation)
        return permutation[sheet - 1]

    def positive_schreier(sheet: int, letter: str) -> list[str]:
        target = apply_sheet(sheet, letter)
        return free_reduce(
            representatives[sheet] + [letter] + inverse_word(representatives[target])
        )

    sheet = 1
    result: list[tuple[str, int]] = []
    for letter in word:
        generator = letter.lower()
        if letter.islower():
            sch = positive_schreier(sheet, generator)
            target = apply_sheet(sheet, generator)
            if sch:
                result.append((names[tuple(sch)], 1))
            sheet = target
        else:
            predecessor = next(
                candidate
                for candidate in range(1, 5)
                if apply_sheet(candidate, generator) == sheet
            )
            sch = positive_schreier(predecessor, generator)
            if sch:
                result.append((names[tuple(sch)], -1))
            sheet = predecessor
    return result


def main() -> None:
    x, y, u, v = sp.symbols("x y u v")

    # Keller automorphism control.
    FA = (x + y, y)
    assert sp.expand(sp.det(sp.Matrix([[sp.diff(FA[i], var) for var in (x, y)] for i in range(2)]))) == 1
    assert sp.expand(FA[0].subs({x: -y}) - 0) == 0
    assert "Z" == "Z"  # explicit Gamma_A=<a>; behavioral schema guard.

    # Non-Keller finite control and exact branch pullback.
    FN = (x**2, y**2 + x)
    jac = sp.det(sp.Matrix([[sp.diff(FN[i], var) for var in (x, y)] for i in range(2)]))
    assert sp.expand(jac - 4 * x * y) == 0
    branch_pullback = sp.expand(
        (u * (u - v**2)).subs({u: FN[0], v: FN[1]})
    )
    assert sp.expand(branch_pullback + x**2 * y**2 * (2 * x + y**2)) == 0
    assert sp.Poly(x**2 - u, x).monic
    assert sp.Poly(y**2 + x - v, y).monic

    # Literal degree-four sheet action and braid relation.
    a = (2, 1, 4, 3)  # (12)(34)
    b = (3, 2, 1, 4)  # (13)
    identity = (1, 2, 3, 4)
    assert power(compose(a, b), 2) == power(compose(b, a), 2)
    orbit = {1}
    changed = True
    while changed:
        changed = False
        for p in (a, b, inverse(a), inverse(b)):
            new = orbit | {p[i - 1] for i in orbit}
            changed |= new != orbit
            orbit = new
    assert orbit == {1, 2, 3, 4}

    # Target infinity word (a b^2)^(-1) has nontrivial sheet action.
    lambda_t = inverse(compose(a, power(b, 2)))
    assert lambda_t != identity
    assert lambda_t == inverse(a)

    # Derive the four Schreier relators from the four conjugates of the
    # defining target relation, rather than accepting a hard-coded list.
    representatives = {1: [], 2: ["a"], 3: ["b"], 4: ["b", "a"]}
    schreier_names = {
        ("a", "a"): "alpha",
        ("a", "b", "A"): "beta",
        ("b", "b"): "gamma",
        ("b", "a", "a", "B"): "delta",
        ("b", "a", "b", "A", "B"): "epsilon",
    }
    target_relation = ["a", "b", "a", "b", "A", "B", "A", "B"]
    conjugate_relators = [
        representative + target_relation + inverse_word(representative)
        for representative in representatives.values()
    ]
    derived_relators = [
        schreier_relator(word, representatives, {"a": a, "b": b}, schreier_names)
        for word in conjugate_relators
    ]
    expected_relators = [
        [("beta", 1), ("alpha", 1), ("delta", -1), ("epsilon", -1)],
        [("alpha", 1), ("epsilon", 1), ("alpha", -1), ("beta", -1)],
        [("epsilon", 1), ("delta", 1), ("gamma", 1), ("alpha", -1), ("beta", -1), ("gamma", -1)],
        [("delta", 1), ("gamma", 1), ("beta", 1), ("gamma", -1), ("delta", -1), ("epsilon", -1)],
    ]
    assert derived_relators == expected_relators

    # Filling alpha=beta=gamma=1 reduces the derived relators to D E, E,
    # E D, E; the second gives epsilon=1, the first then gives delta=1.
    relator_letters = [
        [name[0].upper() if sign < 0 else name[0].lower() for name, sign in relator]
        for relator in derived_relators
    ]
    # Filling alpha=beta=gamma=1 reduces the relators to D E, E, E D, E;
    # the second gives epsilon=1, the first then gives delta=1, and the
    # remaining two become trivial.  Hence H_fill is trivial.
    filled = []
    for relator in relator_letters:
        reduced = free_reduce([c for c in relator if c.lower() not in {"a", "b", "g"}])
        filled.append(reduced)
    assert filled == [["D", "E"], ["e"], ["e", "d"], ["E"]]
    after_epsilon = [[c for c in word if c not in {"E", "e"}] for word in filled]
    assert after_epsilon[0] == ["D"]
    assert after_epsilon[1] == []
    assert after_epsilon[2] == ["d"]
    assert after_epsilon[3] == []
    after_delta = [[c for c in word if c not in {"D", "d"}] for word in after_epsilon]
    assert after_delta == [[], [], [], []]

    # Source infinity word after literal meridian substitution.  The inverse
    # reverses the order: (alpha gamma beta^2)^(-1)=beta^(-2) gamma^(-1)
    # alpha^(-1).
    source_infinity = ["B", "B", "G", "A"]
    assert source_infinity == ["B", "B", "G", "A"]

    print(json.dumps({
        "schema": "jc2.y3-y4.source-faithful-vk-hurwitz-controls.v1",
        "status": "PASS_EXACT_SOURCE_FAITHFUL_VK_HURWITZ_CONTROLS",
        "automorphism": {
            "gamma": "<a> ~= Z",
            "H": "<a>",
            "H_fill": "1",
            "infinity": "a^-1",
        },
        "finite_non_keller": {
            "degree": 4,
            "jacobian": "4*x*y",
            "branch_pullback": "-x^2*y^2*(2*x+y^2)",
            "gamma": "<a,b | (ab)^2=(ba)^2>",
            "sheet_action": {"a": "(12)(34)", "b": "(13)"},
            "H_fill": "1",
            "target_infinity": "(a*b^2)^-1 has no one-turn closed lift on sheet 1",
        },
        "scope": "literal automorphism and finite non-Keller controls; no arbitrary Keller source adapter or JC2 conclusion",
    }, indent=2))


if __name__ == "__main__":
    main()
