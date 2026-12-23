# Control of the ratio mode at d = 7 against the exact msolve data: for j = 2..7 the multiset of
# v_2(q_j) = v_2(u_j) - j v_2(u_1) over all 264 solutions equals the per-orbit data of
# ../all-n-structure/padic_clusters_d7.log weighted by orbit size.
# usage: sage -python control_ratio_d7.py summary_d7_DIGITS_ratios.json
import sys, os, re, ast, json
from collections import Counter
from sage.all import QQ
here = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(sys.argv[1]))
orbit = []
for line in open(os.path.join(here, '..', 'all-n-structure', 'padic_clusters_d7.log')):
    m = re.search(r"factor of degree (\d+) .*v\(u_j\) (\[[^\]]*\])", line)
    if m: orbit.append((int(m.group(1)), [QQ(s) for s in ast.literal_eval(m.group(2))]))
assert sum(size for size, _ in orbit) == 264
ok = True
for j in range(2, 8):
    exact = Counter()
    for size, vu in orbit: exact[vu[j - 1] - j * vu[0]] += size
    r = S['q%d' % j]
    rec = Counter({QQ(a): b for a, b in r['radii']}) if r['ok'] else None
    ok &= exact == rec
    print('q_%d: multiset of v_2 agrees: %s; exact solutions with v_2(q_j) <= 0: %d'
          % (j, exact == rec, sum(b for a, b in exact.items() if a <= 0)))
print('all ratio controls pass:', ok)
