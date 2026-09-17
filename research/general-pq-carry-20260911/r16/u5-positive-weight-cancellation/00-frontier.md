# R16-U5: positive-weight cancellation existence

Date: 2026-09-16. Assigned branch: worker/r16-u5-positive-weight-cancellation-20260916. This is the requested worker packet, not a replacement for PLAN.md.

Terminal verdict: OPEN. All new mathematical claims require independent review. No universal existence theorem or polynomial Keller counterexample has been obtained. Final mathematical target and execution scope are in 04-universal-existence.md and 06-proof-or-falsifier.md.

## Frozen target

For every non-affine P,Q in C[x,y] with J(P,Q)=kappa in C*, produce a,b>0, c in C* and an integer m>=1 such that in_(a,b)(Q)=c in_(a,b)(P)^m, or the symmetric relation. Only actual polynomial operations count. The inverse consumer must provide all four identities.

## Live provenance actually read/refreshed

- initial main: 9da00616268507be84b6c548bdf1ef222c43dde5
- final refreshed main: 1e72d05626576b0cdf9a91815dee31803e9c803c; the only change is two controller PLAN status lines, read and preserved
- U3: 4124e21cec7d236416f79dc260760e45a7baed4d; 03-legal-descent.md read in full
- C0: ac3fb702850ee72de56b0bdd9f344ddfc7868883; terminal-status.md read in full
- U4: 1ebfd33a349ff72424da97fc1e1c649aa0a4978b; all four notes 00-03 read in full
- U2 continuation: 041f533d5d13027f2395a35e04ce250125de9e8d; live ref verified and all continuation notes 00-06 read in full
- X3: afd41f02a629375e468125df7761e73b6d20ce49
- HC3: 53d9a4fee3f39b298fac675f56ae61234c56ea70

Main AGENTS.md, PLAN.md and the full current proof graph were read. The assigned U5 branch was absent at startup and was created at the verified initial main SHA. R16 heads were rechecked unchanged before the return. Writes are confined to U5. Commits are real GitHub connector commits, not an asserted shell git push.

## Original predictions, preserved

The following were registered in the first pushed checkpoint cc767ea4ca670894caaeee58267c0b9bf3040454 before computation:

1. Exact non-affine automorphism controls have ordinary-degree cancellations. Enumerating every chamber and wall of their finite positive fans will find no successful positive cancellation missing at total weight (1,1). Finite regressions are not universal evidence.
2. For H=x^2*y^3, P=H^2+x, Q=H^3+(3/2)H*x, every positive initial pair is (H^2,H^3), hence no positive cancellation exists, but J(P,Q)=(9/2)x^3*y^2 is NOT constant. This is a boundary/prefix-only falsifier, not a Keller falsifier.
3. For P=H^r+U, Q=c*H^s+V, s>=r>=2, the exact full defect is H^(r-1)J(H,rV-c*s*H^(s-r)U)+J(U,V). The row recurrence must agree with independent native differentiation and retain all mixed terms.
4. For h=w^u(w-1)^v, g=u+v and u!=v, A=g*w*(w-1)/(u-v) satisfies g*h*A'-2*h'*A=g*h. Equal multiplicities and three distinct roots fail the degree-at-most-two certificate. Samples do not replace the symbolic degree proof.
5. P=x*(1+x*y), R=y/(1+x*y) has exact J(P,R)=1 but a genuine finite pole in R. It is not a polynomial Keller pair.

The radial coefficient/sparse-resonance predictions were separately pushed in 08-computation-predictions.md before their run. The unequal-positive-face/source-shear predictions were separately pushed in 09-unequal-weight-face-certificate.md before their run. All executed predictions passed at their recorded scopes: 518 plus 118 exact assertions, not a universal existence proof.

## Exact current frontier

U3's positive-weight descent transports a successful cancellation to ordinary degree. The positive fan therefore cannot change a nondivisible degree ratio into an integral one. This packet glues the entire positive boundary, derives the full lower-row and radial coefficient equations, and controls the source shear forced by every nonmonomial unequal positive face.

After these supplied reductions a minimal hypothetical counterexample remains an unbalanced rectangular original-plane pair with fixed nondivisible powers at EVERY positive weight. The universal impossibility of its full nonlinear polynomial equation RNS is not established. U2 is consumed only at its literal original-ring divisibility scope; the multiple-channel polynomial completion is still missing.

## Forbidden promotions

No common-power-to-divisibility inference; no fan-to-existence inference; no dropping centralizer constants; no rational or formal-to-polynomial implication; no fixed family or finite test as terminal progress. U3/C0's independent-pass label is not inherited by U5 claims. Full repository gates, independent review and formal verification were not performed. Every source change used in a degree argument is explicitly written and its effect checked in notes 05 and 09.
