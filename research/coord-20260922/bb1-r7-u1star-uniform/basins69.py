# Sanity check of the parabolic-basin mechanism on the (6,9) member (w7r2):
# T(x) = B(-A(x)), A = 4x^3-4x, B = u^3-2u; g(x,0) = x - T(x). Each of the N=4 parabolic
# fixed points (roots of 8x^4-12x^2+3) should attract a distinct critical value of T.
import numpy as np
A = lambda x: 4*x**3 - 4*x; B = lambda u: u**3 - 2*u; T = lambda x: B(-A(x))
par = np.roots([8, 0, -12, 0, 3])
for q in par:  # multiplier check: T'(q) = 1
    h = 1e-6; print("parabolic", np.round(q, 6), "T'(q) ~", np.round((T(q+h)-T(q-h))/(2*h), 6))
crit = [1/np.sqrt(3), -1/np.sqrt(3)]            # A'(x)=0
for r in np.roots([3, 0, -2]):                     # B'(u)=0 at u = r, u = -A(x)
    crit += list(np.roots([-4, 0, 4, -r]))
vals = sorted(set(np.round([T(c) for c in crit], 9)))
print("distinct critical values:", len(vals))
for v in vals:
    z = complex(v)
    for _ in range(200000): z = T(z)
    d = np.abs(par - z); print("crit value %.6f -> nearest parabolic %d dist %.2e" % (v.real if hasattr(v,'real') else v, d.argmin(), d.min()))
