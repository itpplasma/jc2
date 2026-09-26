# G11 — saturated quadratic R4 cross-ratio stratum

24 September 2026. **MODE: DISCOVER / FALSIFY. RESULT: checkpoint (ii).**
The exact rational ansatz and the complete marked finite-fibre count are
compatible with the stated S12 carrier. They do not give an exclusion. The
first missing input is a source-derived global coordinate / valuation adapter
for both actual missing primes and all four polar marks.

This note is conditional on the reviewed S12 and T01 contracts below. It is
an author derivation, not an independent review or a status promotion. No CAS,
finite census, or guessed coefficient cutoff was used.

## Frozen sources

- Base commit: `de4c2a107186eeec260021c83740fa3a409a2290`.
- S12 proof: `research/coord-20260924/r4-r5-coverage/proof.md`, SHA-256
  `d7e14fd700f3387cf66d9796106a050fecde51fa06594f78e0b1c062d33a698f`.
- S12 scoped review:
  `research/coord-20260924/r4-r5-coverage/review-luna-low.md`, SHA-256
  `35aefc72084b94dfa827e06d5e22fc6b029595fc2744f65764c589d5ac406d51`.
- S12 dependencies:
  `research/coord-20260924/r4-r5-coverage/dependencies.md`, SHA-256
  `0c0af46bcac96608865c6d105512f4fc976a09a35228c89c4aad202fc6b3d28f`.
- S12 freeze manifest SHA-256:
  `392735e1032c04787a55f13c771cead8316bfbd89b5c9851e1b51d21c74decd9`.
  It pins base `22ab5f66124dcb48d133a94acf256a33e9284522` and patch digest
  `b91e398f23abc011000d531303990a4d3074acd28a7af3f2516765cdec25fbe6`.
- T01 result: `research/coord-20260924/strategy-execution/T01/result.md`,
  SHA-256 `6d43d4c5a6720c7cf584cc3edea7ccaf1655350d00921f7b174e3989f678b51b`.
- T01 fresh review:
  `research/coord-20260924/strategy-execution/T01/review-luna-low/review.md`, SHA-256
  `39e4ca6416aa2e30a72db3bd16eceb123a24a433045809d52dae1a263b1760b3`.
- T01 review freeze SHA-256:
  `24a9a5490f88b7c14481d0c00d2a549d67867507a8c3a9acca97676765d0f63f`.
  It pins patch digest `b5dd1789c66bf3158f88a46c5e359b5b8da3272c5e156019c5325ac14c66e8e4`.
- Global-contact result:
  `research/coord-20260924/strategy-execution/global-contact-pilot/result.md`,
  SHA-256 `b3d35636be806391c05f7a76da34982e50c46e98ac114da9268771cc7fc5a0b9`.
- Its fresh scoped review SHA-256:
  `7b0eab8081493c04bf9b30f436919b40f1ff5fb7487606c36e032fed766ec243`.
- Its review path is
  `research/coord-20260924/strategy-execution/global-contact-pilot/review-luna-low/review.md`;
  review-freeze manifest SHA-256:
  `20557b5ad06ebe3c438785305f20c8f960290c9075c040644ab4816c1c029f0c`;
  it pins patch digest `bcc41392aff64bbd238b9657d55f3e3681ef6dd64474ff5581a98b469c37afe6`.

The startup map and source-transfer contract were also consulted at this base.
The contract's key requirement here is to preserve the original source,
complete missing support, markings, residue degrees, and one common map; a
generic-fibre or target-branch calculation is not itself a source transfer.

## Cross-ratio ansatz and exact five-point relation

Fix T01's ordering of the four generic polar sections as
`t=0,1,infinity,lambda(u)`. In the degree-two/local-degree-one-at-base-
infinity stratum, the allowed S3 relabeling has put
`lambda(infinity)=infinity`. T01 then gives

```text
lambda(u) = a*u + b + c/(u-d),       a*c != 0.
```

Let `r0+, r0-` be the two roots of `lambda=0`, `r1+, r1-` the two roots of
`lambda=1`, and `d` the finite simple pole. Equivalently,

```text
lambda     = a (u-r0+)(u-r0-)/(u-d),
lambda - 1 = a (u-r1+)(u-r1-)/(u-d).
```

All five numbers are distinct in the saturated stratum. Comparing the two
numerators gives the necessary and sufficient coefficient relations

```text
a[(r1+ + r1-) - (r0+ + r0-)] = 1,
d = a[r1+ r1- - r0+ r0-].
```

Thus, for a fixed labelled allocation of the five node values,

```text
a = 1/(r1+ + r1- - r0+ - r0-),
d = (r1+ r1- - r0+ r0-)/(r1+ + r1- - r0+ - r0-),
b = a(d-r0+-r0-),
c = a r0+ r0- + b d.
```

The denominator and `c` must be nonzero; pairwise distinctness supplies the
required simple, uncancelled pole and simple roots. The one S12/T01 node set
must satisfy

```text
{d,r0+,r0-,r1+,r1-} = {0,U(xi_1),U(xi_2),U(xi_3),U(xi_4)}.
```

Here the four `U(xi_j)` are pairwise distinct and nonzero. Up to swapping the
two roots in each fibre and the allowed `lambda -> 1-lambda` relabeling, there
are two incidence types: `0=d`, or `0` is one of the roots of `lambda=0`
(`lambda=1` is equivalent by relabeling). The remaining four values are the
four critical values of `U`. This is an exact incidence statement, not a
120-composition pole census.

The ansatz has simple local orders at each finite marked base value:

| Base value | Cross-ratio boundary | Local parameter on base |
|---|---|---|
| `d` | `lambda=infinity` | `ord_(u=d)(1/lambda)=1` |
| `r0+`, `r0-` | `lambda=0` | `ord_(u=r0±)(lambda)=1` |
| `r1+`, `r1-` | `lambda=1` | `ord_(u=r1±)(lambda-1)=1` |

At base infinity, with `s=1/u`,
`lambda=a/s+b+c*s+cd*s^2+...`; hence `ord_(s=0)(1/lambda)=1`. The degree-two
map has two simple ramification points at
`u=d +/- sqrt(c/a)`, with critical values `ad+b +/- 2 sqrt(ac)`. They are
not among the five node values: every finite preimage of `0,1,infinity` is
simple in T01. They are smooth fibres of the source fibration, not additional
nodes.

## Exact compatibility control

The five-point relation is not intrinsically inconsistent with a degree-five
polynomial having four simple critical points and distinct nonzero critical
values. For example, take

```text
U(z)=z^5-5z,
xi in {1,-1,i,-i},
{U(xi)} = {-4,4,-4i,4i},
lambda(u) = ((-1+i)/16)u + 1/2 + (-1-i)/u.
```

Then `U'=5(z^4-1)` has precisely those four simple critical points;
`lambda` has a simple pole at `d=0`, simple zeroes at `4,4i`, simple
`lambda=1` points at `-4,-4i`, and a simple pole at base infinity. Its node
set is exactly `{0,-4,4,4i,-4i}`. This verifies only the cross-ratio/critical-
value incidence checkpoint. Even choosing `V(z)=z` would verify only the
separate polynomial residue requirements `deg U=5` and `C(U,V)=C(z)`; it
would not produce the same mate `N/L`, a compatible pair of embeddings into
the normalized generic coordinate, disjoint closures on the source, or an
original-plane Keller source.

## Complete finite marked-fibre ledger in this stratum

The five boundary values use all five actual node occurrences, each in a
different fibre. Consequently these are exactly five finite singular fibres;
each has one ordinary node and no one-mark tail. Each fibre is two rational
components meeting at that node, with two of the four polar marks on each
component. With the fixed ordering `P1=0,P2=1,P3=infinity,P4=lambda`, the
partitions and (conditional on the unchanged mate-pole divisor) the component
degrees of `v` are:

| Boundary value | Two polar-mark pairs | Component degrees |
|---|---|---|
| `lambda=0` | `{P1,P4}` / `{P2,P3}` | `m1+m4` / `m2+m3` |
| `lambda=1` | `{P2,P4}` / `{P1,P3}` | `m2+m4` / `m1+m3` |
| `lambda=infinity` | `{P3,P4}` / `{P1,P2}` | `m3+m4` / `m1+m2` |

The degrees are positive and add to `11`; no choice of the ordered positive
tuple `(m1,m2,m3,m4)` is imposed here. The table records the stable marked
fibre and its pole allocation, not an extra exclusion. The compactified
four-mark model has the same `lambda=infinity` pairing over base infinity;
that is not a sixth finite source node.

At the actual missing primes, the local orders available from S12 are:

* `E=A1_w` has `u=w^4`, `v=w^6`; its unique point over `u=0` has orders
  `(ord_w u,ord_w v)=(4,6)`. The pullback of the local cross-ratio boundary
  parameter at `u=0` has order four: it is `lambda`, `lambda-1`, or
  `1/lambda` according as `0` is an `r0`, `r1`, or `d` value.
* `E'=A1_z` has `u=U(z)`, `deg U=5`; at each `xi_j`,
  `ord_(z-xi_j)(u-U(xi_j))=2` and, by the reviewed immersion condition,
  `ord_(z-xi_j)(v-V(xi_j))=1`. The local cross-ratio boundary parameter
  pulls back with order two.
* Since all `U(xi_j)` are distinct and nonzero, `U(z)=0` has five simple
  roots. At each `u=U(xi_j)`, `U(z)-U(xi_j)` has one double root `xi_j`
  and three distinct simple roots. At the same value, `w^4=U(xi_j)` gives
  four simple points on `E`. These are divisor orders on the actual
  horizontal primes; their allocation to the two components of each nodal
  fibre is not supplied by T01.
* Each polynomial projection has one point over base infinity. In the local
  parameters `1/w` and `1/z`, the pole orders of `u` are four and five;
  those of `v` are six and `nu=deg(V)`, respectively. Since `lambda` has
  a simple pole at base infinity, `1/lambda` has orders four and five on
  these two prime normalizations. The four-mark compactification has the
  simple `lambda=infinity` pairing `{P3,P4}/{P1,P2}` there; this is moduli
  boundary data, not a sixth finite source node.
* At the node in the `u=0` fibre, the normalized `E` parameter gives
  `ord_w(u)=4`. In local nodal coordinates `xy=u`, the orders of `x` and
  `y` along the normalization of `E` are positive and sum to four. They are
  `(1,3)` or `(2,2)` or `(3,1)` from the pinned facts alone. If an adapter
  additionally proves that `E` is embedded smoothly at this point, the
  `(2,2)` possibility is excluded. For `E'` at each of its four nodes, the
  pinned fold chart makes it smooth and gives contacts `(1,1)` with the two
  nodal branches.

These data do not give the mutual intersection or contact ledger of the two
missing primes in a ruled surface. Disjointness of `E,E'` in the full
normalizer remains a source fact; their images in a proposed `(u,t)` model
can acquire finite intersections that must be resolved and recorded.

## Both A1 residue embeddings and their open valuations

On the generic rational fibre, retain T01's same-mate equations. For
`m_i>0`, `sum m_i=11`, set

```text
L=t^m1 (t-1)^m2 (t-lambda)^m3,
v=N/L,  N in C(u)[t], deg_t N=11, gcd(N,L)=1,
M=t^(m1-1) (t-1)^(m2-1) (t-lambda)^(m3-1),
W=N_t L-N L_t = c(u) M A^2 B,
A,B monic separable irreducibles, deg_t A=4, deg_t B=5.
```

The two actual residue fields must embed into this same `C(u)(t)`:

```text
A(w^4,alpha(w))=0,       N(w^4,alpha(w))/L(w^4,alpha(w))=w^6,
C(w^4,alpha(w))=C(w);

B(U(z),beta(z))=0,       N(U(z),beta(z))/L(U(z),beta(z))=V(z),
C(U(z),beta(z))=C(z),   C(U(z),V(z))=C(z).
```

Thus the image maps `(w^4,alpha(w))` and `(U(z),beta(z))` are each
birational on their own normalization. This is stronger than two abstract
branch-cycle lists, but it supplies no local valuation for `alpha` or
`beta` at `w=0`, `z=xi_j`, any other finite point, or their points at
infinity. `alpha,beta` are rational functions in their normalization
parameters; the exact pole divisor/degree of the generic `t` coordinate on
either prime is not bounded by S12/T01. The coefficient degrees in `u` of
`N,A,B` and their orders over base infinity are also not bounded. The actual
normalization fixes the generic `t` coordinate after ordering the polar
marks; an arbitrary later PGL2 change is not allowed. What is missing is a
source construction of its rational map on the whole surface and its
valuations, not a further formal change of generic coordinate.

The differential restriction is already exact and should be retained:

```text
(partial_u(N/L))|E  = (3/2)w^2,
(partial_u(N/L))|E' = V'(z)/U'(z).
```

It has order `+2` at `w=0` and pole order two at `w=infinity`. On `E'` it
has a simple pole at each `xi_j`; if `nu=deg V`, its order at `z=infinity`
is `5-nu` (the statement is conditional on that actual value of `nu`, which
S12 does not fix). These are restrictions of a rational differential
coefficient in the generic coordinate; they do not say it is regular at a
fold in the total surface.

For orientation only, the field-generation conditions by themselves permit
unbounded pole orders: if `alpha=w` then `alpha+u^N` still generates
`C(w)/C(u)` and has pole order `4N` at `w=infinity`; if `beta=z` then
`beta+U^N` still generates `C(z)/C(U)` and has pole order `5N` at
`z=infinity`. These additions need not preserve the fixed polar normalization
or the common same-mate equations. They demonstrate only why field generation
and residue maps alone do not furnish the missing valuation bound.

## Why the global-contact formula is not yet available

The reviewed conditional formula on one source-derived birational
`P1_u x P1_t` model is

```text
I_infinity(E,E') = 4*deg(beta) + 5*deg(alpha)
                   - sum_p m_(E,p) m_(E',p),
```

provided both parameterizations are birational, all finite and
infinitely-near common centers are included, and the strict transforms have
no remaining finite intersection. For unequal local slopes, the infinity
contact at each common point is the minimum of the two cross-multiplied
orders; equal slopes require leading coefficients. The formula is reviewed
for its stated common-model contract and for the R4 degree-four anchor. The
S12 rational fibre supplies `C(u)(t)` on the generic fibre, not the needed
source-admissible surface map and complete center table. Separate target
maps `(w^4,w^6)` and `(U,V)` cannot be substituted: their intersection
products are not source intersection data, and generic `Res(A,B)!=0` only
separates the two residue points over generic `u`.

The exact G02 adapter must therefore provide, in one packet:

1. a rational map from the original smooth normalizer to a ruled model
   generated by the **same** polar-normalized `t`, with
   `C(Z)=C(u,t)` and birationality on both actual primes;
2. proof that every modification is supported on the recorded boundary so
   the retained open source is still the original `A2`;
3. all four labeled polar sections, every point over base infinity, and every
   finite and infinitely-near center, with both prime multiplicities at each
   center;
4. component allocation of the extra simple `E,E'` points in each marked
   nodal fibre and the local orders at `w=0`, every `xi_j`, and infinity;
5. the actual same-mate/Jacobian relation on that model and a proof that the
   strict transforms of the two source-disjoint primes are disjoint.

Only then can the conditional contact formula or a coefficient comparison
be applied to this original-plane carrier. A source chart without items 2–5
does not close the transfer gap.

## Exact Euler check: compatible, not an exclusion

The saturated stratum also passes the source compactly-supported Euler
ledger. A generic
completed fibre is `P1`; deleting four polar sections and the degree-four and
degree-five missing divisors leaves 13 points removed, so the generic open
fibre has Euler characteristic `2-13=-11`. Each of the five special
completed fibres is two `P1`s meeting once, hence has Euler characteristic
three. At `u=0`, the removed support consists of four poles, the one point of
`E` over zero, and five simple points of `E'`, so the open special fibre has
Euler characteristic `3-10=-7`. At each `u=U(xi_j)`, it consists of four
poles, four points of `E`, and four support points of `E'` (one double at
the node and three simple), giving `3-12=-9`. Therefore

```text
e_c(A1 minus five node values)*(-11) + (-7) + 4*(-9)
= (1-5)*(-11) - 7 - 36 = 1 = e_c(A2).
```

This is a consistency check, not a proof that the open surface is `A2` and
not a contradiction. It explains why a scalar Euler count cannot finish this
stratum.

## Frontier packet

**ESTABLISHED AT PINNED SCOPE.** The quadratic ansatz, its five-point
coefficient relation, five distinct simple finite boundary values, exact
node/pole pairings, the listed projection orders of `E,E'`, and both
same-mate residue-field equations. The exact example shows the boundary-value
conditions are compatible. The Euler ledger is compatible with `A2`.

**FIRST GAP.** No common source-derived model/valuation table computes the
pole orders of the polar-normalized `t` on both `E,E'`, all finite and
infinitely-near centers, the point allocations at the five nodal fibres, and
all contacts at base infinity while preserving the original `A2` and same
mate.

**FALSIFIER.** A single complete G02 adapter for one labelled pole tuple,
followed by an exact incompatible contact/coefficient condition, would close
this stratum. A target-branch or generic-fibre solution does not.

**NON-CLAIMS.** No coefficient tuple `(m_i)` is excluded; no S12 source is
constructed or ruled out; no same-mate solution is asserted by the example;
no R4-wide or JC2 conclusion follows.

**NEXT ACTION.** Consume G02 only after its common-model and boundary-center
ledger are independently checked. If it fails, preserve the finite node and
Euler ledger above and target precisely the missing source extension rather
than running a bounded coefficient search.

**FREEZE.** Exact base is `de4c2a107186eeec260021c83740fa3a409a2290`.
Candidate SHA-256 and the one-file worktree patch digest are recorded in the
adjacent `freeze.json`.
