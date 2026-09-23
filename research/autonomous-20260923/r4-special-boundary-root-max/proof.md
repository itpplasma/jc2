# R4: the root theorem cannot enter through a resolved output pencil

24 September 2026. **AUTHOR-PROOF; independent review required.**
Owner: `r4_special_boundary_root_max`.
Writing base: `008ccc7c5b396f4910d3e938f1f2c3f15261c4b1`.
No R4 exclusion, complete hostile R4 source, or JC2 conclusion is claimed.

## Exact implication and frontier packet

**Carrier.** The unchanged original Keller plane `X=A2_(a,b)`, its
outputs `(u,v)`, and the normalization `Y` of `C[u,v]` in `C(a,b)`.
For the R4 application retain the reviewed complete primes

```
E:  (e,f)=(3,2), image v^2=u^3, deg(u|E)=4, deg(v|E)=6;
E': (e,f)=(2,1), deg(u|E')=4.
```

Here the degrees on `E,E'` are function-field degrees, already including
the residue degrees. The five-horizontal adapter identifies both primes
as horizontal curves on `T=A1_u x P1_t`. Its vertical omissions are all
retained in the present argument.

**Result.** On every smooth boundary completion of `X` where the map
`u` to `P1` is resolved, the indeterminacy of `v:S -->> P1` lies in the
polar support of the original volume form. Consequently no sequence of
boundary blowups of a common model over `T` can produce an RM entrance
at a point where that form is holomorphic. This includes intersections
of boundary components of nonnegative order, as well as free points.

**Additional exact budget.** On an arbitrary original-source model, an
RM root with volume order at least two is impossible in R4. At order
one it is necessarily the single first exceptional prime `E(3,2)`:
both output pole orders and their root multiplicities are `(4,6)`.
Its restrictions to that exceptional curve are fourth and sixth powers
of one affine parameter, up to the compatible nonzero constants.
An exact rational constant-Jacobian control realizes this local survivor.

**First gap.** There is no producer of a contrary source boundary model
or leading face. A useful new source step must make the actual
horizontal prime(s) exceptional over a point where `u` is itself
indeterminate, and use original global polynomiality to force a root
configuration outside the surviving budget. Resolving `u` further
cannot achieve that change of carrier.

**Falsifier.** For the first result, an indeterminate mate at a
holomorphic-volume point on a `u`-resolved actual source with no vertical
missing prime. For the order-one budget, a genuine root with any
multiplicity vector other than `(4,6)` under the complete `{3,2}` budget.

The information beyond the Low horizontal-order calculation is a
statement about every special point and every further blowup, not only
the five generic horizontal valuations. It does not infer that the
full R4 hypotheses are consistent or incapable of yielding a different
contradiction.

## 1. A resolved-pencil obstruction at every holomorphic-volume point

The following statement does not need the numerical R4 budget.

**Theorem H.** Let `(u,v)` be an original polynomial Keller pair, and
suppose `u` is nonconstant on every missing prime of its actual `Y`.
Let `S` be a smooth boundary completion of the same `X` on which
`u:S -> P1` is a morphism. Write `omega=da wedge db`. Then

```
Indet(v:S -->> P1) is contained in Supp(div_infinity(omega)).   (H)
```

The assertion is local at each point of `S`; it therefore also applies
to a nonproper boundary model that embeds in such a completion.
At a boundary crossing, holomorphic means nonnegative order on every
local component, not just on one selected component.

**Proof.** Suppose `v` is indeterminate at `p` while `omega` is
holomorphic near `p`. Resolve the pencil of `v` by point blowups over
`p`. There is an exceptional curve `C` with nonconstant `v|C`.
For example, write `v=A/B` with coprime local numerators. At a base
point both vanish; a generic member `A-lambda B=0` has a branch
through `p`. On the resolution, a generic such member can meet the
exceptional fibre only on a component on which `v` is nonconstant.
Otherwise its finitely many exceptional component values would
exclude every generic `lambda`.

The pullback of `omega` has positive order on every exceptional
component above `p`: the first blowup adds one to its nonnegative
multiplicity at the centre, and every subsequent centre over `p`
lies on an already positive exceptional component. There are no
local poles whose pullback could subtract from this order.

Since `u` was a morphism before the blowups, its restriction to the
whole exceptional fibre is the single value `u(p)`. If this value is
infinite, write at the generic point of `C`

```
u=z^(-m) U(z,s),  m>0, U(0,s)!=0;
v=v_0(s)+O(z),   v_0 nonconstant.
```

The leading coefficient of `du wedge dv` is
`-m U(0,s) v_0'(s)` at order `-m-1`. It is nonzero in
characteristic zero. This contradicts both the positive form order
and `du wedge dv=kappa omega`.

If `u(p)=c` is finite, both outputs are finite at the generic point
of `C`, and its image is the vertical affine line `u=c`. The
same-normalizer dictionary used in reviewed Theorem RM applies:
resolve both output maps and take their Stein factor; its affine
part is exactly `Y`. A curve with nonconstant `v` is not contracted
in the birational factor. Thus `C` gives an actual prime of `Y`,
with its identical valuation and residue field. It is missing,
since its centre on the original completion is outside `X`.
Its `u`-restriction is constant, contrary to the hypothesis.
Both alternatives are impossible, proving (H).

In particular, at a smooth lone boundary point with
`omega=z^k U dz wedge dw`, `k>=0`, an output pole with a positive
leading root is a pencil base point. Theorem H excludes such a
root for `v`, and `u` has no pencil base point because it is already
a morphism. This argument also covers a crossing where the form is
holomorphic; Theorem RM's lone-boundary-coordinate hypothesis is
not being silently extended to that crossing.

## 2. Application to the complete R4 ruled model

Both actual missing primes have `u`-degree four. Thus Theorem H
applies. Take any smooth common boundary model of the original
plane and the five-horizontal ruled model, obtained by resolving
their birational correspondence. Compactify the base if necessary.
Its map to `P1_u` is a morphism. Every further point blowup preserves
that property.

An exceptional divisor over a finite ruled point `u=c` is vertical
for `u`; one above `u=infinity` maps to infinity. It cannot be one
of the two original primes, whose residue of `u` is transcendental
over `C`. In particular, the four geometric points in a generic
fibre of `H_E` are not four different divisorial valuations that
could become vertical primes. They are the points of one horizontal
prime after base change.

At an intersection of a polar section with a missing horizontal
curve the form may still have a pole. For example, if their form
orders are `-alpha-1` and `2` and they meet transversely with no
other form divisor, the first exceptional has order `2-alpha`.
Even when this is nonnegative, a leading root at a point where
the total form is holomorphic is excluded by Theorem H. Remaining
base points must lie on the polar support, possibly at a crossing
with a negative-order strict transform. Merely raising the order
of one exceptional component does not move a base point off that
support. Coefficient poles along special `u`-fibres must be counted
as part of that same support.

This retires the proposed operation “refine the resolved ruled
model until positivity itself provides an RM entrance.” It does
not retire a global incidence contradiction that proves some base
point must lie off the polar support. No such incidence producer
is established here.

## 3. The exact order-one residual on an unresolved model

Now let `S0` be any original-source boundary model, without assuming
that `u` is resolved. At a smooth lone boundary point `p` choose
parameters `(z,w)` with

```
omega=z^k U(z,w) dz wedge dw,  U(0,0)!=0, k>=0.
```

Suppose one output has a positive pole and a positive leading root
at `p`. The reviewed RM theorem produces a nonempty set of actual
missing primes centred there, each with `e>=k+2`.

If `k>=2` this is impossible, since the complete R4 index menu is
`{3,2}`. If `k=1`, the only possible prime is `E`, of index three.
The first blowup over `p` has form order two; every later
exceptional valuation has order at least three. The valuation of
`E` has form order `e-1=2`, so it is exactly the ordinary first
exceptional valuation. It is not merely an unknown later divisor
with `v_E(z)=1`.

Both coordinates are nonconstant on `E`, with degrees four and
six. Thus both output pencils must be indeterminate at `p`.
Since their poles locally are supported only on `z=0`, each has
a positive pole and a positive leading root there. RM gives

```
(h_u,h_v)=(4,6).                                             (1)
```

Their exact pole orders equal these numbers. To see this without
assuming a Laurent normal form, write one output as `z^(-r) H(z,w)`.
In the first blowup chart `w=z s`, its finite restriction to the
exceptional curve is the homogeneous degree-`r` Taylor part of `H`
evaluated at `(1,s)`.
If the leading root has multiplicity `h`, the term `w^h` makes
finiteness imply `r<=h`; the restriction has degree at most `r`.
Its actual degree is `h` by (1), so `h<=r` as well. Therefore

```
(r_u,r_v)=(h_u,h_v)=(4,6).                                  (2)
```

For completeness the exceptional parametrization is also forced.
Let its finite affine coordinate be `s`, and put `u_0=u|E`,
`v_0=v|E`. These are polynomials of degrees four and six; the pole
of either can only be at its intersection with the old boundary.
The cusp equation gives `u_0=q(s)^2`, `v_0=q(s)^3`, with `q` a
degree-two polynomial. For example `q=v_0/u_0` is rational and
integral over `C[s]`, hence polynomial.

Write `v^2-u^3=z^3 K(z,s)` in this first blowup chart. The normal
index is three, so `K_0(s)` is a nonzero polynomial. The leading
coefficient of `du wedge dv` there is a nonzero constant `C` times
`z^2`, since `U(z,zs)|_(z=0)=U(0,0)`. Comparing that coefficient
in `du wedge d(v^2-u^3)=2v du wedge dv` yields

```
-3 q'(s) K_0(s)=C q(s)^2.                                  (3)
```

Thus the unique root of `q'` is also a root of `q`. The quadratic
is `q=c(s-s0)^2`, `c!=0`. The restrictions are consequently
`c^2(s-s0)^4` and `c^3(s-s0)^6`. This is a single residue-two cusp
prime, not two index-three primes.

The argument uses the complete same-normalizer index menu and the
same fixed output `u`; an arbitrary target change does not preserve
the displayed projection degrees.

## 4. An exact local survivor and its global polynomiality failure

Use the previously reviewed finite cusp germ, with variables `(z,s)`:

```
p=s^4+zs,
q=s^6+(3/2)zs^3+(3/8)z^2,
Jac_(z,s)(p,q)=-(3/4)z^2,
q^2-p^3=z^3(8s^3+9z)/64.                                  (4)
```

Its branch `z=0` has normal index three and parametrization
`(s^4,s^6)`, hence residue degree two over the cusp. The polynomial
map in (4) is finite: elimination gives the monic equation for `s`
displayed below, and `z` then satisfies
`z^2+4s^3 z+(8/3)s^6-(8/3)q=0`. Consequently `C[z,s]` is the
full finite normalization in its own fraction field. If the source
is the etale open `z!=0`, this is its one missing prime. Blow it down
with `w=zs`. On the punctured chart the same rational functions are

```
p=w^4/z^4+w,
q=w^6/z^6+(3/2)w^3/z^2+(3/8)z^2,
Jac_(z,w)(p,q)=-(3/4)z.                                    (5)
```

There is exactly the order-one `(4,6)` root of (1)--(3), resolved
by the first exceptional. The generic `p`-fibre has four endpoints
there and the generic `q`-fibre six; these are absorbed by ONE
actual cusp prime of the finite germ, with residue degree two.

The loss of the global source hypothesis can be seen explicitly.
Take the birational original-plane chart

```
x=1/z, y=z^3 w,  dx wedge dy=-z dz wedge dw.
```

Then (5) becomes the rational constant-Jacobian pair

```
p=x^16 y^4+x^3 y,
q=x^24 y^6+(3/2)x^11 y^3+3/(8x^2),
Jac_(x,y)(p,q)=3/4.                                        (6)
```

It is regular on `x!=0`, but its mate has a genuine pole on the
retained source line `x=0`; the first coordinate is critical all
along that line. It is not an original-plane polynomial Keller
pair. Its finite-germ degree is eight, not eleven, and it has
neither the R4 partner nor the five-horizontal global configuration.
Thus this is a sharp control for the local order-one conclusion,
not a control realizing the full R4 contract.

The checker verifies (4)--(6) directly. As an independent behavioral
oracle it eliminates `z` from the finite germ, obtaining

```
s^8-6p s^4+8q s^2-3p^2=0.
```

The displayed equation is irreducible over `C(p,q)`: over `C(p)`
it is primitive as a polynomial linear in `q`, with coprime
coefficients `8s^2` and `s^8-6p s^4-3p^2`. Its quotient is a
domain after inverting `s`, and that primitivity gives irreducibility.
It follows that the field degree is eight. Independently, at
`(p,q)=(1,2)` the polynomial has eight distinct nonzero roots,
each recovering a unique `z=(1-s^4)/s`. It also counts generic
exceptional endpoints directly and reads normal index three from
the pullback of the implicit cusp equation, independently of the
Jacobian order.

Two further exact calibrations identify the hypotheses of H.
The rational pair `(u,v)=(z^3,w/z)` has form `3z dz wedge dw`
and a root on a `u`-resolved model, but its first exceptional maps
onto the forbidden vertical line `u=0`. Conversely, the original
identity plane map in the infinity chart `(u,v)=(1/z,w/z)` has
no missing prime and a mate base point, but form
`-z^(-3) dz wedge dw`; its dicritical maps to `u=infinity`.
Dropping either the no-vertical-prime condition or holomorphicity
therefore defeats Theorem H.

## Scope and next distinct source input

The result rules out every RM entrance on holomorphic-volume points
of a `u`-resolved model of the actual R4 source. It does not rule
out singularities of the ruled boundary, special fibres, retained
contracted components, or global incompatibility among them.
It also does not show that the full R4 hypotheses fail to force a
root by a different global argument.

The remaining useful source condition is explicit: a lawful
original-plane boundary contraction must make at least one actual
horizontal missing prime exceptional above an indeterminate point
of BOTH output pencils. At order one the root must then depart
from the saturated single `(4,6)` branch to yield a contradiction;
at order zero the larger RM budget still has to be analysed or
violated. Producing that contraction and an incompatible face from
the original polynomial triad remains OPEN. Arbitrary blowups of
the ruled fibration are not such a producer.

The dimension-two inputs are point blowups and their volume
discrepancies, curve-pencil dicriticals, and the actual surface
normalizer. No implication about the three-dimensional control is
made. Only the coordinator may promote this author packet after
a fresh independent review. No authority file, index, commit or
remote branch is changed.
