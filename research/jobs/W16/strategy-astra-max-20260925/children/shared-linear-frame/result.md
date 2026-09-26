# One simultaneous pole frame for finitely many actual missing primes

25 September 2026. Conditional source-admission result for the finite set of
actual missing primes of one hypothetical plane Keller source. It constructs
a common linear source frame, the Kummer compositum, and chart opens with
local maps in the full common normalization. It does not produce literal-ring
integrality or promote W16.

## Theorem and hypotheses

Let `S=C[x0,y0]` be the actual source ring of one hypothetical plane Keller
pair, let `Y=Spec(A)` be its finite normalizer in `K=Frac(S)`, and suppose its
nonempty boundary has finitely many distinct actual primes
`M_1,...,M_r`. For each `i`, use the reviewed BGV partial open
`V_i=X union M_i`, where `X=Spec(S)`, and its divisorial valuation `v_i` on
`K`. The reviewed results supply the actual one-prime opens and retained
component bundle construction, including the singular chart adapter. I do
not assume their existential chart statement already supplies a common
frame. Below I apply the fixed-fiber bundle construction to the frame chosen
here and verify directly that it keeps the same complementary source
coordinate for every `i`; the exponent and unrestricted-degree beta form
are then derived from the Jacobian.

Then there is a single linear source coordinate
`x=a*x0+b*y0`, completed by one linear complementary coordinate `y`, such
that `v_i(x)<0` for every `i`. The fixed-fiber construction below gives for
each `i`

```text
q_i=-v_i(x)>0,  n_i=q_i+e_i,
x=w_i^q_i,  u_i=w_i^(-1),
y=u_i^n_i*(c_i-beta_i(1/u_i)),  beta_i in w_i*C[w_i].
```

The `q_i,e_i,beta_i` can vary with `i`; the source coordinates `(x,y)` do
not. The construction permits arbitrary degree of each `beta_i`. In
particular, the BGV line-bundle trivialization does not require changing the
original complementary source coordinate separately for each prime: its
fiber coordinate on the actual source chart is this fixed `y`; the chart
coordinate is related to it by the displayed affine-linear transition.
The frame `(x,y)` is a new linear coordinate description of the unchanged
actual source ring and pair: `P,Q` are re-expressed in these coordinates.
This does not assert that the corresponding source automorphism stabilizes
the literal target subring `R=C[P,Q]` setwise; the pair-stabilizer question
remains separate and open.

## Proof of simultaneous choice

For each `i`, at least one of `v_i(x0),v_i(y0)` is negative. Otherwise both
original generators are regular on `V_i`; then `S` lies in `O(V_i)`, while
restriction to the dense open `X` injects `O(V_i)` into `O(X)=S`. This forces
`O(V_i)=S` and, since `V_i` is affine, `V_i=X`, contrary to the nonempty
boundary `M_i`. This is the reviewed pole-coordinate argument, applied to
each actual prime.

Put `m_i=min(v_i(x0),v_i(y0))<0`. In the one-dimensional graded piece of
the valuation ring at degree `m_i`, the initial forms of `x0,y0` give a
nonzero linear functional
`ell_i(a,b)=in_i(a*x0+b*y0)`. It is nonzero because at least one coordinate
attains `m_i`. A linear form fails to have valuation `m_i` only when
`(a,b)` lies in `ker(ell_i)`. This kernel has C-dimension at most one
(the two initial forms may even be C-linearly independent in the residue
field), so its projectivization is empty or one point of `P^1(C)`. The union
of these forbidden points over finitely many `i` is finite. Choose `(a:b)`
outside it. Then `v_i(x)=m_i<0` for every `i`.
Complete `(a,b)` to an invertible linear matrix to obtain one complementary
linear coordinate `y`. No condition on `v_i(y)` is needed.

For each `i`, the map `x=w_i^{q_i}` is the characteristic-zero cyclic base
change in BGV Theorem 11.2(3c). Over the actual source open its normalized
cover is the actual plane with coordinates `(w_i,y)`, because
`S=C[x,y]` and `x=w_i^{q_i}`. The retained-component affine-line-bundle
open of Theorem 11.2(3a), restricted to the `u_i=1/w_i` affine base chart,
has fiber coordinate `c_i`; on the overlap its transition relative to the
source fiber coordinate `y` initially has the form
`c_i=a_i*w_i^d*y+b_i(w_i)`, where `a_i` is a nonzero constant, `d` is an
integer and `b_i` is Laurent polynomial on
`C[w_i,w_i^(-1)]`. Rescale `c_i` and translate it by a polynomial in `u_i`
to subtract the nonpositive powers of `w_i` in `b_i`. This leaves the same
original `y` and gives `c_i=w_i^d*y+beta_i(w_i)` with
`beta_i in w_i*C[w_i]`; no source shear or other change of source fiber
coordinate is used. Since `x=w_i^q_i`, `u_i=1/w_i` and
`y=u_i^d*(c_i-beta_i(1/u_i))`, direct differentiation gives
`dx wedge dy=-q_i*u_i^(d-q_i-1) du_i wedge dc_i`. By the reviewed tame
different calculation and generic etaleness of the Kummer base change,
`J_{u_i,c_i}(P o lambda_i,Q o lambda_i)` has order `e_i-1` at the generic
point of `u_i=0`. Comparing orders in the pulled-back Keller identity
therefore forces `d-q_i-1=e_i-1`, hence `d=n_i=q_i+e_i`. This recovers the displayed
transition with arbitrary-degree `beta_i`, for every prime, while retaining
the fixed `(x,y)` source frame.

## Common Kummer field and source open

Let `L=lcm(q_1,...,q_r)`. Since `x` is a polynomial coordinate, it is prime
in `S`, and `T^L-x` is Eisenstein at `(x)`. Hence
`[K(z):K]=L` for a root `z^L=x`. In one algebraic closure of `K`, choose
this `z` and the compatible roots
`w_i=z^(L/q_i)`. Then `w_i^q_i=x`, so

```text
K_i=K(w_i) subset K(z)=K(x^(1/L)),   [K(z):K]=L
```

for every `i`. This is an actual common field after root choices, not a
claim that any `K_i` is `K`. Over the common principal source open
`D_X(x)=Spec C[x,x^(-1),y]`, the common Kummer cover is

```text
Spec C[z,z^(-1),y] -> D_X(x),   x=z^L.
```

The explicit comparison with the `i`th admitted chart on `u_i!=0` is

```text
w_i=z^(L/q_i),  u_i=z^(-L/q_i),
c_i=z^(n_i*L/q_i)*y + beta_i(z^(L/q_i)).
```

These give the explicit finite maps from the common cover to each pulled
back chart over `D_X(x)`; their degree over the `i`th Kummer cover is
`L/q_i`. The fiber coordinate is recovered by
`y=u_i^n_i*(c_i-beta_i(1/u_i))`. They are not asserted to be isomorphisms
when `L>q_i`. Moreover `gcd_i(L/q_i)=1` by the definition of `L`, so a
Bezout combination of the exponents `L/q_i` expresses `1`; using inverses
inside the fields, this gives `z` as a product of powers of the `w_i`.
Therefore their compositum is exactly `K(z)`. Thus every per-prime chart
uses the same source frame on this common principal open, even when the
`q_i` differ.

## Extension to the full common normalization

Let `Yhat` be the normalization of the actual finite normalizer `Y` in
`E=K(z)`. This is finite over `Y`; its deck group over `Y` is
`Gal(E/K)=mu_L`. Over the actual source open `X`, normalization is explicit:

```text
Yhat|_X = Spec C[z,y],   x=z^L.
```

Indeed `C[z,y]` is finite and normal over `S=C[x,y]` with fraction field
`E`. This supplies the extension across the source divisor `x=0`; its
preimage is the line `z=0`, with ramification index `L`.

For each `i`, put `r_i=L/q_i` and form the actual finite chart map
`kappa_i:A2_(t,c_i)->A2_(u_i,c_i)`, `u_i=t^r_i`, `c_i=c_i`, followed by the
reviewed actual map `lambda_i:A2_(u_i,c_i)->V_i`. Its source has ring
`C[t,c_i]`, normal with fraction field `E`; the field embedding is the
chosen one with `t=1/z`. Since `V_i` is affine, the map
`O(V_i)->C[t,c_i]` extends to the integral closure `B_i` of `O(V_i)` in
`E`: an element of `B_i` satisfies a monic equation over `O(V_i)`, hence
its image is integral over `C[t,c_i]` and belongs to this normal ring.
This gives a unique morphism

```text
fhat_i: Spec C[t,c_i] -> Vihat := Spec B_i,
```

where `Vihat` is the restriction of `Yhat` over the open `V_i` (normalization
commutes with restriction to an open).

Write `beta_i=sum_k b_ik*w_i^k` and
`g_i=gcd(q_i,{n_i-k:b_ik!=0})`, the reviewed stabilizer/tangential degree.
It divides `q_i`; `g_i=1` is the smooth-boundary branch, while `g_i>1`
allows the one isolated quotient point of type `1/g_i(1,-e_i)`.

This morphism is quasi-finite. On `t!=0`, its map to `D_X(x)` is the finite
Kummer map `(z,y)->(x=z^L,y)`, expressed in the chart coordinates by the
displayed formula for `c_i`. On `t=0`, its restriction to the boundary line
`A1_(c_i)` is the reviewed finite boundary map of degree `g_i` onto
`M_i=A1`; for `g_i=1` this has degree one, and for `g_i>1` the only possible
ramification is at the isolated quotient point. These two strata account for
all points, so fibers are finite. Its function-field map is the identity
of `E`, hence it is birational. Since `Vihat` is normal, Zariski's Main
Theorem (quasi-finite birational morphism to a normal variety) makes
`fhat_i` an open immersion. Thus each `Spec C[t,c_i]` is an actual chart
open in `Yhat`, obtained from the already admitted `lambda_i`, not inferred
from formal chart parameters.

The line `t=0` maps finitely and surjectively to `M_i`. Under the open
immersion it is open in the unique divisor component it meets above `M_i`.
Since `Yhat->M_i` is finite, the boundary-line map is proper as a map to
`Yhat` (its graph is closed because `Yhat` is separated over `M_i`); its
image is therefore closed. Being also open and nonempty in an irreducible
divisor, it is the whole divisor `D_i` in `Yhat`. The Galois group `mu_L` acts
transitively on the primes of the integral closure above `M_i`, so the
translates of this chart open cover every divisor above `M_i`. More
precisely, at the generic point each selected component has ramification
index `r_i` and Kummer-cover residue degree `g_i`, hence local degree
`r_i*g_i`; there
are `q_i/g_i` such components, and
`(q_i/g_i)(r_i*g_i)=L`. This agrees with the degree of `Yhat->Y`.
Together with `Yhat|_X=Spec C[z,y]`, the `mu_L` translates of these opens,
for every actual `M_i`, cover all of `Yhat`.

At a smooth boundary point where the admitted chart map is unramified,
choose its tangent parameter `s` so that the chart parameters are local
coordinates. The completed local extension is

```text
C[[u_i,s]] -> C[[t,s]],   u_i=t^r_i,
```

with the second parameter unchanged. At the isolated quotient point, the
reviewed local ring is `C[[u_i,c_i]]^(mu_g_i)` for the action
`(u_i,c_i)->(epsilon*u_i,epsilon^(-e_i)*c_i)`. The chosen normalization
branch in `Yhat` has completed local ring `C[[t,c_i]]`, with map

```text
C[[u_i,c_i]]^(mu_g_i) -> C[[t,c_i]],
```

This homomorphism is the restriction to invariants of the ambient
substitution `C[[u_i,c_i]] -> C[[t,c_i]]`,
`u_i |-> t^r_i`, `c_i |-> c_i`; it does not assert that `u_i` or `c_i`
individually belongs to the invariant subring. Equivalently an invariant
monomial `u_i^a*c_i^b`, with `a-e_i*b == 0 (mod g_i)`, maps to
`t^(r_i*a)*c_i^b`.

This is the invariant inclusion for the inherited subgroup
`mu_(r_i*g_i) subset mu_L` acting by
`(t,c_i)->(delta*t,delta^(-r_i*e_i)*c_i)`: first quotienting by its
`mu_r_i` subgroup gives `C[[u_i,c_i]]`, then quotienting by `mu_g_i` gives
the displayed source ring. Thus the local degree is `r_i*g_i`; the
`q_i/g_i` lifted boundary components give total degree `L`. This also
accounts for the quotient point without treating the chart as the source
plane.

On the overlap with the source chart `Spec C[z,y]`, the gluing is the
explicit substitution
`t=z^(-1)`, `c_i=z^(r_i*n_i)*y+beta_i(z^r_i)`, valid on `D(z)`. Thus the
source line `z=0` and the missing-prime charts are actual opens of the same
`Yhat`, not merely compatible field embeddings.

## Scope, checkpoint, controls, and remaining maps

This closes the existential common-frame gap in the stated per-prime
admission theorem. It does not show that an arbitrary already selected pair
of frames is in one frame, recover its change-of-frame polynomial
automorphism, or preserve the selected cell `q=1,e=2,beta=w`. The common
frame may have any `q_i,e_i,beta_i`; this therefore loses that selected-cell
scope and does not give the missing coefficients of any arbitrary existing
selected frames. Arbitrary high-degree `beta_i` remain allowed.

**First checkpoint:** for each actual `v_i`, form the initial linear
functional `ell_i`; verify it is nonzero and discard its (possibly absent)
kernel point in `P^1`. A common `(a:b)` outside this finite set is the
required frame. As an abstract control, valuations with leading ratios
`in_i(x0):in_i(y0)`
equal to `(1:1)` and `(2:1)` forbid two different slopes; a generic third
slope avoids both. This shows why one may not prescribe the common slope
without checking the actual finite list.

**Falsifier:** a valid valuation with at least one coordinate pole for which
every linear combination has nonnegative valuation would contradict the
nonzero-initial-form argument. Equivalently, a single valuation whose
forbidden locus contains more than one point of `P^1` falsifies the lemma.
The proof identifies the exact reason neither can occur.

The normalized source extension and all chart opens over the omitted
boundary are now explicit after choosing the common actual frame. This still
does not compute coefficients for arbitrary preselected per-prime frames or
assert that the linear source change stabilizes `R`; `P,Q` are re-expressed
in the new frame. Distinct actual missing primes are disjoint by the
reviewed actual-overlap result. No literal-ring integrality producer or W16
exclusion follows here, and the selected cell `q=1,e=2,beta=w` is not
forced.

## Inputs and frozen state

The proof uses the reviewed source-coverage partition, the singular-chart
Luna repair of pole-coordinate existence and the fixed-fiber-coordinate
transition, the actual-overlap accounting of omitted boundary local rings,
and the sibling Kummer common-cover result for the scope comparison. Exact
input digests and the frozen repository state are recorded in `freeze.json`.
No authoritative state or files outside this child were changed.
