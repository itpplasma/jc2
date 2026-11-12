"""Figure for attempt.md: (a) outer zeros of the extremal solutions, d = 10, class - rescaled;
(b) Q = 4 g1^2 - 3 against the first-order prediction lambda_pm * eps for all solutions, d = 10."""
import os
os.environ.setdefault("MPLBACKEND", "Agg")
import numpy as np
import matplotlib.pyplot as plt
from load import *

d = 10
u, k = load(d); s = sign_class(u, k); g = g1(u, k)
h = {+1: H1, -1: -H1}
r10 = {c: -1 / (-3 - 3 * h[c]) for c in (+1, -1)}
lam = {c: (1 / r10[c]) * (1 + 3 * h[c]) / (3 + 4 * h[c]) for c in (+1, -1)}
col = {+1: "#1f77b4", -1: "#d62728"}

fig, ax = plt.subplots(1, 2, figsize=(10, 4.4))
ext = {}
for cl in (+1, -1):
    idx = np.where(s == cl)[0]
    ext[cl] = zeros_U(u[idx[np.argmin(np.abs(g[idx]))]])
scale = np.exp(np.mean(np.log(np.abs(ext[-1][1:])))) / np.exp(np.mean(np.log(np.abs(ext[+1][1:]))))
ax[0].plot(ext[+1][1:].real, ext[+1][1:].imag, "o", mfc="none", color=col[+1], ms=8, label='class "+": far zeros')
ax[0].plot(ext[-1][1:].real / scale, ext[-1][1:].imag / scale, "x", color=col[-1], ms=8,
           label='class "-": far zeros / %.0f' % scale)
ax[0].plot([ext[+1][0].real], [0], "o", color=col[+1], ms=5, label="smallest zero, class \"+\" (%.3f)" % ext[+1][0].real)
ax[0].set_xlabel("Re r"); ax[0].set_ylabel("Im r")
ax[0].set_title("(a) zeros of U, extremal solutions, d = 10")
ax[0].axhline(0, color="0.8", lw=0.5); ax[0].axvline(0, color="0.8", lw=0.5)
ax[0].set_aspect("equal"); ax[0].set_ylim(-64, 40)
ax[0].legend(fontsize=7.5, loc="lower center", ncol=1, framealpha=0.9)

for cl in (+1, -1):
    idx = np.where(s == cl)[0]
    Q = 4 * g[idx]**2 - 3
    eps = np.array([np.sum(1 / zeros_U(u[j])[1:]) for j in idx])
    ax[1].loglog(np.abs(lam[cl] * eps), np.abs(Q), ".", ms=2, color=col[cl],
                 label='class "%s" (%d solutions)' % ("+" if cl > 0 else "-", len(idx)))
xx = np.array([1e-3, 1e2])
ax[1].loglog(xx, xx, "k-", lw=0.8, label="|Q| = |lambda eps| (first order)")
ax[1].set_xlabel("|lambda eps|,  eps = sum of 1/rho over the far zeros rho of U")
ax[1].set_ylabel("|Q| = |4 g1^2 - 3|,  g1 = U'(0) - K'(0)")
ax[1].set_title("(b) Q against its first-order prediction, d = 10")
ax[1].legend(fontsize=8)
fig.tight_layout()
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "conjecture_d.png"), dpi=130)
print("scale ratio class -/+ (geometric mean of outer zeros): %.2f" % scale)
