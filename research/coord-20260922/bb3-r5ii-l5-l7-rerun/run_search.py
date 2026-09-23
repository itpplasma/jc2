#!/usr/bin/env python3
"""Independent pure-Python cross-check of search_generic.g, on the SAME new
puiseux=False presentations (pres_L5_x.g / pres_L7_x.g / pres_L8_x.g,
bb2-r5ii-census-c1-review/review-opus/). Relators below are GAP ExtRepOfObj
output copied verbatim from extrep.g's run in this directory (independent
transcription path: no manual relator rewriting, straight machine dump)."""
import sys
from search import run, parse_extrep

L5_rels_raw = [
 [2,-1,1,-1,2,-1,1,-1,2,1,1,1,2,1,1,1,2,1,1,-1],
 [2,-1,1,-1,2,-1,1,-1,2,-1,1,1,2,1,1,1,2,1,1,1],
 [3,-1,1,-1,3,1,1,1,3,1,1,-1],
 [3,-1,1,-1,3,-1,1,1,3,1,1,1,2,1,1,-1,3,-1,1,-1,3,1,1,1,3,1,2,-1],
 [3,-1,1,-1,3,-1,1,1,3,1,1,1],
 [3,-1,1,1,2,-1,1,-1,3,1,1,1,2,1,1,1,2,-1,1,-1,3,-1,1,1,2,1,1,-1,3,1,1,-1],
 [3,-1,1,1,2,-1,1,-1,3,1,1,1,2,1,1,-1,2,-1,1,-1,3,-1,1,1,2,1,1,-1,3,1,1,1,2,1,1,1,2,-1,1,-1,3,-1,1,1,2,1,1,-1,3,1,2,-1],
 [3,-1,1,1,2,-1,1,-1,3,1,1,1,2,1,1,-1],
]
L7_rels_raw = [
 [3,-1,2,-1,3,-1,2,1,3,1,2,1,3,1,2,-1],
 [3,-1,2,-1,3,-1,2,-1,3,1,2,1,3,1,2,1],
 [3,-1,1,-1,3,-1,1,-1,3,1,1,1,3,1,1,1,3,1,1,-1],
 [3,-1,1,-1,3,-1,1,-1,3,-1,1,1,3,1,1,1,3,1,1,1,2,1,1,-1,3,-1,1,-1,3,-1,1,-1,3,1,1,1,3,1,1,1,3,1,2,-1],
 [3,-1,1,-1,3,-1,1,-1,3,-1,1,1,3,1,1,1,3,1,1,1],
 [3,-1,2,-1,3,1,1,1,3,1,1,1,3,-1,1,-1,3,-1,2,1,3,1,1,-1],
 [3,-1,2,-1,3,1,1,1,3,1,1,-1,3,-1,1,-1,3,-1,2,1,3,1,1,1,3,1,1,1,3,1,1,-1,3,-1,1,-1,3,-1,2,-1,3,1,1,1,3,1,1,1,3,-1,1,-1,3,-1,2,1,3,1,2,-1],
 [3,-1,2,-1,3,1,1,1,3,1,1,-1,3,-1,1,-1,3,-1,2,1,3,1,1,1,3,1,1,1,3,-1,1,-1,3,-1,2,1],
]
L8_rels_raw = [
 [2,-1,1,-1,2,1,1,1,2,1,1,-1],
 [2,-1,1,-1,2,-1,1,1,2,1,1,1],
 [3,-1,2,-1,1,1,2,1,3,1,1,-1],
 [3,-1,2,-1,1,-1,3,1,1,1,2,1,3,1,2,-1],
 [3,-1,2,-1,1,-1,3,-1,2,1,3,1,1,1,2,1],
]

if __name__ == "__main__":
    name = sys.argv[1]
    if name == "L5":
        rels = [parse_extrep(r) for r in L5_rels_raw]
        sols = run("L5-mu10-newpres", n=10, d=5, relwords=rels)
    elif name == "L7":
        rels = [parse_extrep(r) for r in L7_rels_raw]
        sols = run("L7-mu10-newpres", n=10, d=5, relwords=rels)
    elif name == "L8":
        rels = [parse_extrep(r) for r in L8_rels_raw]
        sols = run("L8-mu10-newpres", n=10, d=5, relwords=rels)
    else:
        raise SystemExit("unknown case")
    print("num raw solutions:", len(sols))
    if sols and len(sols) <= 30:
        for s in sols:
            print(s)
