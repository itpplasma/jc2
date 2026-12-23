# Validation: the orbit data of kappa_padic.py at kappa = 2/3, d = 7 (computed from the numerical solution list)
# against ../all-n-structure/padic_clusters_d7.log (computed from the msolve parametrization over Q).
# Compares the multisets of (orbit size, v(u_j), v(k_j), zero radii of U, K, S).
# usage: python3 compare_d7.py logs/kappa_2o3_d7.log ../all-n-structure/padic_clusters_d7.log
import re, sys
from collections import Counter
def orbits(path):
    rows, cur = Counter(), None
    for line in open(path):
        m = re.search(r"factor of degree (\d+) .*v\(u_j\) (\[[^\]]*\]) \| v\(k_j\) (\[[^\]]*\])", line)
        if m:
            cur = (m.group(1), m.group(2), m.group(3)); continue
        m = re.search(r"zeros \(v\(r\), mult\): (U .*\])\s+K (.*\])\s+S (\[[^\]]*\)\])", line)
        if m and cur:
            rows[cur + (m.group(1), m.group(2), m.group(3))] += 1; cur = None
    return rows
a, b = orbits(sys.argv[1]), orbits(sys.argv[2])
print('orbits: new %d, reference %d; solutions: new %d, reference %d' % (sum(a.values()), sum(b.values()),
      sum(int(k[0]) * n for k, n in a.items()), sum(int(k[0]) * n for k, n in b.items())))
print('identical multisets of orbit data:', a == b)
for k in set(a) | set(b):
    if a[k] != b[k]: print('differs:', k, a[k], b[k])
