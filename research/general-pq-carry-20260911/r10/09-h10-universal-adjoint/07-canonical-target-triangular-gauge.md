# Canonical target-triangular gauge for the complete polynomial kernel

2026-09-15. GPT-5.6 Sol. **AUTHOR PROOF relative to the quoted-checked
Cheng--McKay--Wang centralizer theorem used by R10-04. Independent review
pending.** Universal H10 is not promoted by this note.

Decision: FOLLOW THROUGH by quotienting the TRUE polynomial homogeneous
kernel by an actual target automorphism, rather than by formal endpoint
modes. The source pair remains a polynomial pair and all H6/H9 boundary
data used below are preserved.

## 1. Scope

Let P,Q in C[x,y] be an actual nonzero-source Keller pair in the prepared
H6 source rectangles

    supp P subset [0,mU] x [0,mV],
    supp Q subset [0,nU] x [0,nV],

with 1<m<n coprime and U,V>0. Retain the complete H6 strict upper
successor, highest-y row, starting common-power face and the exact source
coefficient equations. Put

    d=floor(n/m).

R10-04 note 05 quotes and checks Cheng--McKay--Wang in precisely the needed
form:

    J(P,H)=0 and J(P,Q) in C^*  =>  H in C[P].             (CMW)

This note does not reprove CMW.

## 2. A unit triangular coordinate system on C[P] inside the Q rectangle

For k=0,...,d let

    v_k=(kmU,kmV).

The coefficient of x^(mU)y^(mV) in P is a prescribed unit tau. Hence

    [x^(kmU)y^(kmV)] P^k=tau^k in C^*.

Order k from d down to zero. The coefficient matrix

    C_{k,l}=[x^(kmU)y^(kmV)]P^l, 0<=k,l<=d,

has C_{k,l}=0 whenever k>l: P^l has total degree at most
l*m*(U+V), whereas v_k has total degree k*m*(U+V). Its diagonal is
1,tau,...,tau^d. Thus C is upper triangular with unit determinant.

Consequently for every Q there is a UNIQUE polynomial

    p_Q(T)=sum_(k=0)^d c_k T^k                               (1)

such that

    Q^can=Q-p_Q(P)                                           (2)

satisfies the d+1 gauge equations

    [x^(kmU)y^(kmV)]Q^can=0, 0<=k<=d.                      (3)

The coefficients c_k are obtained by downward unit-pivot elimination;
no root, discriminant, coefficient fraction field or nonconstant minor is
inverted.

## 3. The gauge is an actual target automorphism

The map on target coordinates

    (r,s) -> (r,s-p_Q(r))                                  (4)

is a polynomial automorphism with inverse (r,s)->(r,s+p_Q(r)). Therefore

    J(P,Q^can)=J(P,Q)=kappa,                               (5)

and polynomial invertibility/noninvertibility of the pair is preserved in
both directions.

This is NOT subtraction of a formal fractional power or an endpoint germ.
It is a legal global polynomial target operation on the same source plane.

## 4. Prepared H6/H9 structural data are unchanged

For every k<=d one has km<n. Every monomial of P^k lies in

    [0,kmU] x [0,kmV],

which is strictly inside the n-scaled Q rectangle at its top/right
boundaries. Hence (2) does not change Q's x-degree nU, y-degree nV or its
corner coefficient at (nU,nV).

More generally, every homogeneous linear source-support inequality used by
H6 has the form

    L(i,j)<=m*c                                           (6)

on P and L(i,j)<=n*c on Q, with the strict boundary data carried at the
n-scaled face. Minkowski addition gives L<=km*c on P^k. Since km<n,
P^k lies strictly below every positive-c boundary on which Q has its
prescribed n-scaled face. In particular:

* the strict upper successor of Q is unchanged;
* the complete highest-y row tau_n*x^(nU) is unchanged;
* a starting face in_(rho,-h)Q=a_n R^n is unchanged, because
  in_(rho,-h)P^k has weight kmW<nW;
* every source coefficient required to vanish outside the allowed Q
  rectangle/strip remains zero.

Internal coefficients not prescribed by support/face equations are merely
changed by the legal target normalization. No claim is made that an
arbitrary additional ad-hoc interior coefficient mark would be invariant.
The complete original pair is recovered by (4), so any such separately
retained mark can instead be transported exactly if a consumer needs it.

Thus the universal H6/H9 structural class is stable under (4). If a
particular worker packet freezes numerical coordinates after preparation,
perform this target normalization BEFORE freezing that packet, or transport
its literal coefficient marks by the inverse (4).

## 5. The normalized homogeneous kernel is zero

Let M_n be the full Q rectangle module and impose (3). Suppose H in M_n
satisfies

    J(P,H)=0                                             (7)

and all gauge equations (3). Since an actual Keller mate Q exists at this
fibre, CMW applies and H=p(P). The x-degree bound gives deg p<=d: the term
P^r has exact x-degree rmU, so a term r>d would exceed nU and cannot be
cancelled by lower powers. But the coefficient matrix C above is invertible,
so (3) forces every coefficient of p to vanish. Therefore

    H=0.                                                  (8)

**Theorem 1 (canonical injective slice).** On every complex nonzero-source
Keller fibre, the complete Jacobian map restricted to the gauge slice (3)
is injective. Equivalently, if two gauge-normalized polynomial mates of the
same P have the same kappa, they are equal.

This is stronger than a generic-rank statement and has no root-separation
hypothesis. It is a field-fibre theorem at the CMW scope. R10-04 note 05
supplies the corresponding split-module/minor-cover semantics when
nonreduced coefficient rings are retained.

## 6. Dual consequence

Let

    D_P^can : M_n^can -> J_target                            (9)

be the complete coefficient Jacobian matrix after adding the d+1 unit
pivots (3), and retain every other source mark as affine rows. Theorem 1
says that every actual Keller fibre has

    rank D_P^can=dim M_n^can.                              (10)

Hence all remaining linear compatibility is COKERNEL data; there are no
hidden polynomial homogeneous columns left. In particular any endpoint or
source functional which vanishes on the image of (9) cannot later be
cancelled by an untracked polynomial composition mode.

This sharpens the interpretation of notes 01 and 04:

* the bottom cochain of note 06 is still only the first source row and
  cancels tautologically;
* formal complete powers appearing in an endpoint projection are an
  enlarged nuisance space, not additional global polynomial kernel modes;
* once a source class is shown nonzero in coker(D_P^can) on an H9 stratum,
  CMW guarantees that no later global polynomial homogeneous correction can
  repair it.

What is NOT proved here is that the constant source is outside the image of
(9). Actual polynomial automorphisms show that injectivity alone cannot say
that for arbitrary P. The remaining H10 input must use the H9 restriction
on P (or its exact contact/collapse data) to construct a nonzero cokernel
coordinate.

## 7. Exact frontier

The universal adjoint problem is now equivalent, on the normalized target
gauge, to constructing a row covector lambda with

    lambda D_P^can=0,
    lambda(b_marks)=0,
    lambda(source)=c*kappa, c in C^*.                     (11)

There is no residual C[P] ambiguity in (11). The finite cofactor atlas of
note 02 gives every such fibrewise covector once source nonmembership is
known; notes 04--05 give coefficient-independent unit blocks before it.
The remaining mathematical obligation is therefore the H9-specific source
nonmembership itself, not another homogeneous-kernel classification.
