# R16-C0 hostile terminal referee

Date: 2026-09-17. Checkpoint 11: R17 half-divisibility / shared-face / normal-cofactor audit.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Previous checkpoint: `2f97a97d2c55dae817c81f702159758c4c34e442`.

## Terminal contract

PROOF requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, explicit `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian, and independently verified noninvertibility. No result below meets either terminal contract.

Every result receives exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Fresh provenance

The ten R16/R15 producer refs named by the standing prompt remain absent after consolidation; searches for `worker/r15` and `worker/oneshot` returned no branches, while `worker/r16` returned only the controller. Their last audited mathematical commits remain those recorded in checkpoint 10. Supporting R15 P1/P2/X1, R14 X2 and HC2 inputs are unchanged.

Current `main` is `9f2bc7bae8490edadc33cdc697a5e70f544e4361`. Relative to checkpoint-10 main `1652dbe5a0feb653b4c9e5f14bfae667b59b0618`, it is one commit ahead and changes only a PLAN status line recording exhaustive replay of the finite CAS certificates. This is DUPLICATE as mathematics.

Live R17 heads were fetched directly. New mathematical deltas since checkpoint 10 are concentrated in repeated-root valuation `96650b1933fd3a7a87ef887f8d83929e9629369f` and the new repeated-face global closer `3a8a69a6717fdd56c1ee0860738bc96724d69445`. The CAS union advanced to `3c087fa484768899692488f0e2b5db06a9870959` with an exhaustive replay artifact. Other R17 heads are unchanged from checkpoint 10.

## Native all-row half-divisibility

**INDEPENDENT-PASS — repeated-root valuation head `96650b1933fd3a7a87ef887f8d83929e9629369f`.** Retain the exact RNS x-edge notation

`P=sum x^(ru-i) p_i(y)`, `Q=sum x^(su-j) q_j(y)`, `p_0=a^r`, `q_0=beta a^s`, `gcd(r,s)=1`, `r,s>1`.

The prior formal rectification is used only as bookkeeping over `C(y)((x^-1))`. With

`H=1+sum_(i>=1) A_i t^i`, `A_i=p_i/a^r`, `t=x^-1`,

and corrected coefficients `T_j`, the exact triangular identity is

`sum_(k>=1) R_k t^k = sum_(j>=1) T_j t^j H^((su-j)/(ru))`,

where `R=Q-beta P^(s/r)`.

Fix a root `alpha` of `a`, let `m=ord_alpha(a)` and `n=ord_alpha(p_1)`. If `2n<r m`, set `d=r m-n>r m/2`. In the raw coefficient `R_M`, `M=su`, the pure `A_1^M` term has valuation

`V_M=s m-M d<0`.

Because `s/r` is nonintegral, its generalized-binomial coefficient is nonzero. Every monomial containing some `A_i`, `i>=2`, has strictly larger valuation: weighted degree gives the gap at least `q(2d-rm)>0`. For each correction with `1<=j<M`, the homogeneous row gives `ord T_j=m(M-j)/u`, so its valuation at coefficient `t^M` exceeds `V_M` by

`j(d-m/u)>0`.

`T_M` is constant. Hence the unique negative valuation in `R_M` cannot cancel in the exact triangular identity. Contradiction. Therefore

`2 ord_alpha(p_1) >= r ord_alpha(a)`

for every root, equivalently

`a^r | p_1^2`.

This strictly supersedes the previous first-row bound. In particular, for `r=2`, `a|p_1` for every coprime `s>1`, not only `(2,3)`. It still does not propagate all native rows to the full U2 BP/source-line hypotheses.

The proof was independently reconstructed. As a regression check, the valuation inequalities were exhaustively tested for `2<=r<=8`, coprime `r<s<=11`, `1<=u<=7`, `1<=m<=19`, and every integer `n` with `2n<rm`: 83,650 parameter tuples, no failure. This finite check supplements rather than proves the all-index argument.

## Shared first signed face

**INDEPENDENT-PASS — repeated-face global closer head `3a8a69a6717fdd56c1ee0860738bc96724d69445`.** Under the literal RNS rectangle hypotheses, pure northeast y-rows, nonconstant original x=0 restrictions, and coprime `1<r<s`, let `rho` be the first positive slope leaving the northeast corner. The two components must reach that same slope. For the signed weight `(A,-B)`, with `rho=A/B`, their first forms satisfy

`J(f,g)=0`,

because the corresponding Jacobian weight is strictly negative while the actual Jacobian is constant. Weighted Euler identities then give

`f^s=g^r`.

Unique factorization in the ORIGINAL polynomial ring and `gcd(r,s)=1` yield an actual polynomial

`H_E in C[x,y]`, with `f=H_E^r`, `g=H_E^s`.

Consequently the literal first mixed Newton face used in the original-plane blowup is already

`G_P(X)=C(X)^r`, `G_Q(X)=C(X)^s`.

No root extraction is used as a source coordinate. This sharpens checkpoint 10: the repeated first face is not arbitrary repeated data; at simultaneous native scope it is a shared perfect-power face. It does not itself exclude the face, because lower native rows and the nonzero constant row remain essential.

## Normal-cofactor rigidity

**INDEPENDENT-PASS — repeated-face global closer head `3a8a69a6717fdd56c1ee0860738bc96724d69445`.** Let `U,V,H in C[x,y]`, with `H` nonconstant and `1<r<s`. There do not exist nonzero constants `lambda,kappa` such that simultaneously

`J(U,V)=lambda`,
`J(U+H^r,V+H^s)=kappa`.

Expanding the second Jacobian shows `kappa-lambda` is divisible by `H^(r-1)`, hence `kappa=lambda`. With `k=s-r` and

`W=rV-s U H^k`,

one obtains `J(H,W)=0`.

The needed polynomial common-generator step was independently reconstructed rather than taken on faith from the cited paper: normalize the affine image curve of `(H,W)`. Its normalization is a smooth rational affine curve dominated by `A2`; its units inject into `C[x,y]^*=C*`, so it has exactly one point at infinity and is `A1`. Hence `H=h(K)`, `W=w(K)` for a polynomial `K in C[x,y]`.

From `rV=sU h(K)^k+w(K)` one gets

`r lambda=[s k U h^(k-1) h' + w'] J(U,K)`.

Both factors are polynomials whose product is a nonzero constant, hence both are constants. The first then forces `U in C(K)`, so `J(U,K)=0`, contradicting the second constant factor. QED.

Therefore literal simultaneous stripping

`(H^r+U,H^s+V) -> (U,V)`

cannot be a Keller-preserving descent. For every genuine RNS survivor, the lower remainder Jacobian `J(U,V)` is necessarily nonconstant; discarding it is INVALID. This blocks one tempting terminal move but does not exclude the survivor.

## New controls and computations

**OPEN — collision-preserving control preregistration, repeated-face head `3a8a69a6717fdd56c1ee0860738bc96724d69445`.** The newest file preregisters a family retaining noninjective immersive axis curves and explicit collisions while predicting a later nonconstant native Jacobian row. It contains predictions, not a completed verification, and is not promoted.

**EXACT-COMPUTATION — CAS union `3c087fa484768899692488f0e2b5db06a9870959`.** `verification-all.json` records exhaustive replay of all 1005 committed certificates: 985 four-term families and 20 five-lower-term families. The replay regenerates inputs, checks hashes, reparses the polynomial duals and verifies the native Jacobian columns case-by-case. This improves evidence provenance only; all results remain fixed-support/fixed-rectangle exclusions and do not imply unrestricted RNS or unrestricted mate degree.

## Terminal compositions

| Composition | Label | Hostile result |
|---|---|---|
| U3 coverage + U4 divisibility + strict termination | OPEN | Requested R16 packets are unchanged. The direct plane RNS route is sharper, but arbitrary repeated perfect-power mixed faces and full interior native-row propagation remain. |
| G1 finite-end + P1 componentwise data | OPEN | No universal finite-end unramifiedness theorem was added. |
| D1 zero different | OPEN | No global stable-normalization or unit-different theorem was added. |
| P3 attachment exclusion + P2 guarded dictionary/coverage | OPEN | No universal actual-plane contracted-attachment impossibility or selected finite-image `c_E>=2` exhaustion was added. |
| HC3 residual obstruction + U4 induction | OPEN | No theorem closes every composite/two-root surface regime; JD remains an intended output, not an assumed premise. |
| X3 actual bracket-one pair + X2 decoder | OPEN | No actual bracket-one pair was published. |

The leading direct blocker is now more precise: exclude an RNS polynomial solution whose first simultaneous signed face is the shared perfect-power pair `H_E^r,H_E^s`, while the first native lower coefficient satisfies `a^r|p_1^2`, the opposite edge satisfies the analogous tower, the endpoint equation has nonzero constant forcing, and the lower remainder Jacobian is necessarily nonconstant. The conductor-unit route remains separately OPEN.

## Review boundary

Fresh authorized GitHub refs and exact files were used. The half-divisibility proof, signed-face argument and normal-cofactor theorem were independently reconstructed from the displayed equations. One targeted integer regression checked 83,650 half-divisibility valuation tuples with no failure. The 1005 producer certificates were not replayed by this referee; their new aggregate verifier and committed result were inspected and remain labeled EXACT-COMPUTATION. No repository-wide gate, Lean build or formal proof was run.

OPEN