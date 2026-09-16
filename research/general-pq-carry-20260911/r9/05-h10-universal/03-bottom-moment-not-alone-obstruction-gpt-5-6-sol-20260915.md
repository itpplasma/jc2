# R9-05: the bottom affine moment is not by itself a cokernel obstruction

15 September 2026. GPT-5.6 Sol. **AUTHOR DERIVATION / hostile control; registration and review pending.**

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## Prediction recorded before the control calculation

The bottom moment of note 01 is obtained by a weighted residue of the COMPLETE Jacobian identity. Therefore it should constrain a genuine marked solution but should not, by itself, define a left functional annihilating every homogeneous completion column. A small deck-invariant Laurent pair should realize the forced affine moment without contradiction once the full H6 source marks/top face are removed.

The calculation below confirms that prediction exactly.

## 1. Why the moment is a row consequence

For

    q=(rho-h)/(h*m*V),

note 01 proved the identity

    d_u Res_t(G F_t F^q) = -Res_t(J(F,G)F^q).             (1)

For finite Laurent `F,G`, the coefficient of `t^-1` on the right depends on finitely many coefficients of `F^q`. Expanding those coefficients expresses (1) as a finite `F`-dependent linear combination of the coefficient rows of the complete Jacobian block `L_F g=s_kappa` from note 02, followed by the ordinary `u`-coefficient derivative on the left.

Thus the bottom moment is an exact consumer of the complete matrix. It is not a functional `lambda` with `lambda L_F=0` and `lambda s_kappa!=0`. A contradiction requires additional source-mark/endpoint information that constrains the left side.

## 2. Explicit deck-invariant hostile control

Let

    a=rho-h>0,
    d=h*m*V,

and consider the finite Laurent pair

    F=t^-d + u*t^rho,
    G=kappa*t^-h.                                         (2)

Under the H6 deck action

    (u,t)->(zeta^-rho u,zeta t), zeta^h=1,

both terms of `F` and `G` are invariant because `d` and `h` are multiples of `h`.

Direct differentiation gives

    J_(u,t)(F,G)=-h*kappa*t^(rho-h-1)
                =-h*kappa*t^(a-1).                        (3)

So (2) has the exact monomial Jacobian source and the same constant bottom of `F` as the translated bridge. It is deliberately **not** claimed to obey the full H6/H10 top face or all source marks; it is a hostile control against using (1) alone.

## 3. Direct residue evaluation

Here

    F^q=t^-a (1+u*t^(rho+d))^q.

Also

    G F_t F^q
      =kappa[-d*t^(-h-d-a-1)+rho*u*t^(-h+rho-a-1)]
              (1+u*t^(rho+d))^q.                          (4)

In the first summand, the residue `t^-1` occurs only from binomial order one because

    h+d+a = rho+d.

Its contribution is

    -d*kappa*q*u=-a*kappa*u.                              (5)

In the second summand,

    -h+rho-a-1=-1,

so the constant binomial term contributes

    rho*kappa*u.                                          (6)

All higher binomial terms miss `t^-1`. Therefore

    Res_t(G F_t F^q)
      =(rho-a)kappa*u
      =h*kappa*u.                                         (7)

This is exactly the affine source moment of note 01 with `tau_m=1`, and it is realized without contradiction. For `h>1` it also has the required nontrivial deck character and zero integration constant.

## 4. Consequence for the mission

The bottom affine moment is valuable only after it is coupled to the remaining marked endpoint equations on the **same raw coefficient vector**. It cannot supply universal H10 emptiness alone, and treating its nonzero slope as an independent cokernel obstruction would be a false inference.

The control does not refute H10 because it omits the common-power top face, size-`n` endpoint data and inverse-translated source marks. It refutes only the proposed shortcut.

## Persistence decision

**PIVOT TO FALLBACK B / stacked rows.** Reason: the single bottom functional is provably compatible with the monomial Jacobian source. The next executable step is to retain the complete presentation of note 02 and reconstruct the finite-place sourced coordinate/source-lag map. Positive-lag strata may still admit a one-coordinate obstruction after the actual source marks are imposed; nonpositive-lag strata must use a stacked row window or the exact determinantal saturation criterion. No further attempt will treat the bottom moment by itself as terminal.
