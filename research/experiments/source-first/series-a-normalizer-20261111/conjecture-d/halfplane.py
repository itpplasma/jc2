"""Do all zeros of U lie in a sector around the positive real axis?"""
import numpy as np
from load import *
for d in degrees():
    u, k = load(d); s = sign_class(u, k)
    for cl in (+1, -1):
        idx = np.where(s == cl)[0]
        amax = 0; amaxK = 0; amax_outer = 0
        for j in idx:
            z = zeros_U(u[j])
            a = np.max(np.abs(np.angle(z)))
            amax = max(amax, a)
            zk = np.roots(np.concatenate(([1], k[j]))[::-1])
            amaxK = max(amaxK, np.max(np.abs(np.angle(zk))))
        print(f"d={d:2d} class {cl:+d}: max |arg r_i|/pi over zeros of U = {amax/np.pi:.4f};  zeros of K: {amaxK/np.pi:.4f}")
