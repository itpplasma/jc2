"""Sign patterns of the coefficients of the real solutions."""
import numpy as np
from load import *
for d in degrees():
    u, k = load(d); s = sign_class(u, k); g = g1(u, k)
    for cl in (+1, -1):
        idx = [j for j in np.where(s == cl)[0] if is_real(u[j], k[j])]
        alt_u = all(np.all(((-1.0)**np.arange(1, d+1)) * u[j].real > 0) for j in idx)
        pat_k = set()
        for j in idx:
            pat_k.add("".join('+' if x > 0 else '-' for x in ((-1.0)**np.arange(1, d+1)) * k[j].real))
        print(f"d={d:2d} class {cl:+d}: {len(idx)} real; (-1)^j u_j>0 all j: {alt_u}; patterns of (-1)^j k_j: {sorted(pat_k)}")
