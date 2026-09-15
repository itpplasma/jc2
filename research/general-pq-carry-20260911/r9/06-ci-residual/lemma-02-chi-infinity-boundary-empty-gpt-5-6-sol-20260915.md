# R9-06 Lemma 02 — the `chi=infinity` B16 projective boundary is empty

Base: `main@2eee20e8262c66033c8242ba76061f175d71436d`.
Status: AUTHOR PROOF of the stated all-`d` boundary theorem. This is not by itself the full B16 source-fibre exclusion.

## Statement

For every integer `d>=5`, no corrected residual solution exists on the weighted projective boundary

    b=A'(0)=0,
    c=[y^2]A=0,
    m=q(0)!=0,

with a legal leading coefficient `lambda`.

Equivalently, the `chi=m^(2d-1)/b^d=infinity` boundary of the actual B16 source compactification is empty.

## Exact boundary ansatz

Weighted homogeneity leaves exactly

    q(y)=y^d+m,
    A(y)=lambda*y^(2d)+a*m*y^d-m^2/4.

No intermediate coefficient can occur on this axis. Put `t=y^d`. The corrected scalar equation at `b=c=0` is

    6(A-q^2/4+m*q/4)^2 -4*y*A*A' -6*(m*q/4)^2 = 0.       (1)

Since

    y*A' = d*t*(2*lambda*t+a*m),

expansion of (1) as a polynomial in `t` gives the four nonzero coefficient rows

    [t^4] : (-8*d*lambda^2+6*lambda^2-3*lambda+3/8),

    [t^3] : m*(-12*a*d*lambda+12*a*lambda-3*a-3*lambda+3/4),

    [t^2] : m^2*(-4*a^2*d+6*a^2-3*a+2*d*lambda-3*lambda+3/4),

    [t^1] : a*(d-3)*m^3.                                  (2)

These formulas are literal polynomial identities; there is no finite-`d` extrapolation.

## Proof

Because `d>=5` and `m!=0`, the last row in (2) forces

    a=0.

Then the `t^3` row becomes

    3*m*(1/4-lambda)=0,

so

    lambda=1/4.                                           (3)

But the legal leading equation is exactly the `t^4` row

    (-8*d+6)*lambda^2 -3*lambda +3/8 =0.                 (4)

Substituting (3) into (4) gives

    -d/2 != 0.

Contradiction. Therefore the boundary is empty for every integer `d>=5`. QED.

## Adversarial checks

- The argument does not divide by `a`, a discriminant, a residual coefficient, or a leading minor.
- It uses only the actual units `m` and `d-3` on the stated range.
- The `t^4` row is not assumed separately: it is one of the literal coefficients of the complete corrected scalar equation.
- No choice between the two legal leading roots is needed; both are excluded simultaneously because neither can equal `1/4`.
- This theorem concerns the projective `b=0` boundary. It does **not** assert emptiness of finite nonzero `chi` fibres.

## Consequence and next obligation

The nonzero-`m` actual-source algebra has no point at `chi=infinity`. Combined with a genuine finite-over-`K[chi]` theorem this gives properness/finite support over the affine `chi`-line, but it does not make that support empty. The remaining terminal task is therefore one of:

1. prove the finite-`chi` source algebra empty using the complete tail/differential equations; or
2. prove `b in radical(I_d)` directly in the full residual algebra.

The registered CI axis ladders do not supply this mixed-fibre step, so the lane continues on the exact source quotient rather than promoting the open CI claim.

## PERSISTENCE DECISION

FOLLOW THROUGH. Use the exact scaling quotient and source-tail presentation to convert the new empty infinity boundary into a finite algebraic target, then seek a uniform terminal relation; do not treat boundary emptiness as B16 closure.
