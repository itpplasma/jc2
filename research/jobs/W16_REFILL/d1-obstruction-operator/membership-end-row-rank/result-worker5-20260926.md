# Repeated-root Euler row on the all-support solve

26 September 2026. **Exact profile narrowing; varying-array elimination remains
open.** Consumer `W16_INTEGRALITY`. This continues only the dispatched
membership/end-row rank capsule. The source is unchanged, with no chart or
source transfer.

## Concrete retained profile and its exact Euler equation

Specialize to the residual aligned quartic profile

```text
(d,h,k)=(3,2,3), p=6, q=9, w=5, D=13,
r=s^6, S=s^4, A0=s^12, B0=s^18, G0=s^10,
alpha=beta=c0=1, lambda=1.
```

The root `s=0` of `r` has multiplicity six and is not removed. Write the
first corrections of the same arrays as `A1,G1`, and put

```text
Z = G1/G0 - (w/p) A1/A0
  = (6*s^2*G1 - 5*A1)/(6*s^12) = V/(6*s^12).
```

The necessary Euler identity is `2*S*Z' + S'*Z = eta`, with
`eta=-2*kappa/3`. Direct differentiation, clearing only the displayed
nonzero profile monomial, gives the exact polynomial equation

```text
s*V' - 10*V = -2*kappa*s^9,
V = 6*s^2*G1 - 5*A1.
```

For polynomial `V=sum v_i*s^i`, coefficient comparison yields
`v_i=0` for `i!=9,10`, `v_9=2*kappa`, while `v_10` is free. Thus the
repeated-root Euler stratum is exactly

```text
6*s^2*G1 - 5*A1 = C*s^10 + 2*kappa*s^9,  C in C.
```

This retains `kappa!=0`, does not divide by `A1`, and is valid at the
repeated root. It recovers the aligned finite-prefix row
`A1=6*s^10`, `G1=(kappa/3)*s^7+(C0+5)*s^8` (with `C=6*C0`).

## Insertion into the exact patch criterion and surviving bridge

For the full membership-basis variables of `P,Q`, `A1` is a linear
coefficient expression in `P`, whereas `G1=[z^1]G` is the coefficient from
the same full power array `Q^2-P^3=t^5*G(s,1/t)`. Append every coefficient of

```text
6*s^2*G1 - 5*A1 - C*s^10 - 2*kappa*s^9 = 0
```

to the augmented compatibility ideal, with `C` retained as an auxiliary
scalar. Keep all high-`U` rows, the strictness row, and both endpoint rows
`C0=kappa`, `C1=0`. The fixed-`P` matrix still has full column rank on every
permitted specialization, so its maximal-minor patches still cover the
profile, including specializations where a chosen pivot vanishes.

This exact insertion does not by itself eliminate the compatibility ideal:
the Euler row involves `G1` from the nonlinear common-power array, and I did
not obtain a unit certificate on every maximal-minor patch or a full-array
point with `tau*kappa!=0`. The exact surviving bridge is elimination of the
coefficient ideal comprising this Euler equation and the augmented
compatibility minors, on **all** `Delta_I!=0` patches, with the strictness,
Jacobian, leading-profile and membership conditions retained. The aligned
`R2/J2` prefixes and the fixed-array rank theorem do not establish that
elimination. No profile exclusion, full-array solution, or W16 promotion is
claimed.
