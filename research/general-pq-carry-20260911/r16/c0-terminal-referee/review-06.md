# Checkpoint 6 independent hostile review: U3 positive-weight degree descent

Date: 2026-09-16.
Producer commit: `4124e21cec7d236416f79dc260760e45a7baed4d`.
File: `research/general-pq-carry-20260911/r16/u3-universal-descent/03-legal-descent.md`.
Blob: `23821ae2d6779528acfba14dfef8e376a581f580`.
Review label: INDEPENDENT-PASS.
Terminal effect: nonterminal.

## Claim reconstructed

For `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, `deg P+deg Q>2`, and a strictly positive weight `omega=(a,b)`, assume

    in_omega(Q)=c in_omega(P)^m,

with `c!=0` and integer `m>=1`. Then the literal polynomial target shear

    (P,Q) -> (P,Q-cP^m)

strictly decreases ordinary `deg Q`. No source-coordinate transformation occurs.

## Hostile reconstruction

Take the common normal fan of the two Newton polygons in the positive quadrant. In an open two-dimensional cone, both initial forms are monomials `alpha x^v`, `beta x^w` in exponent-vector notation.

If `det(v,w)!=0`, their bracket is nonzero and is the unique top-weight term of the full Jacobian. A positive weight assigns positive value to every nonconstant monomial, so a constant full Jacobian forces the bracket monomial exponent to be zero: `v+w=(1,1)`. Thus the leading monomials are `x,y` in some order. Choosing an unequal weight in the cone shows the coordinate led by the lower-weight variable is affine linear in that variable, while the other is the opposite variable plus a polynomial in it. Hence the original pair is triangular. In a non-affine triangular Keller pair, any actual positive-weight power cancellation is precisely the usual ordinary-leading triangular cancellation and lowers total degree.

Assume no such cone exists. Then `v,w` are proportional in every open cone. The positive support functions `h_P,h_Q` therefore have constant ratio on each cone. Continuity and positivity force the ratios to agree across walls, so `h_Q/h_P` is one global constant. The assumed power relation sets it to `m`.

At a wall, let `A,B` be the leading forms of weights `M,mM`. If `J(A,B)!=0`, the same constant-Jacobian weight count gives `M+mM=a+b`. For `a<=b`, algebraic independence forces one leading form to contain `y`; then the other has weight at most `a` and is linear in `x`, forcing the entire pair into the triangular case. Thus in the nontriangular case `J(A,B)=0` on every wall.

Since `dA,dB` are proportional in `C(x,y)`, contract with the weighted Euler field. This gives

    A dB=m B dA,

so `d(B/A^m)=0`, hence `B=c_wall A^m` for `c_wall in C*`. At a vertex shared by a wall and an adjacent open cone, the coefficient of `B` equals `c_wall` times the `m`th power of the corresponding coefficient of `A`. The same shared vertex on the next wall gives the same scalar. Therefore the scalar propagates through the connected positive fan. At the original hypothesis it is `c`; at total weight `(1,1)` it is still `c`. Hence

    in_total(Q)=c in_total(P)^m,

which is exactly the statement that `deg(Q-cP^m)<deg Q`.

No fixed weight is promoted to universal coverage. The argument only says that whenever a positive-weight cancellation has already been produced, its target shear decreases ordinary total degree.

## Independent exact regression

A separate symbolic sweep generated 20 exact tame polynomial automorphism pairs by composing three elementary triangular automorphisms. Every positive integer weight `(a,b)` with `1<=a,b<=4` was tested. Among these controls, 207 exact instances satisfied an initial-form power identity `in_omega(Q)=c in_omega(P)^m`; all 207 strictly decreased ordinary total degree under the prescribed subtraction. There were zero violations. Jacobians were checked exactly.

This finite sweep is regression evidence only; the unbounded proof is the Newton-fan argument above.

## Scope guards

The producer's signed-weight example is a genuine Keller negative control and confirms strict positivity is material. Its non-Keller positive-weight example confirms the constant-Jacobian hypothesis is material. Neither is a JC2 counterexample.

PW does not give the missing universal move, positive JD on arbitrary plane pairs, fixed-`B_2` coverage, or a source-change-compatible invariant. It therefore changes the iterative target-only proof DAG but not the terminal verdict.

OPEN
