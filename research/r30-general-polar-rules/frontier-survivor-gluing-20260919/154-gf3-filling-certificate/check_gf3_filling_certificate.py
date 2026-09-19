#!/usr/bin/env python3
"""Exact bounded GF-3/GF-4 filling certificates.

The input is deliberately a frozen, synthetic finite presentation.  The
checker does four things that are needed by the actual-source adapter:

* verifies a finite Gamma presentation and a transitive cover action;
* derives the index-N stabilizer H by deterministic Schreier rewriting;
* adds the supplied based retained-meridian words and computes H_fill;
* checks a finite cyclic quotient, or reports the exact retained relation
  on which that candidate quotient fails.

This is an interface/control, not a solver for an actual Keller source.  In
particular, a synthetic Gamma/action record cannot be substituted for
Gamma=pi_1(A^2-D) and its source-labelled retained paths.
"""
from __future__ import annotations

import hashlib
import json
import platform
import sys
from pathlib import Path
from typing import Iterable


HERE = Path(__file__).resolve().parent
INPUT = HERE / "gf3-synthetic-record.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_letter(token: str, generators: list[str]) -> tuple[str, int]:
    if token.endswith("^-1"):
        name, sign = token[:-3], -1
    else:
        name, sign = token, 1
    if name not in generators:
        raise AssertionError(f"unknown generator {name!r} in {token!r}")
    return name, sign


def parse_word(raw: Iterable[str], generators: list[str]) -> tuple[tuple[str, int], ...]:
    return tuple(parse_letter(token, generators) for token in raw)


def inverse_word(word: tuple[tuple[str, int], ...]) -> tuple[tuple[str, int], ...]:
    return tuple((name, -sign) for name, sign in reversed(word))


def concat(*words: tuple[tuple[str, int], ...]) -> tuple[tuple[str, int], ...]:
    result: list[tuple[str, int]] = []
    for word in words:
        for letter in word:
            if result and result[-1][0] == letter[0] and result[-1][1] == -letter[1]:
                result.pop()
            else:
                result.append(letter)
    return tuple(result)


def word_string(word: Iterable[tuple[str, int]]) -> str:
    values = []
    for name, sign in word:
        values.append(name if sign == 1 else f"{name}^-1")
    return " ".join(values) if values else "1"


def inverse_permutation(perm: list[int]) -> list[int]:
    inverse = [None] * len(perm)
    for index, image in enumerate(perm):
        if not isinstance(image, int) or not 0 <= image < len(perm) or inverse[image] is not None:
            raise AssertionError(f"not a permutation: {perm!r}")
        inverse[image] = index
    return [int(value) for value in inverse]


def apply_word(
    word: tuple[tuple[str, int], ...],
    sheet: int,
    permutations: dict[str, list[int]],
    inverses: dict[str, list[int]],
) -> int:
    current = sheet
    for name, sign in word:
        current = (permutations if sign == 1 else inverses)[name][current]
    return current


def free_reduce_h(word: Iterable[tuple[str, int]]) -> tuple[tuple[str, int], ...]:
    result: list[tuple[str, int]] = []
    for letter in word:
        if result and result[-1][0] == letter[0] and result[-1][1] == -letter[1]:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def h_word_string(word: Iterable[tuple[str, int]]) -> str:
    return word_string(free_reduce_h(word))


def direct_cyclic_eval(word: Iterable[tuple[str, int]], images: dict[str, int], modulus: int) -> int:
    """Independent additive evaluator for the finite cyclic certificate."""
    total = 0
    for name, sign in word:
        if name not in images:
            raise AssertionError(f"quotient image missing H generator {name}")
        total += sign * images[name]
    return total % modulus


def main() -> None:
    data = json.loads(INPUT.read_text())
    assert data["record_type"] == "synthetic-control"
    assert data["source_bridge_status"] == "MISSING"

    gamma = data["gamma_presentation"]
    generators = list(gamma["generators"])
    assert generators == sorted(generators), "generator order must be frozen"
    assert len(generators) == len(set(generators))

    permutations = {
        name: list(perm) for name, perm in data["cover_action"]["permutations"].items()
    }
    degree = int(data["cover_action"]["degree"])
    base_sheet = int(data["cover_action"]["base_sheet"])
    assert degree == len(permutations[generators[0]])
    assert 0 <= base_sheet < degree
    assert set(permutations) == set(generators)
    inverses = {name: inverse_permutation(perm) for name, perm in permutations.items()}

    gamma_relators = []
    for relator in gamma["relators"]:
        word = parse_word(relator["word"], generators)
        gamma_relators.append((relator["name"], relator.get("kind", "ordinary"), word))
        for sheet in range(degree):
            assert apply_word(word, sheet, permutations, inverses) == sheet

    infinity_relations = []
    relator_words = {word for _, _, word in gamma_relators}
    for relation in data["infinity_relations"]:
        word = parse_word(relation["word"], generators)
        assert word in relator_words, "infinity relation must be in Gamma presentation"
        infinity_relations.append((relation["name"], word))

    orbit = {base_sheet}
    changed = True
    while changed:
        changed = False
        for sheet in tuple(orbit):
            for name in generators:
                for sign in (1, -1):
                    target = apply_word(((name, sign),), sheet, permutations, inverses)
                    if target not in orbit:
                        orbit.add(target)
                        changed = True
    assert orbit == set(range(degree)), "cover action is not transitive"

    # Deterministic right Schreier transversal, rooted at the supplied base.
    representatives: dict[int, tuple[tuple[str, int], ...]] = {base_sheet: ()}
    queue = [base_sheet]
    while queue:
        sheet = queue.pop(0)
        for name in generators:
            target = apply_word(((name, 1),), sheet, permutations, inverses)
            if target not in representatives:
                representatives[target] = concat(representatives[sheet], ((name, 1),))
                queue.append(target)
    assert len(representatives) == degree

    tree_edges = set()
    for sheet, representative in representatives.items():
        for name in generators:
            target = apply_word(((name, 1),), sheet, permutations, inverses)
            if representatives.get(target) == concat(representative, ((name, 1),)):
                tree_edges.add((sheet, name))

    # The positive edges used by the transversal are exact tree identities.
    # Omit them from the H presentation instead of leaving those identities
    # implicit in an over-large free generating set.
    h_names = [
        f"s{sheet}_{name}"
        for sheet in range(degree)
        for name in generators
        if (sheet, name) not in tree_edges
    ]

    def h_generator(sheet: int, name: str) -> tuple[str, int]:
        return (f"s{sheet}_{name}", 1)

    def rewrite_stabilizer(word: tuple[tuple[str, int], ...]) -> tuple[tuple[str, int], ...]:
        current = base_sheet
        output: list[tuple[str, int]] = []
        for name, sign in word:
            target = apply_word(((name, sign),), current, permutations, inverses)
            if sign == 1:
                if (current, name) not in tree_edges:
                    output.append(h_generator(current, name))
            else:
                # The inverse edge is the inverse of the positive Schreier
                # generator based at the target sheet.
                if (target, name) not in tree_edges:
                    output.append((h_generator(target, name)[0], -1))
            current = target
        assert current == base_sheet, (
            f"word does not lie in H: {word_string(word)} ends on sheet {current}"
        )
        return free_reduce_h(output)

    h_relators = []
    for name, kind, relator in gamma_relators:
        for sheet in range(degree):
            conjugated = concat(
                representatives[sheet],
                relator,
                inverse_word(representatives[sheet]),
            )
            h_relators.append(
                {
                    "origin": name,
                    "kind": kind,
                    "sheet": sheet,
                    "h_word": rewrite_stabilizer(conjugated),
                }
            )

    subgroup = data["subgroup"]
    assert subgroup["base_sheet"] == base_sheet
    assert subgroup["expected_index"] == degree
    subgroup_checks = []
    subgroup_h_words = []
    for item in subgroup["generators"]:
        word = parse_word(item["word"], generators)
        endpoint = apply_word(word, base_sheet, permutations, inverses)
        assert endpoint == base_sheet
        subgroup_h_words.append(h_word_string(rewrite_stabilizer(word)))
        subgroup_checks.append(
            {
                "name": item["name"],
                "gamma_word": word_string(word),
                "h_word": h_word_string(rewrite_stabilizer(word)),
                "stabilizes_base_sheet": True,
            }
        )

    # The input claims an explicit generating list for H.  For this frozen
    # control we require it to contain each canonical non-tree Schreier
    # generator exactly once; membership in the stabilizer alone would not
    # certify that the supplied list is the actual index-N subgroup.
    assert set(subgroup_h_words) == set(h_names)
    assert len(subgroup_h_words) == len(h_names)

    case_results = []
    for case in data["cases"]:
        retained = []
        for meridian in case["retained_meridians"]:
            word = parse_word(meridian["word"], generators)
            assert apply_word(word, base_sheet, permutations, inverses) == base_sheet
            retained.append(
                {
                    "label": meridian["label"],
                    "source_prime": meridian["source_prime"],
                    "target_component": meridian["target_component"],
                    "based_path": meridian["based_path"],
                    "gamma_word": word_string(word),
                    "h_word": rewrite_stabilizer(word),
                }
            )

        quotient = case["candidate_quotient"]
        assert quotient["kind"] == "cyclic"
        modulus = int(quotient["modulus"])
        assert modulus > 1
        images = {name: int(value) % modulus for name, value in quotient["images"].items()}
        assert set(images) == set(h_names)

        base_relation_results = []
        for relation in h_relators:
            value = direct_cyclic_eval(relation["h_word"], images, modulus)
            base_relation_results.append(
                {
                    "origin": relation["origin"],
                    "sheet": relation["sheet"],
                    "h_word": h_word_string(relation["h_word"]),
                    "value_modulus": value,
                    "passes": value == 0,
                }
            )
        assert all(item["passes"] for item in base_relation_results)

        retained_results = []
        for meridian in retained:
            value = direct_cyclic_eval(meridian["h_word"], images, modulus)
            retained_results.append(
                {
                    "label": meridian["label"],
                    "gamma_word": meridian["gamma_word"],
                    "h_word": h_word_string(meridian["h_word"]),
                    "value_modulus": value,
                    "passes": value == 0,
                }
            )

        nonzero_image = [name for name, value in images.items() if value % modulus != 0]
        if all(item["passes"] for item in retained_results) and nonzero_image:
            status = "NONTRIVIAL_FINITE_QUOTIENT"
            certificate = {
                "group": f"Z/{modulus}Z",
                "nonzero_images": nonzero_image,
                "all_gamma_relations_pass": True,
                "all_retained_relations_pass": True,
                "conclusion": "H_fill is nontrivial",
            }
        else:
            killers = [item for item in retained_results if not item["passes"]]
            if killers:
                status = "CANDIDATE_KILLED_BY_RETAINED_RELATION"
                killer = killers[0]
                certificate = {
                    "group": f"Z/{modulus}Z",
                    "killer_label": killer["label"],
                    "killer_gamma_word": killer["gamma_word"],
                    "killer_h_word": killer["h_word"],
                    "killer_value_modulus": killer["value_modulus"],
                    "conclusion": "the supplied quotient does not descend to H_fill",
                }
            else:
                raise AssertionError("candidate has no nonzero image and no retained killer")

        assert status == case["expected_status"]
        case_results.append(
            {
                "name": case["name"],
                "status": status,
                "candidate_quotient": quotient["name"],
                "retained_relations": retained_results,
                "base_relations": base_relation_results,
                "certificate": certificate,
            }
        )

    # Independent behavioral oracle for the two deliberately fixed controls.
    assert case_results[0]["status"] == "NONTRIVIAL_FINITE_QUOTIENT"
    assert case_results[0]["certificate"]["nonzero_images"] == ["s1_b"]
    assert case_results[1]["status"] == "CANDIDATE_KILLED_BY_RETAINED_RELATION"
    assert case_results[1]["certificate"]["killer_h_word"] == "s1_b"
    assert case_results[1]["certificate"]["killer_value_modulus"] == 1

    result = {
        "status": "PASS_EXACT_GF3_SCHREIER_FILLING_CONTROLS",
        "record_id": data["record_id"],
        "record_type": data["record_type"],
        "source_bridge_status": data["source_bridge_status"],
        "input_sha256": sha256(INPUT),
        "checker_sha256": sha256(Path(__file__).resolve()),
        "python": platform.python_version(),
        "degree_N": degree,
        "gamma_generators": generators,
        "gamma_relators": [
            {"name": name, "kind": kind, "word": word_string(word)}
            for name, kind, word in gamma_relators
        ],
        "infinity_relations": [
            {"name": name, "word": word_string(word)} for name, word in infinity_relations
        ],
        "cover_action": permutations,
        "schreier_representatives": {
            str(sheet): word_string(word) for sheet, word in representatives.items()
        },
        "H_generators": h_names,
        "H_relators": [
            {
                "origin": relation["origin"],
                "kind": relation["kind"],
                "sheet": relation["sheet"],
                "h_word": h_word_string(relation["h_word"]),
            }
            for relation in h_relators
        ],
        "subgroup_generator_checks": subgroup_checks,
        "subgroup_generators_generate_H": True,
        "cases": case_results,
        "scope": "finite exact synthetic Gamma/H filling interface; two cyclic quotient controls",
        "first_unsupported_bridge": data["source_bridge_first_gap"],
        "nonclaims": [
            "the synthetic presentation is not pi_1(A^2-D) for a Keller source",
            "the supplied permutations are not an actual Keller cover action",
            "the retained words are not source-labelled meridians of a JC2 source",
            "a surviving quotient for this control does not prove a universal obstruction",
            "a killed candidate quotient does not prove H_fill=1",
            "H_fill=1 would still be only a necessary source condition",
            "no unrestricted JC2 conclusion is claimed",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, KeyError, ValueError, TypeError) as exc:
        print(f"FAIL_GF3_FILLING_CERTIFICATE: {exc}", file=sys.stderr)
        raise
