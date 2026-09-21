#!/usr/bin/env python3
"""ZvK relations and control-loop words by the exact Hurwitz transport.
Writes words.json = {"relations": [[word_j, j], ...], "loops": {name: word}}.
Strand ids 1..4 = principal-branch labels of zvk_two_cubics.roots_at.
"""
import math, cmath, json
import hurwitz as H
from zvk_two_cubics import circle_path, seg_path, concat
H.CONV["sigma"], H.CONV["order"] = 0, 0

def upath(u0, u1): return lambda t: (u0 + (u1 - u0) * t) ** 2 - 3
def ucircle(c, r, th0, th1): return lambda t: (c + r * cmath.exp(1j * (th0 + (th1 - th0) * t))) ** 2 - 3
UN = math.sqrt(4.5)
ARC1_UP = circle_path(0.0, 0.9, 0.0, 2 * math.pi); ARC1_DN = circle_path(0.0, 0.9, 0.0, -2 * math.pi)
ARC1_UP_R = circle_path(0.0, 0.9, 2 * math.pi, 0.0)
ARC2_CW = circle_path(-3.0, 3.9, 2 * math.pi, 0.0); ARC2_CCW = circle_path(-3.0, 3.9, 0.0, 2 * math.pi)
ARC2_CW_R = circle_path(-3.0, 3.9, 0.0, 2 * math.pi)
LOOP_X1 = circle_path(1.0, 0.1, 0.0, 2 * math.pi)
CUSP2 = circle_path(0.0, 0.9, 0.0, 4 * math.pi)
TO_CUSP = seg_path(0.9, 0.2); FROM_CUSP = seg_path(0.2, 0.9)
TO_A = concat([ucircle(-2.0, 0.025, 0.0, math.pi), upath(-2.025, -2.1)])
FROM_A = concat([upath(-2.1, -2.025), ucircle(-2.0, 0.025, math.pi, 0.0)])
LOOP_A = ucircle(-UN, 0.021, 0.0, 2 * math.pi)
TO_B = concat([ucircle(2.0, 0.025, math.pi, 0.0), upath(2.025, 2.1)])
FROM_B = concat([upath(2.1, 2.025), ucircle(2.0, 0.025, 0.0, math.pi)])
LOOP_B = ucircle(UN, 0.021, math.pi, 3 * math.pi)

BASE = {
 "x=1":  circle_path(1.0, 0.1, math.pi, 3*math.pi),
 "x=0":  circle_path(0.0, 0.9, 0.0, 2*math.pi),
 "x=1.5": concat([circle_path(1.0,0.1,math.pi,0.0), seg_path(1.1,1.4), circle_path(1.5,0.1,math.pi,3*math.pi), seg_path(1.4,1.1), circle_path(1.0,0.1,0.0,math.pi)]),
 "x=-3": concat([circle_path(0.0,0.9,0.0,math.pi), seg_path(-0.9,-2.85), circle_path(-3.0,0.15,0.0,2*math.pi), seg_path(-2.85,-0.9), circle_path(0.0,0.9,math.pi,0.0)]),
}
LOOPS = {
 "w1":  [('tube',1,ARC1_UP)], "w1p": [('tube',1,ARC1_DN)],
 "w2":  [('tube',2,ARC2_CW)], "w2p": [('tube',2,ARC2_CCW)],
 "l1_cusp": [('tube',1,CUSP2)], "l1_y1": [('tube',1,LOOP_X1)],
 "l1_y2": [('tube',1,ARC1_UP),('tube',3,LOOP_X1),('tube',3,ARC1_UP_R)],
 "l2_y1": [('tube',2,LOOP_X1)],
 "l2_y2": [('tube',2,ARC2_CW),('tube',4,LOOP_X1),('tube',4,ARC2_CW_R)],
 "l2_nodeA": [('tube',2,TO_A),('tube',2,LOOP_A),('tube',2,FROM_A)],
 "l2_nodeB": [('tube',2,ARC2_CW),('tube',4,TO_B),('tube',4,LOOP_B),('tube',4,FROM_B),('tube',4,ARC2_CW_R)],
 "cusp_a": [('tube',1,TO_CUSP),('fibre',[1]),('tube',1,FROM_CUSP)],
 "cusp_b": [('tube',1,TO_CUSP),('fibre',[3]),('tube',1,FROM_CUSP)],
 "node_a": [('tube',2,TO_A),('fibre',[2]),('tube',2,FROM_A)],
 "node_b": [('tube',2,TO_A),('fibre',[4]),('tube',2,FROM_A)],
 "thetaA": [('tube',2,TO_A),('tube',2,FROM_A),('tube',2,ARC2_CW),('tube',4,TO_B),('tube',2,FROM_A)],
}
if __name__ == "__main__":
    rels = []
    for name, path in BASE.items():
        h, pi = H.transport(path)
        assert pi == ({1:1,2:2,3:3,4:4} if name in ("x=1","x=1.5") else pi)
        for j in range(1, 5):
            rels.append([H.reduce_word(h[j]), j]); print("rel %-5s g%d = %s" % (name, j, h[j]))
    loops = {}
    for name, pieces in LOOPS.items():
        loops[name] = H.tube_class(pieces); print("%-9s %s" % (name, loops[name]))
    json.dump({"relations": rels, "loops": loops}, open("words.json", "w"))
