"""Margin of min |g'(0)| above sqrt(3)/2 per sign class against the degree d.

Reads results/summary_d*_s1.json and writes results/margin.png.
usage: MPLBACKEND=Agg python3 plot_margin.py RESULTS_DIR
"""
import glob
import json
import os
import sys

import matplotlib.pyplot as plt
import numpy as np

root = sys.argv[1]
rows = []
for path in glob.glob(os.path.join(root, "summary_d*_s1.json")):
    o = json.load(open(path))
    if o["solutions"] != o["distinct"]:
        continue
    rows.append((o["d"], o["classes"]["+"]["min_abs_g1"], o["classes"]["-"]["min_abs_g1"]))
rows.sort()
d = np.array([r[0] for r in rows], float)
half_root3 = np.sqrt(3.0) / 2.0
plus = np.array([r[1] for r in rows]) - half_root3
minus = np.array([r[2] for r in rows]) - half_root3

fig, ax = plt.subplots(figsize=(5.5, 4.0))
ax.loglog(d, plus, "o-", label="class +")
ax.loglog(d, minus, "s-", label="class -")
for series in (plus, minus):
    ax.loglog(d, series[0] * d[0] / d, "k:", linewidth=0.8)
ax.set_xlabel("degree d of U")
ax.set_ylabel(r"$\min\,|g'(0)| - \sqrt{3}/2$")
ax.set_title("Smallest |g'(0)| over all solutions of (III)")
ax.legend(title="dotted: slope -1")
ax.grid(True, which="both", alpha=0.3)
fig.tight_layout()
fig.savefig(os.path.join(root, "margin.png"), dpi=150)
print("wrote", os.path.join(root, "margin.png"), "for d =", d.astype(int).tolist())
