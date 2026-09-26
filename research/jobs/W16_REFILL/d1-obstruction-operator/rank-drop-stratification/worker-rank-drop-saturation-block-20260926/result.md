# Repeated-root rank strata and full-array saturation: precise block

26 September 2026. Consumer: `W16_INTEGRALITY`. Result: exact rank-stratum
narrowing and a precise unresolved full-array ideal. No saturation certificate
or admissible point is established.

## Fixed profile and rank conclusion

The assigned profile is

```text
d=3, h=2, k=3, p=6, q=9, w=5, D=13, L=1,
r=s^6, S=s^4, A0=s^12, B0=s^18, G0=s^10, lambda=1, kappa!=0.
```

Its root divisor has one support point, `s=0`, with multiplicity six. There
is no root-separation parameter and hence no further root-collision stratum
within this fixed profile. The local R2/J2 polynomial-solvability map is

```text
C[s]/(s^12) -> (C[s]/(s^24))^2,
y |-> ( (3/2)*s^30*y, (5/6)*s^22*y ).
```

Its image is exactly the span of `s^22,s^23`, so its rank is two and its
kernel is `(s^2)/(s^12)`. This rank is independent of `A1`, `G1`, and `kappa`;
`A1=0` is included and is not a rank-drop case. Thus the congruence map has
no vanishing-minor stratum left to split. This conclusion concerns only the
local congruence map; it does not settle the coefficient-array ideal.

## Remaining full same-array ideal

Keep the unchanged finite arrays
`A=sum(i=0..6) A_i(s) z^i`, `B=sum(i=0..9) B_i(s) z^i`, and
`G=sum(i=0..5) G_i(s) z^i` from the same source pair. Retain all 19 power
coefficient rows of `B^2-A^3=z^13 G`, all 12 Jacobian coefficient rows of

```text
A_s*(5G-zG_z) - (6A-zA_z)*G_s = 2*kappa*z*B,
```

and every literal membership row `H^P_0..H^P_6` and `H^Q_0..H^Q_9`
(`H^W_0..H^W_5` may be included redundantly, with `W` derived from this
same pair). Keep the ordinary-`t` low endpoint
`a_0'*b_1-a_1*b_0'=kappa`, the power high endpoint
`B_9^2-A_6^3=G_5`, and the Jacobian high endpoint
`A_6'*G_4-A_5*G_5'=2*kappa*B_9`.

The shifted power coefficient is actual, not an independent variable:

```text
S15=[z^15](B^2-A^3),  G2=S15,
Phi=72*s^24*S15-60*s^22*A2-48*s^12*A1*G1+45*s^10*A1^2,
Psi=s^30.
```
Eliminating the one scalar `C` from `Phi=72*C*Psi` is exactly
`[s^n]Phi=0` for each `n != 30`; the degree-30 coefficient is unrestricted.
This preserves every coefficient stratum, including `A1=0`, without a
chosen pivot. The only permitted saturation is by `kappa` and the required
nonzero leading scalars.

No unit certificate for this complete saturation and no complex point
satisfying all rows with `kappa!=0` is available here. The endpoint-only
nonzero-J control fails required power support; the full-support
power/membership control has zero Jacobian. They cannot be combined into a
point of this ideal. Singular is installed, but no Singular computation of
this full ideal was run, so this packet claims no computational saturation
result. The precise open implication is whether the complete stated
saturated ideal is unit or has an admissible complex point.

## Scope, provenance, and nonclaims

Scope is only this fixed repeated-root profile in the selected carrier. This
result makes no source-to-cover transfer, chart-admission claim, universal
selector, W16 closure, literal-ring integrality conclusion, or JC2 conclusion.
It does not repeat the rootwise J2/A1 rank computation.

Exact input artifacts and their SHA-256 hashes are recorded in `freeze.json`.
The cited local-rank result, shifted-coefficient elimination, and full-array
audits supply the equations and controls above; this packet adds no verdict
for the remaining nonlinear same-array saturation.
