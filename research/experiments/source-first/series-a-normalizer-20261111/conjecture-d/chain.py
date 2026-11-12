"""The family delta_j = 3 (k_j/u_j)^2 / (2(j+1)) - 1, j = 1..d.  For a real solution,
delta_1 > 0 is Conjecture D (4 g1^2 - 3 = k_1^2 - (4/3) u_1^2 = (4/3) u_1^2 delta_1);
delta_d = 0 and delta_{d-1} = 1/(4d(d+1)) are identities.  Printed: over all solutions
(complex delta_j: real part, argument, |1 + delta_j|), over the real solutions (min delta_j),
and the number and kind of solutions with Re delta_j < 0."""
import numpy as np
from load import *
for d in degrees():
    u, k = load(d); s = sign_class(u, k); g = g1(u, k)
    dl = 3 * (k / u)**2 / (2 * (np.arange(1, d + 1) + 1)) - 1
    # identities
    e1 = np.max(np.abs(4*g**2 - 3 - (k[:, 0]**2 - 4*u[:, 0]**2/3)))
    e2 = np.max(np.abs(dl[:, -1]))
    e3 = np.max(np.abs(dl[:, -2] - 1/(4*d*(d+1)))) if d >= 2 else 0
    minre = np.min(dl.real, axis=0)
    maxarg = np.max(np.abs(np.angle(dl[:, :-1])), axis=0) / np.pi
    minabs = np.min(np.abs(1 + dl), axis=0)
    print(f"d={d:2d} identities: {e1:.1e} {e2:.1e} {e3:.1e}")
    print("   min_j Re delta_j        :", " ".join(f"{x:.2e}" for x in minre[:-1]))
    print("   max |arg delta_j|/pi    :", " ".join(f"{x:.3f}" for x in maxarg))
    print("   min |1+delta_j| - 1     :", " ".join(f"{x-1:.2e}" for x in minabs[:-1]))
    real = np.array([is_real(u[i], k[i]) for i in range(len(u))])
    print(f"   real solutions ({real.sum()}): min_j delta_j:", " ".join(f"{x:.2e}" for x in np.min(dl[real].real, axis=0)[:-1]))
    bad = np.where(np.any(dl.real[:, :-1] < 0, axis=1))[0]
    if len(bad):
        print(f"   solutions with some Re delta_j < 0: {len(bad)}; real: {int(real[bad].sum())}; classes: {sorted(set(s[bad]))};"
              f" j: {sorted(set(int(j) + 1 for i in bad for j in np.where(dl.real[i, :-1] < 0)[0]))}")
