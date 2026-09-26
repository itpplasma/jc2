# One affine factor between two triangular factors at D0

24 September 2026. **AUTHOR-PROOF; fresh independent review pending.**
Scoped valuation checkpoint only; no authoritative node status is changed.

## Exact claim

Use the literal chart

```text
t=xy,  rho=x^3*y^2,  x=rho/t^2,  y=t^3/rho,
```
at the generic point of `D0={t=0}`. Its residue field contains the
transcendental unit `rho`, and `v=ord_D0` has `v(x)=-2`, `v(y)=3`, and
`v(c)=0` for every nonzero `c` in `C`. The ordered D0 mark requires
`v(XY)=1`.

Let

```text
beta_i(x,y)=(a_i*x+p_i(y), b_i*y+c_i),  a_i,b_i in C^*,
alpha(x,y)=(A*x+B*y+u, C*x+D*y+w),
```
with all coefficients in `C`, `AD-BC != 0`, and `C != 0`. Thus `alpha`
is affine and outside the upper triangular subgroup. Assume the displayed
word `beta_2 o alpha o beta_1` is reduced in the triangular/affine
amalgam: in particular `deg(p_1),deg(p_2) >= 2`, so each `beta_i` lies
outside the affine intersection. Set `d=deg(p_2)` and let `ell_d` be the
leading coefficient of `p_2`. For its output coordinates `(X,Y)`, the
exact leading valuations are

```text
v(X)=-2*d,       v(Y)=-2,       v(XY)=-2*d-2 < 0.
```
Therefore no such reduced word preserves even the ordered D0 mark. This
conclusion is uniform in all allowed coefficients and degrees. The proof
actually needs only that `beta_1` is triangular and that `beta_2` is
nonlinear; reducedness supplies those conditions in the requested word.

## Proof

Write `(x_1,y_1)=beta_1(x,y)`, `(x_0,y_0)=alpha(x_1,y_1)`, and
`(X,Y)=beta_2(x_0,y_0)`. Since `v(y)=3`, every term of `p_1(y)` has
nonnegative valuation, whereas `a_1*x` has valuation `-2`. Hence

```text
v(x_1)=-2,       in(x_1)=a_1*rho*t^(-2),
```
where `in` denotes the leading term. Also `v(y_1)>=0`: it is `0` if
`c_1 != 0` and `3` if `c_1=0`.

The second affine coordinate is

```text
y_0=C*x_1+D*y_1+w.
```
Because `C != 0`, its unique term of valuation `-2` comes from `C*x_1`;
the other terms have nonnegative valuation. Thus

```text
v(y_0)=-2,       in(y_0)=C*a_1*rho*t^(-2).
```
The first affine coordinate `x_0=A*x_1+B*y_1+u` satisfies
`v(x_0)>=-2` (including the possibility of cancellation or `A=0`).

Now `X=a_2*x_0+p_2(y_0)` and `Y=b_2*y_0+c_2`. The leading term of
`p_2(y_0)` has valuation `-2d` and leading coefficient
`ell_d*(C*a_1*rho)^d`. Every lower-degree term of `p_2(y_0)` has strictly
larger valuation, and `v(a_2*x_0)>=-2>-2d`; hence no cancellation can
change the leading term of `X`. Likewise the pole of `b_2*y_0` cannot
cancel with `c_2`. Therefore `v(X)=-2d` and `v(Y)=-2`, which gives the
stated product valuation by multiplicativity.

Since `-2d-2` is never `1`, D0 fails. The E/M residue marks are not
reached: they are additional tests only for a word that first preserves
D0.

## Scope and frontier

- This proves the exact `triangular / affine-outside-triangular /
  triangular` reduced shape above at the literal D0 valuation. It is a
  direct valuation argument over `C`, not a bounded search.
- It does not prove that every reduced Jung word containing a lower
  direction fails D0, classify the full marked stabilizer, construct or
  normalize a Keller source, or imply a JC2 result.
- The first unhandled reduced shapes include `alpha_2 o beta o alpha_1`
  with two non-triangular affine factors, as well as longer alternating
  Jung words. Affine triangular factors that merge into neighboring
  factors also require the appropriate reduced-form analysis.
- Sharpness: this closes the previously identified shortest
  affine-containing `beta_2 o alpha o beta_1` test, uniformly in its
  coefficients and degrees. It adds no information about the other
  alternating patterns.
- Wall: this checkpoint is resolved by the strict valuation separation
  above; the unrestricted affine-interleaving frontier remains open.

## Freeze

The exact base commit, candidate content digest, candidate patch digest,
and input digests are recorded in the adjacent `freeze.json`. The package
is uncommitted and scoped to this result; it is not a proof-graph or queue
promotion.
