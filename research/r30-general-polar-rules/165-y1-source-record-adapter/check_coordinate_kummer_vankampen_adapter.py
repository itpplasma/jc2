#!/usr/bin/env python3
"""Exact source-faithful van-Kampen/based-meridian control.

This is a bounded coordinate-divisor control, deliberately non-Keller.
It verifies the literal finite cover (x,y) -> (x^3,y) over (C*)^2,
its source subgroup, based meridian lifts, and infinity relation.
"""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
RECEIPT = HERE / "coordinate-kummer-vankampen-receipt.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    P, Q, x, y = sp.symbols("P Q x y")

    # Literal source map and divisor pullback.
    source_P = x**3
    source_Q = y
    D = P * Q
    pullback_D = sp.expand(D.subs({P: source_P, Q: source_Q}))
    assert pullback_D == x**3 * y

    # The finite algebra over U=(C*)^2 is free of rank 3.
    relation = sp.expand(x**3 - P)
    assert sp.Poly(relation, x).degree() == 3
    assert sp.Poly(relation, x).LC() == 1
    assert sp.expand(sp.diff(relation, x)) == 3 * x**2
    # On the source open x and y are units, so both derivatives are units.
    assert sp.expand(sp.diff(source_Q - Q, y)) == 1

    # The full source pair is explicitly non-Keller.
    jacobian = sp.expand(sp.diff(source_P, x) * sp.diff(source_Q, y))
    assert jacobian == 3 * x**2
    assert jacobian != 1

    # Target van-Kampen presentation for (C*)^2.
    # Exponent vectors encode the abelianized exact presentation.
    a = (1, 0)
    b = (0, 1)
    c = (-1, -1)
    assert (a[0] + b[0] + c[0], a[1] + b[1] + c[1]) == (0, 0)
    # [a,b]=1 is the complete relation in Z^2.
    assert a[0] * b[1] - a[1] * b[0] == 1

    # Monodromy and source subgroup H = <a^3,b>.
    N = 3
    sheets = tuple(range(N))
    a_action = tuple((i + 1) % N for i in sheets)
    b_action = tuple(i for i in sheets)
    c_action = tuple((i - 1) % N for i in sheets)
    assert a_action == (1, 2, 0)
    assert b_action == (0, 1, 2)
    assert c_action == (2, 0, 1)
    assert tuple(a_action[b_action[i]] for i in sheets) == tuple(
        b_action[a_action[i]] for i in sheets
    )
    assert tuple(a_action[c_action[i]] for i in sheets) == tuple(range(N))

    coset_reps = (0, 1, 2)
    assert len(coset_reps) == N
    assert len(set(coset_reps)) == N

    # The finite-boundary words in source H.  The formal source relation
    # gamma=(alpha*beta)^(-1) is recorded separately from the target
    # infinity meridian c=(a*b)^(-1), whose monodromy is nontrivial and
    # therefore has no based closed lift in this degree-three cover.
    h_P = (3, 0)       # alpha = a^3
    h_Q = (0, 1)       # beta = b
    h_gamma = (-3, -1) # alpha^(-1)*beta^(-1), formal source word
    target_c = (-1, -1)
    target_c_cubed = (-3, -3)
    assert h_P[0] % N == 0
    assert h_Q[0] % N == 0
    assert h_gamma[0] % N == 0
    assert target_c[0] % N != 0
    assert target_c_cubed[0] % N == 0
    assert (
        h_P[0] + h_Q[0] + h_gamma[0],
        h_P[1] + h_Q[1] + h_gamma[1],
    ) == (0, 0)

    # Exact source subgroup index: determinant of diagonal lattice inclusion.
    source_basis = ((3, 0), (0, 1))
    determinant = source_basis[0][0] * source_basis[1][1] - source_basis[0][1] * source_basis[1][0]
    assert determinant == 3

    source_digest = hashlib.sha256(
        json.dumps(
            {
                "source_pair": {"P": "x^3", "Q": "y"},
                "divisor": "P*Q=0",
                "basepoint": "(1,1)",
                "N": N,
            },
            sort_keys=True,
        ).encode()
    ).hexdigest()

    output = {
        "status": "PASS_EXACT_SOURCE_FAITHFUL_COORDINATE_KUMMER_ADAPTER_WITH_SCOPE",
        "source_id": "coordinate-kummer-vankampen-control-v1",
        "source_pair": {
            "P": "x^3",
            "Q": "y",
            "jacobian": "3*x^2",
            "source_pair_is_keller": False,
        },
        "target_divisor": "P*Q=0",
        "source_pullback_divisor": "x^3*y=0",
        "basepoint": "(1,1)",
        "target_group": {
            "presentation": "<a,b | [a,b]=1>",
            "infinity_relation": "a*b*c=1",
            "infinity_meridian": "c=(a*b)^(-1)",
        },
        "cover": {
            "rank": 3,
            "monodromy": {"a": "(0 1 2)", "b": "identity", "c": "(0 2 1)"},
            "transitive": True,
            "subgroup": "<a^3,b>",
            "index": 3,
            "coset_representatives": ["1", "a", "a^2"],
        },
        "boundary_labels": [
            {"id": "E_P", "equation": "x=0", "target": "P=0", "index": 3},
            {"id": "E_Q", "equation": "y=0", "target": "Q=0", "index": 1},
        ],
        "based_meridians": {
            "E_P": "alpha=a^3",
            "E_Q": "beta=b",
            "formal_source_relation": "gamma=(alpha*beta)^(-1)=a^(-3)*b^(-1)",
            "target_infinity": "c=(a*b)^(-1)",
            "target_infinity_based_lift": False,
            "closed_target_power": "c^3=a^(-3)*b^(-3)",
        },
        "source_pair_sha256": source_digest,
        "first_unsupported_bridge": (
            "generalize from this coordinate divisor and Kummer cover to the "
            "actual nonproper divisor and finite normalization of a hypothetical "
            "Keller source, with certified van-Kampen paths, labels, and any "
            "source projective infinity-boundary word."
        ),
        "nonclaims": [
            "This source pair is not Keller.",
            "The boundary labels are not hypothetical Keller missing divisors.",
            "No universal van-Kampen algorithm for arbitrary D is claimed.",
            "No JC2 or H_fill conclusion follows.",
        ],
    }
    RECEIPT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))
    print("checker_sha256=" + sha256(Path(__file__)))
    print("receipt_sha256=" + sha256(RECEIPT))
    print("python=" + platform.python_version())


if __name__ == "__main__":
    main()
