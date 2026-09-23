# Independent Luna review: exact topology replacement for N3 sample braids

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.** The analytic packet proves the required
complement-group claims on U5 and U7 without relying on the earlier guarded
braid-word computations. Consequently the original N3 implication applies on
those strata, conditional on its already-reviewed source-local Theorem A and
finite-normalizer inputs. No claim is made on the discriminant or on other
ramified support.

## Frozen inputs and independence

Reviewed `research/autonomous-20260923/n3-certified-topology-low/proof.md`
against base `585d44de8793d13df3881cf9e296446de42c5ec3`; the frozen candidate
patch SHA256 is
`3aa87464f02da8a1bf7f7c4614c028f2867d6ebce52ee5774952d8d52bdd7cac`.
The hash matches `candidate.patch`; `freeze.json` records proof SHA256
`82f59fff88ac07bc125de7e5db94b2e08fdfb4a088ca9437deef3ba348aa64db`.
The prior Luna review was `research/coord-20260922/bl2-r7-nodal-iii-star-deck-lemma/review-luna/review.md`.
I used it to identify the old numerical dependency and checked the new exact
argument independently. The relevant hostile controls are the cuspidal (L)
pair in that upstream proof and its review: there is no separate transverse
F,E crossing there to supply the third commutation used below.

## Reconstruction of the exact deck presentation

At `(b,e)=(2,0)`, set `f=x(x+1)^2` and `g=(x-2)(x+2)^2`. The quotient by
`y -> -y` gives the three graph sections `E:Y=0`, `F:Y=f`, `G:Y=g`, with
`f-g=5x+8`. For `x<-2`, `f<g<0`, so the order is `F,G,E`. The only collisions
are at `-2,-8/5,-1,0,2`: respectively `G/E` of order two, `F/G` simple,
`F/E` of order two, `F/E` simple, and `G/E` simple. The signs of the factors
and the simple zero of `f-g` certify the table's adjacent pairs and show that
no other real or complex collision occurs.

At a contact of order `m`, the relative graph difference winds by `m*pi`
along the chosen semicircle, so the transported basis changes by `T^m` (up to
the simultaneous sign convention); a full loop gives `T^(2m)`. The given
Artin formula shows `T^2` simultaneously conjugates the pair. Starting with
the free fibre basis `(a,b,c)` after `-2`, the `-8/5` node imposes `[a,b]=1`
and leaves the transported tuple `(b,a,c)`. At `-1`, the order-two transport
on `(a,c)` gives a simultaneous conjugate `(u,v)`; the simple crossing at
zero imposes `[u,v]=1`, hence `[a,c]=1`. Modulo this relation the order-two
transport is trivial and the crossing at zero swaps the pair, giving
`(b,c,a)`. The simple crossing at `2` imposes `[b,c]=1`. Thus all three
graph meridians commute. The order-two relations hold in this abelian
quotient, and every full local monodromy preserves graph labels, so its
conjugation relations also hold there. Van Kampen gives exactly `Z^3` for
the downstairs graph complement.

The map `(x,y)->(x,Y=y^2)` is the unbranched double cover after deleting
`E` downstairs and `y=0` upstairs. In the abelian downstairs group, the
cover subgroup has basis `e_E^2,e_F,e_G`; putting back `y=0` kills `e_E^2`.
The complement of the two lifted components therefore has group `Z^2`.
This verifies the U5 deck sample without a group simplifier or braid-word
engine.

## Bounded isotopy and the full nearby complement

For `|x|<=3`, the estimates `|f|<=48`, `|g|<=125` put every point of the
curves in `|y|<13` for `|e|<1`; hence the fixed `|y|=20` face stays disjoint.
At `e=0`, the only singular points in the compact cylinder are the two
self-nodes and the two distinct mutual transverse intersections at
`x=-8/5`, `y^2=-72/125`. The self-nodes persist (one fixed and one translated
by `e`), and the two mutual intersections persist by the implicit-function
theorem since `y != 0` and `(f-g)'=5`. Compactness away from these points
excludes additional singularities for sufficiently small `e`. The vertical
boundary `|x|=3` is transverse to every branch and there are no horizontal
boundary intersections.

The packet's parameter-dependent local coordinates at each transverse node
give a vector field with parameter component one tangent to both moving
branches. Away from nodes the implicit-function theorem gives tangent lifts;
at the boundary these can be chosen tangent to the boundary. A partition of
unity preserves these affine tangency conditions when the cover is chosen
adapted to the nodes. Integrating on the compact cylinder gives an ambient
isotopy of pairs. Thus the bounded-base complement has the same group `Z^2`
for all sufficiently small complex `e`, including nonzero values. This
argument requires no equisingularity at infinity.

For each fixed small nonzero `e`, affine van Kampen for the monic degree-four
projection in `y` says a regular vertical fibre generates the full affine
complement group. It lies over the interior of the chosen disk, so the map
from the bounded-base group to the full group is onto. The two functions
`y^2-f(x)` and `(y-e)^2-g(x)` give a winding map from the full group to
`Z^2`; meridians at smooth points belonging to only one component map to
the two standard generators. The composite from the bounded group `Z^2` to
this `Z^2` is surjective, hence an automorphism. Both intermediate
surjections are therefore isomorphisms. This proves the full nearby group
is `Z^2` even if additional mutual intersections occur outside the bounded
base.

## Stratum propagation, scope, and controls

At `(2,0)`, every factor of the displayed discriminant is nonzero. Therefore
small nonzero `e` gives a point of U7 with group `Z^2`; connectedness and the
original packet's exact parameter-constancy argument propagate that group
throughout U7. On U5, the deck computation propagates by the same argument
on the connected five-punctured `b`-line. The rational point `(1/3,2/5)` is
in U7: all factors are positive, including
`b^3+2b^2+b-e^2=292/675`. Thus both requested sample conclusions follow.

Together with the original Lemma N, this excludes an actual plane Keller
source whose complete ramified support is exactly the displayed nodal III*
pair on U5 or U7, allowing extra unramified missing curves, at every degree
and excess. This remains conditional on the reviewed source-local Theorem A
and finite-normalizer monodromy inputs. It does not prove JC2 and gives no
conclusion on `Delta`, the cuspidal `b=-2/3` profile, other nodal partners,
or additional ramified components.

The cuspidal (L) control does not satisfy the exact wiring hypothesis: its
triple zero has no separate simple `F/E` crossing, so the relation forcing
`[a,c]=1` is absent. The three-dimensional normalization control likewise
has neither this plane graph presentation nor its plane-curve van Kampen
input. Neither control contradicts the stated implication.
