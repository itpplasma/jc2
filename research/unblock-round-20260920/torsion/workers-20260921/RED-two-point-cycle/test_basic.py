import math, cmath, time
from zvk_two_cubics import *
t0=time.time()
for j in range(4):
    J = generator_loop(j); print("g%d word:" % (j+1), J.word())
loops = {
 "x=1":  circle_path(1.0, 0.1, math.pi, 3*math.pi),
 "x=0":  circle_path(0.0, 0.9, 0.0, 2*math.pi),
 "x=1.5": concat([circle_path(1.0,0.1,math.pi,0.0), seg_path(1.1,1.4), circle_path(1.5,0.1,math.pi,3*math.pi), seg_path(1.4,1.1), circle_path(1.0,0.1,0.0,math.pi)]),
 "x=-3": concat([circle_path(0.0,0.9,0.0,math.pi), seg_path(-0.9,-2.85), circle_path(-3.0,0.15,0.0,2*math.pi), seg_path(-2.85,-0.9), circle_path(0.0,0.9,math.pi,0.0)]),
}
rels = {}
for name, path in loops.items():
    for j in range(4):
        J = Journey(); J.base_path(path)
        G = generator_loop(j)
        for (y, k) in G.samples: J.add_sample(y, 0)
        w = J.word(); rels[(name, j+1)] = w
        print(name, "g%d ->" % (j+1), w, " (bumps %d)" % len(J.bumps))
print("time", time.time()-t0)
import json; json.dump({"%s|%d"%k: v for k,v in rels.items()}, open("relations.json","w"))
