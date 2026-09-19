#!/usr/bin/env python3
"""Exact control for the first Y3 source-record bridge.

This is deliberately not a second H_fill/Schreier certificate.  It checks a
smaller under-determination statement: identical local sheet permutations and
local retained-meridian labels admit two exact global group completions with
different stabilizer presentations.  It also checks that a based retained
word is not determined by its local permutation.  The fixture is synthetic;
it is not a plane-divisor complement or a Keller source.
"""
from __future__ import annotations

import copy
import hashlib
import json
import platform
import sys
import time
from pathlib import Path
from typing import Any, Iterable


HERE = Path(__file__).resolve().parent
INPUT = HERE / "source-record-gap-control.json"
NOTE = HERE / "159-y3-source-record-gap.md"
RECEIPT = HERE / "source-record-gap-receipt.json"


Word = list[list[Any]]
Permutation = list[int]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fail(message: str) -> None:
    raise AssertionError(message)


def compose(left: Permutation, right: Permutation) -> Permutation:
    """Return the product left*right in the right-action convention."""
    return [left[right[i]] for i in range(len(left))]


def inverse(permutation: Permutation) -> Permutation:
    result = [0] * len(permutation)
    for i, image in enumerate(permutation):
        result[image] = i
    return result


def word_permutation(word: Word, permutations: dict[str, Permutation]) -> Permutation:
    n = len(next(iter(permutations.values())))
    result = list(range(n))
    for generator, exponent in word:
        permutation = permutations[generator]
        if exponent == -1:
            permutation = inverse(permutation)
        elif exponent != 1:
            fail(f"unsupported exponent {exponent}")
        result = compose(result, permutation)
    return result


def identity_permutation(n: int) -> Permutation:
    return list(range(n))


def orbit(permutations: dict[str, Permutation], start: int = 0) -> set[int]:
    reached = {start}
    changed = True
    while changed:
        changed = False
        for permutation in permutations.values():
            for point in tuple(reached):
                for image in (permutation[point], inverse(permutation)[point]):
                    if image not in reached:
                        reached.add(image)
                        changed = True
    return reached


def free_reduce(word: Word) -> Word:
    reduced: Word = []
    for generator, exponent in word:
        if exponent not in (-1, 1):
            fail("free reduction expects signed unit exponents")
        if reduced and reduced[-1][0] == generator and reduced[-1][1] == -exponent:
            reduced.pop()
        else:
            reduced.append([generator, exponent])
    return reduced


def mod2_rank(rows: list[list[int]], columns: int) -> int:
    rows = [sum((bit & 1) << j for j, bit in enumerate(row)) for row in rows]
    rank = 0
    for column in range(columns):
        pivot = next((i for i in range(rank, len(rows)) if (rows[i] >> column) & 1), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(len(rows)):
            if i != rank and ((rows[i] >> column) & 1):
                rows[i] ^= rows[rank]
        rank += 1
    return rank


def schreier_edge(state: int, generator: str) -> tuple[int, list[list[Any]]]:
    """Index-two Schreier edge table for t_0=1, t_1=a.

    z is the temporary H-generator represented by a^2.  It is removed by
    the a^2 relator in every completion.  u=b and v=aba^{-1} are the two
    surviving edges.
    """
    if generator == "a" and state == 0:
        return 1, []
    if generator == "a" and state == 1:
        return 0, [["z", 1]]
    if generator == "b" and state == 0:
        return 0, [["u", 1]]
    if generator == "b" and state == 1:
        return 1, [["v", 1]]
    fail(f"unknown positive edge ({state}, {generator})")


def inverse_edge(state: int, generator: str, permutations: dict[str, Permutation]) -> tuple[int, list[list[Any]]]:
    positive = permutations[generator]
    predecessor = inverse(positive)[state]
    next_state, edge_word = schreier_edge(predecessor, generator)
    assert next_state == state
    return predecessor, [[name, -exponent] for name, exponent in reversed(edge_word)]


def rewrite_from_state(
    state: int,
    word: Word,
    permutations: dict[str, Permutation],
) -> tuple[int, Word]:
    hword: Word = []
    for generator, exponent in word:
        if exponent == 1:
            state, edge_word = schreier_edge(state, generator)
        elif exponent == -1:
            state, edge_word = inverse_edge(state, generator, permutations)
        else:
            fail("unsupported exponent in relator")
        hword.extend(edge_word)
    return state, hword


def remove_z(word: Word) -> Word:
    return [[name, exponent] for name, exponent in word if name != "z"]


def h_word_to_gamma(word: Word) -> Word:
    """Expand u=b and v=aba^{-1} back to Gamma words."""
    expansion = {
        "u": [["b", 1]],
        "v": [["a", 1], ["b", 1], ["a", -1]],
    }
    result: Word = []
    for generator, exponent in word:
        if generator not in expansion or exponent not in (-1, 1):
            fail(f"unknown H-word symbol {generator}^{exponent}")
        block = expansion[generator]
        if exponent == 1:
            result.extend(block)
        else:
            result.extend([[name, -power] for name, power in reversed(block)])
    return result


def normalize_h_relators(completion: dict[str, Any], permutations: dict[str, Permutation]) -> list[Word]:
    relators: list[Word] = []
    for state in (0, 1):
        for relator in completion["presentation"]["relators"]:
            final_state, hword = rewrite_from_state(state, relator, permutations)
            assert final_state == state, (state, relator, final_state)
            hword = free_reduce(remove_z(hword))
            if hword:
                relators.append(hword)
    return relators


def check_completion(local: dict[str, Any], completion: dict[str, Any]) -> dict[str, Any]:
    assert completion["presentation"]["generators"] == local["generators"]
    permutations = completion["cover_action"]["permutations"]
    assert permutations == local["permutations"]
    n = local["degree_N"]
    identity = identity_permutation(n)
    for relator in completion["presentation"]["relators"]:
        assert word_permutation(relator, permutations) == identity
    assert orbit(permutations) == set(local["sheets"])

    target = local["retained_local_meridian"]["target_generator"]
    assert permutations[target] == identity

    h_relators = normalize_h_relators(completion, permutations)
    expected = completion["stabilizer_expectation"]["h_relators_after_a2_elimination"]
    assert h_relators == expected, (completion["id"], h_relators, expected)

    rows: list[list[int]] = []
    for relator in h_relators:
        row = [0, 0]
        for generator, exponent in relator:
            if generator not in {"u", "v"}:
                fail(f"unexpected H-generator {generator}")
            row[{"u": 0, "v": 1}[generator]] ^= exponent & 1
        rows.append(row)
    rank = 2 - mod2_rank(rows, 2)
    assert rank == completion["stabilizer_expectation"]["mod2_abelianization_rank"]

    # The two path options have the same local b-permutation.  In the free
    # completion they are genuinely distinct reduced H-words.
    options = completion["based_retained_word_options"]
    assert free_reduce(options["identity_path"]) == [["u", 1]]
    assert free_reduce(options["conjugated_path"]) == [["v", 1], ["u", 1], ["v", -1]]
    for option in options.values():
        assert word_permutation(h_word_to_gamma(option), permutations) == identity

    return {
        "id": completion["id"],
        "gamma_relator_count": len(completion["presentation"]["relators"]),
        "h_relators": h_relators,
        "h_mod2_abelianization_rank": rank,
        "transitive": True,
        "retained_local_permutation": permutations[target],
    }


def validate(record: dict[str, Any]) -> dict[str, Any]:
    assert record["schema"] == "jc2.y3.source-record-gap-control.v1"
    assert record["record_type"] == "synthetic-global-completion-under-determination"
    assert record["source_bridge_status"] == "MISSING"
    assert record["realized_source"] is False
    local = record["visible_local_packet"]
    assert local["degree_N"] == 2
    assert local["sheets"] == [0, 1]
    assert local["generators"] == ["a", "b"]
    assert local["permutations"]["a"] == [1, 0]
    assert local["permutations"]["b"] == [0, 1]
    assert local["retained_local_meridian"]["target_generator"] == "b"
    assert local["retained_local_meridian"]["based_word"] == "UNRECOVERED"

    completions = record["global_completions"]
    assert [item["id"] for item in completions] == [
        "free-global-completion",
        "commuting-global-completion",
    ]
    results = [check_completion(local, item) for item in completions]
    assert results[0]["h_mod2_abelianization_rank"] == 2
    assert results[1]["h_mod2_abelianization_rank"] == 1
    assert results[0]["h_relators"] == []
    assert results[1]["h_relators"] == [
        [["v", 1], ["u", -1]],
        [["u", 1], ["v", -1]],
    ]
    assert completions[0]["hidden_global_relations"] == []
    assert completions[1]["hidden_global_relations"]
    assert local["local_relations"] == [
        [["a", 1], ["a", 1]]
    ]
    assert completions[0]["presentation"]["relators"] == local["local_relations"]
    assert completions[1]["presentation"]["relators"][:1] == local["local_relations"]
    assert completions[1]["presentation"]["relators"][1] not in local["local_relations"]

    free_paths = completions[0]["based_retained_word_options"]
    assert free_reduce(free_paths["identity_path"]) != free_reduce(free_paths["conjugated_path"])
    # Both are H-words and therefore act trivially on the sheet set.
    assert results[0]["retained_local_permutation"] == [0, 1]
    assert record["required_source_global_fields"] == [
        "exact_target_divisor_equation",
        "certified_van_kampen_presentation_of_Gamma",
        "complete_infinity_relations",
        "actual_cover_action_on_the_chosen_sheet_set",
        "factorization_of_the_source_pullback_divisor",
        "based_paths_for_each_retained_prime",
        "source_labelled_retained_words_in_H",
    ]
    return {"completions": results}


def main() -> None:
    started = time.monotonic()
    record = json.loads(INPUT.read_text(encoding="utf-8"))
    result = validate(record)

    # Behavioral controls: the verifier must reject a local action that no
    # longer matches the retained one-turn identity, and a completion that
    # silently drops the global relation which distinguishes it.
    mutated_local = copy.deepcopy(record)
    mutated_local["visible_local_packet"]["permutations"]["b"] = [1, 0]
    try:
        validate(mutated_local)
    except AssertionError:
        local_mutation_rejected = True
    else:
        local_mutation_rejected = False
    assert local_mutation_rejected

    mutated_relation = copy.deepcopy(record)
    mutated_relation["global_completions"][1]["presentation"]["relators"] = [
        [["a", 1], ["a", 1]]
    ]
    try:
        validate(mutated_relation)
    except AssertionError:
        relation_mutation_rejected = True
    else:
        relation_mutation_rejected = False
    assert relation_mutation_rejected

    receipt = {
        "schema": "jc2.y3.source-record-gap-receipt.v1",
        "status": "PASS_EXACT_LOCAL_PACKET_UNDERDETERMINATION_WITH_SCOPE",
        "record_id": record["record_id"],
        "record_type": record["record_type"],
        "source_bridge_status": record["source_bridge_status"],
        "realized_source": record["realized_source"],
        "completion_results": result["completions"],
        "same_visible_packet": True,
        "local_action_mutation_rejected": local_mutation_rejected,
        "global_relation_mutation_rejected": relation_mutation_rejected,
        "first_unsupported_bridge": record["first_unsupported_bridge"],
        "nonclaims": record["nonclaims"],
        "input_sha256": sha256(INPUT),
        "note_sha256": sha256(NOTE),
        "python": sys.version,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.monotonic() - started, 6),
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(receipt["status"])


if __name__ == "__main__":
    main()
