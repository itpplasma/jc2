# Review-ready: a cycle-count obstruction for odd local cusp orbits

Status: **AUTHOR-PROOF + exact finite regression; fresh independent review
pending**. No authoritative graph node or existing source class is promoted.
Source start: `612b3d6b92735ffec6d5ba4c898695a4e0d53cf2`.
Published predecessor checkpoints: `b338b30b143a5c81d095a123ca70257e2da986ad`
and `b794342fa841c334ce01bfaa8ede6cc9bb63f774`.

## Strongest result

For ANY transitive odd-degree action of the isolated cusp group
G_n=<a,b | (ab)^k a=b(ab)^k>, n=2k+1 odd, put c=ab, x=c^k a,
and h=c^n=x^2. Let a0,c0,x0 act on the orbits of h, and let z count
permutation cycles including fixed points. The correctly branched-filled
local link M satisfies

    dim_F2 H1(M;F2) = z(x0)+1-z(a0)-z(c0) = 2g+r-1.

Here g is its Seifert-base genus and r is the odd positive number of fixed
points of x0. Every actual plane Keller-normalizer orbit satisfying the
exact isolated-cusp contract therefore requires g=0 and r=1. The proof
allows arbitrary meridian cycle types, product cycle types, and nontrivial
central monodromy. Its odd-degree restriction remains explicit.

This is a necessary LOCAL test. A zero value is not evidence of a global
Keller source or an inverse; no claim closes general R7, row 8c, or JC2.

## Earlier specializations and retained controls

`proof.md` treats a single e-cycle meridian and full N-cycle product with
trivial fibre action. `central-extension.md` removes the trivial-fibre
assumption in that special class and proves the necessary saturation

    N/gcd(N,n) = 2e-N.

`odd-orbit-parity.md` removes the full-product and single-cycle assumptions.
Keep the nine-sheet central-order-three example (H1=0 in its tested cases),
the nine-sheet product-(3,3,3) example (H1=Z/3), and the cyclic five-sheet
trefoil cover as controls. They correctly survive the general parity test.

## Reproducibility

Run from this directory with Python 3 and SymPy:

    python check.py
    python central_check.py
    python odd_orbit_check.py

The executed suites contain respectively 4,266, 4,338, and 22,103 exact
cellular comparisons. They overlap and include relabelings; these are NOT
counts of distinct global JC2 source classes. The JSON files are compact
executed-run summaries; each script prints its full reproducible report
and accepts `--output PATH`. The newest replay used Python 3.13.5 and
SymPy 1.14.0. Finite tests corroborate, but do not replace, the all-degree
Seifert proof or fresh mathematical review.

## Review and controller handoff

Suggested IDs:
- `C_20260924_ODD_FULL_PRODUCT_CUSP_CENTRAL_SATURATION` (earlier special case);
- `C_20260924_ODD_CUSP_ORBIT_PARITY` (strongest local theorem).

Reviewed upstream input: `C_20260923_COMPONENTWISE_MULTIPLE_MISSING_LAT`
and the actual normalizer rational-homology-sphere theorem, at their exact
pinned source scope in proof.md. No independent agent review has been run
for this packet. Check particularly the true central-block base, primitive
meridian/fibre intersections, and the full isolated local branch divisor.
After review, apply the test to supplied actual R7 cusp orbits and record
which source classes it really excludes; do not infer census completeness.
Canonical-literature integration is requested for any missing background
references before authoritative promotion. Novelty is not asserted.
