# R8-2: maximal rank of the actual corrected GGV residual rows

**Hypotheses and status.** Characteristic zero; d >= 4; the exact residual
presentation of `r5-resj-miner-astra-20260914.md`, Sections 1-3; both leading
roots and every free-coordinate zero stratum, including c = 0 and c != 0.
The statements below that assume CI_d explicitly say so. New results are
AUTHOR PROOF, not independently reviewed. No all-d maximal-rank assertion
is made without its nonvanishing argument.

Base: main `5d318ba7f4a2e9122596464bc1573449ae78a9a3`.
Branch: `worker/r8-maximal-rank-gpt-6-astra-pro-20260916`.
The R8 CI lane and the R7 finite-colength/global-connection lanes are not
being duplicated. The R7 Hilbert-Betti and apolarity notes are cited at
AUTHOR PROOF scope; the R6 origin-support review is an inherited reviewed
input, not a review of this note.

TERMINAL CLAIM: assuming CI_d, every multiplication by R_k on the
successive quotient, 3d-1 <= k <= 4d-4, has maximal rank in every weight.
ESTABLISHED: the full descending presentation, including all origin rows;
the conditional duality theorem below.
FIRST GAP: nonvanishing of the actual residual multiplication minors
uniformly in d; no generic-coefficient assumption is available.
FALSIFIER: one actual rank smaller than the minimum of the two graded
component dimensions, at either leading root.
FORBIDDEN INFERENCES: generic complete intersection => Lefschetz; final
Hilbert function => all intermediate ranks without proof; finite ranks
=> all d; positive Koszul Euler coefficients => vanishing of homology.
CHECK: an independent checker will construct the original polynomial E
before extracting the rows; no rational Groebner basis is needed.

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

## 2. Scope of the previously known information

The R7 Hilbert-Betti note excludes Gorenstein and level structures for
the FULL quotient already at d=4. It does not exclude the perfect
pairing of the INITIAL complete intersection used above. The R7
apolarity transfer theorem gives a two-component description over
K[q] after the monic quadratic row; it does not say that the full
inverse module has two generators. Neither statement by itself proves
any of the multiplication minors in Theorem 1 nonzero.

The reviewed R6 origin-support note, Section 4 and review item 9, gives
the Koszul Euler identity. Its alternating homology correction must be
retained. In particular positive truncation cannot be substituted for
actual graded ranks merely by writing down that Euler identity.
