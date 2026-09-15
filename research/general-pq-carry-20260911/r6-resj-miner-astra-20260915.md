# R6-3: residual-module continuation without coefficient localization

**Hypotheses and scope.** Characteristic zero; the corrected normalized GGV
system (9),(11) of `h2ii-family-resj-astra-20260914.md`; q monic of degree
d>=3, q'(0)=0, A(0)=-c^2/4, A'(0)=b, c A''(0)=-6 mu1, with BOTH
leading roots and BOTH c=mu3 strata retained. Set a=A''(0)/2, so
mu1=-ca/3 and mu0=ba/3. The chart implication carries the reviewed
(Res_j) dictionary's hypotheses, d=j+1. **AUTHOR PROOF** of Lemmas 1-3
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

## 3. What the grading does, and an exact power-certificate extractor

**Lemma 3 (AUTHOR PROOF, all d>=3, both roots).** Put p=2d-1 and
w=(1,...,d-2,d). Then:

(a) in_w(I_d)=I_d, and in_w(I_d:b^infinity)=I_d:b^infinity.
This holds for either maximum- or minimum-weight initial forms. Adding
Z*b-1 with wt(Z)=-p also leaves the extended ideal unchanged by taking
initial forms. Thus the proposed scaled-degree weight supplies NO new
initial system. It is not a smaller tropical problem.

(b) For any integer N>=1, b^N belongs to I_d if and only if there is a
polynomial identity

    1 = sum_e U_e R_e + (1-b)H,       wt_max(H) < N*p.     (4)

From any such identity, explicit homogeneous cofactors are

    C_e = sum_(i=1)^N b^(N-i) [U_e]_(i*p-e),
    b^N = sum_e C_e R_e,              wt(C_e)=N*p-e.       (5)

A negative-weight component means zero. These identities take place in
the full polynomial ring over K_d, not in its fraction field. They lose
neither c=0 nor a coefficient/minor zero stratum.

Proof of (a). Every R_e is w-homogeneous of weight e by the reviewed
recursion; hence I_d is graded. Each weight component of every f in I_d
is again in I_d. Its initial form is therefore in I_d, proving one
containment; each homogeneous generator is its own initial form, proving
the other. If b^M f is in I_d, homogeneity of b implies b^M f_r is in
I_d for every weight component f_r. Thus the saturation is also graded
and the same argument applies. Z*b-1 is homogeneous of weight zero,
so it too gives a graded ideal, even with the negative Z weight. QED (a).

Proof of (b). If b^N=sum C_e R_e, take H=1+b+...+b^(N-1) and U_e=C_e;
(4) follows. Conversely write W_i=[sum U_e R_e]_(i*p). Weight zero in
(4) gives H_0=1, since the residual ideal has no weight-zero generators.
For 1<=i<N, its weight i*p component gives
H_(i*p)=b H_((i-1)*p)-W_i. At weight N*p, H_(N*p)=0 by the bound,
so W_N=b H_((N-1)*p). Iterating these equalities gives
b^N=sum_(i=1)^N b^(N-i)W_i. Expanding W_i by the homogeneity of R_e
is precisely (5). Every resulting cofactor has the stated weight.
No root selection, reducedness, or localization was used. QED (b).

For the requested cubic, p<2d<=e makes the i=1 terms vanish. Thus

    C_e = b*[U_e]_(4d-2-e) + [U_e]_(6d-3-e).             (6)

This is an exact way to extract the requested weight-(6d-3) certificate
from bounded cofactors of I_d+(1-b). It is NOT the missing construction
of those U_e. Lemma 2 makes B_d/(b-1) a finite K_d[c]-module, so an exact
presentation over ONE polynomial parameter is sufficient for the unit
question. Neither that presentation nor a uniform unit witness is
asserted here.

Two distinct tropical pitfalls are relevant. A single arbitrary weight
with monomial initial ideal does NOT prove torus emptiness: x^p-1 has
initial monomial x^p at weight 1 but has the torus point x=1. After
normalizing b=1 one must not claim that the original positive grading is
the valuation of a solution. Moreover dense-torus emptiness misses zero
strata: (x) in K[x,z] has no point with x*z!=0, yet x=0,z=1 survives
off b=z=0. A correct tropical exclusion must preserve every coordinate
support stratum, or invert only b, and actually exclude every relevant
valuation. The elementary proof (a), not a quoted tropical theorem, is
the reason the weight specified in the packet gives no simplification.

The coefficient-shift alternative also does not supply a free symmetry:
q(y)=y^d obeys q'(0)=0, whereas q(y+h) has derivative d*h^(d-1) at zero.
Thus ordinary translation does not preserve this normalized parameter
space. No derivative of a row was silently adjoined to I_d.

## Controller computation request and prediction record

Do not repeat the announced j=6 membership computation. Besides its
requested exact cofactors, a useful output is the nonzero homogeneous
pieces at weights 4d-2-e and 6d-3-e of any bounded certificate (4).
Equation (6) converts them to the cubic module target with no minor
inversion. If the available certificate violates the bound on H, it
proves at most the larger power supplied by (5), not cubic membership.
The complete input system is exactly R5 (5)-(9), with b-1 adjoined;
B_d/(b-1) is finite over K_d[c] by Lemma 2. A direct b^3 witness from the
rank-two module is equally acceptable and needs no dehomogenization.

All executed numerical/symbolic predictions matched. The natural-weight
simplification did not materialize: Lemma 3(a) proves it is an identity
operation. This is an obstruction to that shortcut, not to Res_j or to
other tropical weights with a justified valuation argument. The
construction recurrence in coefficient index r is not by itself a
transfer of tail cofactors between degrees d and d+1; no such transfer
has been obtained here. No rational Groebner bases or heavy CAS ran.

## First gap

An all-d identity b^N=sum H_e R_e (or its rank-two module counterpart)
is not proved. Lemma 1 concerns the already b=0 central fibre, not the
b!=0 locus. Lemma 2 proves finite generation over the source parameters, but its
hostile algebra shows exactly why this does not give b^3, or any power
of b, in I_d. Lemma 3 supplies an exact certificate extractor, not its
input. The first unsupported implication is from the actual descending
recursion to the existence, for every d, of cofactors in (4) of the
required weight (or directly of the rank-two module witness).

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

Checker final tier: exact central-fibre and grading oracles, power-certificate
extraction with synthetic identities and deliberately invalid shortcuts.
These controls do not assert a uniform GGV power certificate.
