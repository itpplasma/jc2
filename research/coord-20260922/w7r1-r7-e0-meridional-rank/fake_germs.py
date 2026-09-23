#!/usr/bin/env python3
"""d for model germs at infinity x = t^a, y = t^b + t^e (Laurent in t);
only the branch at infinity and n = max(a,b) enter d = 3n-1-sum m_P."""
import sys
from nn_d import d_invariant
def run(a, b, extra):
    q = {b: 1}
    for e in extra:
        q[e] = q.get(e, 0) + 1
    d, n, ms = d_invariant({a: 1}, q)
    return d, ms
if __name__ == "__main__" and len(sys.argv) == 1:
    for e in [7, 5, 1, -1, -5, -7, -11, -13]:
        d, ms = run(6, 9, [e])
        print("(6;9,%d)" % e, "d =", d, "mults", ms)

def family():
    print("family (2m; km, 2-km):  m, k, d, sum mults (fit: d = 2 + m(2-k))")
    for m in [3, 5, 7, 9]:
        for k in [3, 5, 7]:
            d, ms = run(2*m, k*m, [2 - k*m])
            print(m, k, d, "sum m =", sum(ms), "len", len(ms))
if __name__ == "__main__" and len(sys.argv) > 1:
    family()
