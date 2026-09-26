# Independent Luna review: Theorem D, chart (72,108), and the corner adapter

- VERDICT: **PASS for Theorem D's chart-to-standard-pair dictionary.** The hand derivation proves the stated leading forms and identifies the chart pair as a standard GGV17 (2,3)-pair with A0=(9,27), after a vertical translation. **PASS, with a scoped source argument, for the local GGHV22 (9,27) corner claim:** the chart pair is already standard, and the cited GGV17/GGHV17 chain framework applies to every standard pair; it does not require this particular pair to be globally minimal. This local conclusion does not use GGHV22 Theorem 2.1 as a per-pair degree filter.
- CONDITIONAL CONSUMER: under Theorem D's exact chart hypotheses, the source-supported (9,27) corner list feeds GGHV22 Proposition 4.1 and Theorem 5.1, which contradict the Keller assumption. Thus this is a conditional exclusion of the exact (72,108) chart pair, not a derivation that (72,108) is the first or only residual chart degree. The FA/16 combination remains outside this review; the separate per-pair use of GGHV22 Theorem 2.1 is not endorsed.
- FROZEN INPUTS: requested commit `f027aad84a5bc53a53dfd1b375ee56fa7d16e846`; proof SHA-256 `288e8ba953ae3dc82ac6f2b387cc46b784911d1d04be74e7db4f059836970f40` (same bytes at requested commit and current checkout). Primary PDFs: GGV, arXiv:1401.1784v3, SHA-256 `8b4267512c438c7ceda7e30cb63c225a554cf0d2195dc6325e9d1e42ab520c60`; GGHV, arXiv:1708.07936v1, SHA-256 `e04e3bfd88c62346c467ec7c32f5bb236cdcb2ee4796525408c0c8d68632fcdb`; GGHV, arXiv:2204.14178v1, SHA-256 `ac18e80cc2391f204f73b908a6a6557eb1141d9fbb5ebdb9f6e0a22121db80bd`.
- NO AUTHORITY/PLAN/GRAPH EDITS. No commit or push.

## Reconstruction of the chart computation

Use chart coordinates `x=u, y=f`, so `v_(1,1)` is ordinary degree and `v_(1,0)` is `deg_u`. In the exact transfer expansion, `P=Σ_{j≤18} b_j(f) λ^j`, `λ=f^3u+f^-2β(f)`, `deg β≤4`, and `deg_f b_j≤2`. Each `f^3u` factor has `(1,1)` weight 4; each `f^-2β` factor has weight at most 2. Terms with `j≤17` have weight at most 70. At `j=18`, the coefficients of `f^2` and `f^1` in `b_18` would produce weights 74 and 73, so `deg P=72` kills both. Weight 72 can then only come from the constant term of `b_18` times `(f^3u)^18`. Hence `l_(1,1)(P)=b f^54u^18`, with `b≠0`.

For `j≤17`, a monomial arising from `b_j λ^j` has f-exponent at most `36+k`, where k is its u-exponent. The same bound holds for `j=18` because `b_18` now has f-degree at most 0. Thus `supp(P)` lies in the stated chart envelope `i≤36+k`, `0≤k≤18`, using `(k,i)=(u-exp,f-exp)`. Total degree 72 is attained only at `(18,54)`.

The weight-178 part of `J(P,Q)` must vanish because `J(P,Q)` has weight 2. Since the weight form of P is a monomial, its bracket with a monomial `f^i u^j` in the weight form of Q vanishes exactly when `j=3i`. Weight 108 therefore forces `l_(1,1)(Q)=b'f^81u^27`. The top-u coefficient identity gives `[u^18]P=cφ²`, `[u^27]Q=c'φ³`, with `deg φ=27`. These are direct consequences of the chart transfer and Keller hypotheses; they do not depend on the GGHV corner tables.

In GGV coordinates `(x,y)=(u,f)`, the degree ratios are `v_(1,1)(P)/v_(1,1)(Q)=v_(1,0)(P)/v_(1,0)(Q)=18/27=2/3`. The upper endpoint of the rightmost edge of P is `en_(1,0)(P)=(18,54)`, so `v_(1,-1)(en_(1,0)(P))=-36<0`; this verifies Definition 4.3. Its normalized corner is `A0=(1/2)(18,54)=(9,27)`, agreeing with `(1/3)en_(1,0)(Q)`. Proposition 5.20 of GGV moves `f` by a constant to make this a **standard** pair while preserving these leading data. In the swapped frame `(f,u)`, the sign is positive, so that frame is not the required pair frame.

The algebra above checks each decisive line in Theorem D. No missing hypothesis or dimension-free bridge appears. The plane-specific inputs are the actual two-variable Keller bracket and the GGV standard-pair theory.

## Scope of the cited corner claim

The distinction is between the *local standard-pair corner deduction* and the *universal numerical degree filter* that failed in the separate chart-combination review.

GGV17 (arXiv:1401.1784v3, §4, printed pp.15–18) defines an `(m,n)`-pair and says Proposition 4.7's degree-preserving normalization is for a minimal pair. Its Corollary 5.21 then supplies a pair that is both standard and minimal when JC is false. I do not apply Proposition 4.7 to this chart pair and do not infer that it is minimal.

The primary GGHV17 source (arXiv:1708.07936v1) has a broader structural result: Theorem 2.20, printed pp.12–14, starts “For each standard (m,n)-pair”; it has no minimal-pair hypothesis. The finite-chain construction is stated for all such standard pairs. The §6 table, printed p.28, includes the exact row `A0=(9,27), A1=(9,24), A2=(11/3,8), (m,n)=(2,3), max degree 108`. GGHV22 (arXiv:2204.14178v1), Proposition 4.1, printed p.5, gives the corner list for case `(9,27)`; its proof explicitly invokes GGV Corollary 7.4 to obtain the edge form. GGV Corollary 7.4's hypotheses are those of an arbitrary `(m,n)`-pair (printed p.42 in 1401.1784v3), not a minimal pair. Together these provide the missing scope bridge for this specific standard pair and this specific corner row.

The corner list in the chart coordinates `(u,f)` is

`N(P)=2·{(0,0),(1,0),(9,24),(9,27),(0,9)}` and
`N(Q)=3·{(0,0),(1,0),(9,24),(9,27),(0,9)}`.

The coordinates agree with the envelope and leading forms already proved. In particular the degree-72 top exponents are `(18,54)` (open-case row `(8,28),(3,2)` instead has `(16,56)`). GGHV22's Section 5 Theorem 5.1 rules out the listed configuration after its stated Laurent/coordinate reductions. That is the local corner argument; it is logically separate from Theorem 2.1's claim about all numerical degree pairs.

## Exact scope of the consumer and remaining caveat

The conditional consumer is valid if read as: “there is no Keller pair satisfying this exact chart contract and the exact `(72,108)`, `deg_u=(18,27)` data, provided the GGHV17/GGHV22 corner application above is accepted.” It does not establish that this is the first in-chart case, nor does it exclude other values of d. The latter claim needs the FA/16 combination and its degree filters. The prior fresh review of that combination demonstrated that GGHV22 Theorem 2.1 cannot be used literally per arbitrary counterexample: target shear `(P+Q,Q)` changes degree pairs while preserving Keller status. I make no such inference here.

The additional nonlinear-frame caveat G2 in the author proof concerns relating this standard row to another standard row by a degree-preserving non-affine source automorphism. A separately frozen normalization lemma currently under fresh review claims that any ratio-2:3 pair with ordinary-degree gcd 36 standardizes with corner sum 36, forcing the inverse coordinate degrees M=N=1 and hence an affine normalization. The key formula is sound if its stated rectangle-corner hypothesis holds: a source rectangle corner `(ma,mb)` has strictly larger `(M,N)`-weight than every other support monomial, so its substituted leading term cannot cancel, and `G_original=Ma+Nb`. The GGV standard-pair theory above already identifies the actual pair's `(9,27),(2,3)` row; the normalization lemma would additionally close the broader nonlinear-frame objection. I have not promoted or relied on that separate lemma pending its own review.

## Computation audit

I ran the committed checker once with seed 1. It completed and printed the predicted sample degrees, leading monomials and corner arithmetic. Its two code paths are computationally different (Python dictionaries/Fractions over random coefficients versus a SymPy expansion of one hand-selected `b18 λ^18+b17 λ^17` example). They are **not independent behavioral oracles**: both encode the same chart expansion and verify examples against expected consequences, while the SymPy path checks only the P top-degree assertion and does not independently test Q or the universal envelope. The random runs cannot establish realizability or universal claims. The hand proof above is the independent algebraic justification; label the engines as exact example checks, not as independent proof evidence.

## Closest hostile controls

The leading-form data alone do not imply Keller: `P=f^54u^18`, `Q=f^81u^27` realizes the displayed leading monomials with zero Jacobian. The plane Morrow-shaped pair cited in the proof also has nonconstant Jacobian. These are correctly identified as controls on overreading S1–S3; the contradiction uses the full Keller pair and GGHV corner system. The standard `(8,28),(3,2)` row is an orientation control: its degree-72 top-form factor multiplicities differ from this chart's, and the chart's own standard ratio is `(2,3)`.
