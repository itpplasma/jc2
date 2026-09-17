# R16-C0 hostile terminal referee

Date: 2026-09-17. Checkpoint 14: R18/R19 literature and approximate-root audit.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Previous checkpoint: `09dcc70e983fb167fe07fa1a8fafcea75458cf8d`.

## Terminal contract

PROOF requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, explicit `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian, and independently verified noninvertibility. No result below meets either terminal contract.

Every result below has exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Fresh provenance

Authorized GitHub reads give current `main=b0a2a84b425aea1a269a9e94a2414a60df9cf380`, twenty commits after the main observed in checkpoint 13. Main has now merged checkpoint 13 and the slope-one packet and added R18/R19 literature/strategy work. Fresh worker refs contain only the controller at `09dcc70e983fb167fe07fa1a8fafcea75458cf8d` and `worker/r17-repeated-face-global-closer-20260917` at `5f677251c07b499b87a66c1139d180082a07ed33`. The named R16/R15/one-shot producer refs are no longer live; their integrated mathematical packets are unchanged at the last audited SHAs and are DUPLICATE for this delta.

The live repeated-face tip adds only two preregistered proof targets — an irreducible-fibre rational primitive theorem and a native staircase theorem. Both files explicitly mark the claims OPEN. No producer theorem is promoted from that tip.

## Approximate-root frame

**INDEPENDENT-PASS — algebraic frame, current main R19.** Work in a literal polynomial ring `S[y]` over a characteristic-zero coefficient ring `S`, with `P` monic of degree `rv` in `y`. There is a unique monic `D` of degree `v` for which

`deg_y(P-D^r) < rv-v`.

This can be reconstructed directly: write `D=y^v+d_1 y^(v-1)+...`; successively, the coefficient of `y^(rv-k)` in `D^r` is `r d_k` plus an expression in the previously determined coefficients, so characteristic zero determines `d_k` uniquely for `1<=k<=v`. This is the Abhyankar-Moh approximate root at the scope used by main.

Because `D` is monic, ordinary Euclidean division gives every `Q in S[y]` a unique `D`-adic expansion

`Q=sum_i E_i D^i`, with `deg_y E_i < v`.

If `deg_y Q=sv` and its leading coefficient is `beta in C*`, then all `i<s` terms have y-degree at most `sv-1`; therefore `E_s=beta` is constant and

`S_0:=Q-beta D^s=sum_(i<s) E_i D^i`, `deg_y S_0<=sv-1`.

This independently validates the mathematical content of the new `R19_APPROXIMATE_ROOT_FRAME` at its monic polynomial-ring scope. It does **not** prove the desired extra row `E_(s-1)=0`.

**INVALID — unguarded RNS descent.** The preceding monic-y statement may not be relabeled a degree-lowering RNS move without an explicit legal source-frame adapter. In the native RNS coordinates the leading y-coefficient is `x^(ru)`, not a unit, and a generic monic source direction changes the y-degree and the support geometry. No current result proves that the approximate-root frame is simultaneously compatible with the degree-minimal RNS normalization. Hence no strict descent follows yet.

## Imported degree constraints

**CONDITIONAL — R19 per-pair numerical filter.** Main records the external theorem attributed to Abhyankar--van der Put--Heinzer--Sathaye (1994), Theorem 3.6: when neither total degree divides the other, their gcd is neither `1`, nor prime, nor `4`. For RNS,

`deg P=r g`, `deg Q=s g`, `g=u+v`, `gcd(r,s)=1`, `r,s>1`,

so neither degree divides the other and the translation to a restriction on `g` is exact. Combined with the already recorded Heitmann/GGV/GGHV bounds, main obtains `g>=16`, composite, `g!=2p`, and the max-degree restriction with exceptional pair `(72,108)`.

I independently checked the arithmetic translation and recomputed the allowed `g<60`; it agrees with the repository enumeration. I did **not** independently read the exact text of Abhyankar et al. Theorem 3.6: the repository entry is marked `reader: parallel-reader`, and the primary PDF fetch timed out during this review. Therefore the new per-pair composite-gcd restriction remains CONDITIONAL here on that quoted theorem statement, not INDEPENDENT-PASS.

**EXACT-COMPUTATION — `research/r18-literature-constraints/constraints.py`.** The checker correctly encodes the RNS degree formulas and reproduces the stated finite numerical filters, and separately verifies the displayed approximate-root Jacobian identity on exact symbolic controls. Its second predicate is an independent code path for the same imported hypotheses, not an independent proof of those hypotheses. It is therefore computation/provenance evidence only.

## Strategic literature equivalence

**INDEPENDENT-PASS — Lang 1991 provenance check.** Lang's published abstract states that an affirmative answer to JC2 is equivalent to eliminating positive-slope edges in Newton polygons of Jacobian pairs. This independently confirms the new repository re-scoping: the U5/RNS positive-face target is an equivalent formulation of the hard conjecture, not a historically smaller subproblem. It supplies no missing RNS exclusion by itself.

## Two points at infinity

**INDEPENDENT-PASS — original RNS geometry.** In an RNS survivor,

`P=(x^u y^v)^r+U`

and every monomial of `U` lies in the closed `[0,ru]x[0,rv]` rectangle with the northeast corner removed. Therefore every monomial of `U` has total degree strictly below `r(u+v)`, so the top homogeneous form of `P` is exactly `x^(ru)y^(rv)`. The projective closure of `P=0` meets the line at infinity set-theoretically exactly at the two axis points `[1:0:0]` and `[0:1:0]`.

**OPEN — branch/pole composition.** Two set-theoretic points at infinity do not determine the number of normalized branches above either point and do not show that `Q` has a pole on a branch in both directions. Main imports Chau's one-pole criterion and records this as `R19_FIBRE_AT_INFINITY`, but the actual RNS edge-to-branch/pole calculation remains absent. This result cannot yet consume the two-edge theorem terminally.

## Main wording guard

**INVALID — literal dashboard sentence.** Current `PLAN.md` says the conjecture is OPEN and then literally says “No polynomial plane Keller counterexample exists either.” Taken literally, the latter would prove JC2 and contradict the declared OPEN status. The only defensible reading is “no polynomial plane Keller counterexample has been produced/verified in this repository.” This wording is not a mathematical result and is not promoted.

## Terminal compositions

U3/U5 plus the new literature still stops at unrestricted RNS: the approximate-root frame lacks its frame/descent adapter and `E_(s-1)=0`; the nonproper/fibre route lacks the branch-to-pole computation. G1/P1 remains OPEN at universal finite-end unramifiedness. D1 remains OPEN at global normalization stability/unit different. P3/P2 remains OPEN at universal actual-plane contracted-attachment exclusion plus guarded selected finite-image `c_E>=2` exhaustion. HC3/U4 remains OPEN in the composite/two-root regimes. X3/X2 remains OPEN because no actual bracket-one pair exists. The conductor identities remain exact but no theorem forces the conductor factor to be a unit.

No new explicit polynomial Keller counterexample was published, and no unrestricted polynomial inverse was constructed.

## Execution boundary

This checkpoint used fresh authorized GitHub refs, current exact main/controller files, current R19 literature statements and the live repeated-face tip. I independently reconstructed the approximate-root coefficient recursion, the `D`-adic expansion consequence, the RNS projective two-point calculation, and the arithmetic translation of the quoted degree theorem. I independently checked Lang's equivalence against a public abstract and Chau's one-pole statement against the publisher abstract. I could not retrieve the Abhyankar et al. 1994 theorem page, so its exact Theorem 3.6 wording remains an unreviewed dependency here. I did not rerun the repository gate, the R18 constraints script, or any producer CAS corpus.

OPEN