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

