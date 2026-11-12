# Check of the linear relations on the solution classes (attempt.md, section 2): log10 of the largest relative
# residual over the class of k_1 = 1 + 4 u_1/3, k_(d-1) = (2d+1) u_(d-1)/(3 rho), a_d = rho u_d, a_(d-1) = rho u_(d-1).
# usage: python3 linear_relations.py
from wtools import *
def lg(x): return float(x.log(10)) if x != 0 else -9999
for d in range(2, 7):
    for sg in '+-':
        w = [C(0).real()] * 4
        for o in classes(d)[sg]:
            U, K, rho, u, a = o['U'], o['K'], o['rho'], o['u'], o['a']
            w[0] = max(w[0], abs(K[1] - 1 - 4 * U[1] / 3) / abs(U[1]))
            w[1] = max(w[1], abs(K[d - 1] - (2 * d + 1) * U[d - 1] / (3 * rho)) / abs(U[d - 1]))
            w[2] = max(w[2], abs(a[d] - rho * u[d]) / abs(u[d]))
            w[3] = max(w[3], abs(a[d - 1] - rho * u[d - 1]) / abs(u[d - 1]))
        print('d=%d class %s: log10 residuals %s' % (d, sg, ', '.join('%.0f' % lg(x) for x in w)))
