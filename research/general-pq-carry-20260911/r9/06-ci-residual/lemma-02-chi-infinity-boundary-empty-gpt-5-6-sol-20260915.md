# R9-06 Lemma 02 — the pure `m` axis on the `b=c=0` boundary is empty

Base: `main@2eee20e8262c66033c8242ba76061f175d71436d`.
Status: AUTHOR PROOF of the exact pure-axis theorem below. **REPAIR:** the first committed version overclaimed this as emptiness of the entire `chi=infinity` boundary. That was false as stated: at `b=c=0` mixed positive-drop coordinates may remain. No global boundary or compactness consequence is used from this lemma.

## Statement

For every integer `d>=5`, no corrected residual solution exists on the pure weighted axis

    b=A'(0)=0,
    c=[y^2]A=0,
    m=q(0)!=0,

with **all positive-drop coordinates other than `m` zero** and with a legal leading coefficient `lambda`.

Equivalently, the pure `m` point of the `b=c=0` projective boundary is excluded. This is strictly weaker than exclusion of the full `b=0` boundary.

## Exact axis ansatz

On this pure axis one has exactly

    q(y)=y^d+m,
    A(y)=lambda*y^(2d)+a*m*y^d-m^2/4.

Put `t=y^d`. The corrected scalar equation at `b=c=0` is

    6(A-q^2/4+m*q/4)^2 -4*y*A*A' -6*(m*q/4)^2 = 0.       (1)

Since

    y*A' = d*t*(2*lambda*t+a*m),

expansion of (1) as a polynomial in `t` gives

    [t^4] : (-8*d*lambda^2+6*lambda^2-3*lambda+3/8),

    [t^3] : m*(-12*a*d*lambda+12*a*lambda-3*a-3*lambda+3/4),

    [t^2] : m^2*(-4*a^2*d+6*a^2-3*a+2*d*lambda-3*lambda+3/4),

    [t^1] : a*(d-3)*m^3.                                  (2)

These are literal identities for arbitrary symbolic `d`.

## Proof

Because `d>=5` and `m!=0`, the `t^1` row forces `a=0`. The `t^3` row then gives `lambda=1/4`. But the legal leading equation is the `t^4` row, and at `lambda=1/4` its value is `-d/2`, nonzero. Contradiction. QED.

## Adversarial scope check

- No discriminant, residual coefficient, leading minor, or `a` is inverted.
- The only divisions are by the actual unit `m` and the nonzero integer `d-3`.
- Both legal leading roots are excluded simultaneously.
- The proof does **not** set mixed positive-drop coordinates to zero by consequence of `b=c=0`; their vanishing is part of the pure-axis hypothesis.
- Therefore this lemma cannot be used to deduce that the full fixed-source projective scheme lies in `D(b)`, cannot by itself prove finite-dimensionality over `K_d`, and cannot close B16.

## Repair log

The immediately preceding commit `da670e3676fb97a43a9e406444e6bea15fa4c707` incorrectly called this the whole `chi=infinity` boundary. The source prediction from R9-07 explicitly included the additional hypothesis that all positive-drop coordinates vanish. The current version restores that hypothesis and withdraws every global compactness consequence. The coefficient calculation itself remains valid.

## PERSISTENCE DECISION

PIVOT. The pure axis is a useful control only. The terminal lane must either exclude the complete mixed `b=0` boundary and then the finite `chi` fibres, or prove the weaker sufficient statement `b in radical(I_d)` directly. Continue with the complete mixed residual/source equations; do not use an axis theorem as a mixed theorem.
