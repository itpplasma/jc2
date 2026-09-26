# Check closed form against Method A table: gcd(a,b)=1, g_a=gcd(m,a), g_b=gcd(m,b):
# both >1 -> infinite; else H_1 = (Z/b)^(g_a-1) + (Z/a)^(g_b-1).
import re, math
from sympy import factorint
def pp(lst):
    o = []
    for x in lst:
        if x == 0: o.append(0); continue
        for p, e in factorint(x).items(): o.append(p**e)
    return sorted(o)
bad = 0; n = 0
for line in open("monodromy.log"):
    a, b, m, h = re.match(r"MON a=(\d+) b=(\d+) m=(\d+) H1=\[([^\]]*)\]", line).groups()
    a, b, m = int(a), int(b), int(m); obs = pp([int(x) for x in h.replace(' ', '').split(',') if x])
    ga, gb = math.gcd(m, a), math.gcd(m, b); n += 1
    if ga > 1 and gb > 1: ok = 0 in obs
    else: ok = obs == pp([b]*(ga-1) + [a]*(gb-1))
    bad += not ok
print("entries", n, "formula mismatches", bad)
