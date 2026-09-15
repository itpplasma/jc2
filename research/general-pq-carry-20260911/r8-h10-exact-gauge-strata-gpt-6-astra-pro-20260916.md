# R8-6: exact gauge kernels and the obstruction to one global pivot

**AUTHOR PROOF; independent review pending.** Over C fix c != 0 and a
monic degree-six H with ord_0 H=1, and impose the full descended H5
marks of r8-h10-marked-composition-gpt-6-astra-pro-20260916.md (M).
Let 1<m<n be coprime. Every coefficient stratum is retained. The matrix
below is the COMPLETE G-to-Jacobian matrix, or the reviewed equivalent
full two-window matrix, never a selected high-row block. No source is
assumed for Theorems 2--3. Terminal A/B emptiness remains OPEN.

## Working packet

TERMINAL CLAIM: exclude every sourced A/B point of R6 system (18).
ESTABLISHED HERE: the kernel dimension on EVERY composition stratum;
the exact rank-drop locus; a proof that no one maximal pivot covers even
the non-composite marked F-space. M Theorem 1 is the new input.
FIRST GAP: exclusion on the non-composite source-compatible locus.
FALSIFIER: a missing commuting polynomial, lost face/zero stratum, or
an everywhere nonzero maximal minor on that non-composite space.
FORBIDDEN: injectivity implies source inconsistency; the no-global-pivot
result implies that no source-obstruction certificate can ever exist.
CHECK: check_r8_h10_gauge_ranks.py, plus M's marked-face checker.

Read R7 r7-h10-source-rank-gpt-6-astra-pro-20260915.md, Theorems 6--7,
and r7-h10-explicit-family-systems-gpt-6-astra-pro-20260915.md, Lemma 4.
Their centralizer/source-uniqueness results are not reproved as new work.
The classical input is Arzhantsev--Petravchuk, Closed and Irreducible
Polynomials in Several Variables, arXiv:math/0608157v2, section 2,
Theorem 1 and Lemmas 4--5: every polynomial has a non-composite generative
polynomial W, and the polynomial centralizer of A(W) is C[W]. This is
independent of the Jacobian conjecture. The paper's official arXiv HTML
was checked; no unpublished classification is substituted for this input.

## 1. The exact kernel on every generative stratum

Let V_n be the vector space of differences of allowed size-n G's at
fixed H,c. Its dimension is N_n=(69n^2-13n)/2. Put q=floor((n-1)/m).
Let V_n^0 impose the R7 gauge rows

    [x^(18jm)y^(30jm)] U=0, j=0,...,q.                  (1)

This is a fixed vector space, not an F-dependent choice of pivots.
Its dimension is N_n-q-1. Let M_F be the matrix of J(F,-) on V_n^0,
with the whole polynomial target or both complete endpoint windows.

**Theorem 2 (exact generative-stratum ranks).** Write F=A(W), where W is
non-composite and A has degree d. M Theorem 1 gives d|m and, after the
specified affine normalization, W in S_r(H,c), r=m/d. Then

    ker(J(F,-)|V_n) = span{1,W,...,W^jmax},
    jmax=floor((n-1)/r),
    dim ker M_F = jmax-q
                = floor(d(n-1)/m)-floor((n-1)/m),        (2)
    rank M_F = N_n-jmax-1.                              (3)

For d>1, the constant source column e is outside im M_F, and hence

    rank [M_F|-e] = N_n-jmax.                            (4)

*Proof.* The centralizer input puts every kernel element in C[W].
If a polynomial in W has degree j, its highest toric t-degree is
exactly 6rj. Membership in V_n requires this degree strictly below 6n:
a nonzero size-n outer face is forbidden in the difference space.
Thus j<=jmax. Conversely every such power has the required support and
zero changes to BOTH outer faces and to the finite H^n face, by M
Theorem 1 and the strict inequalities rj<n. This proves the first line.

The gauge functionals (1) have rank q+1 on this kernel. Indeed its
subspace span{1,F,...,F^q} has a unit-triangular evaluation matrix:
F is monic at the shared vertex and lower powers have smaller maximum
x degree. This is the R7 gauge argument, with no variable denominator.
Taking its kernel proves (2), and rank-nullity gives (3).

For d>1, every J(F,U) is divisible by the nonconstant polynomial A'(W),
so it cannot equal the constant 1. This proves (4), not a hypothesis
that any selected-row rank has the same value. QED.

For d=1, (2) gives ker M_F=0, recovering the R7 non-composite theorem.
For a source-compatible F, R7 Theorem 7 further gives full column rank
of [M_F|-e]; that statement is not asserted for arbitrary d=1 points.

On A and B the kernel defect in (2) specializes uniformly to

    A, n=4m-1:
      d<m: 4d-4;             d=m: 4m-5;
    B, 2n=5m-1, m odd:
      d<m: (5d-5)/2;         d=m: (5m-7)/2.               (5)

Here d ranges over ALL positive divisors of m, including 1. In A,
write r=m/d: jmax=4d-ceil(2/r), which is 4d-1 for r>=2 and 4d-2 for
r=1. In B, r,d are odd and jmax=floor(5d/2-3/(2r)); it is
(5d-1)/2 for r>=3 and (5d-3)/2 for r=1. Subtract q=3 or q=2.
These elementary identities prove (5) for every m, not by a scan.

At (2,7), respectively (3,7), a composite F necessarily has d=m.
The complete post-gauge G spaces have dimensions 1641, respectively
1642; their kernel dimensions are 3 and 4. Both matrices have rank
1638 and acquire rank 1639 on adding the source column. No thousand-
column matrix was computed to obtain these exact ranks: (2)--(4) prove
them, and the checker audits the actual marked gauge and row counts.

## 2. The rank-drop locus has high codimension

Let C_m denote the set of composite polynomials in S_m(H,c).

**Theorem 3.** C_m is nonempty and Zariski closed. It is exactly the
common zero set of the maximal-column minors of M_F. Its codimension
in the affine space S_m(H,c) is at least 96. More precisely,

    dim C_m <= max_(d|m,d>1) {N_(m/d)+d-1}.              (6)

*Proof.* Non-composite points have ker M_F=0 by Theorem 2. At a
composite point d>1, jmax>q because r=m/d<m and n>m: writing
n-1=mq+s, 0<=s<m, gives jmax>=dq>q. Thus maximal-column rank drops
exactly on C_m. Entries of M_F are polynomial (indeed linear) in the
fixed affine F coordinates; (1) and the G direction space are fixed.
This proves closedness by the maximal minors.

For every d|m, d>1, the polynomial map

    S_(m/d)(H,c) x A^(d-1) -> S_m(H,c),
    (W,a_0,...,a_(d-2)) -> W^d+sum_(j=0)^(d-2) a_j W^j  (7)

has image in C_m, and M Theorem 1 says the finite union of these
images covers C_m. The dimension of each image is at most its domain
dimension, proving (6). Nonemptiness follows by taking V in S_1(H,c)
and F=V^m. Such V exist from the exact R6 row parametrization; the two
D=0 rows impose no conflicting face equations.

For m=dr, the difference between N_m and the corresponding domain
dimension in (7) is exactly

    (d-1) * [ r*(69*(d+1)*r-13)-2 ] / 2 >= 96.          (8)

The inequality uses r>=1,d>=2; there is no rounding inside the brackets.
Taking the maximum of finitely many image dimensions completes the proof.
QED. At m=2 and 3, (6) gives codimension bounds 96 and 261 respectively.

## 3. No single maximal G pivot covers the non-composite space

**Corollary 4 (a failed determinant mechanism, proved).** Fix m,n,H,c
as above. No single maximal-column minor Delta(F) of M_F is nonzero at
every non-composite F in S_m(H,c). In particular a nonzero such minor
cannot be a function of m alone throughout the marked coefficient space.

*Proof.* An identically zero minor is useless. Any other maximal minor
vanishes on the nonempty C_m, so it is a nonconstant polynomial in an
affine space. Its zero set has a component of codimension one, whereas
C_m has codimension at least 96. Hence Delta vanishes at a point
outside C_m. Theorem 2 says M_F still has full column rank at that
point, so another maximal minor is nonzero there. QED.

This strengthens the caution supplied by zero-source compositions:
even AFTER excluding all composite F, one fixed pivot still cannot
cover the entire remaining F-space. One must retain a cover by minors,
work intrinsically with the cokernel, or prove additional constraints
that put the ACTUAL source-compatible locus in a specific chart.

It does NOT follow that every minor vanishes at a source-compatible
point. Nor does it rule out a future source-obstruction determinant
after using further compatibility equations. The corollary concerns
the specified original complete G matrix over the marked F-space.

## Checks and controls

Run check_r8_h10_gauge_ranks.py alongside M's checker. Result: 634 PASS
in 1.262 s. Actual expanded S_1 polynomials and their powers supply the
calibration gauge matrices, simultaneously over both A roots. The full
N_n is counted from every R6 row and its independent face entries.
Direct plane differentiation checks non-power compositions and the
nonunit source factor. Integer scans audit (5),(8), not their proofs.

The first implementation redundantly multiplied dense bivariate powers
and exceeded its cap; expanding the univariate A(T)^j first avoided that
cost. A subsequent test detected premature integer division in (8) at
odd factors; moving division after multiplication repaired the checker.
The rational identity (8) and all mathematical predictions are unchanged.
No large-matrix rank, Groebner basis, independent review or full gate is
claimed. The classical centralizer theorem, not numerical evidence,
supplies the load-bearing upper bound on the kernel.

Every zero stratum and the whole G-block remain. Compositions have
zero-source mates with the marked faces, so an unconditional pivot must
handle them rather than silently invert kappa. Triangular automorphisms
with J=1 are not excluded: they have different marked parameter spaces.
Abhyankar and near-Keller/finite-row/completion controls do not satisfy
an assumed J=constant here, since no such assumption is used in
Theorems 2--3. A truncated source matrix would invalidate the centralizer
identification and is expressly outside the theorem. M's direct hostile
controls are inherited, with no claim to rerun the omitted legacy files.

## First gap

For non-composite F, prove that the full affine face forcing and nonzero
source are incompatible with im M_F, uniformly on A and B. The precise
unresolved equation is the R7 system M_F*g=kappa*e-v(F), with both faces,
all windows, all coefficients and saturation. The new rank-stratum
classification and no-global-pivot theorem do not decide that equation.
