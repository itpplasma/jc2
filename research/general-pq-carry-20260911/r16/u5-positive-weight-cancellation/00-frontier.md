# R16-U5: positive-weight cancellation existence

Date: 2026-09-16. Assigned branch: worker/r16-u5-positive-weight-cancellation-20260916. This is the requested worker packet, not a replacement for PLAN.md.

Terminal verdict at this checkpoint: OPEN. All new mathematical claims require independent review. No universal existence theorem or polynomial Keller counterexample has been obtained.

## Frozen target

For every non-affine P,Q in C[x,y] with J(P,Q)=kappa in C*, produce a,b>0, c in C* and an integer m>=1 such that in_(a,b)(Q)=c in_(a,b)(P)^m, or the symmetric relation. Only actual polynomial target automorphisms count. The inverse consumer must provide all four identities.

## Live provenance actually read/refreshed

- main: 9da00616268507be84b6c548bdf1ef222c43dde5
- U3: 4124e21cec7d236416f79dc260760e45a7baed4d; 03-legal-descent.md read in full
- C0: ac3fb702850ee72de56b0bdd9f344ddfc7868883; terminal-status.md read in full
- U4: 1ebfd33a349ff72424da97fc1e1c649aa0a4978b; all four notes 00-03 read in full
- U2 continuation: 041f533d5d13027f2395a35e04ce250125de9e8d; live ref verified, continuation packet being read
- X3: afd41f02a629375e468125df7761e73b6d20ce49
- HC3: 53d9a4fee3f39b298fac675f56ae61234c56ea70

Main AGENTS.md and the full current proof graph were read. The assigned U5 branch was absent from the live R16 listing and was created at the verified main SHA. Writes are confined to U5. Commits are real GitHub connector commits, not an asserted shell git push.

## First gap and independent route

U3's positive-weight fan argument transports a successful cancellation to ordinary degree. The existence question therefore cannot be resolved by selecting another positive cone unless ordinary degree divisibility is also proved. Reconstruct the precise equivalence, glue the common leading roots across the whole positive fan, and retain the complete homogeneous Jacobian row equations and their centralizer constants.

Independently test the first coefficient forced by the FULL fixed-P Jacobian identity at ordinary infinity. Prediction: its algebraic primitive yields a polynomial certificate for the top homogeneous form, but this certificate alone does not compare the reduced degrees r,s. A rational primitive must never be promoted to a polynomial source coordinate.

## Registered predictions BEFORE computation

1. Exact non-affine automorphism controls have ordinary-degree cancellations. Enumerating every chamber and wall of their finite positive normal fans will find no positive cancellation missing at total weight (1,1). This is a regression, not universal evidence.
2. For H=x^2*y^3, P=H^2+x and Q=H^3+(3/2)*H*x, every positive initial pair is (H^2,H^3), so no positive weight is cancellable, while J(P,Q)=(9/2)*x^3*y^2 is NOT constant. This preserves the precise failure of fan/common-power/prefix-only reasoning, not a Keller falsifier.
3. For P=H^r+U, Q=c*H^s+V, s>=r>=2, the exact full defect is J(P,Q)=H^(r-1)*J(H,r*V-c*s*H^(s-r)*U)+J(U,V). The row recurrence must agree with direct differentiation, including all mixed lower-row brackets.
4. If h(w)=w^u*(w-1)^v, g=u+v and u!=v, then A=g*w*(w-1)/(u-v) satisfies g*h*A'-2*h'*A=g*h. Equal multiplicities and a full-degree polynomial h with three distinct roots cannot satisfy the corresponding degree-at-most-two certificate. The symbolic proof, not samples, will determine scope.
5. P=x*(1+x*y), R=y/(1+x*y) has exact J(P,R)=1, although R is rational with a genuine finite pole. It is not a polynomial Keller pair. This calibrates the requirement to retain literal polynomiality even after an exact differential has been integrated.

## Forbidden promotions

No common-power-to-divisibility inference; no fan-to-existence inference; no dropping homogeneous centralizer constants; no rational or formal-to-polynomial implication; no fixed-family theorem as terminal progress. U2 is consumed only after checking its literal original-ring divisibilities. U3/C0's independent-pass label is not inherited by U5 claims. Full repository gates and independent review are not claimed by this checkpoint.
