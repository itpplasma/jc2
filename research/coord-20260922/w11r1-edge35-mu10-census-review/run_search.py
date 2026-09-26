#!/usr/bin/env python3
import sys
from search import run, parse_extrep

# Relators as GAP ExtRepOfObj output, copied verbatim from gen_pres.sage
# output in this directory (independently derived from Sage's ZvK
# fundamental_group, unsimplified, generator order [g1,g2,g3]).

L5_rels_raw = [
 [3, 1, 2, 1, 3, 1, 2, 1, 3, 1, 2, -1, 3, -1, 2, -1, 3, -1, 2, -1],
 [3, -1, 2, -1, 1, -1, 2, 1, 3, 1, 2, 1, 3, -1, 2, -1, 1, 1, 2, 1, 3, 1, 2, -1],
 [3, -1, 2, -1, 1, 1, 2, 1, 3, 1, 2, -1, 1, 1, 2, 1, 3, -1, 2, -1, 1, -1, 2, 1],
]
L8_rels_raw = [
 [1, 1, 2, 1, 3, 1, 1, 1, 2, 1, 3, 1, 2, -1, 1, -1, 3, -1, 2, -1, 1, -1, 2, -1],
 [2, -1, 1, 1, 2, 1, 3, -1, 2, -1, 1, -1, 3, 1, 1, 1, 2, 1, 3, 1, 2, -1, 1, -1],
 [2, 1, 1, 1, 2, 1, 1, -1, 2, -1, 1, -1],
]
L9_rels_raw = [
 [2, -1, 1, -1, 3, -1, 2, -1, 3, 1, 2, 1, 3, 1, 1, 1],
 [2, 1, 3, 1, 1, 1, 3, 1, 1, -1, 3, -1, 2, -1, 1, -1],
 [2, 1, 1, 1, 2, -1, 1, -1],
]

if __name__ == "__main__":
    name = sys.argv[1]
    if name == "L5calib":
        rels = [parse_extrep(r) for r in L5_rels_raw]
        sols = run("L5-mu6-calib", n=6, d=3, relwords=rels)
    elif name == "L8":
        rels = [parse_extrep(r) for r in L8_rels_raw]
        sols = run("L8-mu10", n=10, d=5, relwords=rels)
    elif name == "L9":
        rels = [parse_extrep(r) for r in L9_rels_raw]
        sols = run("L9-mu10", n=10, d=5, relwords=rels)
    else:
        raise SystemExit("unknown case")
    print("num raw solutions:", len(sols))
    if sols and len(sols) <= 30:
        for s in sols:
            print(s)
