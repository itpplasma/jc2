# R8 CI: exact limits of the positive-inverse extension

**Hypotheses and scope.** Characteristic zero. Section 1 concerns any
diagonal multiplier on truncated scalar power series satisfying the
hypotheses of cubic-resolvent Theorem 2. Section 2 uses the auxiliary
fractional-linear multiplier of that note at d=10, r=6, BOTH leading
roots. These are **AUTHOR PROOF** counterexamples to precisely specified
proof shortcuts. They are NOT solutions of the normalized GGV system
and do NOT refute CI_d, B16, or the positive-inverse theorem as stated.

Branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Inputs: cubic-resolvent note at 771274e; adjacent-certificate at a331373;
main remains 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

    TERMINAL CLAIM: full CI_d remains the target.
    ESTABLISHED: the positive-inverse theorem for LINEAR forcing;
      all-h K_h nonvanishing and actual cofactors at d=3h+2.
    FIRST GAP: the next mixed-c boundary has quadratic forcing, and
      positivity alone does not control its complex parameter zeros.
    FALSIFIER: either exact product or the displayed minor is zero.
    FORBIDDEN: a control for abstract multipliers is an actual GGV zero;
      the failure of a three-term recurrence excludes all interlacing.
    CHECK: check_r8_ci_quadratic_inverse_obstruction.py, 58 s cap.

## 1. Positive diagonal multipliers allow a two-coefficient gap

Let M(z^j)=mu_j*z^j, where mu_0=mu_1=mu_2=mu_3=1 and mu_4=16.
Every mu_j>=mu_0>0, exactly the positivity hypothesis of the previously
proved linear-forcing inverse theorem. Nevertheless set

    S=1+z-z^2/6.

Direct multiplication gives

    S*M(S^2)=1+3z+(5/2)z^2+(1/2)z^5-(2/27)z^6.          (1)

Thus the recursively unique inverse through degree4 for the QUADRATIC
forcing 1+3z+(5/2)z^2 has S_3=S_4=0, despite S_2=-1/6!=0.
Uniqueness follows because the coefficient of each new S_j is
mu_0+2mu_j>0. Equation (1) is an exact counterexample to the proposed
extension 'two consecutive zero coefficients force triviality under
any positive diagonal multiplier'. It does not contradict the earlier
LINEAR-forcing theorem, whose force has no z^2 term.

The original GGV fractional-linear multiplier is more special than
this control. No assertion that it admits the same gap is made.

## 2. The actual auxiliary family has no classical symmetric three-term law

Fix d=10, r=6 and w^2=30, theta=w/3. Put

    P=12theta^2-6theta, g=6(2theta-1)^2,
    mu_j=(2r+j+g)/(P-2r-j), 0<=j<=4.

Define coefficient polynomials p_j(x) by the unique formal inverse

    S(t)=sum_j p_j(x)t^j, p_0=1,
    S*M(S^2)=mu_0+x*t+t^2 mod t^5.                       (2)

These are AUXILIARY scalar inverse polynomials, not additional q modes
inserted in the marked GGV system. Their construction is exactly the
shifted cubic response from the proven cubic-resolvent identity.

**Proposition.** At both characteristic-zero embeddings there are no
scalars a,b such that p_4(x)=a*x*p_3(x)+b*p_2(x).

For a short exact certificate, form the coefficient matrix with columns
(x*p_3,p_2,p_4) and rows (x^4,x^2,1). Modulo p=30071 its determinants
at the two roots of w^2=30 are

    w=14494: 5295;       w=15577: 20.                    (3)

The checker derives (2) by direct series multiplication and verifies
all coefficients through t^4. Every scalar denominator is invertible
at these places. A nonzero reduced determinant is nonzero in Q(sqrt30),
and hence at BOTH characteristic-zero embeddings. Linear dependence
of the three columns is therefore impossible. An independent replay
recovers a,b from the top two coefficients and obtains a nonzero
constant remainder. No free-coordinate localization occurs. QED.

Rescaling each p_j by a nonzero scalar cannot fix this obstruction:
such rescaling would simply change a and b in the disproved identity.
This excludes that symmetric three-term family, not more general
recurrences, interlacing without orthogonality, or another uniform
resultant argument. A numerical real-root reconnaissance for this
family suggested real roots, but provides no proof and is not used.

## 3. Prediction record, controls, and the continuing gap

`python3 check_r8_ci_quadratic_inverse_obstruction.py`: 9 PASS, zero
failures, 0.203 seconds; exact identities and nonzero modular minors,
no floating-point evidence used in either proposition. The full
original-square construction is also replayed at d=4,5,6, both roots.
No rational Groebner search or independent review was run.

The candidate classical three-term recurrence was a failed prediction,
not a missing proof. It already fails at the first nonautomatic test,
p_4, for d=10. The preceding K_h theorem and polynomial certificates
are unaffected. The abstract positive-multiplier gap control is a
second exact obstruction to a broader proposed shortcut.

For d=3h+1 the analogous mixed-c boundary retains two initial scalar
parameters rather than the single slope of the solved d=3h+2 case.
A uniform nonvanishing or common-zero exclusion for the resulting
parameter polynomials is not established here. Even that boundary
extension would not by itself eliminate arbitrary lower-coordinate
support for the full CI_d target. All zero strata and the genuine
higher-degree residual equations remain obligations, not assumptions.

Upstream completion, finite-row, near-Keller, extreme-row, Abhyankar,
triangular and composition controls retain their dictionary scope.
Nothing in this note asserts a new descent or coverage map. The d=3
exception is outside the d>=4 target and remains in sibling checkers.
