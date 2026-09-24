# Affine–triangular–affine words at the ordered D0 mark

24 September 2026. **AUTHOR-PROOF; narrowed checkpoint for
SOURCE_AUTOMORPHISM.** No graph status is changed.

## Exact claim

Work over the literal chart

```text
t=xy,  rho=x^3*y^2,  x=rho/t^2,  y=t^3/rho,
```

at the generic point of `D0={t=0}`. Thus `v=ord_D0` has residue field
containing the unit `rho`, with `v(x)=-2`, `v(y)=3`, and `v(k)=0` for
every nonzero `k in C`. The ordered D0 mark requires `v(XY)=1`.

Let

```text
alpha_i(x,y)=(A_i*x+B_i*y+u_i, C_i*x+D_i*y+w_i),
beta(x,y)=(a*x+p(y), b*y+c),
```

where each `alpha_i` is invertible affine, `C_i != 0`, `a,b != 0`, and
`p` has degree `d>=2`. For the output `(X,Y)` of the composition
`alpha_2 o beta o alpha_1`,

```text
v(Y) = -2*d,
v(X) = -2*d     if A_2 != 0,
v(X) = -2       if A_2 = 0,
```

and hence

```text
v(XY) = -4*d    if A_2 != 0,
v(XY) = -2*d-2  if A_2 = 0.
```

Both cases are strictly negative, so this word cannot preserve even the
ordered D0 mark. This is uniform in all allowed coefficients, including
translations and either value of `A_1`.

## Reducedness and proof

Use the Jung–van der Kulk amalgam `Aut(C^2)=Aff *_S E`, where `E` is the
triangular subgroup `(a*x+p(y),b*y+c)` and `S=Aff intersect E`. Since
`C_i != 0`, each `alpha_i` is in `Aff\S`. Since `deg(p)>=2`, `beta` is in
`E\S`. Therefore `alpha_2 o beta o alpha_1` is reduced, with syllable
pattern `A-E-A`.

Write `(x_1,y_1)=alpha_1(x,y)`. The second coordinate has the unique
valuation-`-2` term `C_1*x`, so

```text
v(y_1)=-2,   in(y_1)=C_1*rho*t^(-2).
```

For the first coordinate, if `A_1 != 0`, its `A_1*x` term uniquely
dominates and `v(x_1)=-2`. If `A_1=0`, invertibility gives
`-B_1*C_1 != 0`, hence `B_1 != 0` and `x_1=B_1*y+u_1`. In this case
`v(x_1)=0` if `u_1 != 0`, and `v(x_1)=3` if `u_1=0`. This exhausts
the affine-translation cancellation case. In every case `v(x_1)>=-2`.

Let `lambda` be the nonzero leading coefficient of `p`, and put
`(x_2,y_2)=beta(x_1,y_1)`. The degree-`d` term of `p(y_1)` has valuation
`-2*d` and leading term
`lambda*(C_1*rho)^d*t^(-2*d)`. Every nonzero lower-degree term of
`p(y_1)` has valuation `-2*j>-2*d` for its degree `j<d`, while
`v(a*x_1)>=-2>-2*d`. Thus none can cancel the degree-`d` term, and

```text
v(x_2)=-2*d,  in(x_2)=lambda*(C_1*rho)^d*t^(-2*d).
```

Also `y_2=b*y_1+c` has `v(y_2)=-2` and leading term
`b*C_1*rho*t^(-2)`; the translation has valuation zero if nonzero.

Finally,

```text
X=A_2*x_2+B_2*y_2+u_2,
Y=C_2*x_2+D_2*y_2+w_2.
```

Because `-2*d<-2<0` and `C_2 != 0`, the `C_2*x_2` term uniquely
dominates in `Y`, so `v(Y)=-2*d`. If `A_2 != 0`, the same strict
separation makes `A_2*x_2` uniquely dominant in `X`, giving
`v(X)=-2*d`. If `A_2=0`, invertibility gives `-B_2*C_2 != 0`, so
`B_2 != 0`; now `X=B_2*y_2+u_2`, whose pole cannot cancel with the
translation, and `v(X)=-2`. Multiplicativity gives the two displayed
values of `v(XY)`. The leading coefficients in each case are products
of nonzero constants and powers of the residue unit `rho`, so they do
not vanish.

This also addresses the potentially close subleading cancellation when
`d=2` and `A_1 != 0`: the linear term of `p(y_1)` and `a*x_1` may cancel
at valuation `-2`, but the degree-two term has valuation `-4` and remains
the unique leading term. No assumption on translations is needed.

## Controls and exact new implication

The reviewed `SOURCE_AUTO_AFFINE_FACTOR_D0` control treats the opposite
reduced three-syllable pattern `E-A-E`; its formulas do not apply to this
`A-E-A` composition. The reviewed affine-only stabilizer control
(`row8c-width-orbit`) rules out nontriangular affine maps that themselves
preserve its fuller split marks, but does not rule out composites whose
intermediate frames leave those marks. The reviewed nonlinear-shear
control concerns alternating additive shears, not arbitrary affine
interleavings. None settles this claim.

The new implication is exactly the D0 exclusion of the reduced `A-E-A`
pattern above. Together with the reviewed `E-A-E` exclusion, both
alternating reduced word patterns of syllable length three with each
triangular syllable nonlinear and each affine syllable outside `S` are
excluded from the ordered D0 stabilizer. This is not a classification of
longer reduced words or the full marked stabilizer.

## Package boundary

- **Source/chart:** the stated literal D0 valuation chart only; no Keller
  source is constructed or assumed.
- **Claim/consumer:** the exact reduced `A-E-A` word test for
  `SOURCE_AUTOMORPHISM`.
- **First gap:** longer alternating Jung words, and any argument that
  their intermediate affine/triangular factors preserve or restore the
  other marked charts.
- **Cheap falsifier:** one allowed exact coefficient tuple with
  `v(XY)=1`; the proof's two formulas rule out such a tuple under the
  stated hypotheses.
- **Next test:** analyze a genuinely longer reduced affine interleaving
  by a separate coefficient-complete valuation argument; test additional
  marks only if a D0 survivor appears.
- **Owned output:** `research/coord-20260924/queue/source-normalization/aff-tri-aff/`.

No full stabilizer, source-normalization, or JC2 conclusion follows.
