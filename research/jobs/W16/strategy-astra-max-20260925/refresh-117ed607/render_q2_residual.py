#!/usr/bin/env python3
"""Render the reviewed q2 degree theorem; no solver or source search."""
from pathlib import Path
import csv
import hashlib
import json
from math import gcd

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[4]
BASE = "117ed60745402fe6964669866bd2287c9da192d9"
THEOREM = "research/jobs/W16/q2-weight-degree-family-20260925/result.md"
REVIEW = "research/jobs/W16/q2-weight-degree-family-20260925/review-independent-luna-low/review.md"
DMIN, DMAX, RMAX = 3, 48, 72
PALETTE = {"blue": "#0072B2", "orange": "#E69F00", "black": "#202020",
           "gray": "#c4c4c4", "guide": "#727272", "shade": "#f7f7f7"}


def classify(d, r):
    top, source_gcd = 2*r <= 3*d, gcd(d, r) >= 3
    if not top:
        return "fails_top_bound"
    if not source_gcd:
        return "fails_gcd_filter"
    if r > d or (r == d and d % 2):
        return "excluded_by_reviewed_theorem"
    return "residual_even_diagonal" if r == d else "residual_subdiagonal"


rows = []
for d in range(DMIN, DMAX + 1):
    for r in range(RMAX + 1):
        rows.append({"d": d, "R": r, "gcd_d_R": gcd(d, r),
                     "passes_top_bound_2R_le_3d": int(2*r <= 3*d),
                     "passes_G_ge_3": int(gcd(d, r) >= 3),
                     "leading_weight_per_ratio_2R_minus_d": 2*r-d,
                     "category": classify(d, r)})

# Hand-derived checkpoints against the theorem, not a finite proof of it.
checkpoints = {(3, 3): "excluded_by_reviewed_theorem",
               (4, 4): "residual_even_diagonal",
               (6, 9): "excluded_by_reviewed_theorem",
               (6, 3): "residual_subdiagonal",
               (9, 6): "residual_subdiagonal",
               (3, 0): "residual_subdiagonal",
               (5, 4): "fails_gcd_filter",
               (6, 10): "fails_top_bound"}
for point, expected in checkpoints.items():
    assert classify(*point) == expected, (point, expected)

with (OUT / "q2-residual-table.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13,
                     "axes.titlesize": 16, "axes.labelsize": 15,
                     "svg.fonttype": "none", "hatch.linewidth": 0.45})


def render(gray=False):
    colors = dict(PALETTE)
    if gray:
        colors = {k: (0.2126*to_rgb(v)[0]+0.7152*to_rgb(v)[1]+0.0722*to_rgb(v)[2],)*3
                  for k, v in colors.items()}
    fig = plt.figure(figsize=(20, 14), dpi=300, facecolor="white")
    ax = fig.add_axes([0.072, 0.14, 0.625, 0.72])
    side = fig.add_axes([0.735, 0.14, 0.25, 0.72]); side.axis("off")
    fig.text(0.072, 0.948, "q2 degree exclusions leave a subdiagonal region and the even diagonal",
             fontsize=22, weight="semibold", va="top")
    fig.text(0.072, 0.907, "Conditional on the exact actual chart  x = w²,  c = w³y + w²  (q = 2, e = 1, β = w²)",
             fontsize=15, va="top")
    xx = [DMIN-0.65, DMAX+0.65]
    ax.fill_between(xx, [1.5*x for x in xx], RMAX+1, facecolor=colors["shade"],
                    edgecolor=colors["gray"], hatch="///", linewidth=0, zorder=0)
    styles = {
        "fails_gcd_filter": dict(marker=".", s=8, c=[colors["gray"]], linewidths=0),
        "residual_subdiagonal": dict(marker="o", s=39, facecolors="white", edgecolors=colors["blue"], linewidths=1.0),
        "excluded_by_reviewed_theorem": dict(marker="x", s=44, c=[colors["orange"]], linewidths=1.4),
        "residual_even_diagonal": dict(marker="s", s=55, facecolors="white", edgecolors=colors["black"], linewidths=1.35),
    }
    for category, style in styles.items():
        data = [v for v in rows if v["category"] == category]
        ax.scatter([v["d"] for v in data], [v["R"] for v in data], zorder=3, **style)
    ax.plot(xx, [1.5*x for x in xx], color=colors["black"], ls="--", lw=1.1, zorder=1)
    ax.plot(xx, xx, color=colors["black"], ls="-", lw=0.85, zorder=1)
    ax.plot(xx, [0.5*x for x in xx], color=colors["guide"], ls="-.", lw=1.05, zorder=1)
    ax.set(xlim=(DMIN-0.65, DMAX+0.65), ylim=(-1, RMAX+1),
           xlabel="d = gcd(degᵧ P, degᵧ Q)  [integer degree]",
           ylabel="R = degₓ ρ  [integer degree]")
    ax.set_xticks(range(3, 49, 3)); ax.set_yticks(range(0, 73, 6))
    ax.grid(color="#e6e6e6", lw=0.55, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)

    handles = [
        Line2D([], [], marker="x", color=colors["orange"], ls="none", markersize=9,
               label="Excluded by the reviewed theorem"),
        Line2D([], [], marker="o", markerfacecolor="white", markeredgecolor=colors["blue"],
               color=colors["blue"], ls="none", markersize=8, label="Not excluded: R < d"),
        Line2D([], [], marker="s", markerfacecolor="white", markeredgecolor=colors["black"],
               color=colors["black"], ls="none", markersize=8, label="Not excluded: R = d, d even"),
        Line2D([], [], marker=".", color=colors["gray"], ls="none", markersize=6,
               label="Fails gcd(d, R) ≥ 3"),
        Patch(facecolor=colors["shade"], edgecolor=colors["gray"], hatch="///",
              label="Fails the top bound 2R ≤ 3d"),
    ]
    side.legend(handles=handles, loc="upper left", frameon=False, fontsize=12,
                handletextpad=0.65, labelspacing=1.25, borderaxespad=0)
    side.text(0, 0.64, "EXACT THEOREM", weight="bold", fontsize=13)
    side.text(0, 0.60, "R > d is excluded.\nR = d is excluded when d is odd.\n\nFor every coprime h, k ≥ 2,\np = dh,  s = dk;  R = deg ρ.\nOnly the two displayed source filters\nare applied to this arithmetic lattice.",
              va="top", linespacing=1.55, fontsize=12.5)
    side.text(0, 0.345, "BOUNDARY GUIDES", weight="bold", fontsize=13)
    side.text(0, 0.305, "Dashed: R = 3d/2  (top bound)\nSolid: R = d  (theorem threshold)\nDash-dot: R = d/2\n\nLeading weight νₕ = h(2R − d).\nIt is nonpositive at or below R = d/2;\nthat guide adds no exclusion.",
              va="top", linespacing=1.5, fontsize=12.5)
    fig.text(0.072, 0.068, "Window: 3 ≤ d ≤ 48, 0 ≤ R ≤ 72; linear integer axes. The theorem and residual formulas have no degree cap.",
             fontsize=12.5)
    fig.text(0.072, 0.042, "Unexcluded points are not realized sources. Chart admission, other β or (q, e), and W16 source-wide coverage remain separate.",
             fontsize=12.5)
    fig.text(0.072, 0.018, "Source: q2-weight-degree-family-20260925, result + independent Luna review. Advisory base: 117ed607. Exact rows: q2-residual-table.csv.",
             fontsize=10.5, color=colors["guide"])
    name = "q2-residual-map-gray" if gray else "q2-residual-map"
    fig.savefig(OUT / (name + ".png"), dpi=300)
    if not gray:
        fig.savefig(OUT / (name + ".svg"))
    plt.close(fig)


render(); render(gray=True)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
meta = {"base_commit": BASE, "scope": "Exact admitted q=2,e=1,beta=w^2 chart only",
        "window": {"d": [DMIN, DMAX], "R": [0, RMAX]}, "axis_scale": "linear",
        "source_filters": ["gcd(d,R)>=3", "2R<=3d"],
        "exclusion": "R>d or (R==d and d odd)", "unexcluded_is_realized": False,
        "diagnostic_only": "R=d/2 marks h(2R-d)=0; adds no exclusion",
        "color_palette": "Okabe-Ito blue/orange plus neutral grays; redundant markers",
        "grayscale_method": "Re-render same data with Rec.709 luminance colors",
        "matplotlib_version": matplotlib.__version__, "table_rows": len(rows),
        "source_hashes": {p: digest(ROOT/p) for p in [THEOREM, REVIEW]},
        "hand_checkpoint_count": len(checkpoints),
        "outputs": {p.name: digest(p) for p in sorted(OUT.glob("q2-residual-*"))}}
(OUT / "render-metadata.json").write_text(json.dumps(meta, indent=2)+"\n")
print(json.dumps({"png_pixels": [6000, 4200], "table_rows": len(rows),
                  "hand_checkpoints": "PASS", "source_hashes": meta["source_hashes"]}, indent=2))
