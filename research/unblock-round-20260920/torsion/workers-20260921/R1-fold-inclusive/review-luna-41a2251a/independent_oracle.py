#!/usr/bin/env python3
"""Independent finite-word oracle for the R1 fold-inclusive packet.

This deliberately does not import freegrp.py or fold_chain.py.  It parses the
literal DATA assignment, implements the right Artin action independently, and
checks the fold identities on every frozen word file.  It also runs the small
permutation frame control and a deliberate mutated-word negative control.
It does not attempt to certify the actual C/284 tube adapter or a GAP index.
"""

from __future__ import annotations

import ast
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def inverse(word):
    return [-letter for letter in reversed(word)]


def apply_images(images, word):
    out = []
    for letter in word:
        image = images[letter] if letter > 0 else inverse(images[-letter])
        out = reduce_word(out + image)
    return out


def artin_action(word, braid, n):
    """Right action, g_i.s_i=g_i g_(i+1) g_i^-1 and g_(i+1).s_i=g_i."""
    current = list(word)
    for letter in braid:
        i = abs(letter)
        images = {j: [j] for j in range(1, n + 1)}
        if letter > 0:
            images[i] = [i, i + 1, -i]
            images[i + 1] = [i]
        else:
            images[i] = [i + 1]
            images[i + 1] = [-(i + 1), i, i + 1]
        current = apply_images(images, current)
    return current


def load_data(path):
    tree = ast.parse(path.read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "DATA"
            for target in node.targets
        ):
            return ast.literal_eval(node.value)
    raise ValueError(f"no literal DATA assignment in {path}")


def check_word_files():
    files = [
        path for path in sorted(ROOT.glob("*_words.py"))
        if path.name != "fold_tube_words.py"
    ]
    fold_count = 0
    identity_count = 0
    central_failures = []
    for path in files:
        data = load_data(path)
        n = data["n"]
        # The cocycle code assumes every Artin image has a positive central
        # meridian.  Check that assumption independently for every word file.
        for factor_index, braid in enumerate(data["words"]):
            for sheet in range(1, n + 1):
                image = artin_action([sheet], braid, n)
                if len(image) % 2 != 1 or image[len(image) // 2] <= 0:
                    central_failures.append((path.name, factor_index, sheet, image))

        for piece in data["pieces"]:
            if piece["expsum"] != 1 or len(piece["strands"]) != 2:
                continue
            fold_count += 1
            gamma_inv = inverse(piece["gamma"])
            x = artin_action([piece["strands"][0]], gamma_inv, n)
            y = artin_action([piece["strands"][1]], gamma_inv, n)
            beta = data["words"][piece["braid"]]
            expected_x = reduce_word(x + y + inverse(x))
            assert artin_action(x, beta, n) == expected_x, (
                path.name,
                piece["braid"],
                "x.beta != x y x^-1",
            )
            assert artin_action(y, beta, n) == x, (
                path.name,
                piece["braid"],
                "y.beta != x",
            )
            identity_count += 2

    assert files, "no frozen DATA files found"
    assert not central_failures, central_failures
    return len(files), fold_count, identity_count


def compose(first, second):
    # (first then second), on points represented by 1-based tuples.
    return tuple(second[first[i] - 1] for i in range(len(first)))


def inverse_perm(permutation):
    result = [0] * len(permutation)
    for i, value in enumerate(permutation, 1):
        result[value - 1] = i
    return tuple(result)


def generated_group(generators):
    identity = tuple(range(1, len(generators[0]) + 1))
    group = {identity}
    frontier = [identity]
    while frontier:
        current = frontier.pop()
        for generator in generators:
            for next_element in (
                compose(current, generator),
                compose(current, inverse_perm(generator)),
            ):
                if next_element not in group:
                    group.add(next_element)
                    frontier.append(next_element)
    return group


def check_frame_control():
    transposition = (2, 1, 3)
    wrong = (1, 3, 2)
    wrong_fold = compose(compose(wrong, transposition), inverse_perm(wrong))
    tube_group = generated_group([transposition])
    wrong_group = generated_group([transposition, wrong_fold])
    orbit = {element[0] for element in wrong_group}
    assert len(tube_group) == 2
    assert len(wrong_group) == 6 and orbit == {1, 2, 3}
    assert transposition[2] == 3 and wrong_fold[2] != 3
    return len(tube_group), len(wrong_group), sorted(orbit)


def check_mutation():
    data = load_data(ROOT / "R295_straight_m4_3_words.py")
    piece = next(
        piece for piece in data["pieces"]
        if piece["expsum"] == 1 and len(piece["strands"]) == 2
    )
    n = data["n"]
    gamma_inv = inverse(piece["gamma"])
    x = artin_action([piece["strands"][0]], gamma_inv, n)
    y = artin_action([piece["strands"][1]], gamma_inv, n)
    beta = list(data["words"][piece["braid"]])
    beta[-1] = 1  # in-memory mutation only; do not alter the frozen packet
    return artin_action(x, beta, n) != reduce_word(x + y + inverse(x))


if __name__ == "__main__":
    files, folds, identities = check_word_files()
    frame = check_frame_control()
    assert check_mutation()
    print(
        f"PASS: {files} DATA files, {folds} fold pieces, "
        f"{identities} Artin identities; central cocycle assumptions hold"
    )
    print(f"PASS: independent frame control tube/wrong group orders={frame[:2]}, orbit={frame[2]}")
    print("PASS: deliberate fold-word mutation falsifies the first fold identity")
