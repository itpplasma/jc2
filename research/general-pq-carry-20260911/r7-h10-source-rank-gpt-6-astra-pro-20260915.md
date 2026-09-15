# R7-5: the complete sourced system has no post-gauge rank-drop solution

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, at the conditional
H5 embedding; terminal H10 OPEN.** All polynomial rings are over C.
Read with r7-h10-explicit-family-systems-gpt-6-astra-pro-20260915.md (S),
and the R6 independent review cited in the normalized-families note.
The matrices below encode the COMPLETE Jacobian, or a proved equivalent
window system with polynomial descent and every mark retained. The result
does NOT apply to arbitrary selected rows or independent endpoint germs.

## 1. Standard centralizer input, explicitly attributed

A non-composite polynomial F is one not expressible as A(W) with
A in C[T], W in C[x,y], deg A>1. The standard characteristic-zero fact is

    F non-composite and J(F,H)=0 => H in C[F].              (1)

Source: I. V. Arzhantsev and A. P. Petravchuk, Closed and Irreducible
Polynomials in Several Variables, arXiv:math/0608157v2, section 2,
Theorem 1 and Lemmas 4--5. The official arXiv HTML was read directly.
Lemma 4 gives algebraic dependence from the zero Jacobian; Lemma 5 puts
F,H in C[W] for one closed polynomial W. Non-compositeness makes F linear
in W, proving (1). Constant H is included separately. This standard
input is not claimed as new work and does not assume the Jacobian
conjecture, properness, or polynomial inversion.

**Lemma 5 (AUTHOR PROOF).** A polynomial F admitting any polynomial G
with J(F,G)=kappa!=0 is non-composite.

Proof. If F=A(W), deg A>1, then
J(F,G)=A'(W)J(W,G). Characteristic zero makes A'(W) a nonconstant
polynomial, a nonunit of C[x,y]. It cannot divide a nonzero constant.
This covers all repeated-root and coefficient-zero specializations. QED.

## 2. Exact kernel of the marked linear G problem

Fix a descended F with the size-m H5 support, both marked faces and
finite H^m. Fix the corresponding size-n face data. Let V_n be the
linear space of differences of two allowed G's: the same support,
zero changes on both outer faces and zero change of the finite H^n.
Let V_n^0 additionally impose the homogeneous gauge rows S(10).
Put q=floor((n-1)/m), with 1<m<n coprime.

**Theorem 6 (AUTHOR PROOF).** If F is non-composite, then

    ker(J(F,-):V_n -> C[x,y])=span{1,F,...,F^q};
    ker(J(F,-):V_n^0 -> C[x,y])=0.                        (2)

Proof. By (1) every commuting polynomial is P(F). If deg P=j, its
highest toric t-degree is exactly 6mj, since F has leading coefficient
R(u)^m!=0 and lower powers cannot cancel that term. Membership in V_n
requires this degree to be strictly less than 6n. Thus j<=q.
Conversely every F^j with j<=q is in V_n by S Lemma 4, including its
finite Newton condition and both outer faces. That lemma's unit-triangular
gauge kills their span exactly, including the constant. QED.

Let M be the full coefficient matrix of J(F,-) on V_n^0. In S(11),
which fixes the marked affine part of G separately, M is precisely the
linear part in the remaining G variables. Equations (1)--(2) show:

    the locus rank(M)<dim(V_n^0) has EMPTY intersection
    with the complete system J(F,G)=kappa, kappa!=0.       (3)

Indeed a source solution gives non-compositeness by Lemma 5 and then
injectivity by Theorem 6. This is a geometric all-stratum proof of (3),
not a modular rank sample and not a bounded-power ideal certificate.

## 3. The source column is also independent at every possible solution

Let e be the coefficient vector of the constant polynomial 1 in the
complete Jacobian system (or its two signed window copies). The
augmented linear matrix for unknowns (g,kappa) is [M|-e].

**Theorem 7 (AUTHOR PROOF).** At every F and fixed marked data admitting
an allowed G with J(F,G)=kappa!=0, the matrix [M|-e] has full column rank.
Consequently, for fixed F and face data, the gauged pair (G,kappa) is
unique whenever a nonzero-source solution exists.

Proof. A kernel vector gives an H in V_n^0 and scalar a with J(F,H)=a.
For a=0, Theorem 6 gives H=0. Suppose a!=0 and fix an allowed source
solution G with source kappa!=0. Then

    J(F,aG-kappa H)=0.

By Lemma 5 and (1), aG-kappa H=P(F). Because H has zero top face,
aG-kappa H has toric degree exactly 6n with nonzero leading coefficient
aR(u)^n. But a nonconstant P(F) has degree 6m*deg P. Hence m divides n,
contradicting coprimality and m>1. Thus a=0 and H=0. This proves full
column rank. The difference of two solutions of the same affine linear
system is such a kernel vector, proving uniqueness. QED.

An equivalent direct uniqueness proof uses
J(F,kappa_2 G_1-kappa_1 G_2)=0. If the sources differ, the same top-degree
contradiction applies. If they agree, S's gauge removes the commuting
difference. Thus source normalization is not a hidden free parameter
once F and the two fixed G faces have been chosen.

## 4. Exact consequence for elimination, and what it does not prove

For a coefficient vector F admitting a source solution, there is at least
one maximal minor of [M|-e] that is nonzero. On its principal open set,
adjugate elimination reconstructs g and kappa rationally from F and the
fixed face data. All other rows remain compatibility equations in F.
The common zero locus of ALL maximal minors has no nonzero-source point
by Theorem 7. This allows a complete cover by maximal-minor charts,
without a separate sourced rank-drop branch for the FULL matrix.

However, the zero locus of ONE chosen maximal minor can contain points
where another maximal minor is nonzero. No single minor has been proved
nonzero on the entire sourced locus, and no minor has been shown to be
a nonzero function of (m,n) alone. Dividing by an arbitrarily selected
minor would still discard strata. The all-maximal-minor cover, or an
equivalent intrinsic elimination, remains necessary.

This strengthens S section 3's rank-stratum warning for the COMPLETE
matrix only. It does not justify discarding rank drops of a truncated
high-row block. The distinction is essential: the polynomial prefix
controls in the companion R7 note are actual descended pairs but have
nonconstant Jacobian. They do not meet Lemma 5's source hypothesis.

## First gap

Exclude the remaining full-column-rank source compatibility locus in F,
uniformly on the three labelled families, with both quadratic roots and
all zero coefficient strata. Theorems 6--7 give uniqueness and exclude
rank-drop source points; they do not show nonexistence. No family, fixed
calibration, atlas corner or unrestricted JC2 case is declared solved.

## Controls and validation

P9 of check_r7_h10_common_coefficients_gpt_6_astra_pro.py uses independently
built plane-Jacobian coefficient matrices. For F=x+y^4 the centralizer
kernel in degree<=5 is exactly span{1,F}, and the source is in the image
(via y), as a genuine automorphism requires. Prescribing an incompatible
higher face is not confused with source-image membership. For
F=(x+y^2+1)^2, an extra commuting polynomial occurs and every Jacobian
has the nonunit factor 2(x+y^2+1); the source vector is not in the image.
These controls distinguish the homogeneous kernel, the source column,
and the affine face forcing. They do not prove the general theorem:
the all-degree proof is (1)--(3) and the top-degree contradiction above.
No rational Groebner basis or large-system computation was run.
