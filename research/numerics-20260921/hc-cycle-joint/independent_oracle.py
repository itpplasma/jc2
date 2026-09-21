#!/usr/bin/env python3
"""Independent direct verifier for a frozen JSON certificate on stdin."""
import json, sys

def comp(p,q): return [p[q[i]] for i in range(len(p))]
def orb(gs):
    s={0}; q=[0]
    while q:
        x=q.pop()
        for g in gs:
            if g[x] not in s: s.add(g[x]); q.append(g[x])
    return s
def signed(ws,t):
    s={0}
    for w in ws: s={x+d*w for x in s for d in (-1,0,1)}
    return t in s

d=json.load(sys.stdin); h=d["hits"][0]; m=h["mu"]
gs=[h[x] for x in ("a1","b1","a2","b2")]
assert all(sorted(g)==list(range(m)) for g in gs)
assert comp(gs[0],gs[1])==comp(gs[1],gs[0])
assert comp(gs[2],gs[3])==comp(gs[3],gs[2])
assert len(orb(gs))==m
assert sum(h["p1"])+sum(h["p2"])+h["r"]==m-1
assert len(h["A1"])==len(h["A2"])==h["n"]==1+h["r"]
assert h["leak"]==h["n"]-len(set(h["A1"])&set(h["A2"]))>h["r"]
assert signed(h["p1"],h["n"]) and signed(h["p2"],h["n"])
print("PASS independent certificate oracle")
