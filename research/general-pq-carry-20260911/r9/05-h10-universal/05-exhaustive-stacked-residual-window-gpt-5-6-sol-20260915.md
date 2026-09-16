# R9-05: the exact exhaustive stacked residual window

15 September 2026. GPT-5.6 Sol. **AUTHOR DERIVATION from the registered translated bridge; registration and independent review pending.**

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## 1. Purpose

For the nonpositive-lag sector identified in note 04, this note freezes an explicitly determined row stack that is actually exhaustive. No shorter universal window is asserted. The input is the registered/reviewed translated two-projection bridge on current main, not an unregistered R8 truncation.

## 2. Translated two-ended notation

Use one translated global pair from the registered bridge,

    F=P(1+u*t^rho,t^-h),
    G=Q(1+u*t^rho,t^-h),
    J(F,G)=-h*kappa*t^e,
    e=rho-h-1.                                            (1)

Put

    S=mW>0,
    d=h*m*V>0.                                            (2)

The same pair has

    deg_t F=S,
    ord_t F=-d,

with nonzero common-power top and nonzero constant bottom. The reviewed translated two-projection theorem gives exact high and low homogeneous completions of `G`, with every deck character and source mark retained.

## 3. Outside rows and the residual support theorem

Let

    Qres=J(F,G)+h*kappa*t^e.                              (3)

The exact two-projection theorem states that after the complete high and low homogeneous endpoint conditions are imposed,

    supp_t Qres subset [-d-1, S-2].                      (4)

Equivalently:

- every row `k>=S-1` is exactly the high homogeneous endpoint equation;
- every row `k<-d-1` is exactly the low homogeneous endpoint equation;
- neither family contains the source, because

      -d-1 <= e <= S-2.                                  (5)

The left inequality is immediate from `d>0,e>=0`; the right is the registered bridge/H6 inequality `W>=rho`, hence `S=mW>=rho+1` for `m>1` and `e=rho-h-1<=rho-2<=S-2`.

Thus the complete remaining row set is

    W_res={-d-1,-d,...,S-2}.                             (6)

Its cardinality is

    |W_res|=S+d.                                         (7)

There is no limiting process and no guessed cutoff.

## 4. Exact stacked theorem

**Theorem 1 (exhaustive stack).** Fix `F` and impose the complete translated source marks plus the exact high/low endpoint projection conditions for `G`. Then

    J(F,G)=-h*kappa*t^e                                  (8)

holds identically if and only if

    [t^k]Qres=0  for every k in W_res.                   (9)

**Proof.** Necessity is coefficientwise equality. Conversely, the endpoint projection conditions make all rows outside `W_res` zero by the registered high/low completeness theorem, while (9) kills every row inside it. Therefore `Qres=0` as a finite Laurent polynomial. QED.

Every coefficient in (9) is still a polynomial identity in `u`; hence each `t` row means all of its finitely many `u` coefficients, not one evaluation or one Taylor jet.

## 5. Moment form is the same full stack

Over the finite coefficient-root extension used by the reviewed U1 moment theorem, define

    I_j=Res_t(G F_t F^(-j/S)),
    j=-d,...,S-1.                                        (10)

The product identity gives

    I_j'=h*kappa*Res_t(t^e F^(-j/S)).                    (11)

The pairing of (10) with residual rows `k=-d-1,...,S-2` is triangular, row `k=j-1` on the diagonal, with nonzero diagonal coefficient from the top of `F`. Therefore the `S+d` moment equations (11) are equivalent to the `S+d` Laurent row equations (9).

This is useful for residues and local primitives, but the coefficient-ring presentation of note 02 remains preferable for rank-drop/collision/nonreduced strata because it does not require passing to the coefficient-root field.

## 6. Same-variable coefficient-ring form

In the raw `G` coefficient vector `g` of note 02, split the complete Jacobian matrix into

    L_F = [ L_out ; L_mid ],                              (12)

where `L_mid` consists of every `u`-coefficient row whose `t` degree lies in `W_res`; `L_out` is every row outside it. Let

    s_mid=[t^k u^i](-h*kappa*t^e)                         (13)

on precisely those rows; the outside source is zero.

Then the exact system is

    B g=d_marks,
    L_out g=0,
    L_mid g=s_mid.                                        (14)

Here `B g=d_marks` is the complete inverse-translated source-mark system from note 02. Solving `B` and `L_out` by any valid local pivot/root-projection basis gives

    g=g_part+K_out*c,                                     (15)

and the exhaustive middle problem becomes

    (L_mid K_out)c=s_mid-L_mid*g_part.                    (16)

Equation (16) is the exact stacked source-cokernel problem. It contains the actual source and the nonlinear forcing created by the prescribed endpoint/face data. It uses the SAME coefficient variables at both ends.

No `Lag<=0` cancellation is hidden: such cancellations simply mean the source vector on the right of (16) can have support in several opposite-order coordinates and must be tested against the full image of `L_mid K_out`.

## 7. All-strata criterion for the stack

Let

    M=L_mid K_out,
    b_stack=s_mid-L_mid*g_part                            (17)

on any locally closed stratum where (15) is an exact parametrization. Then the stack is incompatible on that stratum exactly when

    rank M < rank [M|b_stack]                             (18)

at every geometric fibre.

Globally, without selecting a pivot, use the raw complete matrix of note 02. Its determinantal/saturation criterion is invariant under the elimination leading to (16). Thus collision, rank-drop and nonreduced strata are not delegated to a generic calculation.

The universal H10 theorem still requires proving nonmembership (18), or the equivalent saturation certificate, on every admissible H9 branch. This note proves the stack is finite and exhaustive; it does **not** prove its source class nonzero.

## 8. Why no shorter universal stack is currently licensed

A positive source lag can expose one recovered coordinate only after all secondary homogeneous resonances are shown to lie later in the opposite filtration. Note 04 proves positive lag itself already fails on broad legitimate corner data. For `Lag<=0`, no reviewed theorem bounds all possible cancellations to a fixed proper subwindow of (6).

Therefore any proper universal row truncation would be an additional theorem. Until such a resonance bound is proved, the only certified universal stack is the complete window (6).

## Persistence decision

**FOLLOW THROUGH via FALLBACK B.** Reason: the nonpositive-lag problem is now a finite exact source-membership problem with no silent cutoff. The next executable step is to seek a filtration/adjoint on the complete stack (16). If no global left functional annihilates every homogeneous column, use the all-rank determinantal saturation of note 02; a local one-row contradiction will be used only on positive-lag strata where its secondary-resonance hypothesis is proved.
