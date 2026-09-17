# R16-C0 hostile terminal referee

Date: 2026-09-17. Checkpoint 13: slope-one native-wedge closure and canonical residue boundary.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Previous checkpoint: `825fb7f21425aba07d1c1eda14e4cdc59b98b52c`.

## Terminal contract

PROOF requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, explicit `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian, and independently verified noninvertibility. No result below meets either terminal contract.

Every result receives exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Fresh integrated provenance

Fresh authorized GitHub reads show current `main=d3ac4358f703a5aa5f5450ea9e8ffa22e4e60ca0`. Commit `7416253c5bb9366f8cb7c4809de07a688603fee0` history-preservingly integrated the R17 worker packets and controller checkpoints 10--12, repaired the referee DAG YAML and recorded nine frozen PASS entries; `d3ac4358...` is a later status/hygiene commit. This integration is DUPLICATE as new mathematics: its mathematical packets were already audited at their exact scopes. The gate reported on main was not rerun by this checkpoint.

The controller head was re-read immediately before this checkpoint and remained `825fb7f21425aba07d1c1eda14e4cdc59b98b52c`. Current live worker refs are the controller, repeated-face-global-closer `1afa70ee6d6764a73ba34166e136114c2f07492d`, RNS-CAS-union `a8497ced793c21d9f5c37d587e5977171020cb11`, and the new slope-one-support-wedge branch `86db4e0295c25f6779b97e078db8c8600a31b9f9`.

## Slope-one native wedge theorem

**INDEPENDENT-PASS — `worker/r17-slope-one-support-wedge-20260917` at `86db4e0295c25f6779b97e078db8c8600a31b9f9`.**

Let `a=rd>0`, `b=sd>0`, `N=a+b`, and let finite `p,q in C[t,z]` satisfy

`p(0,z)=C(z)^r`,

with `C` possessing a nonzero root. Assume the literal original-polynomial wedges

`i-j<=a` for every monomial `t^i z^j` of `p`,

`i-j<=b` for every monomial `t^i z^j` of `q`.

Put

`E=(a p-t p_t) q_z-p_z(b q-t q_t)`.

Then there are no such finite `p,q` with

`E=-kappa t^N+O(t^(N+1))`, `kappa!=0`.

The decisive proof is original-plane, not a corrected-tail pole argument. The two wedges make

`P=t^(-a)p`, `Q=t^(-b)q`, `t=1/y`, `z=xy`

literal polynomials. For `F=J(P,Q)` define the polynomial primitives

`A_F(x,y)=integral_0^x F(u,y)du`,

`R=integral_0^x Q(u,y)P_x(u,y)du + integral_0^y Q(0,v)P_y(0,v)dv`.

Direct differentiation gives

`dR=Q dP+A_F dy`.                                           (S1)

For a Keller pair this is

`dR=Q dP+kappa x dy`.                                       (S2)

At any nonzero root `alpha` of `C`, normalize any branch of the actual fibre `p(t,z)-c t^a=0` as

`t=tau^e`, `z=Z(tau)`, `Z(0)=alpha`.

Then `x=tau^e Z(tau)`, `y=tau^(-e)` and restriction of (S2) to `P=c` gives

`d(R|gamma)=kappa x dy`.

The left side has residue zero, whereas

`Res_gamma(x dy)=-e alpha!=0`.

Contradiction. Repeated face roots are handled on the normalized reduced branch; no simple-root, square-free, corrected-series termination, rational-source automorphism or finite-prefix assumption occurs.

I independently reconstructed (S1)--(S2) and the branch residue calculation. A direct symbolic polynomial test of (S1) also returned zero residual in both partial derivatives. The producer's standalone checker was not adopted as independent proof.

## Canonical Liouville-residue boundary

**INDEPENDENT-PASS — new controller theorem.** For every polynomial Keller pair and every normalized branch `gamma` of an original fibre `P=c`,

`Res_gamma(x dy)=0`.                                        (L1)

Moreover if `Phi=(X,Y)` is any polynomial source automorphism with constant Jacobian `delta in C*`, then

`Res_gamma(X dY)=delta Res_gamma(x dy)`.                    (L2)

Indeed `d(X dY-delta x dy)=0`; a closed polynomial one-form on `A^2` is polynomial-exact, so its pullback to the normalized branch has zero residue. Thus the zero/nonzero Liouville residue is invariant, up to the nonzero scalar `delta`, under every legal polynomial source automorphism.

For a signed branch

`x=tau^A X(tau)`, `y=tau^(-B)`, `X(0)!=0`,

one has exactly

`Res_gamma(x dy)=-B [tau^(B-A)]X(tau)`.                    (L3)

Consequently:

- if `A>B`, the residue vanishes automatically;
- if `A=B`, it equals `-B X(0)` and is nonzero, giving the slope-one contradiction;
- if `A<B`, Keller polynomiality forces the later coefficient `[tau^(B-A)]X` to vanish, but the first face alone does not determine that coefficient.

**INVALID — rejected shortcut.** A legal polynomial source shear cannot be invoked merely to turn an arbitrary residue-zero signed branch into the slope-one contradiction. Equation (L2) proves that any such transformed corresponding branch still has zero Liouville residue. A terminal arbitrary-slope argument must use information beyond the area-form primitive itself, e.g. native rows determining the coefficient in (L3), componentwise global gluing, or another genuine global invariant.

## Terminal composition after the slope-one closure

The new theorem consumes the integrated bridge completely when the primitive signed normal is slope one: both original support wedges plus the full native endpoint are incompatible. The two standing rational/one-forbidden-monomial controls are not misclassified because at least one literal original-polynomial wedge fails, so the polynomial primitive (S1) is unavailable.

The remaining RNS survivor therefore has first mixed signed slope `A/B != 1`. The shared-face theorem still gives an actual perfect-power pair on that face, the all-row and endpoint recurrences still apply, and the monomial short-edge theorem still applies. For `A>B`, the canonical residue gives no new condition; for `A<B`, the unresolved bridge is now the concrete coefficient `[tau^(B-A)]X(tau)`: the full native RNS data must force it nonzero, or another global theorem must replace the Liouville residue. No current packet proves either statement.

This is a strict narrowing of `R17_NATIVE_TO_ORIGINAL_SUPPORT_BRIDGE`, not unrestricted RNS elimination.

## Other terminal routes

G1/P1 remains OPEN at universal finite-end unramifiedness. D1 remains OPEN at global normalization stability/unit different. P3/P2 remains OPEN at universal actual-plane contracted-attachment exclusion plus guarded selected finite-image `c_E>=2` exhaustion. HC3/U4 remains OPEN in the composite/two-root regimes. X3/X2 remains OPEN because no actual bracket-one pair exists. The conductor identities remain exact, but no theorem proves the polynomial conductor factor is a unit.

No exact polynomial plane counterexample was found.

## Execution boundary

This checkpoint used fresh GitHub refs and exact files after the R17 integration landed. The slope-one theorem was independently reconstructed from its polynomial primitive and normalized branch residue. A targeted symbolic polynomial check verified the primitive identity. The source-automorphism residue theorem is an elementary all-input proof written above. No producer CAS corpus, repository-wide gate, Lean build, or formal proof was rerun by this checkpoint.

OPEN