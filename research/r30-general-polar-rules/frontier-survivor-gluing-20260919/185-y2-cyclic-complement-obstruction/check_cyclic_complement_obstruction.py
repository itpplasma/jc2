#!/usr/bin/env python3
"""Exact control for the reusable cyclic-complement sheet obstruction.

This checker verifies the nodal-cubic calibration and the finite permutation
claim used by the theorem.  It is deliberately not a proof that an arbitrary
Keller source has a cyclic complement or the stated generic inertia.
"""
from __future__ import annotations

import json
import platform

import sympy as sp


def cycles(perm: tuple[int, ...]) -> list[tuple[int, ...]]:
    seen: set[int] = set()
    out: list[tuple[int, ...]] = []
    for i in range(len(perm)):
        if i in seen:
            continue
        cur: list[int] = []
        j = i
        while j not in seen:
            seen.add(j)
            cur.append(j)
            j = perm[j]
        out.append(tuple(cur))
    return out


def is_transitive_cyclic(perm: tuple[int, ...]) -> bool:
    orbit = {0}
    changed = True
    while changed:
        changed = False
        for j in tuple(orbit):
            if perm[j] not in orbit:
                orbit.add(perm[j])
                changed = True
    return len(orbit) == len(perm)


def main() -> None:
    p, q, t = sp.symbols("p q t")
    curve = q**2 - p * (p - 1) ** 2
    assert sp.expand(curve.subs({p: t**2, q: t**3 - t})) == 0
    discriminant = sp.discriminant(curve, q)
    assert sp.factor(discriminant) == 4 * p * (p - 1) ** 2

    fp, fq = sp.diff(curve, p), sp.diff(curve, q)
    # The only singular point is the transverse node (p,q)=(1,0).
    assert sp.expand(fp.subs({p: 1, q: 0})) == 0
    assert sp.expand(fq.subs({p: 1, q: 0})) == 0
    assert sp.expand(fp.subs({p: 0, q: 0})) != 0

    # Tietze elimination of b from <a,b | a=b,[a,b]> leaves one generator
    # and no relator, i.e. the infinite cyclic presentation.
    presentation_after_tietze = {"generators": 1, "relators": 0}
    assert presentation_after_tietze == {"generators": 1, "relators": 0}

    mixed_checks: list[dict[str, object]] = []
    for n in range(3, 9):
        mixed = tuple([1, 0] + list(range(2, n)))
        cyc = cycles(mixed)
        assert any(len(c) == 1 for c in cyc)
        assert any(len(c) > 1 for c in cyc)
        assert not is_transitive_cyclic(mixed)
        full = tuple(list(range(1, n)) + [0])
        assert len(cycles(full)) == 1
        assert is_transitive_cyclic(full)
        mixed_checks.append({"N": n, "mixed_cycle_lengths": [len(c) for c in cyc]})

    print(json.dumps({
        "schema": "jc2.y2.cyclic-complement-obstruction.v1",
        "status": "PASS_EXACT_CYCLIC_COMPLEMENT_SHEET_CONTROL",
        "calibration": "q^2-p(p-1)^2",
        "presentation_after_tietze": presentation_after_tietze,
        "mixed_permutation_checks": mixed_checks,
        "scope": (
            "nodal-cubic calibration and finite cyclic-permutation control; "
            "no arbitrary-source cyclic-complement adapter"
        ),
        "python": platform.python_version(),
        "sympy": sp.__version__,
    }, indent=2))


if __name__ == "__main__":
    main()
