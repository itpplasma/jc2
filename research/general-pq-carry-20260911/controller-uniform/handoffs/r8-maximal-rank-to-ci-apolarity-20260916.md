# Handoff: R8 MR to the CI, apolarity, and corrected-contract lanes

AUTHOR PROOF, not independently reviewed. Source branch:
`worker/r8-maximal-rank-gpt-6-astra-pro-20260916`.
Base main: 5d318ba7f4a2e9122596464bc1573449ae78a9a3.
The later main 4a98d94ac3fbdbed7f4b4995c687e3870386e9bc and its review
`controller-uniform/reviews/r7-resj-structure-lanes-opus.md` have been
read. That review confirms the inherited formal results at their scope;
it does NOT review any of the new R8 results below.

## Immediate contract correction

CI_d alone implies finite colength of the full ideal. MR_d is a strictly
stronger target. More importantly, CI plus the FINAL Froberg Hilbert
series does NOT, as a general algebraic implication, imply every-weight
maximal rank at EACH intermediate row, even with exactly the d4 weights
and generator degrees. The actual GGV MR conjecture is not refuted.

Committed at 6f2fde31040bc317a057763a38656ce08b1fa233:
`research/general-pq-carry-20260911/r8-froberg-does-not-imply-stepwise-mr-20260916.md`.
In K[u,v,c], weights (1,2,4), take the five forms

  c^2, u^9, v^5, c*u*(u^2+v)^3, u^4*v^4+c*u^8.

The initial three are CI. The length sequence is 90 -> 72 -> 66, and
the FINAL Hilbert function is EXACTLY the d4 Froberg truncation. But
the degree-11 multiplication in source weight 4 has rank 3 between
two four-dimensional spaces. The last generator repairs the excess
in weights 15 and 16. This is an algebraic hostile control, not a GGV
solution or a counterexample to B16. Any use of the advertised
'equivalently' must supply additional actual-row information.

## Uniform first-defect theorem

Committed at 6f16e690150319d0f342df1e01fecca87b5090df:
`research/general-pq-carry-20260911/r8-weighted-first-defect-20260916.md`.
For ANY positively weighted ring presentation by positive-degree forms,
put Z_i=(0:_(A_(i-1)) f_i)(-deg f_i). The exact identity is

  H_(A_m)-H_S product_i(1-t^e_i)
    = sum_i H_(Z_i) product_(j>i)(1-t^e_j).

At the least weight of ANY nonzero Z_i, the right side is a strictly
positive sum: no negative shifted term can yet occur. Therefore a
Hilbert match with the RAW Euler series in EVERY weight <=D is
EQUIVALENT to all prefix kernels vanishing in target weights <=D,
and also to all positive Koszul homologies vanishing through D.
This resolves the additional interpretation question in R6 review
item 9 when an initial Hilbert match has already been established:
it is not merely an alternating-sum statement at d>=6. An isolated
matching coefficient is insufficient; an entire initial window is used.

Scope: a modular match gives modular vanishing, not characteristic-zero
vanishing. The theorem produces no previously unknown Hilbert match.
It gives a weighted LEXICOGRAPHIC lower bound; no unconditional weighted
COEFFICIENTWISE bound is claimed. Above the final cutoff the remaining
prefix rank obligations persist, as the control above proves.

## Actual d4 and the conditional duality window

Committed at 56a53574e6563b564277bbf45ff373e8211631f2:
`research/general-pq-carry-20260911/r8-maximal-rank-gpt-6-astra-pro-20260916.md`.
Conditional on CI_d, the first added row R_(3d-1) has dual multiplication
ranks in source weights i and 2d(d-3)+1-i. Thus only source weights
0 through d(d-3) need checking. A single central injective map implies
all lower maps IF the specified q_1 powers into the central component
are injective; that extra hypothesis is automatic at d=4, not asserted
for all d. The all-d CI search remains with its existing lanes.

Committed at 816be0393191fd994990846d866043ac39a66ce7:
`research/general-pq-carry-20260911/r8-maximal-rank-d4-certificate-20260916.md`.
Both ACTUAL d4 rows have maximal rank in EVERY weight, certified by
one 20x20 original Macaulay determinant at weight 15 (R_11) and one
18x18 original minor at weight 14 (R_12). Modulo 30071 at sqrt(12)=14122,
the specified minors are 25687 and 28394. They prove nonzero exact
quadratic-field minors and therefore cover BOTH characteristic-zero
roots. Lengths: 90 -> 70 -> 66; images have lengths 20 and 4. This
proves the stepwise assertion not addressed by the R7 structure notes,
as distinguished in the new main review, item 15.

## Checker and first gap

Committed at d65f3f252035d1b296005a76db97c76262af405e:
`research/general-pq-carry-20260911/check_r8_maximal_rank.py`.
39 PASS, about 0.3 seconds. Constructs the ORIGINAL E, verifies every
non-residual coefficient, both field embeddings, exact integer
replays of the two modular minors, the full hostile-control Hilbert
function, and the first-defect identity including its high-weight
negative terms. No rational Groebner bases, repository imports,
free-coordinate localizations, or generic-form assumption.

FIRST GAP: no uniform-in-d proof that the actual remaining residual
multiplication minors have maximal rank. The full MR_d / Froberg_d
assertions have not been established by this worker.
