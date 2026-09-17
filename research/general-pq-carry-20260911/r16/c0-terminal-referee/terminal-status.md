# R16-C0 hostile terminal referee

Date: 2026-09-17. Checkpoint 12: native lower-defect / lower-critical-curve audit.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Previous checkpoint: `207b9f87a95fe4665bc8e613d6f5de91fe8e6cf6`.

## Terminal contract

PROOF requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, explicit `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian, and independently verified noninvertibility. No result below meets either terminal contract.

Every result receives exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Fresh provenance

Fresh authorized GitHub branch searches show that the ten requested R16/R15/one-shot producer refs remain absent after consolidation: `worker/r16` contains only the controller, and `worker/r15` and `worker/oneshot` return no producer refs. Their last audited mathematical commits and the supporting R15 P1/P2/X1, R14 X2 and HC2 pins are unchanged from checkpoint 11.

Current `main` remains `9f2bc7bae8490edadc33cdc697a5e70f544e4361`; there is no main delta since checkpoint 11.

Among live R17 continuations, only two heads moved after checkpoint 11: repeated-face-global-closer advanced from `3a8a69a6717fdd56c1ee0860738bc96724d69445` to `e0141d7a5d43bc2c6876e443a3caae8b4dbf7df3`, and RNS-CAS-union advanced from `3c087fa484768899692488f0e2b5db06a9870959` to `a8497ced793c21d9f5c37d587e5977171020cb11`. All other R17 heads are unchanged.

## Full native lower-critical curve

**INDEPENDENT-PASS — repeated-face-global-closer `e0141d7a5d43bc2c6876e443a3caae8b4dbf7df3`.** Let

`P=H^r+U`, `Q=H^s+V`, `2<=r<s`, `H in C[x,y]` nonconstant, and `J(P,Q)=kappa in C*`.

Put

`W=rV-s U H^(s-r)`, `D0=J(U,V)`.

Direct expansion gives the exact native identity

`D0 + H^(r-1) J(H,W) = kappa`.                         (C1)

Checkpoint 11 independently passed the normal-cofactor theorem forbidding both `J(U,V)` and `J(P,Q)` from being nonzero constants when `H` is nonconstant. Hence `D0` is nonconstant. Therefore

`C_H = Spec C[x,y]/(D0)`

is a nonempty affine one-dimensional scheme. Reducing (C1) modulo `D0` gives

`H^(-1) = kappa^(-1) H^(r-2) J(H,W)` on `C_H`.        (C2)

Thus `H` is a unit on the full scheme, including nonreduced strata, so `C_H` is scheme-theoretically disjoint from `H=0`. Moreover `J(H,W)=kappa H^(1-r)` is a unit on `C_H`. Since `D0=0`, the lower differential `(dU,dV)` has rank at most one; rank zero would make both `dP` and `dQ` multiples of `dH`, contradicting `J(P,Q)=kappa`. Hence the lower map has rank exactly one at every closed point of `C_H`, while `(H,W)` has full rank there.

This theorem applies literally to the actual polynomial `H_E` supplied by the already-reviewed shared signed-face theorem. It does **not** identify `C_H` with a same-x collision divisor, the conductor divisor, a P-critical divisor, or a finite-end ramification divisor. Those identifications remain unsupported.

## Arbitrary-support two-sided lower defect

**INDEPENDENT-PASS — repeated-face-global-closer `e0141d7a5d43bc2c6876e443a3caae8b4dbf7df3`.** In the monomial-power frame

`H=x^u y^v`, `0<u<v`, `P=H^r+U`, `Q=H^s+V`, `2<=r<s`,

define the grade `lambda(x^i y^j)=u j-v i`, `c=u-v<0`, and

`Delta=J(U,V)-kappa`.

With `E=u y d/dy-v x d/dx` and `d=s-r`, native differentiation gives

`J(H,W)=H/(xy) E(W)`,
`Delta=-H^r/(xy) E(W)`,                               (D1)

and

`r kappa = J(U,W) - s d H^d/(xy) U E(U) + r H^r/(xy) E(W)`.  (D2)

Because `H^r,H^s` have no linear terms, the linear parts of `U,V` are independent. If the y-linear term lies in `V`, then `lambda_max(W)>=u`. Otherwise let `M=lambda_max(U)>=u`; if `lambda_max(W)<M`, the middle term of (D2) has the unique highest grade `2M-c>0`, with nonzero coefficient `-s d M H^d/(xy) U_M^2`, impossible against the grade-zero left side. Therefore `lambda_max(W)>=u`. The symmetric x-linear argument gives `lambda_min(W)<=-v`. The two nonzero extreme grades survive the Euler operator in (D1), hence

`lambda_max(Delta)>=v`,
`lambda_min(Delta)<=-u`.                              (D3)

So the lower Jacobian defect is necessarily nonzero, nonconstant and two-sided, for arbitrary supports. Coprimality of `r,s` is not needed.

**NEGATIVE-CONTROL — same head.** The identity automorphism `P=x,Q=y`, decomposed with arbitrary `H=x^u y^v` as `U=x-H^r`, `V=y-H^s`, attains the bounds in (D3) exactly and also has the finite lower-critical curve from (C1)-(C2). Thus two-sidedness, a rank-one lower-critical curve, and invertibility of `H` on that curve are not contradictions by themselves. A legal source shear can also enlarge signed defect width, so no decreasing source invariant follows from (D3).

The referee independently rederived (C1), (D1) and (D2). Exact symbolic substitution for four tuples `(u,v,r,s)` gave zero residual for all identities, and five identity-automorphism controls gave defect extreme grades exactly `(-u,v)`. These are regression checks; the displayed all-support arguments are the proof.

## Slope-one endpoint prediction remains OPEN

**OPEN — repeated-face-global-closer `e0141d7a5d43bc2c6876e443a3caae8b4dbf7df3`.** The new slope-one/log-chart note predicts an endpoint relation after the rational bookkeeping substitution `t=1/y`, `z=xy`, but explicitly warns that corrected-series poles are not original polynomial poles. It publishes a hostile rational constant-Jacobian control and a preregistered endpoint test, not a completed original-plane adapter. No terminal or intermediate theorem is promoted from this prediction.

## CAS mechanism extraction

**EXACT-COMPUTATION — RNS-CAS-union `a8497ced793c21d9f5c37d587e5977171020cb11`.** The new extractor scans all 1005 previously verified finite dual certificates and asks which dual rows are constant across every case. Its recorded conclusion is that only the normalization row is universal among the constant rows, while the correction rows depend on support. This is useful negative evidence against extracting a fixed support-independent dual from this corpus, but it remains a statement about the finite enumerated certificate family and is not an all-support impossibility theorem. The referee inspected the script and artifact but did not rerun the 1005-case corpus.

## Terminal compositions

| Composition | Label | Hostile result |
|---|---|---|
| U3 coverage + U4 divisibility + strict termination | OPEN | Requested R16 packets are unchanged. The direct RNS route now additionally carries the exact lower-critical curve and two-sided defect, but no all-interior-row contradiction or universal positive-end JD/static coverage theorem follows. |
| G1 finite-end + P1 componentwise data | OPEN | No universal finite-end unramifiedness theorem was added. The new lower-critical curve is not a finite-end ramification divisor. |
| D1 zero different | OPEN | No global stable-normalization or unit-different theorem was added. |
| P3 attachment exclusion + P2 guarded dictionary/coverage | OPEN | No universal actual-plane contracted-attachment impossibility or selected finite-image `c_E>=2` exhaustion was added. |
| HC3 residual obstruction + U4 induction | OPEN | No theorem closes every composite/two-root surface regime; JD remains an intended output, not an assumed premise. |
| X3 actual bracket-one pair + X2 decoder | OPEN | No actual bracket-one pair was published. |

The direct RNS blocker is sharpened but not removed: a survivor must combine the shared perfect-power first face, `a^r|p1^2`, both native edge towers and nonzero endpoint forcing with a nonconstant two-sided lower Jacobian defect whose zero curve is disjoint from the common power and carries full `(H,W)` rank. No published theorem turns that structure into a contradiction, a conductor-unit theorem, a finite-end contradiction, or an explicit polynomial counterexample.

## Review boundary

Fresh authorized GitHub refs and exact files were used. The new lower-critical-curve theorem and arbitrary-support grade-extreme theorem were independently reconstructed from their native identities. Targeted exact symbolic checks were executed as stated above. The producer's recovered `verify_continuation.py` reports 733 exact assertions, but that suite was not adopted as independent proof. The CAS mechanism corpus was inspected, not replayed. No repository-wide gate, Lean build or formal proof was run.

OPEN