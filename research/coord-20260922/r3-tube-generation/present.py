"""Build my own ZvK presentation + tube-frame words for a curve; emit GAP code."""
import sympy as sp, numpy as np, sys
from tube import *
X0 = -0.3 - 1.5j
import os
RHO = float(os.environ.get("RHO", "0.2"))
def setup(xt, yt):
    f, co = implicit(xt, yt)
    return f, co
def start_positions(co):
    T = Tracker(co, X0); return T.r.copy()
def xloop_relations(co, c):
    T = Tracker(co, X0); r0 = T.r.copy()
    u = (X0 - c) / abs(X0 - c); p = c + RHO * u
    circ = [c + RHO * u * np.exp(2j * np.pi * s) for s in np.linspace(0, 1, 60)[1:]]
    T.xloop([p] + circ + [X0])
    rels = []
    for k in range(T.d):
        s = int(np.argmin(abs(r0 - T.r[k])))
        rels.append((s, T.B[k]))
    return rels
def gapword(w):
    if not w: return "One(F)"
    return "*".join(("g%d" % a) if a > 0 else ("g%d^-1" % -a) for a in w)
def presentation_gap(co, crit):
    d = len(start_positions(co))
    rels = []
    for c in crit:
        for s, w in xloop_relations(co, c):
            rels.append("g%d^-1*%s" % (s + 1, gapword(w)))
    return d, rels
if __name__ == "__main__":
    import explore_curves as ec
