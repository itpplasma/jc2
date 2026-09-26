# Independent proof audit: T01 rational-branch consequences

VERDICT: **PASS**

## REVIEWED SCOPE

Audited the exact rational-branch consequences claimed in
`research/coord-20260924/strategy-execution/T01/result.md`: the five node
occurrences and their locations; the degree 0/1/2 cross-ratio alternatives
and finite balanced-node counts; the same-mate generic-fibre divisor and
rational equations for both omitted residue curves; the two residue-field
embeddings and disjointness condition; the restrictions of `dv` along the
residue curves; and the stated missing source-coordinate/valuation adapter.
This is conditional on the source statements in the pinned S12 proof and its
cited reviewed contracts. It is not a re-audit of those underlying reviews.

## FREEZE AND SOURCE PROVENANCE

- T01 base: `de4c2a107186eeec260021c83740fa3a409a2290`.
- Candidate SHA-256: `6d43d4c5a6720c7cf584cc3edea7ccaf1655350d00921f7b174e3989f678b51b`.
- T01 worktree patch digest, as supplied by the review freeze:
  `b5dd1789c66bf3158f88a46c5e359b5b8da3272c5e156019c5325ac14c66e8e4`.
- T01 `review-freeze.json` SHA-256:
  `24a9a5490f88b7c14481d0c00d2a549d67867507a8c3a9acca97676765d0f63f`.
- S12 `freeze.json` SHA-256:
  `392735e1032c04787a55f13c771cead8316bfbd89b5c9851e1b51d21c74decd9`.
  All five listed S12 artifact hashes and all 18 dependency hashes recompute
  exactly. S12 records base `22ab5f66124dcb48d133a94acf256a33e9284522`,
  earlier than the T01 base; its source content is nevertheless pinned by
  those matching hashes.

## FIRST BAD BRIDGE

None in the reviewed consequences. The source-coordinate/valuation adapter is
explicitly identified as missing, so the result does not use it as a premise
or claim an original-plane realization or exclusion.

## EVIDENCE

1. **Five node occurrences.** S12 locates one rank-zero node on `E` at
   `w=0`, over `u=0`. On `E'`, the fold chart makes fibre singularities
   exactly the roots of `U'`; the immersed-branch hypothesis and nodalness
   make all four roots simple. Since `deg U=5`, these are four occurrences,
   even if some have the same `U`-value. S12 rules out other finite
   singularities. Thus the occurrence multiset is exactly the asserted one.

2. **Balanced-fibre count and cross-ratio cases.** For each boundary value
   `a` in `{0,1,infinity}`, the fibre of a degree-`d` map has total degree
   `d`. S12 proves each finite boundary preimage is simple. Consequently
   `3d - sum_a e_infinity(a)` counts *distinct finite balanced fibres*, not
   node occurrences with multiplicity. A base value cannot map to two
   different boundary values. Each such fibre requires at least one of the
   five node occurrences, so the count is at most five. Coincident values
   `U(xi_j)` lower `|supp(Sigma)|`; multiple nodes in one such fibre do not
   add balanced fibres, and nodes contracted as one-mark tails are not
   balanced nodes. This gives the stated constant, linear, and quadratic
   alternatives. In degree two, the local-degree-one case over base
   infinity has five distinct finite balanced fibres and therefore forces
   all five occurrence values (`0` and the four `U(xi_j)`) to be distinct;
   the local-degree-two case has four. The displayed rational forms follow
   from the pole order at base infinity. No coefficient-degree bound is
   used.

3. **Same-mate divisor and equations.** On the generic rational fibre the
   four `K`-rational poles can be normalized to `0,1,infinity,lambda`, with
   positive pole orders summing to 11. The mate is then `N/L` with the
   stated coprimality. The pinned divisor
   `2[p_E]+[p_E']-sum_i(m_i+1)[P_i]` gives the square of the degree-four
   minimal factor, the degree-five simple factor, and no other critical
   factors. The degrees are consistent: `deg W=21-m4`, `deg M=8-m4`,
   and `deg(A^2 B)=13`. The equations evaluating the *same* `N/L` on both
   residue curves follow from their pinned `(u,v)` maps.

4. **Residue fields and disjointness.** Since `C(w)/C(w^4)` has degree four,
   an embedding of the degree-four residue field into `C(w)` has image all
   of `C(w)`; likewise `deg U=5` gives `[C(z):C(U)]=5`, so the degree-five
   residue embedding has image all of `C(z)`. Thus the nontrivial
   `alpha(w)` and `beta(z)` are required to realize the full residue fields
   inside the chosen generic coordinate `t`; they are not optional
   parametrizations or auxiliary roots. The candidate correctly states
   global disjointness of the closures as a separate source condition and
   does not substitute generic resultant nonvanishing for it.

5. **Differentials.** On either critical residue curve, `partial_t v=0`.
   Applying the chain rule to `u=w^4,v=w^6` gives
   `partial_u v=(6w^5)/(4w^3)=(3/2)w^2` in the function field. On the
   second curve it gives `partial_u v=V'/U'`. The pinned immersed-branch
   condition yields `V'(xi_j) != 0`; each simple zero of `U'` therefore
   gives an exact simple pole of this rational restriction. The restriction
   is an equality in the residue function field, not a claim that `partial_u
   v` is regular on the total normalizer at those folds.

The node ledger, divisor-degree check, and cross-ratio count are algebraic
consequences of the pinned source contract. No CAS elimination or
coefficient cap is needed for them.

## CONDITIONAL SUFFIX THAT SURVIVES

The five-occurrence ledger, cross-ratio stratification, generic same-mate
factorization, both residue-field equations, disjoint-closure requirement,
and differential restrictions remain necessary conditions for any source in
this carrier. They can support a later elimination once a valid adapter
supplies global coordinate and coefficient valuations.

## UNNECESSARY DEPENDENCIES

No branch-cycle checker, CAS calculation, coefficient cap, or r=4 passport
result is needed for the audited implications. The essential prior inputs are
the S12 node/fold and balanced-node simplicity statements, its divisor of
`dv`, and the actual residue-map and immersion contracts.

## NON-CLAIMS

This does not realize or exclude the rational branch, classify labelled
node passports, or prove JC2. It does not provide the valuations of
`N,A,B,alpha,beta` at special fibres or base infinity, nor prove that an
open complement constructed from generic equations is the original `A2`.

## REOPENING CONDITION

Reopen for a source exclusion or realization only when a proved
source-coordinate adapter supplies finite valuation/intersection constraints
at all five occurrences, finite mark collisions, and base infinity while
retaining the two actual disjoint `A1` omissions and four polar sections.
