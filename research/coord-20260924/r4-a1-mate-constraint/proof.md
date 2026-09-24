# R4 quadratic cusp-graph mates cannot have the required polynomial residual image

24 September 2026. AUTHOR-PROOF; fresh review required.
Base: `e39a9f6f4b80f6e6ba16d90effbc9971315e6e80`.

## Exact statement

Let `k=C(u)`, let `a,b` be arbitrary complex constants, and put

```
H=t^2+a t+b,       R=H^2-u,       D=t(t-1).
```

There is no rational mate `v in k(t)` satisfying all these conditions:

1. Its poles are exactly `0,1,infinity`, of orders `(1,1,9)`.
2. At the degree-four point `R=0`, its ramification index is three and
   its value is `uH` (one may instead choose `-uH`).
3. Its remaining finite critical point is an irreducible degree-four
   point, with ramification index two and residue degree one over its
   image in the `(u,v)` plane.
4. That residual affine image has normalization `A1`, with `u` a
   polynomial on that normalization.

This excludes every constant quadratic cusp graph in the `(1,1,9)`
pole partition, including all translations and constant terms of the
previous `R=t^4-u` example. It does not exclude arbitrary quartic cusp
points, other pole partitions, or any of the six actual R4 passports.

## Hermite uniqueness retains the same mate

The polynomial `R` is irreducible in `C(u)[t]`: `H(t)^2-u` is linear
in the indeterminate `u`, with constant nonzero coefficient there,
and defines the integral graph `u=H(t)^2`. Its generic derivative is
nonzero, so its four roots over an algebraic closure of `k` are distinct.

Define the following polynomial over `k`:

```
L=uH-HR/2+3HR^2/(8u).
```

Modulo `R^3`, `L^2=u^3`, and `L=uH` modulo `R`. Consequently, at each
root of `R`, the first two derivatives of `L` vanish: differentiate
the congruence and use `L!=0` there, first once and then twice.
This is the unique order-three jet with the chosen cusp value and
vanishing first two derivatives. The ramification hypothesis on `v`
therefore forces `v=L mod R^3`.

Condition 1 writes `v=N/D`, with `N in k[t]`, `deg N=11`, and no
cancellation at `0,1`. Since `D` is coprime to `R`, condition 2 forces

```
N = rem_t(LD,R^3).
```

Indeed `deg R^3=12`, so two possible numerators of degree at most eleven
with these jets coincide. There is no further correction parameter.
The opposite cusp sign only changes `N` and `v` by a minus sign and
does not change the critical points or pole obstruction below.

## The residual critical curve and its two poles

Expansion of this exact remainder gives

```
N'D-ND' = -3 R^2 S/(8u),

S = (2t-1)u + F(t),
F(t) = 9(a+1)t^4
     + (4a^2-6a+8b-10)t^3
     + (-5a^2+2ab-5a-10b)t^2
     + (-4ab-2b^2)t + b^2.
```

All identities take place in `C(a,b,u)[t]`; the accompanying symbolic
check verifies this displayed identity and the cusp jet independently
by polynomial differentiation and division. Since the prescribed
critical point is irreducible of degree four, `S` must be irreducible
of degree four as well. It is not allowed to split off a section.

The coefficient of `t^4` is `9(a+1)`, and

```
F(1/2)=-(a+1)(12a+24b+11)/16.
```

The exceptional cases cannot evade the obstruction:

* If `a=-1`, then
  `S=(2t-1)(u-b^2+4bt^2-4bt)`. Its degree is at most three and it
  cannot be the required irreducible quartic.
* If `a!=-1` and `12a+24b+11=0`, then `2t-1` divides `S` in `k[t]`.
  Its remaining factor has degree three; again condition 3 fails.

In every other case the irreducible residual curve has function field
`C(t)`, with

```
u=U(t)=-F(t)/(2t-1).
```

This rational function has exactly two poles on `P1_t`: a simple pole
at `t=1/2`, and a pole of order three at infinity. There is no
cancellation, by the nonvanishing statements above. Its degree is four.
Put `V(t)=v(U(t),t)`. Condition 3, residue degree one, says exactly
`C(U,V)=C(t)`. Thus the smooth projective normalization of the residual
image is this very `P1_t`, and the pole divisor of its coordinate `u`
has two distinct supporting points.

If its affine normalization were `A1`, its projective completion would
remove just one point. A regular coordinate function `u` on `A1` can
have poles only at that point. The two poles of `U` contradict
condition 4. This proves the statement. If residue degree one fails,
condition 3 already fails, so no assumption about a hidden quotient
of `C(t)` is being made.

## Source boundary, novelty and remaining adapter

The reviewed five-horizontal R4 adapter supplies poles at `0,1,infinity`,
two degree-four critical points with normal indices three and two, and
the residue-one polynomial residual image. It does **not** supply pole
partition `(1,1,9)` or the equation `R=(t^2+a t+b)^2-u` with constant
coefficients. The latter says that the marked coordinate `t` itself
parametrizes the cusp missing curve and that the cusp parameter is
quadratic polynomial in that coordinate. Rationality alone supplies
neither assertion.

Hence the result is a strengthened generic-family obstruction, not an
original-source admission theorem or a passport exclusion. Its new
information beyond the generic mate control is the polynomial `A1`
normalization of the residual image. Special-fibre extension remains
unattempted because this family already fails that necessary condition.

Dependencies: `../r4-global-mate/proof.md` and its fresh scoped review
are the closest control; `../r4-joint-triad-incidence/proof.md` retains
the six passports. The actual-source contract is
`research/autonomous-20260923/astra-triad-all-noncoordinate/r4-five-horizontal/`.
The registry was checked for the quadratic-graph and mate mechanisms.
This scoped statement makes no universal JC2 or dimension-free claim.
