# Visual inspection and mathematical reading

The overview and four dense figures are exploratory artifacts. Their data are
frozen at graph commit `99e6908c17286b38e0cc497e09fe5fe709efb00a`, following
the controller's correction of the natural-Picard scope. The original task
base was `2bbc15bc041e8fed4a4b961c449d4336924e81e5`. The quantitative figures
use exact reviewed source identities already present at that original base.
No unreviewed child claim enters a figure.

The synthesis also consumes three later reviews without changing the plotted
data: the repaired finite-order embedded-source jet theorem (PASS), the
retained cofactor/divisor identities (PASS WITH SCOPE), and the controller's
conductor repair (PASS at exactly two selected m9 adapter points). The first
uses triangular residual correction after a genuinely invalid direct-sum
argument. None yields one exact global pair, a genus bound, or conductor
control elsewhere. Their result/review hashes are in `handoff.json`.

## Inspected outputs

| Figure | Inspection and acceptance |
|---|---|
| 00 overview | Color and grayscale: source input, missing condition and consumer occupy separate columns. Dashed arrows are explicitly prospective. The retained/missing distinction and unrestricted-target scope remain visible. Rounded-box margins were expanded after inspection. |
| 01 graph | Color and grayscale: evidence circles and requirement squares remain distinct. Full direct row labels and matching column indices survive in the vector export; normal screen reading requires zoom. The side panel states the actual AND/OR gap and warns that evidence is not sufficiency. |
| 02 m9 | Color and grayscale: every matrix value is printed; modulo classes also use circle/square/triangle shapes and numeric labels. The retained-genus floor is a necessary inequality only. No remaining branch or infinity term is set to zero. |
| 03 m7 | Color and grayscale: the signed defect axis includes negative values; the unramified slice remains visible. An initially overlapping annotation was moved into empty space. Curve-only series have distinct markers and line styles. Effective zeros and signed poles remain in separate panels. |
| 04 d=0 | Color and grayscale: the retained and missing contributions have different hatches and explicit values. The dense partition cells show intersection orders. A legend that overlapped the critical-level bar was moved into extra space. The infinity-only alternative remains separate and open. |

The palette is Okabe–Ito plus `cividis`, with redundant non-color encodings.
The `colorspacious` simulation package is unavailable, so no protanopia or
deuteranopia simulation is claimed. The explicit grayscale renders are
included. Figures export PNG, SVG and PDF; the latter two support zoom and
sharing. SVG IDs and document timestamps are fixed/removed for reproducibility.

## Findings checked against the equations

The m9 diagram has the expected three degree residues because
`delta=3+sum(residual indices)`. The displayed retained-genus staircase is
exactly `2r <= 2g-2+2delta`, with `g>=0`; it supplies a lower genus floor,
not an upper genus or degree bound. Positive integer partition counts merely
measure the bounded equation-level inventory; they do not count maps or
sources. The missing global grouping remains visible as a separate unknown.

The m7 unramified slice contains `different=0, tau=m-3iota`. For the reviewed
curve control, all `h1` zeros are unramified under `z=t^k`, so its weighted
different contribution at those zeros is zero while total zero degree is
`4k`. This is already explained by the exact reviewed control; it is no new
source counterexample. The arithmetic scatter retains negative incidence
defects, demonstrating why dropping that signed summand changes the identity.

The d=0 chart makes the 7/13/9 floors visually comparable. Their common
feature is one fixed normalization fiber with all marked retained points plus
a distinct active missing prime. Tangency, node contact and the critical-level
control place respectively 5, 7 and 9 intersection units at infinity. None
supplies a source upper bound, and the critical-level profile prevents an
unconditional finite-contact argument.

No new exclusion emerged from the plots. Every apparent pattern above was
checked against an exact identity or the bounded symbolic oracle in
`build_data.py`, whose results and declared ranges are in `data/checks.json`.
The plots changed presentation and helped locate missing terms; they did not
change proof status or demonstrate convergence toward JC2.

The data-backed next priority is to couple the unknown seven-root partition
across actual retained primes to each prime's residue degree, genus and full
ramification divisor for the same P,Q. Fixed-prime totals and bounded counts
of index partitions cannot provide a ceiling for unrestricted source data.

## Reproduction

Run from this directory with Python 3 and the installed Matplotlib, NumPy,
SymPy, Pillow and PyYAML versions recorded in `reproducibility.json`:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 freeze_inputs.py
PYTHONDONTWRITEBYTECODE=1 timeout 120 python3 build_data.py
PYTHONDONTWRITEBYTECODE=1 timeout 120 python3 plot_structure.py
PYTHONDONTWRITEBYTECODE=1 timeout 120 python3 plot_ledgers.py
```

`freeze_inputs.py` reads exact Git blobs, not moving HEAD. One reviewed
no-contact input was uncommitted at the baseline; its bytes are preserved by
the hashed `data/uncommitted-inputs.patch`, and its SHA-256 is in
`sources.json`. The graph JSON contains only the requested figure input, not
another authoritative status table. The numerical JSON includes all plotted
arithmetic and finite ranges. No generated Python cache is part of this packet.
