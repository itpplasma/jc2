# R8-2: maximal rank of the actual corrected GGV residual rows

**Hypotheses and status.** Characteristic zero; d >= 4; the exact residual
presentation of `r5-resj-miner-astra-20260914.md`, Sections 1-3; both leading
roots and every free-coordinate zero stratum, including c = 0 and c != 0.
The statements below that assume CI_d explicitly say so. New results are
AUTHOR PROOF, not independently reviewed. The actual all-d MR assertion
remains OPEN in this delivery. The actual d4 every-weight assertion is
proved in the companion certificate, not extrapolated to larger d.

Base: main `5d318ba7f4a2e9122596464bc1573449ae78a9a3`.
Branch: `worker/r8-maximal-rank-gpt-6-astra-pro-20260916`.
Later main `4a98d94ac3fbdbed7f4b4995c687e3870386e9bc` was checked, including
its review `controller-uniform/reviews/r7-resj-structure-lanes-opus.md`.
That review confirms the inherited R7 formal results at their stated
scope; it does not review the new R8 results. The R8 CI lane and the R7
finite-colength/global-connection lanes are not being duplicated.

TERMINAL CLAIM: assuming CI_d, every multiplication by R_k on the
successive quotient, 3d-1 <= k <= 4d-4, has maximal rank in every weight.
ESTABLISHED: the full descending presentation, including all origin rows;
the conditional duality theorem below; actual MR_4; the weighted
first-defect theorem; the precise finite rank contract in Section 3.
FIRST GAP: nonvanishing of the actual residual multiplication minors
uniformly in d; no generic-coefficient assumption is available.
FALSIFIER: one actual rank smaller than the minimum of the two graded
component dimensions, at either leading root.
FORBIDDEN INFERENCES: CI => Lefschetz; final Hilbert function => all
intermediate ranks; finite ranks => all d; positive Euler coefficients
=> vanishing of homology without an actual initial Hilbert match.
CHECK: `check_r8_maximal_rank.py`, 39 PASS, about 0.3 seconds. It constructs
the original polynomial E before extracting the rows; no rational
Groebner basis, repository import, or free-coordinate localization.

## 1. The precise CI consequence and first-row duality window

Write R = K[q_1,...,q_(d-2),c], with weights 1,...,d-2,d, and
J = (R_(2d),...,R_(3d-2)). Assume these d-1 rows form a regular sequence.
Then A = R/J is a zero-dimensional graded complete intersection. In
particular CI_d ALONE implies V(I_d) = {0}, since J is contained in I_d.
MR_d is a stronger Hilbert-function conclusion, not a second condition
needed for that implication.

The Koszul resolution gives

    H_A(t) = product_(e=2d)^(3d-2)(1-t^e)
             / ((1-t^d) product_(r=1)^(d-2)(1-t^r)).       (1)

The dual Koszul resolution identifies the canonical module with A shifted
by

    T = sum_(e=2d)^(3d-2) e - d - sum_(r=1)^(d-2) r
      = d(2d-3).                                        (2)

Equivalently A_T is one-dimensional, A_(>T) = 0, and multiplication into
A_T gives perfect pairings A_i x A_(T-i) -> A_T. Its length is

    length(A) = (3d-2)! / ((2d-1)! d (d-2)!).             (3)

These statements hold separately at BOTH roots; when the coefficient
algebra splits they are statements on both factors, not on just one.

**Theorem 1 (AUTHOR PROOF; conditional on CI_d).** Let f = R_(3d-1),
k = 3d-1, and M_i: A_i -> A_(i+k) be multiplication by f. Then

    rank M_i = rank M_(T-k-i).                            (4)

Consequently maximal rank for this first additional row need only be
proved in weights 0 <= i <= d(d-3). Negative components and targets
above T are automatic. This is a finite window for each d, NOT a
uniform nonvanishing theorem.

Proof. For a in A_i and b in A_(T-k-i), associativity gives
<a f,b> = <a,f b>. The two perfect pairings identify the two matrices
with transposes. Thus their ranks agree; their source and target
dimensions are interchanged. Since T-k = 2d(d-3)+1 is odd, every
nontrivial pair of indices has exactly one member at most d(d-3).
This proves (4) and the window assertion. No parameter is divided out.

**Lemma 2 (AUTHOR PROOF; exact, additional hypotheses).** Put h=d(d-3).
Suppose q_1^(h-i): A_i -> A_h is injective for 0 <= i <= h, and
M_h: A_h -> A_(h+k) is injective. Then all M_i, i <= h, are injective.
If also dim A_i <= dim A_(i+k) throughout that window, M_i has maximal
rank in EVERY weight.

Proof. If af=0, then (q_1^(h-i)a)f=0; injectivity of M_h and of the
specified power of q_1 gives a=0. Apply Theorem 1 for the other half.
The q_1 hypotheses are not consequences of CI_d and must not be dropped.

For d=4, h=4 and there are no relations below weight 8. Hence the q_1
hypotheses in Lemma 2 hold without an additional computation. Formula
(1) gives dim A_4 = dim A_15 = 4; the entire first-row maximal-rank
claim reduces to ONE actual 4-by-4 quotient determinant. This is not
an extrapolation to d >= 5, where the central weight reaches the first
relation degree.

## 2. Actual results and the distinction between the two Hilbert targets

`r8-maximal-rank-d4-certificate-20260916.md` proves both actual d4 row
maps have maximal rank in EVERY weight. Two specified nonzero original
Macaulay minors certify the maps; exact field conjugacy covers both
roots. The length sequence is

    90 --R_11--> 70 --R_12--> 66,
    66 = 90 - 20 - 4 = 90 - 24.                          (5)

The R7 Hilbert-Betti note excludes Gorenstein and level structures for
the FULL quotient already at d=4. It does not exclude the perfect
pairing of the INITIAL complete intersection used above. The R7
apolarity transfer theorem gives a two-component description over
K[q] after the monic quadratic row; it does not say that the full
inverse module has two generators. Neither statement by itself proves
any of the multiplication minors in Theorem 1 nonzero. The current
main review, item 15, explicitly distinguishes the final d4 Hilbert
match from the stepwise assertion proved here.

`r8-weighted-first-defect-20260916.md` proves an all-weighted transfer
without CI: a match with the RAW Euler series in every weight through
D is equivalent to vanishing of every prefix kernel in TARGET weights
through D, and to vanishing of all positive Koszul homologies there.
It uses the first nonzero kernel weight, not positivity of an entire
alternating Euler correction. It gives no previously unknown Hilbert
match and makes no characteristic-zero inference from a modular match.

`r8-froberg-does-not-imply-stepwise-mr-20260916.md` proves that the
advertised reverse implication from the FINAL Hilbert series to
all-weight stepwise MR is false for general weighted presentations,
even with CI and exactly the d4 degrees and weights. Its five forms
are c^2, u^9, v^5, c*u*(u^2+v)^3, u^4*v^4+c*u^8. The final length and
Hilbert function equal (5), but the intermediate lengths are 90,72,66
and the degree-11 map from weight 4 to weight 15 has rank 3 rather
than 4. These forms are NOT the GGV rows. The actual MR conjecture
is not refuted; an additional actual-row argument is required for
that reverse implication.

## 3. Exact finite rank contract for the controller

This section is AUTHOR PROOF of a finite equivalence conditional on
CI_d, NOT a decision or a uniform-rank certificate.

Put w=(1,...,d-2,d), and M_t={a in N^(d-1): w.a=t}, ordered
lexicographically increasingly; N_t=|M_t|, with N_t=0 for t<0.
For 2d <= k <= 4d-4 let B_(k,t) have columns M_t and rows

    (e,a), 2d <= e <= k, a in M_(t-e),

ordered first by e and then by a. Its entry in column v is the
coefficient of q^v in q^a R_e. The R_e are EXACTLY the polynomials
constructed from the original E, not generic forms of the same
weights. Let r_(k,t)=rank B_(k,t); empty matrices have rank zero.
Then

    dim A_(k-1),t = N_t-r_(k-1,t),
    rank(multiply R_k in target weight t)
      = r_(k,t)-r_(k-1,t).                               (6)

Consequently MR in this target weight is exactly

    r_(k,t) = r_(k-1,t)
       + min(N_(t-k)-r_(k-1,t-k), N_t-r_(k-1,t)).         (7)

Proof. The new ideal component modulo the old one is the image of
multiplication by R_k from the preceding quotient. Its dimension is
the difference of the two ideal-component ranks. This proves (6),
and maximal rank is by definition the minimum in (7).

Under CI_d it suffices to enforce (7) for

    3d-1 <= k <= 4d-4,     k <= t <= T=d(2d-3).          (8)

Targets below k have zero source, while targets above T vanish in
EVERY later quotient, since each is a quotient of the initial CI.
For the first row Theorem 1 cuts the source-weight interval in half.
No truncation of E is involved: (8) bounds weights of multiplication
maps AFTER all residual generators have already been defined.

This is an exact finite linear-algebra input for each d. In particular,
for a prescribed expected rank r, rank >=r means some specified
r-by-r minor is nonzero; rank <=r means every (r+1)-minor is zero.
No modular rank deficiency proves the latter in characteristic zero.
For fixed d the coefficients are taken in the complete leading algebra

    Q[lambda]/((6-8d)lambda^2-3lambda+3/8).

At d=4 the two embeddings are conjugate in a field. At split degrees
such as d=12, both rational factors must be checked independently;
the d4 conjugacy argument cannot be reused there. The reviewed R5
unit-pivot theorem permits all the coefficient constructions at both
roots without dividing by any free coordinate.

## 4. Cutoff and induction shortcuts that do not supply (7)

An element of I_d in EACH large weight does not show that the entire
component in that weight is in I_d. For example (x) in K[x,z] with
weights (1,4) contains x^t for every t>=1, but z^n survives for every
n. Conversely, proving that ALL components vanish above a proposed
cutoff does not establish their dimensions below that cutoff.

Even cutoff plus a Froberg lower bound is insufficient for equality.
In K[x,y,z] of standard weights take five quadrics

    x^2, y^2, z^2, xy, xy+x^2.

Their quotient has Hilbert function (1,3,2), while the five-quadric
Froberg truncation is (1,3,1). Both vanish above degree 2. The first
three form a CI. The last generator being redundant is precisely
information a cutoff assertion fails to detect. The checker counts
the monomials directly, without a Groebner calculation.

A one-weight zero is also not a cutoff in a weighted ring: K[x,z]/(x)
with weights (1,4) has zero weight 1 but nonzero weight 4. The d4 CI
certificate uses a FULL consecutive window of length max(w)=4; its
monomial-factor induction is stated explicitly in that note.

The naive degree induction q_(d+1)=y*q_d, A_(d+1)=y^2*A_d is REFUTED:
q_(d+1)'(0)=c violates the marked linear-coefficient condition for
c!=0. Even on c=0, it preserves lambda while changing its required
leading equation by

    f_(d+1)(lambda)-f_d(lambda) = -8 lambda^2 != 0.        (9)

Here lambda!=0 follows from the nonzero constant term 3/8 of f_d.
Thus this proposed induction is not a map of the exact systems at
either root or across both mu_3 strata. Formula (9) is checked
symbolically in d. It does not rule out other, nontrivial inductions.

## 5. Lower-bound source audit and hostile controls

The weighted first-defect theorem proves a LEXICOGRAPHIC lower bound.
It does not prove an unconditional COEFFICIENTWISE weighted bound.
R. Froberg, "An inequality for Hilbert series of graded algebras",
Mathematica Scandinavica 56 (1985), 117-144, DOI
10.7146/math.scand.a-12092, is not a citation for the stronger assertion
as stated: page 118 fixes the usual grading and distinguishes the two
orders, the main theorem on page 120 uses the lexicographic order,
and the note on page 123 explicitly distinguishes this conclusion
from the coefficientwise inequality. These pages were checked in
the original PDF. This audit does not assert that no stronger theorem
exists elsewhere; it prevents silently importing a stronger result
from this particular source.

The original E checker retains EVERY residual row and verifies all
higher and origin coefficients separately. The completion f+alpha*w,
Max finite-row, and (32,48) near-Keller controls are upstream of the
reviewed GGV dictionary: no new Laurent descent, pair coverage,
leading-form perfect-power, or finite plane-row truncation is asserted
here. Their scope is checked against AGENTS and the current R7 review's
CONTROLS section; their full plane-pair coefficient arrays are not
claimed to have been replayed by this checker.

The checker DOES directly compute the Jacobians of the requested
triangular automorphisms, the Jacobian-zero composition control and
Abhyankar's C=x^2*y*(y+1)^3, D=x*y*(y+1), obtaining J(C,D)=C rather
than a nonzero constant. It also directly verifies the exceptional
d=3, lambda=-1/4, q=y^3+c, A=-q^2/4 family against the original E.
That family survives; no all-d argument in this delivery erases it.

FIRST GAP remains (7) uniformly in d. Neither the exact d4 determinants,
the first-defect transfer, the counterexamples to formal shortcuts,
nor the finite matrix specification proves this missing uniform
nonvanishing statement.
