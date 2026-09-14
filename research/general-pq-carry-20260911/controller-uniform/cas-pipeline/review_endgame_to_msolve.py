#!/usr/bin/env python3
"""review_endgame_to_msolve.py -- msolve input for the reviewer's small
formulation of the m=3 collapsed endgame.

Technical package T9.  The independent Opus review of
`m3-weighted-collapse-and-pole-endgame.md` built the (3,4) collapsed endgame
from scratch in the z = 1/v coordinate and decided it by a Groebner basis
(`controller-uniform/review-m3-opus/oracle_part5b_n4_system.py`, "14 equations
in the 12 unknowns u0..u2, v0..v3, H, alpha, t, kappa, lambda2 plus the two
integration constants").  That formulation is far smaller than the 19-variable
system of `collapsed_endgame_m3.py`, and small enough for an explicit
Nullstellensatz cofactor certificate.

This script does not re-derive anything.  It executes the reviewer's own
oracle up to the line that finishes the system (the marker `# --- 4.`), takes
the list `eqs` and the variable list `VARS` that the oracle built, appends the
saturation `eta*kappa - 1`, and writes the msolve input with integer
coefficients through the same writer as `to_msolve.py`.  Provenance is
therefore exactly the review artefact; nothing of the notes' own checkers
enters.

    python3 review_endgame_to_msolve.py --out FILE.ms [--char 0] [--verify]

Scope: the system written here is the reviewer's independent formulation of
the same (3,4) endgame, not the 69-generator system of
`collapsed_endgame_m3.py`.  A certificate for it certifies that formulation.
"""

import argparse
import json
import sys
from pathlib import Path

import sympy as S

HERE = Path(__file__).resolve().parent
ORACLE = HERE.parent / "review-m3-opus" / "oracle_part5b_n4_system.py"

sys.path.insert(0, str(HERE))
from to_msolve import write_ms, verify  # noqa: E402


def build():
    src = ORACLE.read_text()
    cut = src.index("# --- 4. emptiness")
    ns = {"__name__": "review_oracle_prefix", "__file__": str(ORACLE)}
    exec(compile(src[:cut], str(ORACLE), "exec"), ns)          # noqa: S102
    eqs = ns["eqs"]
    variables = [str(v) for v in ns["VARS"]] + ["eta"]
    eta, kappa = S.Symbol("eta"), S.Symbol("kappa")
    polys = [(f"e{i}", S.expand(e)) for i, e in enumerate(eqs)]
    polys.append(("nonzero", eta * kappa - 1))
    return variables, polys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--char", default="0")
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    variables, polys = build()
    used = set()
    for _t, e in polys:
        used |= {str(s) for s in e.free_symbols}
    missing = sorted(used - set(variables))
    if missing:
        raise SystemExit(f"symbols outside VARS: {missing}")
    out = Path(args.out)
    index = write_ms(out, variables, polys, args.char, "primitive")
    print(f"wrote {out} ({out.stat().st_size} bytes, {len(index)} polynomials, "
          f"{len(variables)} variables, characteristic {args.char})")
    Path(str(out) + ".index.json").write_text(json.dumps(
        {"target": "review_m3n4_endgame", "source": str(ORACLE),
         "variables": variables, "characteristic": args.char,
         "normalize": "primitive", "generators": index}, indent=1) + "\n")
    if args.verify:
        import random
        n = verify(out, variables, polys, int(args.char), index, "primitive",
                   1, random.Random(20260914))
        print(f"VERIFY PASS: {n} polynomials re-parsed and identical to the "
              f"oracle's system up to the cleared denominators")


if __name__ == "__main__":
    main()
