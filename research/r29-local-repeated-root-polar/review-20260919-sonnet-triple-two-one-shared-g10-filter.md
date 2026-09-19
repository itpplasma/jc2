# Cross-model independent review — R29_Q3_TRIPLE_TWO_ONE_SIMPLE_SHARED_G10_FILTER

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r29-local-repeated-root-polar/29-triple-two-one-simple-zero-shared-g10-filter.md
  sha256: 218cc995ee7d0cef5aa84ccb69fe410e02eed3106b886024c239c412821cc7b2
research/r29-local-repeated-root-polar/check_triple_root_3_2_1_simple_zero_shared_g10_filter.py
  sha256: 8a142cf8d52095aeb8a005f46306b2771b1b15310535b74b20d7fcc6db717b2f
```

The checker digest matches the Luna review's frozen digest exactly. The note
digest differs from Luna's frozen `d00ec94055ec310b9ec17d0a33afbf2af8b3ceb22629fbff6cbda21113f2dca8`
because of the documented post-commit wording repair (the sentence about the
`h^2` cancellation), which Luna's own review records and approves; the
formulas, checker, and fingerprints are unchanged. No undocumented drift.

## Replay

`timeout 300 python3 check_triple_root_3_2_1_simple_zero_shared_g10_filter.py`
→ **PASS** in 37.9s, output identical to both the note's and Luna's recorded
transcript (`Q9` degree 56/783 terms, `Q10` degree 70/1542 terms, all three
gcds units).

## Independent derivation

Two independent checks, both in `review_20260919_sonnet_triple_two_one_shared_g10_filter.py`
(this folder; combines the extraction and cross-engine steps actually run
during review):

**1. Cross-engine gcd confirmation.** Extracted the checker's own `Q9`, `Q10`,
`H5` polynomials and recomputed all three gcds in SageMath 10.9 (Singular/
FLINT backend, a different multivariate-gcd algorithm than SymPy's
subresultant-based one): `gcd(Q9,Q10)`, `gcd(Q9,H5)`, `gcd(Q10,H5)` all have
total degree 0 (confirmed units), matching the checker exactly. Degree/term
fingerprints (56/783 and 70/1542) also independently confirmed via
`len(Q9.monomials())`/`len(Q10.monomials())` in Sage.

**2. Independent branch reconstruction.** Rebuilt the shared-allocation
Hensel branch through `g10` via a genuinely different algorithm: instead of
the checker's `coefficient_lists`/`total_coefficient` convolution helper
(shared infrastructure across many R29/R30 notes), I solved the branch
order-by-order with `sp.solve` on a truncated-series substitution
`t = g1*s+...+gn*s^n` at each order `n`, and independently re-solved the
`C2` pivot (`g5=0`) the same way rather than reusing the checker's `K5,R5_0`
construction. At 3 random rational instances on the legal chart
(`h*q*(h+q)*b!=0`, `H5!=0`, seed 20260919), the resulting numeric `g9`,`g10`
values match the checker's own `Q9`,`Q10`/content/monomial-factor extraction
algebra exactly (3/3 matches; see script output `MATCHES: 3 / 3`). This
validates both the branch construction and the "clear `K5`, remove content
and monomial factor" extraction step independently of the shared
convolution helper.

## Verdict: PASS

Full agreement with the Luna review. The gcd claims are confirmed by a
second, independently implemented algorithm on a different CAS engine, and
the underlying Hensel branch is confirmed by an independently coded
recursion at random legal instances. No gap found in the legal-division
audit (only `h^2`, `h`, `q`, `m` (implicitly via `H5`) are divided; `h+q`
and the leakage scalar are never divided, matching both notes).

## Exact scope

Unchanged: fixed packet-13 `q=3, ell=0, r=2` `[3,2,1]` cell, shared
allocation `m=b*h`, contacts through `g10` only. Coprimality removes common
hypersurface factors only; it is not a unit-ideal or emptiness certificate
for the full contact system, and the note and Luna review both say so
explicitly. The complementary `m!=b*h` allocation and `H5=0` stratum are
separate nodes (reviewed below). The inherited 24-unit opposite-face polar
budget (`R27_Q3_SMALLEST_POLAR_BUDGET`, status **CONDITIONAL**,
`research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md`)
does not enter this specific filter node's own algebra; it is a listed
dependency for downstream contact-cap use, not a hypothesis of the gcd
claims checked here.

## Comparison with the Luna review

No disagreement. Luna's review independently rebuilt the same branch with a
different per-coefficient factorization strategy and reported the same
fingerprints; my review used yet a third, structurally different
construction (order-by-order `sp.solve` rather than either party's
convolution/factorization approach) and a different CAS engine for the gcd
step, and obtained the same results. Neither review found an omitted chart,
illegal division, or unsupported bridge beyond what both already state as
open (the complementary allocation, `H5=0`, and contacts after `g10`).

## Lean scope comparison

No dedicated Lean file formalizes this specific node's `Q9`/`Q10` identities
or gcd claim; it is not among the two Lean files named for this review batch
(`TripleTwoOneH5G11Filter.lean`, `GenusDeltaBudget.lean`). No scope
comparison issue arises from this node in isolation.
