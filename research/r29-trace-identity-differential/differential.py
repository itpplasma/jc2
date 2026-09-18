#!/usr/bin/env python3
"""Differential test of the R27 trace identity. Not a JC2 proof.

PLAN.md item R27-A carries the identity
    Tr(f)(c,d) = - sum_gamma Res_gamma( f dQ/(Q-d) )
as AUTHOR-PROOF from two independent derivations, both awaiting cross-review.
`../r27-trace-residue/check_trace_identity_controls.py` implements both sides
independently -- `trace_oracle` from a lex shape basis (no parametrization)
and `residue_side` from residues along a supplied parametrization -- but
exercises them on only four hand-picked (P,Q) controls.

This runs the same two implementations against each other on proposed inputs.
A surviving disagreement refutes a standing AUTHOR-PROOF claim; wide agreement
is evidence for the cross-review PLAN.md asks for.

Every proposal is mechanically validated first: the parametrization must
actually satisfy P(x(t),y(t)) = c identically. A model that supplies a wrong
parametrization is rejected here, not counted as a disagreement.
"""
from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp

x, y, c, d, t = sp.symbols("x y c d t")


def _load():
    """Import the checker without running its main()."""
    src = (Path(__file__).resolve().parents[1] / "r27-trace-residue"
           / "check_trace_identity_controls.py").read_text()
    src = src.split("def main()")[0]
    ns: dict = {}
    exec(compile(src, "check_trace_identity_controls.py", "exec"), ns)
    return ns


NS = _load()


def validate(P, param) -> bool:
    """The parametrization must lie on the fibre P = c, identically in t."""
    xt, yt = param
    return sp.simplify(sp.cancel(P.subs({x: xt, y: yt}) - c)) == 0


def compare(P, Q, f, param, punctures, order: int = 12):
    """Return ('agree'|'DISAGREE'|'invalid'|'error', detail)."""
    if not validate(P, param):
        return "invalid", "parametrization does not satisfy P = c"
    try:
        lhs, _mu = NS["trace_oracle"](P, Q, f)
        rhs, _parts = NS["residue_side"](param, punctures, Q, f, order)
        diff = sp.cancel(sp.together(lhs - rhs))
        if sp.simplify(diff) == 0:
            return "agree", sp.nsimplify(lhs)
        return "DISAGREE", {"lhs": lhs, "rhs": rhs, "diff": diff}
    except Exception as exc:  # a side that cannot be evaluated is not a refutation
        return "error", f"{type(exc).__name__}: {exc}"
