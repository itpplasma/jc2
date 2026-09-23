#!/usr/bin/env python3
"""Compare stage-1 hom counts of search_k1.py (run_n8.log, u^a v^b meridian, own enumeration)
with the GAP braid-closure oracle (oracle_gap.log). Only n > e, n <= 8, e in {2,3}."""
import re
py, ga = {}, {}
for l in open('run_n8.log'):
    m = re.match(r"LOCAL (\S+) e=(\d) n=(\d+) type=\d\^(\d+) 1\^\d+ delta=-?\d+ homs=(\d+)", l)
    if m and int(m.group(5)) > 0: py[(m.group(1), int(m.group(3)), int(m.group(2)), int(m.group(4)))] = int(m.group(5))
for l in open('oracle_gap.log'):
    m = re.match(r"ORACLE (\S+) n(\d+)_e(\d)_r(\d+) homs=(\d+)", l)
    if m and int(m.group(2)) > int(m.group(3)): ga[(m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)))] = int(m.group(5))
bad = [k for k in set(py) | set(ga) if py.get(k, 0) != ga.get(k, 0)]
print(f"keys python={len(py)} gap={len(ga)} mismatches={len(bad)}", sorted(bad))
print("ORACLE AGREES" if not bad else "ORACLE DISAGREES")
