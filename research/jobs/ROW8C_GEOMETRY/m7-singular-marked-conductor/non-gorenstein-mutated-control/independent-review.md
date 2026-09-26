# Independent review: non-Gorenstein mutation control

**Disposition: abstract algebra control checks; actual-source transfer is blocked.** The control keeps the normalized generator orders `(3,5)` on `C[[t]]` while comparing `A_G=C[[t^3,t^5]]` and `A_N=C[[t^3,t^4,t^5]]`. The former is Gorenstein; the latter has gaps `{1,2}`, pseudo-Frobenius set `{1,2}`, and type two. The reviewed correction values differ (`−2` and `−1`), so normalized branch orders alone do not determine the correction across these abstract rings.

The named actual-source test cannot be completed from this packet: no selected singular marked `(B,y)`, completed image ring, or expansions on every normalization branch are supplied. The control does not establish that either ring occurs on a Keller source or that Gorensteinness varies on the actual source family. Therefore no actual correction value or full `T_iB` bound follows.

## Evidence

- `result.md`, lines 3–28, records the abstract same-order control and correction values.
- `research/jobs/ROW8C_GEOMETRY/m7-singular-marked-conductor/actual-normalized-local-ring/result.md`, lines 43–63, specifies the absent actual marked ring and branch data.
- `research/jobs/ROW8C_GEOMETRY/m7-singular-marked-conductor/singular-marked-census/result.md`, lines 53–57, confirms the source-data block.
