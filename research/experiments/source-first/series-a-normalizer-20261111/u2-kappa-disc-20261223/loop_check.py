# Tracking control: the solution set at kappa0 after the loop kappa0 -> kappa1 -> kappa0 (two different arcs)
# must be a permutation of the original set. usage: python3 loop_check.py d original.txt.gz returned.txt.gz
import sys, gzip
import numpy as np
d = int(sys.argv[1])
def load(f):
    A = np.array([[float(s) for s in l.split()] for l in gzip.open(f, 'rt')])
    return A[:, 0:4 * d:2] + 1j * A[:, 1:4 * d:2]
X, Y = load(sys.argv[2]), load(sys.argv[3])
W = np.maximum(np.abs(X), 1e-300)
m = [(int(np.argmin(r)), float(r.min())) for r in (np.max(np.abs(X - y) / W, axis=1) for y in Y)]
print('%d returned solutions match %d distinct original solutions, max relative deviation %.1e'
      % (len(Y), len(set(i for i, _ in m)), max(e for _, e in m)))
