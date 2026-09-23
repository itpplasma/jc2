# Independent Luna review: d=8, G=16 GGHV adapter

23 September 2026. **INDEPENDENT-PASS-WITH-SCOPE** for the exclusion of
`s=1,3,5,7` in the `d=8`, `G=16` branch of the already reviewed exact bb2
chart implication. Thus this branch has `s=n/4` odd and `s>=9`, conditional
on Theorem T's reviewed chart scope and its degree transfer. This review does
not establish chart production, eliminate the `G=16` branch, or prove
unrestricted JC2.

## Frozen inputs

- Base commit: `471bded6192a30024ac9cfe607c4f0661b59c6d2`.
- `proof.md` SHA-256: `567d9f7fe2e038626b5305e5561bce5132d07c99d80a33699bd3851c1671d86d`.
- Frozen patch SHA-256: `53e8c5d5ed905dd48228b1cf61aeb59352fd0d435064ecf2527185b1412d16e6`.
- Retained primary PDF SHA-256: `ac18e80cc2391f204f73b908a6a6557eb1141d9fbb5ebdb9f6e0a22121db80bd`.
- Theorem T proof/review hashes: `4c860ea1de5d19a4d9f1e8fe14a43714ee6f58559eb6bb6af499abadcfa00365`,
  `8395c4fc961cd7d11062bfbad3c5d9d15427636fd2be0c82587fe1c631793df3`.
- Fixed-output proof/review hashes: `8806409f09fc1a55cd8b477dcce102234d482a373b98f4cecf23050182bd37e6`,
  `7a56a632c522c754dc943e57daac2677db876091ac9b6f6d24b8f67f55b768a8`.
- `G=17` adapter/review hashes: `9b7eea288b2c29131b0e643de6de80ba56c5656869c27f4b94881cb3bbf7c730`;
  see `research/autonomous-20260923/d8-g17-prime-gcd-source-low/review-luna/review.md`.
- `s=1` cell review: `research/autonomous-20260923/composite-degree-46-descent-low/review-luna-s1/review.md`.

The candidate and frozen metadata match the handoff. The review uses the
retained arXiv v1 PDF and the listed already reviewed dependencies; it does
not re-audit their proofs.

## Primary-source verification

I opened the primary arXiv PDF for `2204.14178v1`, dated 29 April 2022,
*Increasing the degree of a possible counterexample to the Jacobian
Conjecture from 100 to 108*. Its printed p. 1 introduces a plane pair in
`K[x,y]` with bracket in `K×`; printed p. 2 (PDF page 2), Theorem 2.1, says:
if `(P,Q)` is a counterexample, then either
`max{deg(P),deg(Q)} >= 125`, or
`(deg(P),deg(Q))` is `(72,108)` or `(108,72)`. The theorem is universal over
counterexamples, with no minimal-counterexample restriction. The degrees in
this statement are the ordinary polynomial total degrees used in the
introduction; the weighted valuations later in the paper are separately
introduced and are not the degrees in Theorem 2.1.

The theorem's statement and the introduction use the field symbol `K` and
`K×`; they do not print a separate characteristic qualification there. The
application here is over `C`, a characteristic-zero field, and needs no
stronger field claim. I checked this exact arXiv v1, not a later revision.
Its theorem is an import rather than a proof re-audit: the paper's listed
dependencies and elimination arguments are not independently checked here.

## Adapter reconstruction

Work under the reviewed Theorem T hypotheses in its exact original-plane
polynomial chart `C[f,u]`, with `Qtilde=Q-E(P)` the reduced mate. At `d=8`,
`g=4`, Theorem T gives `r=2`, `n=4s`, `s` a positive odd integer, and
`G=gcd(deg P,deg Qtilde)=16` in this branch. Its global same-coordinate
degree identities give

```text
deg_(f,u) P = rG = 32,
deg_(f,u) Qtilde = sG = 16s.
```

For `s=1,3,5,7`, the ordered degree pairs are `(32,16)`, `(32,48)`,
`(32,80)`, and `(32,112)`. Their maximum is below 125, and none equals either
ordered exception because its first entry is 32. Theorem 2.1 therefore
contradicts the assumption that this pair is a counterexample. This proves
`s>=9` for odd `s`; at `s=9`, the pair is `(32,144)`, so this import gives no
exclusion at `s=9` or above.

The target map `T(X,Y)=(X,Y-E(X))` is a polynomial automorphism with inverse
`T^{-1}(X,Y)=(X,Y+E(X))`, and `(P,Qtilde)=T o (P,Q)`. Hence their generated
output subrings and invertibility are equivalent. If `H` is a two-sided
polynomial inverse of `(P,Qtilde)`, then `H o T` is a two-sided inverse of
`(P,Q)`; composing the source chart's polynomial coordinate isomorphism and
its inverse transports these identities to the original source coordinates.
Thus the adapter preserves the Keller property and gives the inverse
identities required by the contradiction. It applies Theorem 2.1 to ordinary
polynomials in the whole global source ring, not to a Laurent or local chart.

## Assembly with the other d=8 cells

The reviewed Theorem T chart conclusion leaves `G=16` and `G=17`, with `s`
positive odd. The independently reviewed `G=17` adapter excludes that whole
odd-`s` branch: it uses ABH94 for `s>=3` and the reviewed prime-source-degree
consumer for `s=1`. Separately, the already reviewed fixed-output consumer
excludes `G=16,s=1` from its degree-16 output; the GGHV step independently
excludes `G=16,s=1,3,5,7`. These inputs have the same `C[f,u]` carrier and
ordinary total-degree convention as Theorem T, and their target shears are
polynomial automorphisms, so there is no change-of-chart or noninvertibility
combination gap.

Consequently, conditional on the reviewed Theorem T chart scope, any
hypothetical noninvertible `d=8` chart pair must have `G=16`, `s=n/4` odd
with `s>=9`, and total-degree pair `(32,16s)`. The first remaining numerical
pair is `(32,144)`. The GGHV argument is the new step only for the
`G=16,s=3,5,7` cells (and is redundant at `s=1`); it neither proves those
remaining cells realizable nor addresses other charts.

## Scope and verdict

**First bad bridge:** none found in the GGHV adapter or in its stated
combination with the cited reviewed cells. The decisive literature bridge is
the quoted Theorem 2.1, whose scope is exactly what the adapter needs. The
exact chart source and degree hypotheses come from reviewed Theorem T; this
review does not promote them beyond that scope. No computation is load-bearing.

The three-dimensional normalization control does not meet the imported
two-variable plane theorem's carrier and is unaffected. No dimension-free
argument is used.
