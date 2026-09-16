# R16-C0 hostile terminal referee

Date: 2026-09-16. Checkpoint 6: delta from checkpoint 5 `ed6cd17554350afa3a66f7656801daa6dca8134a`.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Base main: `9da00616268507be84b6c548bdf1ef222c43dde5`, rechecked unchanged.

## Terminal contract and verdict

PROOF requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, polynomial inverse coordinates `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian and independently verified noninvertibility. No currently published producer satisfies either contract.

Each result below has exactly one review label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Exact live delta

The requested R16 heads were refreshed. Since checkpoint 5, only `worker/r16-u3-universal-descent-20260916` changed: `e7eb4cdb0dbf55b4b3d97c112f8ac70c8888a803 -> 4124e21cec7d236416f79dc260760e45a7baed4d`. The compare is one commit and one added file, `research/general-pq-carry-20260911/r16/u3-universal-descent/03-legal-descent.md` (blob `23821ae2d6779528acfba14dfef8e376a581f580`). U4, G1, D1, X3, HC3 and P3 are unchanged from checkpoint 5; R15-U2 and the two requested one-shot heads are also unchanged. Supporting R15 P1/P2/X1, R14 X2 and HC2 pins therefore need no new mathematical audit in this checkpoint.

## New U3 result

INDEPENDENT-PASS: positive-weight target cancellation has a single ordinary-degree termination invariant.

Let `omega=(a,b)` with `a,b>0`. For a non-affine polynomial Keller pair, if

    in_omega(Q)=c in_omega(P)^m,  c in C*, m>=1,

then the same legal triangular target operation satisfies

    deg(Q-c P^m)<deg(Q)

in ordinary total degree. The symmetric statement holds after exchanging the coordinates.

The decisive proof was independently reconstructed rather than accepted from the commit message:

1. On an open cone of the common Newton normal fan, the two initial forms are monomials with exponent vectors `v,w`. If `det(v,w)!=0`, their bracket is the unique top-weight Jacobian term. Since the full Jacobian is a nonzero constant and the weight is strictly positive, this forces `v+w=(1,1)`. Choosing an unequal positive weight in that cone makes the original pair triangular in the coordinate axes. In that case any available power cancellation is exactly the ordinary leading triangular cancellation and lowers total degree.
2. Otherwise `det(v,w)=0` in every open cone. The ratio of the two positive support functions is constant on each cone and, by continuity across adjacent walls, constant on the whole positive quadrant. The hypothesized power relation fixes this ratio to the integer `m`, including at total weight `(1,1)`.
3. If the leading Jacobian on a wall were nonzero, `M+N=a+b`; with `a<=b`, one coordinate must then be linear in `x` and the other of the form `beta*y+f(x)`, again the triangular case. Hence outside the triangular case every wall has `J(A,B)=0` for its leading forms of weights `M,mM`.
4. Weighted Euler plus `J(A,B)=0` gives `A dB=m B dA`, hence `B=c_omega A^m` with `c_omega in C*`. Shared vertex coefficients propagate the same constant across adjacent fan cones. Therefore `in_total(Q)=c in_total(P)^m`, and subtracting `cP^m` strictly lowers ordinary degree.

This theorem removes the earlier termination concern for a sequence of target-only cancellations that may use different strictly positive weights: `deg(P)+deg(Q)` is a common strictly decreasing positive integer. It does NOT supply such a cancellation for every pair, does NOT apply to signed weights, and does NOT control nonlinear source automorphisms inserted between steps.

EXACT-COMPUTATION: an independent symbolic sweep generated 20 exact tame polynomial automorphism pairs by three elementary triangular compositions, tested every positive weight `(a,b)` with `1<=a,b<=4`, and found 207 exact initial-form power relations. Every non-affine relation lowered ordinary total degree after the prescribed target subtraction; zero violations occurred. This is regression evidence only; the all-weight result is the fan argument above. No producer checker, full repository gate or formal kernel build was run.

NEGATIVE-CONTROL: strict positivity is essential. The genuine Keller pair recorded by U3, `P=y+x^2`, `Q=x+P^2`, admits a signed-weight cancellation that improves that signed weight while increasing ordinary degree. Thus PW must not be extended to signed weights or arbitrary rational valuations.

## Requested cross-lane compositions after PW

| Composition | Label | Current blocker |
|---|---|---|
| U3 static coverage + U4 positive JD + fixed-`B_2` termination -> JC2 | OPEN | Universal static plane-to-fixed-`B_2` coverage and positive JD are still both missing. PW is not needed for fixed-surface termination. |
| Iterative target-only positive-weight descent -> JC2 | OPEN | PW now supplies strict termination by ordinary degree. The remaining missing premise is a legal positive-weight power cancellation for every nonterminal arbitrary plane Keller pair. |
| Iterative descent that changes source coordinates -> JC2 | OPEN | PW does not control nonlinear source moves; universal legal coverage plus a source-change-compatible well-founded invariant remain missing. |
| G1 finite-end + P1 componentwise data -> degree one -> four inverses | OPEN | Unchanged: universal finite-end unramifiedness is missing. |
| D1 zero different -> degree one -> four inverses | OPEN | Unchanged: global finite-normalization stability / zero different is missing. |
| P3 attachment exclusion + guarded P2 dictionary -> degree one | OPEN | Unchanged: universal actual-plane attachment impossibility and guarded configuration exhaustion are missing. |
| HC3 residual obstruction + U4 induction -> universal surface no-pair | OPEN | Unchanged: positive JD and composite noncoprime residual regimes remain. JD is an output target, not a redundant premise on HC3. |
| X3 actual bracket-one pair + X2 decoder -> explicit plane counterexample | OPEN | Unchanged: no actual bracket-one surface pair exists in the published packet. |

## Scope and execution limits

All other requested producer and support heads match checkpoint 5 exactly. No unchanged theorem was re-promoted. No rational source change was treated as a polynomial automorphism, no fixed weight was treated as universal coverage, no common power was treated as a coordinate, no finite search was promoted to polynomiality, and no inverse consumer was used without all four identities.

The new U3 theorem is meaningful because it removes one termination blocker for positive-weight target-only descent. It does not prove the missing universal move or any terminal JC2 premise.

OPEN
