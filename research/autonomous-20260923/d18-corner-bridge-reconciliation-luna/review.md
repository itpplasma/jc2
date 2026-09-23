# Independent reconciliation: the (72,108), d=18 corner bridge

**Verdict.** Theorem D passes at its stated exact chart scope. Corollary D remains conditional: the available source text does not establish that every standard GGV17 (2,3)-pair with `A0=(9,27)` has the full upper corner set used in GGHV22 Proposition 4.1. The missing bridge is the relevant directional/successor window, not global minimality. In the chart this window is equivalent to two coefficient equalities, but neither is proved from the Keller condition in the reviewed material.

This reconciles the Luna and Opus reviews as follows. Luna is right that GGHV17 Theorem 2.20 is stated for every standard pair and does not require this chart pair to be globally minimal. Opus identifies the remaining defect correctly: that chain result and the printed GGHV17 table give the lower chain, whereas GGHV22 Proposition 4.1 also uses an upper corner and an edge form. The per-pair application of that extra corner conclusion has not been shown from standardness and `A0` alone.

## Frozen inputs

- Checkout base when this review was written: `0bc7d6ac4b29d13c93fce9924191c6689d026378` (`origin/main`, “Exclude non-four indices at the R6 j5 marked cap”). The shared checkout advanced during the review; no branch or index changes were made by this reviewer.
- Theorem D proof SHA-256: `288e8ba953ae3dc82ac6f2b387cc46b784911d1d04be74e7db4f059836970f40`.
- Luna review SHA-256: `671921f69cf920e7c39888b9d630a8051cbb6c0e6c1560851cf6ad412ebd46c4`.
- Opus proof SHA-256: `2e1858bd6cdd7d955a66a5d08d4dff7bc5a01c9005b3c61250246fb0121e2216`.
- Opus review SHA-256: `dae43eeab37c509bb6d3c7758fd53f488b518dbd2cb8bff8cfe25ed8f7d56647`.
- GGV17, arXiv:1401.1784v3, local PDF SHA-256: `8b4267512c438c7ceda7e30cb63c225a554cf0d2195dc6325e9d1e42ab520c60`.
- GGHV17, arXiv:1708.07936v1, local PDF SHA-256: `e04e3bfd88c62346c467ec7c32f5bb236cdcb2ee4796525408c0c8d68632fcdb`.
- GGHV22, arXiv:2204.14178v1, local PDF SHA-256: `ac18e80cc2391f204f73b908a6a6557eb1141d9fbb5ebdb9f6e0a22121db80bd`.

The proof and review files were hashed at this checkout and match their frozen hashes above. No claim here depends on the repository's untracked research directories as implicit evidence; the cited source PDFs are individually hashed.

## First decisive bridge

The chart calculation establishes `l_{1,1}(P)=b f^54 u^18`, `l_{1,1}(Q)=b' f^81 u^27`, `deg_u(P,Q)=(18,27)`, and the pair is a GGV17 (2,3)-pair in coordinates `x=u,y=f`. After the translation from GGV17 Proposition 5.20 it is standard, with `A0=(9,27)`. These statements use the exact chart hypotheses, the Keller bracket, and the chart degree assumptions. They do not use minimality.

The primary GGV17 text supports the standard-pair portion of the Luna argument: Theorem 2.20 (printed pp. 12–14) begins “For each standard (m,n)-pair.” The GGHV17 §6 table (printed p. 28) contains the row `A0=(9,27), A1=(9,24), A2=(11/3,8), (m,n)=(2,3)`. But the table's displayed chain does not state the additional upper corner `(0,9)` or the edge between `(9,27)` and `(0,9)`. GGHV22 Proposition 4.1 (printed p. 5) asserts those corners for “the case (9,27)” and says the edge has form `y^9(xy^2-alpha_1)^9`, citing GGV17 Corollary 7.4.

GGV17 Corollary 7.4 (printed p. 42) is indeed formulated for an arbitrary (m,n)-pair, not just a minimal pair. It is not an unconditional corner statement: it assumes a selected direction `(rho0,sigma0)` in `Dir(P)` with positive valuation, a matching scaled start `m^-1 st(P)=n^-1 st(Q)` in the stated lattice, the inequality `b<a/l`, and a further condition on the homogeneous element `F`. It then yields power forms for directions below that selected direction. GGHV22's short proof does not verify these hypotheses for every standard pair with `A0=(9,27)`, nor explain why the upper-edge direction is always available. In particular, the standard-pair start and the displayed lower chain do not supply the strict successor window used to locate that upper edge.

For this chart, the relevant GGV17 Corollary 5.21(4) window is

`(-1,1) < Succ_P(1,0), Succ_Q(1,0) < (-1,0)`.

The chart envelope makes the P-side lower inequality equivalent to absence of support on `i=36+k`, where `k=deg_u` and `i=deg_f`. Direct coefficient extraction gives the coefficient on that line at `u^k f^(36+k)`:

`binom(17,k)[f^2]b17 * beta4^(17-k) + binom(18,k)b * beta4^(18-k)`, for `0<=k<=18`.

If `beta4 != 0`, vanishing at `k=0` forces `[f^2]b17=-b*beta4`, while the `k=1` coefficient then equals `b*beta4^17 != 0`. If `beta4=0`, the `k=17` coefficient is `[f^2]b17`. Thus the strict P-side window is equivalent to

`beta4=0` and `[f^2]b17=0`.

The Q-side follows from the chart's proportional top forms as in the Opus review. This verifies the exact G3 criterion, not its truth for a Keller chart pair. Standardness after `f -> f+lambda` instead gives the order condition on the translated `u^18` coefficient; it does not establish these two equalities. The coefficient test is therefore not a proof that Corollary D applies.

I find no statement in the printed sources that lets one infer these two vanishings from “standard (2,3)-pair, `A0=(9,27)`” alone. Nor does the chart leading data establish them. Consequently, the Luna review's unconditional local corner claim overstates what its cited chain theorem and Corollary 7.4 supply. The Opus review's narrowed first-gap diagnosis is the correct one. This is a scope gap, not a demonstrated counterexample to the per-pair corner claim; no standard Keller pair violating G3 has been constructed here.

## Separate verdicts and retained suffix

**Theorem D — INDEPENDENT-PASS-WITH-SCOPE.** The exact chart-to-standard-pair dictionary is valid under the stated chart hypotheses. The leading forms, degree data, envelope, `A0=(9,27)`, and standardization survive this reconciliation. The chart row is the `(9,27),(2,3)` row, not the `(8,28),(3,2)` row; the degree-72 top-form multiplicities differ, so the latter is excluded in affine frames.

**Corollary D — CONDITIONAL.** GGHV22 Theorem 5.1 rules out the exact polygon and edge configuration stated in its hypotheses. The implication from this chart pair to that configuration remains conditional on the GGHV22 Proposition 4.1 corner adapter, specifically the unproved per-pair upper-edge/successor bridge (equivalently the chart equalities above at the cited GGV17 window). Theorem 2.1 is not a substitute: its universal numerical degree filter cannot be applied per arbitrary counterexample under target shears. No unconditional exclusion of the (72,108) chart cell follows from the reviewed inputs.

The valid suffix is therefore the chart calculation and identification of its standard row. The cited finite-system contradiction remains intact once its polygonal hypotheses have been supplied; the missing step is solely the adapter into those hypotheses. The FA/16 cell combination remains outside both reviews, so this review makes no claim that `d=18` is the first or only residual chart degree.

## Scope and actions

This reconciliation was read-only apart from creating this review file. No authority file, PLAN, graph, result registry, shared status, or git index was changed. No commit or push was made.
