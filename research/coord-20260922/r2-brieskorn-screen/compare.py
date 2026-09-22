# Compare Method A (monodromy.log) and Method B (cyclic_gap.log) as prime-power multisets.
import re, sys
from sympy import factorint
def norm(lst):
    out = []
    for x in lst:
        if x == 0: out.append(0); continue
        for p, e in factorint(x).items(): out.append(p**e)
    return sorted(out)
def load(fn, tag):
    D = {}
    for line in open(fn):
        mm = re.match(tag + r" a=(\d+) b=(\d+) m=(\d+) H1=\[([^\]]*)\]", line)
        if mm:
            a, b, m = map(int, mm.groups()[:3])
            D[(a, b, m)] = norm([int(x) for x in mm.group(4).replace(' ', '').split(',') if x])
    return D
A = load("monodromy.log", "MON"); B = load("cyclic_gap.log", "CYC")
bad = [k for k in A if A[k] != B.get(k)]
print("entries", len(A), len(B), "disagreements", bad)
def show(v):
    if not v: return "0"
    return "+".join("Z" if x == 0 else "Z/%d" % x for x in v)
def status(v):
    if 0 in v: return "INF"
    return "cyc" if len(v) <= 1 or all(__import__('math').gcd(x, y) == 1 for i, x in enumerate(v) for y in v[i+1:]) else "NONCYC"
for (a, b) in [(2,3),(2,5),(2,7),(3,4),(3,5),(3,7)]:
    print("(%d,%d): " % (a, b) + " | ".join("m%d %s %s" % (m, show(A[(a,b,m)]), status(A[(a,b,m)])) for m in range(2, 13)))
