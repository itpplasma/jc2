# R7 joint H9/H10: the incoming edge excludes the third H5 family

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed**, for
Theorems 1 and 2 at their stated scopes. **OPEN** for the requested joint
all-corner terminal theorem. This is not an unrestricted JC2 proof.

## Working packet

TERMINAL CLAIM: every actual marked pair reaches an impossible primitive
configuration or an empty, globally compatible terminal system.
ESTABLISHED: reviewed H9 route-(b), sections 9--12, especially the secondary
graph and its three contact families; U1's full finite rank-stratified
system; reviewed R6 H10 two-window equivalence, NOT its emptiness.
FIRST GAP: after the exclusion proved here, the A/B H5 systems and the
all-corner, endpoint-preserving continuation remain to be closed.
FALSIFIER: a rational solution of (5) below; an alternative path to the
third-family contact in the reviewed graph; a discarded lower mode.
FORBIDDEN INFERENCES: local sourced contact is impossible; old failed
H10 checkpoint proves two-family coverage; rational correction inherits
endpoint marks; H5 support is an every-corner theorem.
CHECK: check_r7_joint_h9_h10.py, 18 exact checks, 0.325 s; derivatives,
Laurent expansion, independent residue differentiation, linear-operator
rank, and actual sourced controls. No Groebner basis.

Inputs are in this directory. H9 means
r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md, main blob
c4393dd21e48b84954ef334dce793901b42087f8, sections 9--12. Its reviewed
scope is recorded in PLAN H9 and the H10 review below. H10 means
r6-h10-two-endpoints-gpt-6-astra-pro-20260915-first-source-jets.md,
system (18), with controller-uniform/reviews/r6-h10-two-endpoints-astra-opus.md
(blob 4c9348fc2ccd316dd9b8894b1162309f76dde999). In particular all H5
rescaling/support and shared-face hypotheses of that review are retained.
The R6 coupled-atlas theorem and R7 contact-index note were read on their
worker branches; neither unreviewed theorem is needed in the proof below.

Branch: worker/r7-h9-h10-global-dichotomy-gpt-6-astra-pro-20260915.
Started from main 62278980268ee769e6295d32f57037064457132f; reconciled
before checkpoint with fffe81c42990494ba9bfc780da13f3b6f2531c8b.
Only new worker files are added. No PLAN/graph promotion or full gate is
claimed; integration and independent review belong to the controller.

## 1. An incoming common face that cannot carry the actual source

Work over C. Let delta be a local variable, and use the complete ring
C[[delta]]((t^-1)). Coefficients are regular at delta=0; the upper
t-degree is finite, with no lower support restriction. Give delta,t
weights (-1,2). For eta != 0 put

    Q=delta^3*t^2*(delta^2*t+eta), wt(Q)=1.                 (1)

**Theorem 1.** There is no pair F,G in this ring with weighted faces
Q^m,Q^n, 1<m<n, and exact Jacobian J(F,G)=-C*t, C != 0.
Nonzero constant multiples of the two faces are harmless. In particular
there is no such pair on the common edge (3,5)->(2,3).

*Proof of the complete rational-source extraction.* Introduce an
independent scaling variable xi and substitute delta -> xi^-1*delta,
t -> xi^2*t. The resulting F_xi and G_xi have upper xi-degrees m,n.
Every coefficient is a finite Laurent polynomial in delta,t: for fixed
weight q=-k+2i and i bounded above, k>=0 bounds i below. Thus all the
following operations belong to C(delta,t)((xi^-1)). The source is

    J(F_xi,G_xi)=-C*xi^3*t.                               (2)

The complete binomial root S=F_xi^(1/m) exists with leading term xi*Q;
every coefficient of S^j for j in Z is a finite binomial sum, since
all nonleading xi deficits are strictly positive integers.

If a rational homogeneous R of integer weight q commutes with Q,
weighted Euler and J(Q,R)=0 imply dR=q*(R/Q)dQ, so R=c*Q^q.
For q=0 this says R is constant. This proves the whole rational kernel,
including negative q; it is not an assertion about polynomial descent.

Starting with G_xi, subtract the COMPLETE c*S^q whenever its largest
xi exponent q is greater than 3-m. The source then forces its leading
coefficient to commute with Q, so the subtraction is permitted. Its
largest exponent strictly decreases in Z. There are finitely many
steps before q=3-m. Passing below that exponent, or obtaining zero,
would contradict the nonzero source (2). At exponent 3-m its rational
coefficient R therefore satisfies J(Q^m,R)=-C*t. Set

    U=m*Q^(m-1)*R, wt(U)=2; then J(Q,U)=-C*t.              (3)

No source endpoint, support constraint or polynomiality has been assigned
to this rational correction. All constants and negative powers of S were
retained. The original F and G have not been replaced by a marked pair.

*Proof of the obstruction.* Substitute delta=tau^-1, t=tau^2*v.
This is a birational change with determinant -1. Homogeneity gives
Q=tau*A(v), U=tau^2*N(v), where

    A=v^2*(v+eta), N in C(v).

Direct differentiation of (3) gives

    A*N'-2*A'*N=C*v,
    (N/A^2)'=C/[v^5*(v+eta)^3].                           (4)

But

    Res_(v=-eta) dv/[v^5*(v+eta)^3]
        = (1/2)*(d^2/dv^2)(v^-5)|_(v=-eta)
        = -15/eta^7 != 0.                                (5)

A derivative of a rational function has zero residue at every finite
point: differentiating each Laurent monomial never creates exponent -1.
Equations (4)-(5) contradict C != 0. This proves the theorem for all
indices, with no extrapolation from finite computations. QED.

## 2. Uniform exclusion of n=3m-1 at the inherited H5 scope

**Theorem 2.** Under the complete marked H5 embedding, source, and common
slope-three hypotheses in the reviewed H9/H10 inputs, no solution with
nonzero source has n=3m-1, for ANY m>=2. Consequently the exact H10
system (18) on this family is empty. This includes (2,5), but is not
merely a fixed-(2,5) computation.

*Proof.* Consume H9 sections 10--11 at their reviewed scope. At the
primary slope-three edge the common degree-six angular polynomial h
has a simple zero at zero. Its source equation is
3R'-2(h'/h)R=constant != 0. The classification in H9 section 8, applied
to this same equation, and the exclusions of nonzero multiplicities two
and three in section 11.3 leave only a multiplicity-four or -five root.
A multiplicity-four root requires n=4m-1, incompatible with n=3m-1.
Thus there is a multiplicity-five root, with normalized vertex (3,5)
and source degree 1, in the ACTUAL complete pair.

H9 section 11.2 lists every reachable secondary vertex. A first sourced
noncommuting face must satisfy

    n*L-(n-m)*K=1.                                       (6)

At (3,5), substituting n=3m-1 makes the left side minus 1 equal 1-m,
not zero. At (3,4) it is m, also not zero. The only permitted contact on
this family is (2,3). There is no decreasing-slope source-free terminal
path from (3,5). The only incoming path to (2,3) is therefore the common
edge (3,5)->(2,3) of slope 2. Its primitive normal is (a,b)=(1,2), and
its common root has exactly the two monomials

    delta^5*t^3+eta*delta^3*t^2, eta != 0,

up to nonzero scalar. Theorem 1 excludes this edge. Hence the actual
marked pair cannot exist. The reviewed equivalence of system (18) with
the complete marked source system then proves its emptiness. QED.

This is a new proof of the previously unsupported removal of the third
family, NOT acceptance of the rejected H10 checkpoint. Its obstruction
is on the INCOMING STRICT-GAP EDGE, not on the contact at (2,3).
The latter really has nonzero-source homogeneous solutions, as checked
below. Theorem 2 still inherits the H5 support hypothesis; it asserts
neither every-corner coverage nor unrestricted JC2.

## 3. Exact remaining H5 alternatives

After Theorem 2 the necessary H5 alternatives, in the normalization of
the R7 H10 note, are

    A: n=4m-1, m>=2,
       h=z(z-beta)^4(z-b*beta), 2b^2-5b+5=0;
    B: 2n=5m-1, odd m>=3,
       h=z(z-beta)^5;
    beta != 0 in both cases, both quadratic roots retained.

These systems are NOT declared empty here. Their first contacts occur
directly at (3,4) or (3,5), rather than through the edge of Theorem 1.
The contact identity (6) cannot be silently replaced by commutation.

## First gap

Prove inconsistency of the full same-coefficient two-endpoint systems on
A and B uniformly in m; construct and terminate an endpoint-preserving
continuation for other marked corners. Theorems 1--2 close one genuine
uniform terminal family, not the user's entire architectural target.

## Controls and prediction record

All 18 predictions/checks passed; no mathematical prediction changed.
The residue is computed independently by Laurent expansion and by the
regular-factor derivative at its pole. At eta=1 the directly constructed
operator N -> A*N'-2*A'*N has rank 6 on degree <=6, kernel C*A^2, while
adjoining source v raises the rank to 7. This linear check is secondary;
the rational-residue argument proves impossibility without a degree cap.
For m=2..5 the complete physical n=3m-1 contact controls are differentiated
and retain NONZERO Jacobian. Thus this proof does not repeat the invalid
claim that the sourced contact itself is impossible. The r=3 fractional
control B=t(delta^3*t-1)^2, U=delta/(delta^3*t-1), J(B,U)=1 also survives.
It has different weights and an actual pole, and refutes any indiscriminate
extension of Theorem 1 to all nonprimitive faces.
Compositions fail C!=0. The Abhyankar control has a variable source and
is not subjected to a perfect-power inference. Automorphisms lack the H5
marks. The completion, finite-row, extreme-row and (32,48) controls lack
the exact combination of prescribed top faces and complete source; no
selected-row check is promoted to a full source identity. K1/K2 remain
different actual endpoints; none of their data is inferred or removed.
