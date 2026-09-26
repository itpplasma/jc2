"""Render exact source gates and a curated scope table; not a proof checker."""
from pathlib import Path
from fractions import Fraction
import csv
import hashlib
import json
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PACKAGE = HERE.parent
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
BLUE, ORANGE = "#0072B2", "#E69F00"


def save(fig, name):
    fig.savefig(HERE / (name + ".png"), dpi=170, bbox_inches="tight")
    fig.savefig(HERE / (name + ".svg"), bbox_inches="tight")
    with Image.open(HERE / (name + ".png")) as im:
        im.convert("L").save(HERE / (name + "-grayscale.png"))
        im.thumbnail((1800, 1600))
        im.save(HERE / (name + "-preview.png"))
    plt.close(fig)


fig, (ax, table_ax) = plt.subplots(
    1, 2, figsize=(17.5, 8.8), gridspec_kw={"width_ratios": [1.05, 1]}
)
fig.suptitle(
    "One target frame forces one normalization-degree ratio",
    fontsize=19, x=0.51, y=0.995,
)
ax.set_title("Cusp frame: every component has (r, s) = (2n, 3n)", pad=15)
ax.scatter(
    [r for r in range(1, 13) for s in range(1, 20)],
    [s for r in range(1, 13) for s in range(1, 20)],
    s=5, c="#c7c7c7", marker=".", zorder=1,
)
ax.plot([0, 12.65], [0, 18.975], color=BLUE, lw=1.5, ls="--", zorder=2)
ax.annotate("", xy=(12.7, 19.05), xytext=(11.8, 17.7),
            arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 1.5})
ax.scatter([2], [3], marker="s", color="black", s=75, zorder=5)
ax.annotate("Fixed cusp\n(2, 3)", (2, 3), xytext=(0.6, 5.0),
            arrowprops={"arrowstyle": "-", "color": "black"}, fontsize=11)
ax.scatter([4], [6], marker="X", color="black", s=95, zorder=5)
ax.annotate("(4, 6) passes this gate;\nexact R4 carrier separately excluded",
            (4, 6), xytext=(4.6, 2.0),
            arrowprops={"arrowstyle": "-", "color": "black"}, fontsize=10)
ax.scatter([6, 8, 10, 12], [9, 12, 15, 18], marker="o", facecolors="white",
           edgecolors=BLUE, s=65, linewidths=1.7, zorder=4)
ax.annotate("Ratio compatible only\nNo source existence asserted",
            (8, 12), xytext=(8.0, 8.3),
            arrowprops={"arrowstyle": "-", "color": BLUE}, fontsize=11)
required = Fraction(3 * 5, 2)
ax.scatter([5], [float(required)], marker="x", color=ORANGE, s=150,
           linewidths=3, zorder=6)
ax.plot([5, 5], [0, float(required)], color=ORANGE, ls=":", lw=1.4)
ax.annotate("r = 5 forces s = 15/2\nNot a polynomial degree",
            (5, float(required)), xytext=(0.5, 12.0),
            arrowprops={"arrowstyle": "->", "color": ORANGE}, fontsize=12,
            bbox={"facecolor": "white", "edgecolor": ORANGE, "pad": 5})
ax.set(xlim=(0, 13), ylim=(0, 20), xlabel="r = deg(u on the component normalization)",
       ylabel="s = deg(v on the component normalization)")
ax.set_xticks(range(0, 14, 1)); ax.set_yticks(range(0, 21, 2))
ax.grid(alpha=0.15)
table_ax.axis("off")
table_ax.set_title("The degree test precedes the detailed consumers", pad=15)
comparisons = [
    ["Common first degree", "(r, s₁), (r, s₂)", "r(s₂ − s₁) = 0\n⇒ s₁ = s₂"],
    ["Exact T04 / G13 pair", "(3, 4), (4, 5)", "3·5 − 4·4 = −1\n⇒ incompatible"],
    ["Literal S12 / r = 5", "(2, 3), (5, s)", "2s − 15 = 0\n⇒ no integer s"],
    ["Same degree pair", "(r, s), (r, s)", "Degree test passes\nLeading invariant must also agree"],
    ["Different scales", "n₁(d, e), n₂(d, e)", "Degree test passes\nNo source admission follows"],
]
tbl = table_ax.table(cellText=comparisons,
                     colLabels=["Source hypothesis", "Normalization degrees", "Necessary conclusion"],
                     colWidths=[0.29, 0.29, 0.42], cellLoc="left", loc="upper center",
                     bbox=[0, 0.16, 1, 0.77])
tbl.auto_set_font_size(False); tbl.set_fontsize(10.5)
for (row, col), cell in tbl.get_celld().items():
    cell.PAD = 0.08
    if row == 0:
        cell.set_facecolor("#dddddd"); cell.set_text_props(weight="bold")
    elif row % 2 == 0:
        cell.set_facecolor("#f3f3f3")
table_ax.text(0.02, 0.045,
    "Chau Theorem 1 + finite normalization factorization.\n"
    "Finite parameter covers multiply both degrees together.\n"
    "Shared coefficient: lc(q)ᵈ / lc(p)ᵉ is common to all components.",
    transform=table_ax.transAxes, fontsize=11, va="bottom")
fig.text(0.5, -0.012,
    "Exact necessary conditions, not sampled source data. The finite plotting window is not a degree bound.\n"
    "Source: Chau 2004, Theorem 1 (pp. 203–204); frozen application: chau-frame-gate.md. JC2 remains open.",
    ha="center", fontsize=10.5)
fig.tight_layout(pad=2)
save(fig, "01-common-frame-degree-gate")

with (PACKAGE / "result-applicability.csv").open(newline="") as f:
    records = list(csv.DictReader(f))
widths = [0.105, 0.292, 0.303, 0.300]
fields = ["packet", "valid_scoped_content", "source_relevance", "first_missing_implication"]
wraps = [18, 52, 55, 54]
rows = [[textwrap.fill(row[field], width=n, break_long_words=False)
         for field, n in zip(fields, wraps)] for row in records]
line_heights = [max(cell.count("\n") + 1 for cell in row) for row in rows]
fig_height = 2.6 + sum(max(0.52, h * 0.215) for h in line_heights)
fig, ax = plt.subplots(figsize=(24, fig_height))
ax.axis("off")
fig.suptitle("Correct scoped mathematics and source applicability are separate questions", fontsize=21, y=0.994)
ax.set_title("All execution rows retained. A missing producer is stated explicitly; this table is a curated index, not a progress score.",
             fontsize=12, pad=21)
table = ax.table(cellText=rows,
                 colLabels=["Packet", "Valid scoped content", "Original-source relevance", "First missing implication / next restriction"],
                 colWidths=widths, cellLoc="left", loc="upper center")
table.auto_set_font_size(False); table.set_fontsize(10.9)
total_lines = sum(max(2.5, h) for h in line_heights) + 3.5
for (row, col), cell in table.get_celld().items():
    cell.PAD = 0.065
    cell.set_edgecolor("#9d9d9d"); cell.set_linewidth(0.55)
    if row == 0:
        cell.set_height(3.1 / total_lines)
        cell.set_facecolor("#dddddd"); cell.set_text_props(weight="bold")
    else:
        cell.set_height(max(2.5, line_heights[row - 1]) / total_lines)
        cell.set_facecolor("#f3f3f3" if row % 2 == 0 else "white")
fig.text(0.5, 0.014,
         "Source rows and exact review paths: result-applicability.csv. Snapshot: 24 September 2026.\n"
         "Chau applications have a separate frozen proof/review package; active author work remains labelled pending. No unrestricted source exclusion is asserted.",
         ha="center", fontsize=10.5)
fig.subplots_adjust(left=0.02, right=0.98, top=0.94, bottom=0.052)
save(fig, "02-result-source-applicability")

inputs = [PACKAGE / "chau-frame-gate.md", PACKAGE / "result-applicability.csv",
          PACKAGE / "source-survivor-matrix.csv", HERE / "specification.md", Path(__file__)]
(HERE / "plot-inputs.json").write_text(json.dumps({
    "meaning": "Source-pinned mathematical illustration and manually curated categorical evidence index; no CAS source search",
    "input_sha256": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs},
    "finite_display_window": "r <= 12 and s < 20; illustration only, no theorem cutoff",
}, indent=2) + "\n")
print("Rendered two figures as PNG, SVG, grayscale and preview; source hashes saved.")
