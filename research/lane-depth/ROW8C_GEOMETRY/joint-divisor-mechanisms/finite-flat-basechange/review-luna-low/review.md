# Independent Luna low review: finite-flat base change

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.** Frozen candidate checked against base `7cbec3cf9e09ff3fbeab7935191d982dea2bfb44`. All 17 input digests in `freeze.json` rehash correctly at that base. Candidate SHA-256 is `4cffc20a759f97a71b98feadcb565e7e248121a9e35efb3ae7b50ace2da7ab56`; patch SHA-256 is `2825a6422e3c7e6aa3854d84e58f1449622220962f82229df3f621eecd218fd3`.

## Valid scope

The finite-flat proof applies to the actual normalization (A) of (R=\mathbb C[P,Q]) in (L=\mathbb C(x,y)), provided the common hypothetical Keller pair is the carrier specified by the m=7/m=9 packages. Algebraic independence gives a finite separable field extension; excellence gives finite normalization. For each (q\mid p), going down plus incomparability gives equal local dimensions, and the finite fiber has dimension zero. The normal local rings (A_q) have dimension at most two and are Cohen--Macaulay by (S_2). Miracle flatness therefore applies. Finite flatness gives a finite locally free algebra of rank \(\mu=[L:K]\).

The consequences stated in (1) and (2) are valid: finite projectivity gives arbitrary-base-change compatibility for \(\operatorname{Hom}_R(A,R)\), including the whole possibly nonreduced fiber and base change to the normalization of a target curve. Kähler different/Fitting base change is separate from comparison with the duality different; the candidate correctly does not infer lci or Gorensteinness from finite flatness.

On the stated Gorenstein/Cartier locus, Cartier adjunction gives (3)--(4). The component map is finite flat there: it is finite and dominant between integral curves, hence its source ring is torsion-free over the one-dimensional target domain. Normalizing the dualizing-line identity and using the conductor divisors gives (5) with the displayed signs. Restricting (5) to this open locus is essential. The candidate correctly does not claim that the omitted closed points or infinity corrections vanish.

The generic codimension-one different exponent \(\epsilon_B-1\) is valid in characteristic zero (the DVR extension is tame), and its cancellation with \(B_i-C_\Gamma\) is correctly computed. The hostile finite-normalization example illustrates failure of finite flatness to imply Gorensteinness; it is explicitly not presented as a Keller source.

## First unsupported bridge and valid suffix

There is no unsupported bridge in the finite-flat theorem, Hom base-change statement, or local formula (5) as restricted. The first missing source step is extending the local component comparison to the complete normalized residue branches and using it for a bound: the packages do not provide the bad-point Gorenstein/Cartier and conductor corrections or compactified infinity corrections, nor bounds for the complete retained/missing/exceptional contact totals. Thus (5) cannot presently be turned into a global Riemann--Hurwitz budget or a source obstruction.

Valid suffix: finite flatness and the full-fiber dualizing-module base-change statement hold; the component adjunction/conductor equality holds on its good Gorenstein/Cartier locus; the codimension-one cancellation holds. The m=7 and m=9 ledgers remain exact identities with their complete residual terms, not upper bounds.

## Information gain and nonclaims

The finite-flat result is a real structural addition to the cited carrier work. It gives a source-wide flatness theorem and clarifies what dualizing base change actually controls. It does **not** produce a new numerical source constraint beyond the already reviewed generic rank identity \(\mu=\sum_B\epsilon_B\delta_B\) and the existing complete contact ledgers. It supplies no bound on \(\mu\), any \(\delta_B\), or the residual contact/conductor terms; no m=7/m=9 exclusion, row-8c exclusion, actual-source counterexample, or JC2 conclusion follows.
