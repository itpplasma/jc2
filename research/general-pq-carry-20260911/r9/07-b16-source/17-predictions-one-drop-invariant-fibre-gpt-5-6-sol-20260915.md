# R9-07 predictions before the corrected one-drop invariant-fibre probe

Status: PREDICTIONS ONLY. This supersedes the incorrect source interpretation in checkpoint 12; the normalization repair is checkpoint 16.

Work on the lawful orbit slice

    d=2n+1>=5,
    q=y^d+y^(d-2)+m,                                      (1)

obtained by setting the single nonzero drop coefficient `u=1`. Do NOT impose `c=-3b` on this slice.

Weighted homogeneity gives

    b=B_d(theta) m,
    c=C_d(theta),
    chi=m^2.                                               (2)

The leading branch is represented by

    theta^2=d/3,
    lambda=1/[4(1-2theta)],
    xi=(d-theta)/(2(2d-1)),
    psi0=(-3)^(2d-1) xi^2.                                (3)

## Predictions

1. The exact top residual on (1) is affine in `chi`:

       S_(2d)=K_d(theta) chi + T_d(theta),                 (4)

   because weight `2d` cannot contain an odd power of `m` when the only drop has weight two. The registered nonzero-axis coefficient implies `K_d!=0` for `d>=4`.

2. Hence any full one-drop solution has the UNIQUE invariant

       chi_res=-T_d/K_d.                                  (5)

3. The actual-source invariant fibre is

       C_d^p = psi0 B_d^(p-1) chi^(d-1),
       p=2d-1.                                             (6)

   I predict that (6) fails at `chi=chi_res` for both conjugate leading branches in the finite controls `d=5,7,9,11,13`.

4. The exact discrepancy

       Delta_d=C_d^p-psi0 B_d^(p-1) chi_res^(d-1)          (7)

   should be nonzero in `K_d`. If its reduced pair `(a_d,b_d)` has no simple pattern, finite nonvanishing remains only a control; it must not be interpolated into an all-degree theorem.

5. If `Delta_d=0` in any sample, the one-row invariant route is refuted for that degree but B16 is not. The full remaining residual rows must then be tested at `chi_res` before deciding the one-drop family.

## Computation contract

- reuse sparse arithmetic in `Q(theta)/(theta^2-d/3)`;
- derive `K_d,T_d,B_d,C_d` from the original corrected-square reconstruction;
- no `c=-3b` after setting `u=1`;
- no Groebner basis/factor campaign;
- exact d=5,7,9,11,13 only, internal runtime target <10 s;
- commit all results before further inference.

## PERSISTENCE DECISION

FOLLOW THROUGH with the corrected invariant fibre. The next executable step is exactly the finite equality test (7), followed, only if it succeeds uniformly in the samples, by a symbolic all-degree recurrence attempt.
