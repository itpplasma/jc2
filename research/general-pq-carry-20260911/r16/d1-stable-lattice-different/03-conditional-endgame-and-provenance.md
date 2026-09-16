# Conditional endgame, exact remaining implication, and delivery provenance

2026-09-16. Terminal verdict: OPEN. This packet proves the requested local failed-arrow falsifier and its original-field realization, not unrestricted JC2. No polynomial Keller counterexample is supplied. All new proofs remain AUTHOR-PROOF pending independent review.

## 1. Precise original objects and the first remaining implication

For a GENUINE polynomial Keller pair write

    R=C[x,y], K=C(P), F=C(x,y), q=Q,
    S=K tensor_(C[P])R,
    B=integral closure of K[q] in F,
    delta=J(P,-)/kappa, delta(q)=1.

B is finite over K[q] and is contained in S, because S is normal. The actual polynomial derivation preserves S. The unproved step is

    both lifted derivations preserve the original R, with Q in R
       ==> delta(B) subset B at every finite Q-place.       (G)

Equivalently, one could PRODUCE an intrinsic finite full-rank K[q]-lattice stable under delta. The mere A-module K[q], a finite set of source monomials, or the finite normalization B without its stability does not meet that requirement.

Note 01 proves that the proposed local principal-part test cannot establish (G): B^vee*dQ is regular at every completed local branch, including a ramified one. Note 02 proves that the same failure occurs inside the actual field C(x,y), and identifies exactly which polynomial-source memberships fail in its rational control. It does NOT claim the control satisfies Q in R.

Nothing in this packet proves (G) universally. In particular the next sections are downstream consumers only; their completeness is not counted as production of (G).

## 2. Constant-field guard: no hidden constant extension

For a genuine Keller pair, K is relatively algebraically closed in F. Here is the complete classical argument used in R10-11/07.

Let E be the relative algebraic closure of K in F. Choose s transcendental over K so that F/K(s) is finite. Every finite subextension E0/K has degree [E0(s):K(s)] bounded by [F:K(s)]. Taking one of maximal degree shows E/K is finite. Normalize C[P] in E to get a finite normal affine curve ring C0. Every element of C0 is integral over R and lies in F, so C0 is contained in R.

Restrict R to an affine line on which P is nonconstant. The restriction of C0 is injective: a nonzero prime kernel would have zero-dimensional image, hence image C, contradicting nonconstancy of P. Thus A1 maps dominantly to Spec C0. The map extends to a finite surjective map from P1 to its smooth projective completion X. Riemann-Hurwitz forces genus(X)=0. Every omitted point of X must have all its preimages at the single source point at infinity, so X minus Spec C0 has at most one point. It has at least one since Spec C0 is a positive-dimensional affine curve. Consequently C0=C[H] for a polynomial H in R, and P=h(H) for h in C[T].

The Keller identity gives (P_x,P_y)=R. Since both partial derivatives of P are divisible by h'(H), that polynomial is a unit, and h is linear. Hence E=K. In characteristic zero F/K is therefore a regular extension, so the generic source curve stays geometrically integral. This removes a necessary constant-field hypothesis before the finite-cover argument below.

## 3. Trivial finite different implies original field degree one

Assume NOW, conditionally, that (G) has been proved. At a geometric finite Q-place put Q-a=t^e. Stability of the integral local ring forces e=1, since delta(t)=1/(e*t^(e-1)) would otherwise be nonintegral. Conversely e=1 makes that local ring stable. Thus the finite different of B/K[q] is zero.

B is finite torsion-free over the PID K[q], hence free. The vanishing local different gives Omega_(B/K[q])=0, so B is finite etale over K[q]. Pass to an algebraic closure of K. By section 2 the source remains connected. Complete it to a smooth projective curve and extend q to a finite map of degree mu to P1. All ramification is above infinity. If r>=1 points lie there, their total ramification contribution is mu-r. Riemann-Hurwitz gives

    2g-2=-2mu+(mu-r)=-mu-r.

Since g>=0, mu+r<=2; hence mu=1 and r=1. Therefore

    F=K(q)=C(P,Q).                                        (1)

The degree is the original field degree, not a degree after a source cover or after suppressing a constant extension. Every finite place was included. Primary references for the finite-normalization/open-immersion setting and curve formula are Stacks tags 02LQ and 0C1B, checked in HTML; the local different formula is also in tag 0BWB.

## 4. Constructive polynomial denominator removal

For a Keller map, coprime a,b in C[U,V] have coprime pullbacks in R. Suppose instead that an irreducible h in R divides both a(P,Q) and b(P,Q). The irreducible curve h=0 maps into the finite common zero set of a,b, so P,Q are constant, say u0,v0, along that curve. Thus h divides both P-u0 and Q-v0. Writing those two polynomials as h*r and h*s shows h divides their Jacobian, contradicting J(P,Q)=kappa in C*. This proves the coprime-pullback statement.

Using (1), write

    x=a(P,Q)/b(P,Q), y=c(P,Q)/d(P,Q)

with coprime numerator-denominator pairs in C[U,V]. Since x and y belong to R, b(P,Q) divides a(P,Q) and d(P,Q) divides c(P,Q). The coprime-pullback statement makes both denominators units. Algebraic independence of P,Q then makes b,d nonzero constants. Define

    A(U,V)=a(U,V)/b, B_inv(U,V)=c(U,V)/d.

These are the required polynomial inverse coordinates. This is explicit removal of denominators, not an appeal to a rational inverse without descent. Equivalently, given the degree-one result, exact coefficient linear algebra can search increasing finite degrees for A(P,Q)=x and B_inv(P,Q)=y; existence just proved guarantees termination.

## 5. All four identities, separately

The construction directly gives

    A(P,Q)=x,
    B_inv(P,Q)=y.                                         (2)

Let H(U,V)=P(A(U,V),B_inv(U,V))-U. Substitution of (P,Q) into H and use of (2) gives H(P,Q)=0. The substitution C[U,V] -> R is injective, because the nonzero Jacobian makes P,Q algebraically independent. Thus H=0, or

    P(A,B_inv)=U.                                         (3)

The same argument with Q(A,B_inv)-V yields

    Q(A,B_inv)=V.                                         (4)

Equations (2)-(4) finish the requested endgame UNDER (G). The unproved input has not been hidden inside any of these four identities. The checker also verifies all four identities UNCONDITIONALLY on the composed-shear controls P=x+y^d, Q=y+P^k, A=U-(V-U^k)^d, B_inv=V-U^k.

## 6. What was actually fetched and read

Initial and repeatedly re-fetched main: 9da00616268507be84b6c548bdf1ef222c43dde5. AGENTS.md, PLAN.md, docs/target.md and the complete compact docs/proof-graph.yaml were read at this base. No archived full proof graph is being claimed as a new independent audit.

The strongest directly relevant exact texts inspected were:

- R10-05 at 8bc1e5d294c2a5d99c8fbdee27087d495df1e282: 14-terminal-global-invariant-theorem.md. Only its original-field different criterion and scope restrictions are used; no chart index or H9 conclusion is imported.
- R10-11 at 832c69c44016b8dd9f7c87c61f93cd26e6827d24: 07-constant-field-and-complete-homogeneous-kernel.md. Its constant-field argument is reconstructed above; the marked saturation problem is not reopened.
- R11 Astra B at b285e2d8a1dc1ccbc8a7c413d3966ae5041f2728: 01-global-lie-key-and-iteration-obstruction.md, especially the exact iteration formulas and section 6's rational frame/different control. It is a scope guard, not a terminal producer.
- R12-01 at 39e33fe4faa96de370ff17f57253df5a8c3da988: 00-working-packet.md, 02-exact-different-growth.md and 03-integral-stable-order-theorem.md. Theorem 6 and Theorems 4-5 were read at their exact scopes; no coefficient scheme was replaced by a field in an integral claim.
- R13 current fetched head a6cede08440a6866ac2bd4dc5ed11027ed151336: 06-contact-different-and-lattice-control.md, with the literal original-field/image failure and full place inventory. The generic saturation files were not made a proof environment.
- R15-P1 fetched head b91484183ef88ad999f395a528b1a02dda18b2c6: exact notes 01-original-source-local-cancellation.md, 02-individual-transverse-residue-image.md and 03-higher-moments-and-pole-ladders.md, plus its status for file discovery. No status summary replaces those theorem statements.
- U2 fetched head 041f533d5d13027f2395a35e04ce250125de9e8d: continuation/01-global-extension-obstruction.md. Its original-plane extension theorem explicitly consumes transversality on every missing component. Neither that hypothesis nor arbitrary surface coverage is assumed here.
- One-shot boundary/cokernel head 22d4f70d076d5e85e0618c957a982adfb118cffd: exact 02-actual-finite-end-order.md, 03-torsion-classification.md and 04-arbitrary-genus-rational-controls.md in research/oneshot-continuation-20260916. The native annihilator in note 02 of this packet is proved directly, not inferred by identifying affine poles with finite-Q different.

This list records actual relevant reading, not a claim to have read or replayed every file in every worker branch.

## 7. Execution and commits

Only worker/r16-d1-stable-lattice-different-20260916 is written. The branch was created from the fetched main; initial predictions were pushed as 316c89a1b10182bfd4990374e4d6d57e46030a6c, the local theorem as 0b5156994ca94dcff8499b2c23176aecc8f378bb, and the original-field/divisor/annihilator theorem plus additional predictions as fd55d1217818d2be4523161959d9ef082ac48ffa.

Local command:

    python check_different.py

Final result: 4413 exact assertions PASS, zero failed assertions, Python 3.13.5, SymPy 1.14.0. The exact category counts and script SHA-256 are in verification.json. Its script hash is 84de29b1d350146d3aac22988aacf0a6142cc1e173fa418ab157e27facd77258. The earlier 3789-assertion revision is superseded, not added to the final count.

The execution container could not resolve github.com for direct git transport. Connected GitHub reads and worker-branch writes worked; explicitly materialized code was executed locally. The full repository gate, upstream suites, Lean/kernel checking and independent review were NOT run. No such success is claimed. Main and sibling refs are untouched, and the terminal proof graph is not promoted.

Final mathematical output: exact falsifier to the proposed local implication, original-field realization for every e>=2, exact affine divisor obstruction and native annihilator, plus the explicitly conditional four-inverse consumer. Universal stable-lattice existence and unrestricted JC2 remain OPEN in this packet.
