# Full-array second-layer intersection: precise block

26 September 2026. Consumer `W16_INTEGRALITY`; scope is the valid
`(h,k)=(2,3)`, `d>=3` same-pair arrays in this capsule. This work finds no
new full-array separator or complete array. It preserves the exact second-layer
slice and records the remaining coefficient problem without weakening it.

## Fixed scope and consumed result

Keep the unchanged source pair and literal chart, with
`p=2d`, `q=3d`, `w=d+2`, `D=5d-2`,
`f=alpha*r^2`, `b=beta*r^3`, `g=gamma*r*S`,
`S|r`, `S'/S=(2/d)r'/r`, `alpha*beta*gamma!=0`, and `kappa!=0`.
All arrays have complete finite support. A prior claimed exclusion for
`d=1,p=2,q=3,deg(r)=3` is withdrawn: its `H^Q_2` row used `u^4*B1(1/u)`
instead of the canonical `u^6*B1(1/u)`. The correction and independent review
are recorded in `rootwise-to-global-image/worker-global-image-correction-20260926/`.
This `d>=3` block does not depend on the withdrawn exclusion and makes no claim
about the `d=1` residual.

For the present range the exact second-layer locus remains

```text
A1=r*J,
F=(w-1)/w*A1*Z + (w/p-1)/2*A1^2/f,
A2=-F+(r/S)*T,
```

with `J,T` polynomial, `Z=G1/g-(w/p)A1/f`, and the existing free scalar
`C` in `G2`. This follows from the reviewed valuation specialization. It
does not choose any leading coefficient or make `kappa` zero or invertible
beyond the required condition.

## Intersection attempted and remaining block

The slice was checked against the complete identities, not just their
second rows: every coefficient of `B^2-lambda*A^3=z^D*G`, every Jacobian
row, all literal `H^P_j,H^Q_j` membership rows (including the displayed
next caps), both actual power endpoints, and both Jacobian endpoints remain
simultaneous conditions on the same arrays. In particular, the mandatory
`G2=[z^(D+2)](B^2-lambda*A^3)` equation is retained, as are
`kappa=a0'*b1-a1*b0'` and
`A_p'*G_(w-1)-A_(p-1)*G_w'=2*kappa*B_q`.

The residue and caps parameterize part of the coefficient space, but the
remaining high and low array coefficients occur jointly in the full power,
Jacobian, and membership rows. The available universal identities do not
eliminate them, and no coefficient-independent contradiction follows from
`A1|r` or the `A2` congruence alone. I found neither a valid exact elimination
that keeps zero coefficients admissible nor an all-row specialization. Thus
the present result is a precise block: decide feasibility or infeasibility
of this constrained finite system, uniformly over valid first-layer data
and `d>=3`. No d=2, reversed-exponent, chart-transfer, literal-integrality,
or W16-wide conclusion is made.
