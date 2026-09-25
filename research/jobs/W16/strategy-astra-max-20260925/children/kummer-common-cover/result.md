# Two actual source frames: Kummer compositum and normalized cover

25 September 2026. Conditional algebraic theorem for the two actual polynomial
coordinate functions in the W16 source-frame setting. This adds a cover
comparison consumer to the reviewed normalizer-overlap result. It asserts no
noninvertible Keller source and makes no promotion claim.

## Theorem

Let `S=C[x,y]`, `K=Frac(S)`, and let `x_i,x_j` be nonconstant polynomial
coordinates of two actual frames `(x_i,y_i)` and `(x_j,y_j)` on this same
source plane. Let `q_i,q_j >= 1`, choose roots in an algebraic closure
`Omega/K`, and set

```text
alpha^q_i=x_i,  beta^q_j=x_j,  E=K(alpha,beta),
R=S[1/(x_i*x_j)] = O(D(x_i*x_j)).
```

All roots of unity are in `C`, and roots may be rescaled by constants without
changing the generated fields. The fiber product of the two Kummer covers on
this open is

```text
Z = Spec B,  B=R[A,B0]/(A^q_i-x_i, B0^q_j-x_j).
```

It is finite etale over `D(x_i*x_j)`. Its connected components and
normalization are as follows.

1. **Nonassociate divisors.** If `x_i` and `x_j` are not associates in `S`,
   then
   ```text
   [E:K]=q_i*q_j,
   B = R[alpha,beta] is a domain and is the integral closure of R in E.
   ```
   Thus the fiber product is connected; its geometric monodromy map onto
   `mu_(q_i) x mu_(q_j)` is surjective. This holds whether the source curves
   `x_i=0` and `x_j=0` intersect or are disjoint.

2. **Associated divisors.** If `x_j=a*x_i` for `a in C*`, put
   `g=gcd(q_i,q_j)`, `m=q_i/g`, `n=q_j/g`, so `gcd(m,n)=1`, and `l=lcm(q_i,q_j)=gmn`.
   Choose `c in C*` with `c^q_j=a` and write `V=B0/c`. Then
   ```text
   B = R[A,V]/(A^(gm)-x_i, V^(gn)-x_i)
   ```
   is a product of exactly `g` connected components, indexed by `zeta in mu_g`:
   ```text
   B_zeta = R[A,V]/(A^(gm)-x_i, V^(gn)-x_i, A^m-zeta*V^n).
   ```
   Each factor `B_zeta` is a normal domain; its fraction field has degree
   `l` over `K`, and `B_zeta` is the integral closure of `R` in that field.
   Explicitly, for each `zeta` choose integers `a,b` with `n*a+m*b=1`
   and constants `r in mu_(gm)`, `s in mu_(gn)` satisfying
   `r^a*s^b=1` and `r^m/s^n=zeta`. Then it is isomorphic to
   `R[T]/(T^l-x_i)` via `A=r*T^n`, `V=s*T^m`. Such constants exist because
   the exponent matrix with rows `(a,b)` and `(m,-n)` has determinant `-1`.
   Equivalently each component field is `K(x_i^(1/l))`.
   The compositum `E` from any fixed choices of `alpha,beta` is one of these
   components' fields and has degree `l`; the other `g-1` components encode
   the other relative root-of-unity choices. Its deck subgroup inside
   `mu_(q_i) x mu_(q_j)` is, after the above rescaling,
   ```text
   H={(epsilon,delta): epsilon^m=delta^n},
   ```
   a cyclic group of order `l`.

On either case, the displayed algebra is already the normalization on
`D(x_i*x_j)`. The cover is etale there, so every local ring above a point of
this open is regular. This statement concerns only this localization.

## Proof

Each coordinate polynomial is irreducible and hence defines a prime divisor
of `S`. First suppose these prime divisors differ. The discrete valuation
`v_i` of `K` at `(x_i)` has `v_i(x_i)=1`, so `T^q_i-x_i` is Eisenstein and
`[K(alpha):K]=q_i`. At the other divisor `(x_j)`, `x_i` is a unit. The
extension defined by `T^q_i-x_i` is etale over that DVR: its root is a unit
and its derivative `q_i*T^(q_i-1)` is a unit. Thus every valuation of
`K(alpha)` above `v_j` has ramification index one, and `v(x_j)=1` there.
For every prime `p|q_j`, this valuation shows that `x_j` is not a pth power
in `K(alpha)`. Since the field contains all roots of unity, the binomial
criterion gives `[K(alpha,beta):K(alpha)]=q_j`. This proves the product
degree, including when `q_i,q_j` share prime factors.

For the associated case, rescaling by `c` makes both radicands `x_i`. The
ratio `A^m/V^n` is a unit whose `g`th power is one, so the algebra splits by
the pairwise comaximal factors `A^m-zeta V^n`, `zeta in mu_g`. The original
algebra is finite free of rank `q_i*q_j` over `R`. Scaling `A` by an element
of `mu_(q_i)` can send any one factor to any other, since the mth-power map
`mu_(gm) -> mu_g` is onto. The g direct factors therefore have equal
projective rank, namely `l`.

Fix one factor and choose integers `a,b` with `n*a+m*b=1`. Inside this
factor set `T=A^a*V^b`; negative powers are legal because A and V are units
on this open. It satisfies `T^l=x_i` exactly, since `l=n*q_i=m*q_j`.
Put `r=A/T^n` and `s=V/T^m`. Then `r^q_i=s^q_j=1`, `r^a*s^b=1`, and
`r^m/s^n=zeta`. The exponent matrix with rows `(a,b)` and `(m,-n)` has
determinant `-1`; hence these two monomial equations force `r,s` to be
constant roots of unity. Thus A,V are constant multiples of `T^n,T^m`, and
the map `R[T]/(T^l-x_i) -> B_zeta` is surjective. Both sides are finite
projective R-modules of rank `l`; the surjection is an isomorphism (it splits
and its projective kernel has rank zero). Since `T^l-x_i` is Eisenstein at
`(x_i)` over `K`, this algebra is a domain with fraction field of degree
`l`. It is finite etale over `R`, hence regular and normal, so it is the
integral closure of `R` in that fraction field.

In the nonassociate case the same finite-etale argument shows `B` regular;
its generic fiber is the single field just proved, so `B` is a domain and
normal. These finite normal algebras are therefore the integral closures
claimed.

## Source crossings and omitted boundary

The open `D(x_i*x_j)` omits every point on either source divisor, including
their intersections. No local ring over such a point is needed to identify
the normalization on this open, and the normalizer-level theorem in
`actual-overlap/result.md` does not recover a Kummer-cover local ring there.
In particular, for tangent or otherwise nontransverse intersections this
result makes no claim about the normalization of
`S_p[A,B0]/(A^q_i-x_i,B0^q_j-x_j)`.

There is one elementary boundary control where a local answer is justified:
if a closed source point `p` is a transverse intersection, meaning
`x_i,x_j` form a regular system of parameters of the regular local ring
`S_p`, then the fiber product has a unique point above `p`, and its completed
local ring is
```text
C[[A,B0]]
```
because completion and substitution `x_i=A^q_i`, `x_j=B0^q_j` identify the
completed finite algebra with this power-series ring. It is therefore
already normal there. This conditional calculation applies to the cover
fiber product, not to omitted points of the finite normalizer `Y` or to a
chart quotient point. No such transversality is assumed by the theorem.

For an associated pair the two divisors coincide, so there is no crossing
case. Their common divisor is also omitted from `D`; the theorem makes no
extension claim there.

## Closest hostile controls

- **Associated bases:** take `x_j=x_i`, `q_i=q_j=2`. Then `g=2,l=2`, and
  the fiber product is two copies of the same double cover, not a connected
  degree-four cover. This verifies that the nonassociate hypothesis is
  essential and that independent root choices select one component.
- **Intersecting nonassociate divisors:** for frames `(x,y)` and `(y,x)`,
  with `q_i=2,q_j=3`, the divisors meet at the origin, yet on `D(xy)` the
  degree is six and the normalized cover is
  `C[x,y,1/(xy),A,B0]/(A^2-x,B0^3-y)`, a domain.
- **Disjoint nonassociate divisors:** for frames `(x,y)` and `(x-1,y)`,
  with `q_i=q_j=2`, the divisors `x=0` and `x=1` are disjoint and
  nonassociate, and the degree is four; the
  same valuation proof applies.

The first is the failure control for divisor independence. The latter two
distinguish intersection geometry from the function-field criterion.

## Checkpoint, falsifier, and exact remaining gap

**First checkpoint:** for any proposed pair, compute whether the irreducible
source divisors are equal up to a scalar. If not, the two independent DVR
valuations force the full product degree and a connected normalized fiber
product on the common principal open. If they are associated, compute `g`;
the cover has `g` components of degree `l`, and the root choices select one.
The component localizations are explicit finite-etale normal algebras.

**Falsifier:** a nonassociate pair for which `x_j` becomes a pth power in
`K(x_i^(1/q_i))` for some `p|q_j` would invalidate the degree proof; the
valuation above `(x_j)` rules this out because `x_i` is a unit there and the
extension is etale. The associated `q_i=q_j=2` example falsifies any
unqualified product-degree assertion.

**Gap to omitted boundaries:** this comparison is made over
`D(x_i*x_j) subset X` only. It supplies no map from the normalized Kummer
fiber product to the finite normalizer `Y`, no local map at an omitted
normalizer quotient point, and no chart gluing over either omitted source
divisor. The transverse-point calculation is only for the source fiber
product and requires its explicit regular-parameter hypothesis. For
nontransverse points, determining the normalized local rings requires
additional local equations and is outside this result.

## Priority implication

This gives a concrete conditional cover-comparison consumer beyond root
selection: the actual pair of source divisors decides whether two auxiliary
Kummer charts form one cover of degree `q_iq_j` or `gcd(q_i,q_j)` distinct
components of degree `lcm(q_i,q_j)`. It resolves the field/component choice
over the natural common source open but does not bridge q>1 covers to `Y` or
close the actual omitted-boundary gap; W16 remains open.
