#!/usr/bin/env python3
"""Exact controls for result.md; no JC2 or independent-review verdict."""
from __future__ import annotations
import json
from pathlib import Path
import sympy as s


def check() -> dict:
    counts = {"local_lengths": 0, "weighted_cycles": 0,
              "laurent_jacobians": 0, "inverse_identities": 0,
              "commutator_defects": 0}
    # T has basis t^(1-e),...,1. Multiplication by t is a nilpotent shift.
    for e in range(1, 25):
        shift = s.zeros(e)
        for col in range(e-1):
            shift[col+1, col] = 1
        for j in range(e+2):
            assert (shift**j).rank() == max(e-j, 0)
            counts["local_lengths"] += 1
        assert shift.rank() == e-1
        assert e-shift.rank() == 1
        assert shift**e == s.zeros(e)
        assert shift**(e-1) != s.zeros(e)
        # Truncated derivative on C[t]/t^e fails the Weyl relation at the top.
        derivative = s.zeros(e)
        for col in range(1, e):
            derivative[col-1, col] = col
        comm = derivative*shift-shift*derivative
        correction = s.zeros(e); correction[e-1,e-1] = e
        assert comm == s.eye(e)-correction
        assert s.trace(comm) == 0
        counts["commutator_defects"] += 1
    for ef in [[(1,1)], [(2,1)], [(1,3),(4,2)], [(3,2),(7,3),(1,5)]]:
        complete = sum(e*f for e,f in ef)
        reduced = sum(f for e,f in ef)
        ramified = sum((e-1)*f for e,f in ef)
        assert complete == reduced+ramified
        for d in (1, 2, 7, 19):
            assert d*ramified == d*complete-d*reduced
            counts["weighted_cycles"] += 1
    x,y,u,v = s.symbols('x y u v')
    for n in range(1, 10):
        p = 1+x**(-n); q = -x**(n+1)*y/s.Integer(n)
        assert s.simplify(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x)) == 1
        counts["laurent_jacobians"] += 1
    for m in range(2, 8):
        # Genuine entire-plane triangular compositions, not arbitrary finite models.
        p=x+y**m; q=y+p**2
        iy=v-u**2; ix=u-iy**m
        assert s.expand(ix.subs({u:p,v:q}, simultaneous=True)-x) == 0
        assert s.expand(iy.subs({u:p,v:q}, simultaneous=True)-y) == 0
        assert s.expand(p.subs({x:ix,y:iy}, simultaneous=True)-u) == 0
        assert s.expand(q.subs({x:ix,y:iy}, simultaneous=True)-v) == 0
        counts["inverse_identities"] += 4
    return {"status":"PASS", "checks":sum(counts.values()), "categories":counts,
            "scope":"Finite identity/control checks only; independent review NOT RUN; JC2 OPEN"}


if __name__ == '__main__':
    print(json.dumps(check(), sort_keys=True, indent=2))
