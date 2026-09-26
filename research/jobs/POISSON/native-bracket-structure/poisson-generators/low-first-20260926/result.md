# Poisson bracket compatibility on the B2 presentation

26 September 2026. Exact check for
`B2=C[q,w,r]/(f)`, `f=q^2*r-w(w-1)`, with
`{q,w}=q^2`, `{q,r}=2w-1`, `{w,r}=2qr`.

Extend the displayed values by skew-biderivation on `C[q,w,r]`. Direct
calculation gives `{f,q}={f,w}={f,r}=0` exactly, so `(f)` is a Poisson
ideal. The Jacobiator is an alternating triderivation; on the generator
triple its cyclic terms are

```text
{q,{w,r}}=2q(2w-1),  {w,{r,q}}=0,
{r,{q,w}}=-2q(2w-1),
```
whose sum is zero. Thus the bracket descends and satisfies Jacobi.

The presentation and relation alone do not determine a unique bracket.
Uniqueness holds relative to the decoder-Jacobian normalization: half of
the generator Jacobians are exactly `q^2`, `2w-1`, and `2qr`. This is a
structural verification, not a bracket-one candidate or an admission result.

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.
