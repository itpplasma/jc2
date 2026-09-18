#!/usr/bin/env python3
"""Run proposed cases through the differential test. Not a JC2 proof."""
import json, sys
from collections import Counter
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).parent))
import differential as D

ENV = {"x": D.x, "y": D.y, "c": D.c, "t": D.t, "oo": sp.oo, "sqrt": sp.sqrt}


def parse(e):
    return sp.sympify(e, locals=ENV)


def run(path, order=12):
    cases = json.loads(Path(path).read_text())
    tally, disagreements = Counter(), []
    for cs in cases:
        try:
            P, Q, f = parse(cs["P"]), parse(cs["Q"]), parse(cs["f"])
            param = tuple(parse(s) for s in cs["param"])
            punct = [sp.oo if str(p) in ("oo", "inf") else sp.Integer(0)
                     for p in cs["punctures"]]
        except Exception as exc:
            tally[f"unparsable: {type(exc).__name__}"] += 1
            continue
        verdict, detail = D.compare(P, Q, f, param, punct, order)
        tally[verdict] += 1
        if verdict == "DISAGREE":
            disagreements.append((cs.get("name", "?"), cs, detail))
    return tally, disagreements


def main(paths):
    total, all_dis = Counter(), []
    for p in paths:
        tally, dis = run(p)
        total += tally
        all_dis += dis
        print(f"{Path(p).name}: {dict(tally)}")
    print(f"\nTOTAL: {dict(total)}")
    if all_dis:
        print(f"\n*** {len(all_dis)} DISAGREEMENT(S) — these refute the identity "
              f"as stated, or reveal a bug in one side ***")
        for name, cs, det in all_dis[:5]:
            print(f"\n  {name}")
            print(f"    P={cs['P']}  Q={cs['Q']}  f={cs['f']}")
            print(f"    param={cs['param']}  punctures={cs['punctures']}")
            print(f"    lhs={det['lhs']}")
            print(f"    rhs={det['rhs']}")
            print(f"    diff={det['diff']}")
    else:
        print("\nno disagreement: every valid case confirms the identity")


if __name__ == "__main__":
    main(sys.argv[1:])
