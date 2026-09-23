# A three-weight polar-curve obstruction on the Danielewski endpoint

23 September 2026. AUTHOR-PROOF, awaiting fresh independent review. Base
`c5fa5c94`. No claim about unrestricted JC2 or arbitrary bracket-one pairs.

## Contract

Let `S=Spec B`, `B=C[x,v,w]/(x^2 w-v(v-1))`, and `z=2v-1`. The actual
F endpoint `x^2 w=v(v-a)` with `a!=0` is identified by `V=v/a`,
`W=w/a^2`, so `x^2 W=V(V-1)` and `z=2V-1`. For `n>=2`,
`alpha,beta in C*`, and **any** `h in C[z]`, set

    F = w^n + alpha*x + beta*x^2 + h(z).                     (1)

**Claim.** `F` has a critical point on `S`, in the open set `x!=0`.
Hence no `G in B` can satisfy `{F,G} in C*` for the reviewed nondegenerate
Poisson bracket. The same holds if a nonzero constant pencil member of a
proposed bracket-one pair equals (1). The original carrier is this exact
surface, with both retained lines; no source-plane realization is assumed.

The two retained restrictions are `w^n+h(1)` and `w^n+h(-1)`. The nonzero
weights are `-2n,1,2` for `wt(x,v,w)=(1,0,-2)`, so the reviewed D0 two-layer,
balanced three-layer, and maximum-positive-weight-one theorems do not
contain this family. The closest D0/14 critical certificate concerns a
different surface ring. This claim supplies a structural polar test within
the F producer, not the arbitrary-output normalization it still needs.

## Polar curve and critical-point proof

On `x!=0` put `t=x^2w=(z^2-1)/4`; then `(x,z)` are regular coordinates and

    F = t(z)^n/x^(2n) + alpha*x + beta*x^2 + h(z).

The equation `F_x=0`, after multiplying by `x^(2n+1)`, is

    P(x,z) := x^(2n+1)*(alpha+2*beta*x)-2n*t(z)^n=0.       (2)

Put `C={P=0,x!=0}`. No irreducible component of `P=0` is vertical over the
`z`-line: for each fixed `z`, the coefficient `2*beta` of `x^(2n+2)` is
nonzero. Thus on the smooth completion of the normalization of any
component, `z` is nonconstant and has a pole.

Along `C`, the other partial derivative is the rational function

    R = F_z = h'(z) + n*z*t(z)^(n-1)/(2*x^(2n)).            (3)

Dividing (2) by `2*beta` makes `x` integral over `C[z]`, so a place with
finite `z` cannot have a pole of `x`. Every finite point omitted from `C`
therefore has `x=0`; equation (2) then forces
`t=0`, hence `z=1` or `-1`. At a normalization point above one of them,
write `p=ord(x)>0`, `q=ord(z∓1)>0`. Since `alpha!=0`, the leading orders
in (2) give `(2n+1)*p=n*q`. The second term of (3) has order

    (n-1)*q-2n*p = -(n+1)*p/n < 0.                     (4)

`h'(z)` is regular there, so `R` has a pole at every such omitted point.

At any point over `z=infinity`, put `p=-ord(x)>0`, `q=-ord(z)>0`.
Equation (2) forces `x` to have a pole; its highest `x` term has coefficient
`2*beta`, so `(2n+2)*p=2n*q`. The second term of (3) has pole order

    (2n-1)*q-2n*p = (n-1)*q/(n+1),                       (5)

which is strictly between zero and `q`. If `h'` is constant, including
zero, this is the pole order of `R`; if `h'` is nonconstant, its pole order
is `deg(h')*q>=q`, so its leading term cannot cancel (5). Thus `R` has a
pole at every point over infinity as well.

The rational function `R` on the smooth projective normalization of each
component of `P=0` has a pole, hence a zero. It is regular wherever
`x!=0` and has poles at every omitted point by (4)--(5). A zero therefore
lies in `C`. At that point both `F_x` and `F_z` vanish; `(x,z)` are local
coordinates on `S`, so it is an actual critical point. This proves the
claim. Since `{F,G}=1` would make `dF` nowhere zero, no regular mate exists.

## Scope and controls

The example `n=2, alpha=beta=1, h(z)=z^5` has highest `v`-degree from
`h`, with cleared leading coefficient vanishing at `x=0`; it is beyond the
reviewed rational-time leading guard. The proof uses all polar components
and their actual omitted points, so no bounded degree search is promoted.
The `beta=0` mutation returns to D0's reviewed maximum-positive-weight-one
class; the `alpha=0` mutation changes the finite `x=0` order balance. Those
mutations are outside this claim. In dimension three the surface equation
and the complete polar curve used above are absent, so the C3 Keller
control is unaffected.

**First remaining gap:** normalize an arbitrary nonzero constant pencil
member of a hypothetical bracket-one pair into a class covered by a
critical-point theorem, or find another source-specific obstruction for
the three-weight residual. Neither follows from this family calculation.
