# The Nori margin on the finite source compactification

AUTHOR-PROOF, 22 September 2026. Base revision:
`f6a32fc40fafbd32a2098e8617a653afc511c728`.
This is an exact bridge, not a positivity theorem or a JC2 exclusion.

## 1. Carrier and statement

Use the actual one-boundary, smooth-normalizer setting. Thus an original
plane Keller map factors as

\[
X=\mathbf A^2_{x,y}\ \subset\ Y\ \xrightarrow{\pi}\
\mathbf A^2_{P,Q},
\]

where the second map is finite, `Y` is smooth, `Y\X=M` is an affine line,
and the only ramified prime is `M`. Its ramification index is `e>=2`, its
residue degree over the irreducible image curve `C` is one, and `M` maps
isomorphically to the normalization of `C`. No auxiliary cover replaces
this finite map.

Let `T -> P^2_target` be the complete target modification used in the Nori
test. Write `C_T` for the strict transform and `E_T` for the full divisor
removed to recover `A^2\C`. Require precisely the following resolution
properties: `C_T` has `n` ordinary nodes, these are unmodified finite
ordinary nodes of `C` and are disjoint from `E_T`, and away from these
nodes `C_T+E_T` is simple normal crossings, with `C_T` smooth. In particular
the entire boundary at infinity, and every finite exceptional divisor, is
retained. The reviewed Nori resolution has these properties.

Normalize `T` in the ORIGINAL field `C(x,y)`, obtaining a finite normal
projective surface

\[
\pi_T:W_T\longrightarrow T.
\]

Let `M_T` be the closure of the prime `M`, and let `D_T` be the sum of all
other primes above `C_T`. Then

\[
\boxed{\quad \pi_T^*C_T=eM_T+D_T,\qquad
D_T\cdot M_T=2n,\qquad
eM_T^2=C_T^2-2n.\quad}                                      \tag{1}
\]

Here `D_T` is reduced, `M_T` is a smooth rational curve, `eM_T` is Cartier,
and intersections are the rational intersections on the NORMAL surface
`W_T`. Formula (1) does not use a self-intersection on the affine surface
`Y`, or the square of a strict transform on a smooth resolution.

Consequently, in the reviewed two-stage setting,

\[
\boxed{eM_T^2=B_\infty-E_{\rm fin}
=mr+\beta-1-E_{\rm fin}.}                                  \tag{2}
\]

This holds without the maximal-index assumption `P_pol=0`. With that
additional assumption and the isolated cusp/node hypotheses of the reviewed
source ledger, it becomes

\[
M_T^2=\frac{mr+\beta-1}{e}-(I+h).                           \tag{3}
\]

The consumer is exactly the established one: `M_T^2>0` gives the positive
Nori margin, a cyclic full affine complement, and the contradiction to the
actual missing-plus-retained transitive action. Positivity is NOT asserted.

## 2. Separation at every resolved boundary corner

Over `T\(C_T+E_T)` the finite map is etale. At a smooth point of `C_T`, or
at a transverse intersection of `C_T` with one component of `E_T`, choose
a sufficiently small analytic polydisc in which these divisors are one or
two coordinate axes. The fundamental group of their complement is `Z` or
`Z^2`.

The meridian of `C_T` acts on the full geometric generic fibre by ONE
`e`-cycle and fixes all other sheets. This uses both the single missing
prime and residue degree one; all other primes are unramified because
their generic points lie in the original Keller open.

In the two-axis case the second meridian commutes with this permutation.
It therefore preserves the support of its unique nontrivial cycle. Thus
the sheets of the missing prime and all retained sheets are in disjoint
orbits of the local complement group. This gives disjoint connected local
finite covers, not merely disjoint generic divisors. Their normal finite
extensions over the polydisc are disjoint as well: normalization extends
each field factor separately. Equivalently, two such factors cannot meet
in a normal local analytic space.

It follows that `D_T` is disjoint from `M_T` at EVERY such corner, including
the infinity corner and all finite exceptional corners. On the missing
local component, the pullback of a local equation of `C_T` has divisor
exactly `eM_T`; hence `eM_T` is Cartier there. The induced finite map from
the reduced missing curve to the smooth axis is birational, so it is an
isomorphism ([Stacks, 0AB1](https://stacks.math.columbia.edu/tag/0AB1)).
This also proves smoothness of `M_T` at these points. One may
describe the component as the normalization of `z^e=a b^k`; no assertion
that this surface itself is smooth is needed.

These arguments also apply at smooth points of `C_T` outside `E_T` with
only the first meridian. No unlisted retained intersections occur there.

## 3. The nodes and the projection calculation

At each remaining node there are two different points of the actual
smooth curve `M`, one for each point of the target normalization. Near
either source point, the selected target branch is smooth and its
parametrization is immersive. Choose target coordinates `(a,b)` in which
the selected branch is `a=0` and the other branch is `b=0`. On the smooth
source use `v=pi^*b` as a coordinate along `M` and write
`pi^*a=u^e h(u,v)`, where `u=0` defines `M`. The Jacobian divisor is exactly
`(e-1)M`, since the finite map is unramified off `M`. Its expression is
`u^(e-1)(e h+u h_u)`. Hence `h(0,0)` is nonzero. Absorbing an analytic
`e`th root of this unit puts the map in the local form

\[
(u,v)\longmapsto (a,b)=(u^e,v).
\]

The pullback of the nodal equation is `u^e v`. Thus the retained divisor
has local equation `v=0` and meets `M` transversely with multiplicity one.
There are two such points per node. Together with Section 2 this proves
`D_T.M_T=2n`, and shows that `M_T` is the smooth normalization of `C_T`.

Finiteness is important in the divisor equality in (1). Every prime in
the pullback of `C_T` dominates `C_T`; no prime can map to an isolated
point. Primes above the target exceptional divisors are not additional
components of this pullback, since a local equation of the STRICT curve
`C_T` is a unit at the generic point of every such divisor. The retained
primes above `C_T` all have coefficient one. This proves its asserted
complete decomposition. It also proves that `eM_T` is Cartier globally:
at the nodes `M_T` lies in the original smooth `Y`, and at every other
point on it Section 2 gives a local Cartier equation. Off `M_T` the
assertion is immediate.

Finally the projection formula, using `pi_T|M_T` of degree one, gives

\[
C_T^2=(\pi_T^*C_T)\cdot M_T=eM_T^2+D_T\cdot M_T.
\]

Here projection is just degree preservation for the pullback of
`O_T(C_T)|C_T` along a finite birational map of proper curves; it does not
assume smoothness of the nodal curve or of `W_T`
([Stacks, 0AYZ](https://stacks.math.columbia.edu/tag/0AYZ)).

This proves (1). Substitution of the independently reviewed target ledger
`C_T^2-2n=B_infty-E_fin` proves (2), and its reviewed equality-case source
ledger proves (3).

## 4. The full original-source graph, with no lost contractions

Take a smooth common resolution

\[
Z\xrightarrow{\rho}W_T,\qquad Z\xrightarrow{\alpha}\mathbf P^2_{x,y},
\]

where both arrows are birational morphisms. Resolving the target finite
singularities may also require blowups over original AFFINE source points;
there is no claim that this entire new graph is obtained by infinity
blowups alone. Let `M_Z` be the strict transform of `M_T`, list ALL
`rho`-exceptional curves as `E_1,...,E_s`, and put

\[
Q=(E_i\cdot E_j),\qquad b_i=M_Z\cdot E_i.
\]

The matrix `Q` is negative definite. Disconnected exceptional blocks are
included; blocks not meeting the pullback of `M_T` contribute zero. The
numerical pullback and the exact square are

\[
\rho^*M_T=M_Z+\sum_i a_iE_i,\qquad
Qa=-b,\qquad
\boxed{M_T^2=M_Z^2-b^{\mathsf T}Q^{-1}b.}                  \tag{4}
\]

Indeed, a pullback divisor has zero intersection with every contracted
curve; expanding its square then gives (4). Since `eM_T` is Cartier, this
is also its ordinary rational Cartier pullback. In particular every
exceptional contribution to the pullback on the smooth graph is present.
One must not replace `pi_T^*C_T` by `eM_Z` plus strict retained transforms
on `Z` and discard the intervening curves.

The ORIGINAL source supplies `M_Z^2<0`: `M_Z` is contracted by `alpha`
to a point of the source line at infinity. It cannot have centre in the
original affine plane, where the open immersion is the identity. It
cannot dominate that line, since a nonconstant polynomial such as `P`
has a pole at its generic point, while `P` is regular at the generic point
of `M`. Exceptional curves of a birational morphism of smooth surfaces
have negative-definite intersection matrix.

Thus the additional source statement needed for the Nori consumer is
precisely the strict correction bound

\[
-b^{\mathsf T}Q^{-1}b>-M_Z^2                              \tag{5}
\]

for the SPECIFIED Nori target modification. The two sides of (5) are on
one complete original-source graph. Neither source `S^3` unimodularity
nor the principal-divisor equations for `x,y` have here supplied (5).
This is an unresolved inequality, not a refutation of its possible
consequences from further original-source information.

## 5. Calibration: why the target model and correction matter

The dependence on the chosen target modification is exact. At a smooth
point of the branch curve the local cover is `(u,v)->(u^e,v)`. Blow up
that target point once, and normalize the base change. In the chart
`a=s b` the new source is the normalization of

\[
u^e=s b.
\]

The strict missing curve meets the cyclic surface singularity of type
`A_(e-1)`. Resolving it gives a chain of `e-1` curves of square `-2`.
The strict missing curve meets an end of the chain. Its square on the
smooth graph has dropped by ONE: resolve the source ideal `(u^e,v)` by
successive point blowups, of which only the first centre lies on the
strict transform of `u=0`. Contraction of the chain adds
back `(e-1)/e`: for this chain `Q`,
`- (Q^{-1})_(1,1)=(e-1)/e`. The latter identity follows directly by solving
`Q a=-epsilon_1`, with `a_i=(e-i)/e`, `1<=i<=e-1`.
The square on the normalized finite cover therefore drops by `1/e`,
exactly as the target self-intersection and (1) require. Omitting the
contracted chain gives the incorrect drop of one.

These extra blowups are NOT part of a claimed minimum finite resolution.
They show why positivity cannot be asserted for an unspecified source
completion, and why (5) must be proved on the prescribed model. This
calibration is a local finite-cover calculation, not an actual Keller
counterexample and not a falsifier of the missing original-source bound.

## 6. Dependencies and novelty boundary

The two-stage target margin, equality-case source ledger, and cyclic
Nori consumer are reused at their existing reviewed scope:

- [Nori source continuation](../../unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/b-nonzero-continuation/nori-source-continuation/proof.md)
  and its [scoped review](../../unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/b-nonzero-continuation/nori-source-continuation/review-luna-20260922/review.md).
- [Full affine-complement consumer](../../unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/b-nonzero-continuation/full-source-extension/proof.md).

The earlier [conductor-companion identity](../../../docs/conductor-companion-intersection.md)
determines finite affine intersections and explicitly does not identify a
compact square. The earlier [resolved-boundary obstruction](../../../docs/obstructions.md)
records an upper bound on a smooth-model square and warns that arbitrary
blowups change it. Neither is being promoted here or used to infer a sign.

The additional statement is (1): after normalizing the COMPLETE Nori target
in the original field, the margin is exactly the rational square of the
missing prime. Its corner separation and its complete exceptional
correction are proved above. This is a universal actual-source adapter
within the stated smooth, one-prime, residue-one sector. The low- and
zero-margin sectors remain open.
