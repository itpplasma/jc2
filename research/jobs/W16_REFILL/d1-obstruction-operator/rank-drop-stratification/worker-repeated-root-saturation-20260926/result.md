# Repeated-root full saturation: exact scope and unresolved separator

26 September 2026. Consumer: `W16_INTEGRALITY`. Result: precise block after
checking the complete saturation target. No full-array exclusion or pair is
established. Base: `8f80d6be36f361b5f86190bea776a5c936a6eca6`.

## Repeated-root strata retained

The dispatched fixed specialization is

```text
d=3, h=2, k=3, p=6, q=9, w=5, D=13, L=1,
r=s^6, S=s^4, A0=s^12, B0=s^18, G0=s^10, lambda=1, kappa!=0.
```

Its root divisor has exactly one support point, `s=0`, of multiplicity six.
There is no root-separation parameter or additional root-collision stratum
in this fixed profile. The proposed saturation therefore has to retain this
entire sixfold-root locus; splitting it by a root difference would discard
the profile. Coefficient/rank degeneracies remain in the same ideal and are
not localized at a pivot.

## Complete remaining-row target

Use the unchanged arrays `A=sum(i=0..6) A_i(s) z^i`,
`B=sum(i=0..9) B_i(s) z^i`, and `G=sum(i=0..5) G_i(s) z^i` from one
source pair. Keep every coefficient of

```text
B^2-A^3 = z^13 G                         (19 power coefficient rows)
A_s*(5G-zG_z)-(6A-zA_z)*G_s = 2*kappa*z*B (12 Jacobian coefficient rows)
```

as well as all literal membership rows `H^P_0..H^P_6` and
`H^Q_0..H^Q_9`. The `H^W_0..H^W_5` rows may be included redundantly because
`W=Q^2-P^3` is formed from these same arrays; this does not replace any P or
Q row. Retain the ordinary-`t` low endpoint
`a_0'*b_1-a_1*b_0'=kappa`, the power high endpoint
`B_9^2-A_6^3=G_5`, and the Jacobian high endpoint
`A_6'*G_4-A_5*G_5'=2*kappa*B_9`.

The shifted row uses the actual finite-array coefficient, with no independent
`G2`:

```text
S15 = [z^15](B^2-A^3),  G2=S15,
Phi = 72*s^24*S15 - 60*s^22*A2 - 48*s^12*A1*G1 + 45*s^10*A1^2.
```

Since `Psi=s^30`, eliminating the one scalar is exactly `[s^n]Phi=0` for
every `n != 30`. This retains `A1=0` and every other coefficient stratum.
The required saturation is only by `kappa` and the original required
nonzero leading scalars (normalized to 1 here).

## Verdict and exact gap

No unit certificate for the complete saturated ideal and no complex point
satisfying all rows with `kappa!=0` is available from this continuation. The
remaining implication is precisely from the complete same-array power and
Jacobian coefficient system, all literal P/Q membership rows, the three
endpoints, and the scalar-free shifted row to either a unit ideal after the
specified saturation or an admissible point. The fixed profile's only root
stratum is accounted for, but the coefficient-array ideal has not been
eliminated or decomposed with all those rows. This is a block, not evidence
that the saturation is empty.

The endpoint-only nonzero-J control and the zero-J full-support control remain
separate: the former fails required power support, while the latter has zero
Jacobian. They are not combined into a candidate pair. No R2/J2 rank test is
repeated here. No transfer, source-admission claim, W16 closure, or JC2
conclusion follows; the corrected d=1 cancellation and unresolved d=2
monomial case are unaffected.
