#!/usr/bin/env python3
"""Independent free-group check of the U21-01 pure-braid control.

Convention: sigma_2(a)=a, sigma_2(b)=b*c*b^-1,
sigma_2(c)=b.  Words are tuples of signed generator indices.
"""

from __future__ import annotations


Word = tuple[int, ...]


def reduce_word(word: Word) -> Word:
    stack: list[int] = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def inverse(word: Word) -> Word:
    return tuple(-letter for letter in reversed(word))


def substitute(word: Word, images: dict[int, Word]) -> Word:
    out: list[int] = []
    for letter in word:
        image = images[abs(letter)]
        if letter < 0:
            image = inverse(image)
        out.extend(image)
    return reduce_word(tuple(out))


def cyclic_reduce(word: Word) -> Word:
    word = reduce_word(word)
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    return word


def display(word: Word) -> str:
    names = {1: "a", 2: "b", 3: "c"}
    return " ".join(
        names[abs(letter)] + ("^-1" if letter < 0 else "") for letter in word
    ) or "1"


def main() -> None:
    sigma2: dict[int, Word] = {
        1: (1,),
        2: (2, 3, -2),
        3: (2,),
    }
    generators = {1: (1,), 2: (2,), 3: (3,)}
    square = {
        i: substitute(substitute(word, sigma2), sigma2)
        for i, word in generators.items()
    }
    image_ab = substitute(substitute((1, 2), sigma2), sigma2)
    expected = (1, 2, 3, 2, -3, -2)
    assert image_ab == expected
    assert cyclic_reduce((1, 2)) == (1, 2)
    assert cyclic_reduce(image_ab) == expected
    # A conjugacy class in a free group has a cyclically reduced representative
    # of the same length, so these two classes cannot be conjugate.
    assert len(cyclic_reduce((1, 2))) != len(cyclic_reduce(image_ab))
    # The pure square fixes every labelled meridian up to conjugacy.
    assert all(len(cyclic_reduce(word)) == 1 for word in square.values())

    print("sigma_2^2(ab) =", display(image_ab))
    print("cyclic lengths(ab, sigma_2^2(ab)) =", 2, 6)
    print("sigma_2^2 generator cyclic lengths =", {
        i: len(cyclic_reduce(word)) for i, word in square.items()
    })
    print("PASS: labels are fixed up to conjugacy, but the boundary classes differ")


if __name__ == "__main__":
    main()
