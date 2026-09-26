# Repeated-root saturation: exact full target, unresolved separator

26 September 2026. Consumer: `W16_INTEGRALITY`. This is a scoped block for
the assigned repeated-root discriminator. It does not exclude or construct a
full polynomial pair.

## Fixed same-pair system

Keep the selected `q_chart=1,n=3,beta=s` carrier and specialize

```text
d=3, h=2, k=3, p=6, q=9, w=5, D=13, L=1,
r=s^6, S=s^4, A0=s^12, B0=s^18, G0=s^10, lambda=1.
```

Use one unchanged pair and complete arrays
`A=sum(i=0..6) A_i z^i`, `B=sum(i=0..9) B_i z^i`,
`G=sum(i=0..5) G_i z^i`. The power rows are all coefficients of
`B^2-A^3=z^13 G`: coefficients through `z^12` vanish and those at
`z^13..z^18` equal `G_0..G_5`. The Jacobian rows are all coefficients of

```text
A_s*(5G-zG_z) - (6A-zA_z)*G_s = 2*kappa*z*B.
```

Retain all literal membership conditions `H^P_0..H^P_6` and
`H^Q_0..H^Q_9` on this pair, with `W=Q^2-P^3` and all corresponding
`H^W_0..H^W_5` if written. Keep the low ordinary-`t` endpoint
`a_0'*b_1-a_1*b_0'=kappa` and the actual high endpoints
`B_9^2-A_6^3=G_5` and `A_6'*G_4-A_5*G_5'=2*kappa*B_9`.
The power high endpoint is also a coefficient row of the full power
identity, but remains named explicitly in the target. Saturate only by the
required nonzero leading scalars and `kappa`; do not invert root differences,
coefficient pivots, or generic minors. The root `s=0` remains with
multiplicity six.

The shifted coefficient is not free:

```text
S15 = [z^15](B^2-A^3)
    = sum(i+j=15) B_i*B_j - sum(i+j+k=15) A_i*A_j*A_k,
G2 = S15.
```

Using the corrected J2 row, elimination of its one scalar `C` is the
coefficient condition that

```text
Phi = 72*s^24*S15 - 60*s^22*A2 - 48*s^12*A1*G1 + 45*s^10*A1^2
```
be a scalar multiple of `s^30`. Equivalently, every coefficient of `Phi`
except degree 30 vanishes. This keeps all coefficient strata, including
`A1=0`, without selecting a pivot.

## Verdict

The requested full test is the ideal of those scalar-free rows together with
every coefficient of the complete power and Jacobian identities, all
literal membership rows, and both actual endpoints, saturated by the
required nonzero scalars and `kappa`. The fixed-profile records available in
this capsule specify these equations, but do not supply either a unit-ideal
certificate for that saturation or a complex point satisfying it with
`kappa!=0`. The repeated-root rank-two local R2/J2 map does not imply either
alternative: its rank is unchanged across `A1=0`, and it omits the later
rows and endpoint coupling.

Thus the fresh discriminator remains blocked precisely at the bridge from
the complete saturated same-array ideal to a separator or an admissible
point. No row, endpoint, or multiplicity stratum was dropped, and no
full-array verdict is claimed. Scope is this fixed profile and selected
carrier only; no source transfer, chart-admission result, W16 closure, or
JC2 conclusion follows.
