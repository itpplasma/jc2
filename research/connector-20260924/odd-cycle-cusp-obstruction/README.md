# Review-ready: odd full-product cusp links

Source start: `612b3d6b92735ffec6d5ba4c898695a4e0d53cf2`.
First published checkpoint: `b338b30b143a5c81d095a123ca70257e2da986ad`.
Status: **AUTHOR-PROOF + finite exact regressions; independent review pending**.
No authoritative proof-graph status or existing source class is changed.

## Result to review

For an isolated local T(2,n) cusp, n odd, with two meridians each one
e-cycle on an odd N-sheet orbit, and with meridian product one N-cycle,
let d=N/gcd(N,n). An actual plane Keller normalizer requires

    d = 2e-N.

Otherwise the correctly filled local link has mod-two first Betti number
at least two, contrary to the reviewed local cyclicity theorem.
This is universal in N,e,n at this precise local contract. It generalizes
the seven-sheet obstruction without a new finite-degree cutoff.

## Files and replay

- `proof.md`: fibre-degree-one theorem and its coprime/prime-degree consumer.
- `central-extension.md`: arbitrary central fibre order and explicit exceptions.
- `check.py`: 4,266 exact cellular comparisons; integral Smith calibrations.
- `central_check.py`: 4,338 comparisons, including every admissible exponent
  residue in the listed finite cases; nontrivial-centre and non-full-product controls.
- `verification.json`, `central-verification.json`: compact executed-run summaries.

Run `python check.py` and `python central_check.py` (Python 3, SymPy 1.14.0
used here). Their full JSON reports can be saved with `--output`. These
finite replays corroborate the proof; they do not certify its universal
source adapter or replace fresh review.

## Controller handoff

Suggested claim ID: `C_20260924_ODD_FULL_PRODUCT_CUSP_CENTRAL_SATURATION`.
Main reviewed source input: `C_20260923_COMPONENTWISE_MULTIPLE_MISSING_LAT`
plus the actual normalizer rational-homology-sphere theorem. The local
Seifert/primitive-slope derivation is supplied in full. Preserve the original
meaning of N (local orbit degree), n (cusp exponent), e (cycle length), and
d (central permutation order).

Please obtain a fresh independent review before promoting or consuming the
new implication as reviewed. Add the checked background references to the
canonical literature apparatus during integration if not already present.
Do not claim all mu=10/11 sources, full R7, row 8c, or JC2 closed. No evidence
here makes every cusp pair have full-cycle product. The central-order-three
nine-sheet example and the cyclic-H1 non-full-product example must remain
regression controls.
