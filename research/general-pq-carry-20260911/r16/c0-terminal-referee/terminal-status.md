# R16-C0 hostile terminal referee

Date: 2026-09-17. Checkpoint 7: delta from checkpoint 6 `ac3fb702850ee72de56b0bdd9f344ddfc7868883`.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.

## Terminal contract and verdict

PROOF requires arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, explicit polynomial `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian, and independently verified noninvertibility. No currently audited result satisfies either contract.

Each mathematical result below receives exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Exact requested-branch delta

All ten producer branches explicitly named in the referee prompt are unchanged from checkpoint 6:

- U3 `4124e21cec7d236416f79dc260760e45a7baed4d`
- U4 `1ebfd33a349ff72424da97fc1e1c649aa0a4978b`
- G1 `908d3567363fadc37e9be13c14e543e670de2ed4`
- D1 `5b7b9fd751bc5ed1e337c76055edc844dc4a9b17`
- X3 `afd41f02a629375e468125df7761e73b6d20ce49`
- HC3 `53d9a4fee3f39b298fac675f56ae61234c56ea70`
- P3 `f3e71f95fe54acf27819e0e3b28585dfc9275492`
- R15-U2 `041f533d5d13027f2395a35e04ce250125de9e8d`
- one-shot boundary/cokernel `22d4f70d076d5e85e0618c957a982adfb118cffd`
- one-shot Pluecker/Newton `7574fda5ad0636b89e988bd2ee53bc2959aa42d2`

Supporting R15 P1/P2/X1 and HC2 are unchanged. Main advanced from `9da00616268507be84b6c548bdf1ef222c43dde5` to `1e72d05626576b0cdf9a91815dee31803e9c803c` by one commit changing only two PLAN ownership/status lines for a bounded cubic highest-row audit. This is a material provenance change but no theorem promotion.

Two newly published adjacent branches were also inspected because they directly address checkpoint-6 terminal blockers: `worker/r16-u5-positive-weight-cancellation-20260916` at `c41e72f079b67e90e7397ef42b6a97731115baec`, and `worker/oneshot-marked-ramification-20260916` at `4e9c1bfc0beec02d30c1c3f14ffeded3f65d8566`. They were not substituted for any requested producer branch.

## U5 positive-cancellation audit

**INDEPENDENT-PASS — positive cancellation is equivalent to ordinary degree divisibility.** For a non-affine plane Keller pair with ordinary degrees `d,e`, existence of a cancellable power initial relation at any strictly positive weight is equivalent to a power relation at total weight `(1,1)`, hence to `d|e` or `e|d`. The forward implication is checkpoint-6 U3 PW: the same subtraction lowers ordinary degree, which forces equality of the ordinary leading degrees and the same coefficient/exponent. The reverse implication follows from the vanishing homogeneous top Jacobian plus Euler: if `e=m d`, then `A dB=m B dA`, hence `B=c A^m`.

**INDEPENDENT-PASS — coherent positive-fan root and exact defect.** In the nontriangular, nondivisible case, all positive faces have one fixed reduced exponent pair `r,s`. UFD plus wall compatibility yields one coherent polynomial boundary root `H_+` with `in_w(P)=in_w(H_+)^r` and `in_w(Q)=beta in_w(H_+)^s` for every positive weight. Writing `P=H^r+U`, `Q=beta H^s+V`, direct bilinearity gives exactly

`J(P,Q)=H^(r-1) J(H,r V-beta s H^(s-r)U)+J(U,V)`.

The mixed bracket is retained; no common power is treated as a coordinate.

**INDEPENDENT-PASS — radial first coefficient and leading-line restriction.** In the original plane radial chart, the exact fixed-`P` identity forces all differentials

`[q^k] f(q,w)^((k-2)/d) dw`

to be exact in the specified Kummer field. At `k=0`, projection to the `zeta^-2` character yields the polynomial certificate

`d h A' - 2 h' A = d h`.

The pole and degree calculation independently checks that the ordinary leading form has at most two distinct linear factors, with unequal multiplicities in the two-factor case. This is a necessary theorem, not polynomial-image sufficiency.

**INDEPENDENT-PASS — unequal positive faces and guarded source shear.** For coprime `a<b`, any nonmonomial `(a,b)`-initial form of a Keller component must have `a=1` and shape `alpha x^u (y-c x^b)^n`, with `u!=n`. The explicit source automorphism `(x,y)->(x,y+c x^b)` cancels the pure-axis leading term and strictly lowers both ordinary component degrees at that guarded face. The support inequality was reconstructed termwise; no arbitrary source move is assigned this invariant.

**INDEPENDENT-PASS — minimal rectangular reduction.** Combining the preceding results with legal linear source alignment, a degree-minimal hypothetical nonautomorphism can be reduced to

`P=(x^u y^v)^r+U`, `Q=beta (x^u y^v)^s+V`,

with `u,v>0`, `u!=v`, coprime `r,s>1`, and the literal lower supports contained in the corresponding rectangles minus the top corners. The remaining full original-ring equation is

`H^(r-1) J(H,rV-beta s H^(s-r)U)+J(U,V)=kappa`  (RNS).

**OPEN — RNS.** No proof that this equation has no polynomial solution is supplied. Conversely a full RNS solution would be a genuine Keller pair with nondivisible ordinary degrees; by the standard plane automorphism degree theorem it would be noninvertible. Thus U5 sharpens the universal positive-move blocker but does not resolve it.

**CONDITIONAL — inverse consumer.** Given universal positive cancellation or RNS exclusion, U5's finite target/source descent writes every map and inverse explicitly. The original inverse is composed in the correct order and all four identities are separately derived. This does not supply the missing antecedent.

**EXACT-COMPUTATION.** U5 reports 636 exact author-side assertions. They were not replayed wholesale in this referee run. Independently, 41 exact SymPy assertions were executed here: 30 unequal-root certificate identities, five full RNS bilinear identities, the marked-tail polynomial syzygy, and five repeated-root valuation calibrations. All passed.

## Supplementary marked-ramification audit

**INDEPENDENT-PASS — square-free `(2,3)` surface exclusion.** On `B_T=C[q,w,r]/(q^2 r-T(w))` with square-free `T`, the full `(2,3)` coefficient equations imply

`R c1=3(b^2-gamma)/8`,
`g3=(b^3-3 gamma b)/16+R^2 K`,
`g3'=kappa R/2`,

with `gamma!=0` and `gcd(R,T)=1`. If a root of `R` has multiplicity `m>=2`, the first two equations force `ord(g3')>=2m-1`, contradicting `ord(g3')=m`; hence `R` is square-free. Then `D=-8g3` has `deg D=deg R+1`; each root of `R` is exactly a double zero of `D^2-1`, and every other zero is simple. Only two simple zeros remain, so every square-free marked `T` has degree at most two. Therefore maximal weights `(2,3)` are excluded on every square-free surface with at least three roots. The original two-root `B_2` Chebyshev stratum remains open.

**EXACT-COMPUTATION.** The supplementary branch reports 601 exact author-side assertions. This run independently verified the decisive polynomial syzygy and repeated-root order mechanism, not the whole suite.

## Requested cross-lane compositions

| Composition | Label | Current blocker after this review |
|---|---|---|
| U3 coverage + U4 divisibility + strict termination | OPEN | U5 proves that any positive target move is exactly ordinary degree divisibility and supplies guarded source reductions, but universal divisibility/RNS exclusion is still absent. Static fixed-`B_2` coverage and positive JD are also absent. |
| G1 finite-end + P1 componentwise data | OPEN | Requested heads unchanged; universal finite-end unramifiedness is still absent. |
| D1 zero different | OPEN | Requested head unchanged; global stability/unit different is still absent. |
| P3 attachment exclusion + P2 guarded dictionary | OPEN | Requested heads unchanged; actual-plane universal attachment impossibility and guarded configuration exhaustion remain absent. |
| HC3 residual obstruction + U4 induction | OPEN | The supplementary square-free `(2,3)` theorem closes an additional surface sector, but positive JD and composite residual regimes on the original two-root surface remain. JD is an output target, not an assumed premise. |
| X3 actual bracket-one pair + X2 decoder | OPEN | X3 is unchanged and still supplies no actual bracket-one pair. |

No rational source change has been promoted to a polynomial automorphism; no finite computation has been promoted to polynomiality; no family exclusion has been promoted to arbitrary coverage; P2's selected finite-image and `c_E>=2` guards remain unchanged.

OPEN