import numpy as np
def p(z): return z**3/3 - z**2/2
def q(z): return z**8 - 6*z**7 + 4/9*z**6 + 71/3*z**5 - 71/4*z**4 - 2/3*z**3 - 7*z**2 - 2
quartic_roots = np.roots([8,-8,0,-8,-1])
for r in quartic_roots:
    x = p(r)
    # solve p(t2)=x, t2 != r : cubic in t2: t2^3/3 - t2^2/2 - x = 0
    coeffs = [1/3, -1/2, 0, -x]
    ts = np.roots(coeffs)
    for t2 in ts:
        if abs(t2-r) < 1e-6: continue
        q1, q2 = q(r), q(t2)
        if abs(q1-q2) < 1e-4:
            print("NODE: t1=%s t2=%s x=%s q=%s"%(r,t2,x,q1))
