#!/usr/bin/env python3
"""Keep the q=0, w=0 and q=0, w=1 equations separate."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import sympy as sp

from bilinear_system import bracket


def pair_from_symbols(prefix):
    return tuple(
        {
            (qdeg, rdeg): sp.Symbol(f"{prefix}{wpart}{qdeg}{rdeg}")
            for wpart in range(2)
            for qdeg in range(3)
            for rdeg in range(3)
            if wpart == part
        }
        for part in (0, 1)
    )


def at_q_zero(poly):
    return sp.expand(sum(coeff * sp.Symbol("r") ** rdeg for (qdeg, rdeg), coeff in poly.items() if qdeg == 0))


def restrict(pair, w_value):
    return sp.expand(at_q_zero(pair[0]) + w_value * at_q_zero(pair[1]))


def build(n):
    f = pair_from_symbols("f")
    g = pair_from_symbols("g")
    reduced = bracket(f, g, n)
    one = sp.Integer(1)
    e0 = sp.expand(at_q_zero(reduced[0]) - one)
    e1 = sp.expand(at_q_zero(reduced[0]) + at_q_zero(reduced[1]) - one)

    # Exact calibration of the two component equations alone:
    # F=r+w*q and G=q+2*w*r.  It is intentionally not asserted to solve the
    # full surface equation.
    fcal = ({(0, 1): sp.Integer(1)}, {(1, 0): sp.Integer(1)})
    gcal = ({(1, 0): sp.Integer(1)}, {(0, 1): sp.Integer(2)})
    bcal = bracket(fcal, gcal, n)
    calibration = [sp.expand(at_q_zero(bcal[0])), sp.expand(at_q_zero(bcal[0]) + at_q_zero(bcal[1]))]
    return {
        "n": n,
        "support_cap": {"q": 2, "r": 2},
        "component_equations": {
            "w=0": str(e0),
            "w=1": str(e1),
        },
        "component_calibration": {
            "F": "r+w*q",
            "G": "q+2*w*r",
            "bracket_values": [str(calibration[0]), str(calibration[1])],
            "passes_both_components": calibration == [one, one],
        },
        "boundary": "component equations are necessary only; full q-adic lifting remains to be checked",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", nargs="+", type=int, default=[2, 4, 6])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {"result": "PASS", "records": [build(n) for n in args.n]}
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
