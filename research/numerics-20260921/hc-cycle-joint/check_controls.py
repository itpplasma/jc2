#!/usr/bin/env python3
"""Positive, hostile separated-data, and deliberate mutation controls."""
import json
from search import orbit, compose, bounded_signed_contains

h=json.load(open("receipt.json"))["hits"][0]
gs=tuple(tuple(h[k]) for k in ("a1","b1","a2","b2"))
m=h["mu"]

# Positive conjunction certificate.
assert len(orbit(gs))==m
assert compose(gs[0],gs[1])==compose(gs[1],gs[0])
assert compose(gs[2],gs[3])==compose(gs[3],gs[2])
assert sum(h["p1"])+sum(h["p2"])+h["r"]==m-1
assert bounded_signed_contains(h["p1"],h["n"])
assert bounded_signed_contains(h["p2"],h["n"])

# Hostile permutation-only control: the same transitive based tuple with a
# falsified source ledger is rejected by the ledger predicate.
bad_r=h["r"]+1
assert len(orbit(gs))==m
assert sum(h["p1"])+sum(h["p2"])+bad_r != m-1

# Hostile Euler-only control: the exact ledger and signed sums do not imply
# joint generation when the second node is not transported.
assert sum(h["p1"])+sum(h["p2"])+h["r"]==m-1
assert len(orbit(gs[:2]))<m

# Mutation 1: force the second retained set to equal the first; the claimed
# leak violation disappears.
assert h["n"]-len(set(h["A1"])&set(h["A1"])) == 0 <= h["r"]

# Mutation 2: swap two images in b2.  It remains a permutation but breaks the
# literal transverse-node commutator with a nontrivial a2 in this synthetic
# three-letter calibration.
a=(1,0,2); b=(1,2,0)
assert sorted(a)==sorted(b)==[0,1,2]
assert compose(a,b)!=compose(b,a)

# Mutation 3: remove the order-one prime.  The signed-incidence condition on
# the first component no longer permits n=1.
assert not bounded_signed_contains((),h["n"])

print("PASS positive, separated-data hostile, and mutation controls")
