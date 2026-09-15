# R6-3: residual-module continuation without coefficient localization

**Hypotheses and scope.** Characteristic zero; the corrected normalized GGV
system (9),(11) of `h2ii-family-resj-astra-20260914.md`; q monic of degree
d>=3, q'(0)=0, A(0)=-c^2/4, A'(0)=b, c A''(0)=-6 mu1, with BOTH
leading roots and BOTH c=mu3 strata retained. Set a=A''(0)/2, so
mu1=-ca/3 and mu0=ba/3. The chart implication carries the reviewed
(Res_j) dictionary's hypotheses, d=j+1. **AUTHOR PROOF** of Lemmas 1-2
below; **OPEN** for uniform b^N membership and the terminal b=0 claim.
Lemma 1 studies the special fibre b=c=0; it does not assume this fibre
is the whole solution locus and does not claim to exclude b!=0.

Base: main `e9be8323ed3bb67fe252d08ab8d52ccb5c43e3a8`.
Branch: `worker/r6-resj-miner-astra-20260915`.
The announced `t9-resj-module-membership-20260915.md` was absent from
main when read; no j=6 membership result is assumed.

    TERMINAL CLAIM: for every d>=3, b is nilpotent in the complete
      residual algebra, preferably b^3=0, at both leading roots.
    ESTABLISHED: reviewed R5 miner Sections 1-3 and 8; its review
      controller-uniform/reviews/r5-resj-miner-astra-opus.md, items 1-3,9;
      the reviewed dictionary (9),(11),(14); the unit-divisor recursion.
    FIRST GAP: an all-d polynomial certificate b^N in the residual ideal;
      no generic minor or set-theoretic special-fibre argument supplies it.
    FALSIFIER: a normalized polynomial solution with b!=0, or an Artinian
      coefficient-ring solution with b^3!=0 for the proposed cubic power.
    FORBIDDEN INFERENCES: invert a parameter/minor; regard a grading as a
      new degeneration; promote finite-j or radical evidence to b^3 membership.
    CHECK: check_r6_resj_miner.py; original, unexpanded GGV equation as
      oracle, symbolic identities, both roots, zero-stratum controls; no GB.

## 1. The central fibre is supported at the monomial point

Let K_d be the complete etale leading-root algebra

    K_d = Q[lambda]/((64d-48)lambda^2+24lambda-3).

Use the reviewed descending construction, with free coordinates
q1,...,q_(d-2),c of weights 1,...,d-2,d. Let I_d be its COMPLETE residual
ideal (R_(2d),...,R_(4d-4)), and B_d=K_d[q1,...,q_(d-2),c]/I_d.
Here b is the constructed homogeneous polynomial of weight 2d-1,
not an additional independent free coefficient. The free q coordinates
and this distinction agree with R5 miner Sections 1-3.

**Lemma 1 (AUTHOR PROOF, all d>=3, both roots).** On the fibre b=c=0,
the only complex point is

    q(y)=y^d,        A(y)=lambda*y^(2d).

Consequently, componentwise over the leading-root algebra,

    radical(I_d+(b,c)) = (q1,...,q_(d-2),c).                 (1)

Proof. At b=c=0 the forced mu1 and mu0 vanish. Expand the ORIGINAL
GGV equation, not a truncated collection of residuals. It is exactly

    E = (3/8)(q^2-4A)^2 - 4y A A' = 0.                    (2)

Thus y A A' is a square up to the nonzero scalar 3/32. Suppose alpha!=0
is a root of A of multiplicity m>=1. In characteristic zero write
A=(y-alpha)^m V with V(alpha)!=0. Then

    ord_alpha(y A A')=2m-1,
    [(y-alpha)^(2m-1)](y A A')=alpha*m*V(alpha)^2 != 0.

An odd valuation is impossible for a square. Therefore A has no nonzero
root. A is a nonzero polynomial of degree 2d by the reviewed dictionary
Section 4 (or directly by leading-degree comparison in (2)), hence
A=lambda*y^(2d). Equation (2) then gives
(q^2-4lambda*y^(2d))^2=(64d/3)lambda^2*y^(4d).
The polynomial q^2-4lambda*y^(2d) is a scalar times y^(2d). Monicity
therefore forces q=y^d. Substitution in the original equation gives
exactly (64d-48)lambda^2+24lambda-3=0; both roots work.

The exact reconstruction in R5 Sections 1-3 identifies every point of
the residual fibre with a normalized polynomial solution. Thus the
preceding classification and the Nullstellensatz give (1). For a split
K_d, apply this separately to each field factor; neither is inverted
away. QED

The zero root is deliberately NOT excluded: at y=0, ord(y A A')=2m,
which is even. Nor is the central fibre asserted to be reduced. This
matters critically for b^3 membership, which is scheme-theoretic.

## 2. An all-d finite module over the two source parameters

**Lemma 2 (AUTHOR PROOF, all d>=3, both roots).** The COMPLETE algebra
B_d, with its nilpotents, is a finite module over K_d[b,c]. This means
finite over the image of K_d[B,C] under B->b,C->c; algebraic independence
of b,c is NOT asserted. No coefficient, discriminant or minor is inverted.
In particular every fixed (b,c) fibre is a finite scheme, and each
component of Spec B_d has dimension at most two.

Proof. By (1), each free variable has some power in I_d+(b,c).
Consequently B_d/(b,c) is finite-dimensional over K_d. Choose finitely
many homogeneous lifts v_1,...,v_L of a spanning set of that quotient.
The weights of b,c are positive, respectively 2d-1,d. Induct on the
weight N of an element z in B_d. Its class modulo (b,c) is a K_d-linear
combination of the v_i of weight N. Subtract that combination and write

    z - sum_i alpha_i v_i = b*z_1 + c*z_2,
    wt(z_1)=N-(2d-1),       wt(z_2)=N-d.                  (3)

Take homogeneous components to obtain the displayed weights; negative
weight components are zero. Both weights are strictly below N, so the
inductive hypothesis expresses z_1,z_2 over K_d[b,c] in the same v_i.
This proves finite generation, without assuming that B_d is reduced.
The two consequences follow by taking a fibre and by integrality,
respectively. For the split K_d the argument runs on both factors. QED

Thus B_d/(b-1) is finite over K_d[c]. This is a concrete reduction in
parameter dimension, not the original rank-two module over the growing
ring K_d[q1,...,q_(d-2)]. It excludes positive-dimensional families with
BOTH source parameters fixed and proves that such fixed fibres cannot
escape to coefficient infinity. It supplies no uniform bound on L and
no explicit finite-module presentation yet.

**Essential hostile algebra.** Finiteness is NOT b-nilpotence. Put
p=2d-1, D=K[x,c]/(c^2), wt(x)=1, wt(c)=d, b=x^p. Then
D/(b,c)=K[x]/(x^p) has just the origin as support; c has a monic quadratic
relation; and D is finite over K[b,c], with generators 1,x,...,x^(p-1).
But b^3=x^(3p) is nonzero. All these statements hold in every degree.
This is NOT a GGV solution: it is a control refuting a shortcut from the
structural conclusions of Lemmas 1-2 to the target.

Independent small oracle: at d=3, BOTH roots, direct solution of the
original high coefficients followed by c=0 gives

    (I_3,b,c)=(q1^5,c).

The checker establishes this via a univariate gcd (not a Groebner basis).
It is a check of the central-fibre argument, not another Res_2 decision.

## First gap

An all-d identity b^N=sum H_e R_e (or its rank-two module counterpart)
is not proved. Lemma 1 concerns the already b=0 central fibre, not the
b!=0 locus. Lemma 2 proves finite generation over the source parameters, but its
hostile algebra shows exactly why this does not give b^3, or any power
of b, in I_d. The missing step remains a property of the actual GGV rows.

## Controls

The checker starts with the unexpanded dictionary equation and checks
(2), the local odd-valuation coefficient, the origin exception, and both
leading roots including the split algebras d=3,12,27. Its independent
coefficient solve at d=3 accounts for every coefficient of the original
equation and checks the b/residual weights; it imports no miner formulas.

The square argument requires b=c=0: applying it to either nonzero-source
sector is forbidden. All complex coefficients are permitted; the proof
uses valuation parity, NOT real positivity. It requires characteristic
zero and polynomial A; no rational or positive-characteristic variant
is claimed. The checker verifies the Abhyankar Jacobian J=C, the
polynomial automorphism J=1, and the composition J=0. These are not new
applications of the GGV reduction. The completion, finite-row,
(32,48), and extreme-row controls remain upstream applicability controls
in the reviewed dictionary and R5 review; their chart exclusions are not
claimed to have been rerun here. No row is dropped and no perfect-power
inference about a leading chart coefficient is made.
