# R12-15 continuation: escape-row transport attack

Base branch head before this note: `9c42d63fab5d69f04e5d1e186112bf0ed59396c2`.
Date: 16 September 2026.
Status: DISCOVERY packet; no H9/H10 promotion.

## New upstream facts consumed

1. R10-03 radial replacement theorem: at terminal contact the complete source chart is

   `x=A(t)+z*t^R, y=t^(-H)`, `R>H>=1`, `R-H=(m+n)D`,

   and every nonconstant exponent actually present in `A` is strictly greater than `R`.
2. R12-10 note 001, branch `worker/r12-10-sourceclass-saturation-20260916` @ `842af8ad653f71340915b70a303f3a23227f8122`: direct source/defect incidence and canonical-source incidence have exactly the same literal coefficient ideal, even after adding every original mark and arbitrary nonreduced base change.
3. R12-10 note 002: if `L=deg A>R`, `ell=L-R`, and every lower row of

   `F=t^alpha(h(z)+sum f_j(z)t^-j)`

   obeys `ell*deg(f_j)-j < ell*deg(h)`, then the exact inverse-source mark contains the unit `lc(h)(-lc(A))^deg(h)`. Hence a descended candidate must contain an escape row satisfying the reverse inequality.
4. R12-10 note 004: nilpotent determinantal/Fitting certificates can be lifted without choosing an invertible minor once the two exact Fitting witnesses are supplied.

## Terminal claim for this continuation

Either prove that a zero-source canonical pair at every terminal positive contact cannot contain an escape row, thereby obtaining a literal unit inverse-image certificate; or derive a smaller exact residual system for the first escape row whose saturation can be attacked universally.

## First gap

For a finite source-free canonical pair, prove or falsify the statement

`(E0)  ell*deg(f_j)-j < ell*mE` for every `j>=1`,

where `deg h=mE` and `ell=deg(A)-R>0`.

The R12-10 calibration shows E0 can hold on a large source-free family, but does not prove it universally. The actual H9/H10 marks are now transportable without scheme-theoretic loss, so a proof of E0 would be load-bearing.

## Predictions frozen before computation

P17. For an arbitrary finite Laurent pullback of an original polynomial under `x=A(t)+z*t^R`, the quantity `t_degree + ell*z_degree` of a term is bounded by the source weight `L*i-H*j` of its originating monomial. Equality tracks leading powers of `A`; cancellation is the only mechanism that can hide an above-contact contribution.

P18. In the source-free contact recurrence, a first escape row cannot be created by the homogeneous kernel correction alone unless the associated defect row has an equal-or-larger escape weight. Thus a minimal first escape transfers to the same global binomial defect `Delta=G^m-Lambda F^n`.

P19. At a first escape index, all earlier nonlinear source contributions lie strictly below the escape weight. The top escape coefficients therefore satisfy the homogeneous linearized contact equations. Exact leading-degree comparison should reduce them to a common-power/kernel direction.

P20. The common-power/kernel direction is incompatible with being the first escape once the complete defect coefficient is tied to an original polynomial through the same inverse-source map; either it cancels in `Delta`, forcing descent to the next weight, or produces an explicit forbidden positive-`t` source mark.

P21. If P19 fails, the failure will identify a specific nonlinear convolution of earlier subcritical rows that reaches the critical escape weight; its weight equality will be recorded as a recurrence suitable for an all-depth determinant/resultant certificate rather than hidden under degree estimates.

## Controls

- retain the exact source-free rational calibration from R12-10 note 002;
- allow nilpotent finite tails of arbitrary order;
- no reduction to geometric points;
- no fraction-field span or generic pivot;
- no fixed row template;
- no assumption that the response separator from the first R12-15 packet annihilates the complete raw H10 matrix;
- constant `A` is a separate terminal-center stratum and must not be covered by the `ell>0` argument.

## Intended consumers

A successful escape exclusion feeds R12-10 through its exact ideal-transport theorem and then R12-02/H9. Any exact first-escape residual certificate is also consumable by R12-03 through the complete marked map only after an explicit chain-map/block identification.
