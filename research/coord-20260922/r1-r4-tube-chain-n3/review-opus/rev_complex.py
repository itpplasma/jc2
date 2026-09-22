# Cross-check of the author's complex-curve oracle runs (C7, C8) with the reviewer code path, straight whiskers.
import sys, numpy as np; sys.path.insert(0, '.')
from rev_oracle import Curve, H0
def integ(A):   # q = int (t^2-1) A(t) dt, q(0)=0; returns high-first coefficients
    a = np.polynomial.Polynomial(A) * np.polynomial.Polynomial([-1, 0, 1]); q = a.integ()
    return list(q.coef[::-1])
CUR = {'C7': integ([2+1j, -1, 3-2j, 1, 1+1j]), 'C8': integ([1, 2j, -3, 1-1j, 2, 1])}
for nm, q in CUR.items():
    C = Curve(q)
    for x0 in (0.7-1.1j, -0.5+1.3j):
        for eps in (1e-3, 1e-2):
            paths = [(tc, [x0, xc + eps * (x0 - xc) / abs(x0 - xc)]) for xc, tc in ((-2.0, 1.0), (2.0, -1.0))]
            out = []
            for j0 in range(3):
                try: r, info = H0(C, x0, paths, j0); out.append((j0, r and r[0], r and r[1], None if r else info))
                except RuntimeError as e: out.append((j0, 'path hits discriminant', str(e)))
            print(nm, x0, eps, out)
