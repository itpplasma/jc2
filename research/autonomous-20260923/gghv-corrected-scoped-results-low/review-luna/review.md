# Independent Luna review: corrected GGHV scoped results

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE** for the retained normalization,
`G=16`, u-degree transport, d=20, and d=22 claims, and for the packet's
corrected boundary statements. The exact admitted d=18, `G=36` chart cell is
excluded by the separately reviewed G3 and G1' results at their stated chart
scope. No numerical `d>=18` floor or arbitrary chart-admission result follows.

## Frozen inputs

- Corrected packet base commit: `b454c04101e9c9720838376d6b28ececc89c9d8f`.
- `proof.md` SHA-256: `903ee6cb33b2b566fa94352e997796984f8c07097c19b5650e576168d55d555f`.
- `candidate.patch` SHA-256: `315711a1055f41b4fbcfb9f55704a6d4c7195300d2bff9811b8c1fd2f006dd67`.
- `freeze.json` SHA-256: `f694350d8be5bf6cd3867350d769b0549661592d8969e5a19f84bc5595a9f0a9`.
- The proof and candidate-patch hashes match the corrected `freeze.json`.
- The pinned dependency hashes for the two prior scoped reviews match the
  files read: per-pair proof/review `6664e8e7cbc25465824964b3de342171da351c2d883cd9f740ec513de6086c34` /
  `715826bdd554ec9d5fac3016c8a87bc340238f39187447a4bc06114931d2a228`, and
  u-degree proof/review `37c60dd88838afdeaa3a282c595ad5d15fceea4f96b4748adcd52517360db5b6` /
  `f8dd96106fe51f23ec2192a53bfa45f9bbb98db60ff0053c228f1e605b6ff8e3`.
- The D18 adapter and fresh Luna review match their pinned hashes
  `536aef7757d13c678a8e5142a1681e7e5d5daa7233a6a1151116cf912c266c4d` and
  `bf0608eadc446fddb8c7e8349cad8bc2f63b123151e1821db5cdd2db96389df7`; the
  separately reviewed G3 proof and review match
  `3bae0b34d2ae9cf1b909147b0063f8e38f21164546d38a53813fb3bc11ea2acf` and
  `8774fc0c9600aa8dde90865846b3afc03a9494938d3ed3a3c0dcb2219b67776e`.

## Reviewed scope and findings

**Normalization and table scope — PASS.** The normalization claim is the
nonminimal formula reconstructed in the prior per-pair review: the original
pair is carried by its actual inverse source automorphism from a normalized
standard pair; the positive total-degree weights select the attained
rectangle corner uniquely, yielding `G=aM+bN` and `G0=a+b<=G`. The proof
does not apply Proposition 4.7's minimal-pair degree equality to a nonminimal
pair. GGHV17 Theorem 2.20 and its tables are applied to the resulting
standard pair and `G0`, not asserted directly for the original pair. The
printed table contents remain imported necessary filters, not a reproduced
enumeration.

**`G=16`, ratio `(2,s)` — PASS.** The Heitmann lower bound and `G0<=G`
force `G0=16`. The unbounded Section 5 F1 family at `(4,12)` has ratios
`(2j+3,3j+4)` or their exchange, neither of which contains 2. This matches
the earlier independent review and does not depend on the disputed small
degree eliminations.

**u-degree transport and raw census — PASS.** The claim keeps the original
source coordinate `u` and the actual inverse automorphism. At a positive
weight corner, the corner monomial is uniquely highest in u-degree and its
top coefficient is nonzero. In the zero-weight case, the automorphism
Jacobian forces the other coordinate to be affine in `f`, and the top-column
coefficient remains nonzero. This is the symbolic argument reviewed in the
u-degree packet; its finite probes are only corroborative. The raw table
through `G0<=45` retains both the sum-25 and sum-40 rows and permits output
exchange, as the prior review requires.

**d=20 and d=22 — PASS at exact chart scope.** For d=20, `g=10`; positive
weights contradict `G0>=16`, and no retained raw corner has coordinate 10.
For d=22, `g=11`; the sole possible corner coordinate is `(11,33)`, forcing
the zero-weight orientation and `G=11M+33N<=45`, hence `M=N=1` and `G=44`.
The conclusion is only a numerical filter, not a Keller-pair realization.
These reproduce the scope of the earlier independent transport review.

**d=18 — corrected conditional exclusion passes.** The packet now cites the
separate D18 results rather than claiming the exact cell remains open. The
G3 review proves the required coefficient equalities for a pair already
admitted to the exact common original-plane chart. The G1' adapter review
then proves the full polygon and edge input for that same chart carrier and
composes it with the GGHV22 exclusion. Thus the exact admitted chart cell
with ordinary degrees `(72,108)` and u-degrees `(18,27)` is excluded under
the stated chart contract and imported standard-pair/source results. This
does not exclude every pair of ordinary degrees `(72,108)`, establish
admission of an arbitrary row-8c source to the chart, or supply a numerical
lower-degree floor.

**Open boundaries — accurately stated.** The raw sum-25 standard-pair row
`(50,75)` is retained. Its cited GGHV14 section-5 route lacks the preliminary
source reduction and gamma dichotomy identified in the earlier review, so
the H5-std bridge and the compound `G=36` or `G>=42` arbitrary-pair filter
remain open. Consequently the packet does not claim a numerical `d>=18`
floor, does not say d=22 is first, and leaves arbitrary chart admission
open. The sum-28, sum-33, and sum-40 source-audit descriptions match the
earlier per-pair review and are not used to remove the raw rows in the
retained d=20 or d=22 deductions.

## Verdict boundary

There is no new bad bridge in the corrected packet at its stated scope. The
standard-pair results are not silently applied to the unnormalized original
pair; the source normalization inequality supplies that transfer where
used. The new D18 exclusion is limited to the exact admitted chart carrier
and relies on two separately reviewed conditional producers. The H5-std
gap prevents the broader numerical floor, and no arbitrary chart admission
is asserted. No computation was rerun because the corrected packet adds no
new retained arithmetic or proof map beyond the independently reviewed
dependencies.

No authority file, PLAN, proof graph, result registry, git index, commit, or
remote branch was changed.
