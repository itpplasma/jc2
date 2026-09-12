# Universal scalar carry-flux identity

12 September 2026. AUTHOR PROOF / exact algebraic identity. Original
unrestricted plane JC2 remains OPEN.

## Frontier packet

Let

```text
A=D^p+sum_(h=0)^(p-2) C_hD^h,
S=sum_r a_r A^(r/p),
```

and let `F_k` be the raw coefficient of `D^(-k)` in the complete Magnus
negative expansion. Canonical monic division is written

```text
F_k+Q_(k+1)=D Q_k+R_k,
deg_t R_k<beta.                                         (1)
```

The full boundary syzygy is

```text
F_p=-(1/p)sum_(h=1)^(p-2) h C_hF_h.                    (2)
```

No Magnus column, digit, zero stratum, discriminant, or later tail is removed.

## Identity

Reducing (2) modulo the monic `D` and using (1) gives

```text
R_p = rem_D(Q_(p+1)
      +(1/p)sum_(h=1)^(p-2)h C_h(Q_(h+1)-R_h)).         (3)
```

On the complete pre-scalar locus `R_1=...=R_(p-1)=0`, this becomes

```text
R_p = rem_D(Q_(p+1)
      +(1/p)sum_(h=1)^(p-2)h C_hQ_(h+1)).               (4)
```

Call the class on the right the scalar carry-flux `F`. This is a universal
arbitrary-`p,q,beta` identity; the `Q_k` are the actual quotient classes from
the common Magnus generating series, not independently chosen digits.

The finite pre-scalar cutoff makes the relevant quotient classes finite at
every fixed row, while later post-scalar tails remain present in the complete
series.

## Hostile separation of the missing premise

Carry recursion plus (2) alone does not force the flux to vanish. For every
`p>=2`, take `alpha=1,beta=4`,

```text
D=(t^2+z^(-2))^2,
C_0=...=C_(p-2)=0,
H=eta*z^3*t+rho.
```

Then `D` is source-invariant and moving, and its hatted form is
`Dhat=(w^2+x)^2`. If one prescribes the raw blocks

```text
F_(p+1)=D H,  F_k=0 for k!=p+1,                     (5)
```

exact downward division gives

```text
R_1=...=R_(p-1)=0,  R_p=H,  R_(p+1)=0.
```

The all-digit-zero stratum satisfies (2), but the scalar flux is `H`, whose
source carrier is the required `eta*w` in hatted coordinates. Thus neither
the canonical row ideal nor its carry-map discriminant can annihilate the
flux without using the fact that all `F_k` arise from one Magnus expression.

## Exact remaining G0 target

For an actual common-Magnus state, a producer theorem must prove the carrier
projection

```text
Pi_car rem_D(Q_(p+1)
 +(1/p)sum_(h=1)^(p-2)h C_hQ_(h+1)) = 0,                (6)
```

or force degree loss/common-power descent. An actual residual Keller branch
requires this projection to be the fixed nonzero source carrier. The missing
input is therefore a theorem linking the quotient classes through their
common Magnus origin and both endpoint/plane attachments, scheme-theoretically
including zero, vertical, singular, and discriminant components.

## Boundary

The identity is a route-sharpening invariant, not a closure. The artificial raw
control (5) is not asserted to be a Magnus state or Keller pair. Source
characters alone do not kill (6), and the G1 original-plane attachment remains
separate.

The exact algebraic replay is the monic-division derivation in the repository
state; no finite computation is being promoted to a universal proof.
