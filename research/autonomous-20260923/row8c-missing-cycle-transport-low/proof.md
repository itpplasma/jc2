# The same missing cycle from a standard cusp to infinity

23 September 2026. AUTHOR-PROOF, pending independent review.
Frozen base: `616c3f5845b28492067a7131d5a6bee8bb490463`.
Owner: row8c_missing_cycle_transport_low. No authoritative status changes.

## Claim and precise scope

Let pi:Y->A² be the finite normalizer of an actual plane Keller map
F:X=A²->A². Its missing primes are disjoint copies of A¹. Suppose one
component C of the complete nonproper divisor D has a polynomial
normalization of coordinate degrees (2,3), and has a cusp. Assume its cusp
p does not lie on another component of D. Fix ONE actual missing prime
M over C, with normalization residue degree one and normal index e=3.
No smoothness assumption on Y at the point of M above p is imposed.

Then the regular weighted Seifert fibre h_infty on the peripheral torus
of C at infinity acts trivially on the SAME three-letter meridian cycle
S_M belonging to M. More precisely, in the one tube constructed below,

    rho(h_infty)|S_M = rho(tau h_p tau^-1)|S_M = identity,

where h_p is the local cusp centre, and tau is the specified tube
connector. Both sides are based at the same target point. This is equality
of restricted permutations, not equality of ambient fundamental-group
classes. The ambient classes may differ by crossing factors.

Consequently any lifted Seifert piece adjacent to this M-torus has fibre
degree o=1, provided its target fibre is the weighted (2,3) fibre just
specified. In particular the o=3, e=3 leaf of w9r3 (N) cannot attach to
such a cuspidal C. This conclusion does not require smooth Y. It is not
a claim that every C of local cusp type (2,3) has this global form, nor
that every row-8c target piece has this fibre marking.

The exact geometric input beyond an anonymous peripheral action is the
actual disjoint prime M and its residue-one identification with C's
normalization, together with the global degree-(2,3) presentation.
The consumer is the cuspidal subcase of the marked (N) leaf. The first
checkpoint is its meridian-framing correction: it is +3 at BOTH ends,
so the net correction is zero, not an omitted meridian.

## Inputs and source scope

We reuse the unchanged scoped local cusp lemma and review:

* `research/coord-20260922/w11r3-row8c-cusp-orbit-lemma/proof.md`;
* its `review-opus/review.md` (LC-normal and LC-lens pass, including a=0).

Actual Y has cyclic quotient singularities at missing points, hence lens
links (S³ at a smooth point), in the repaired actual-source chart scope:
`research/autonomous-20260922/singular-chart/01-singular-source-retained-chart.md`
and `review-luna/review.md`. The reviewed same-source dictionary
`research/a1-20260923/chart-tail-dictionary-low/{proof.md,review-astra/review.md}`
explicitly identifies this same germ and its quotient link. We use only
that link consequence, not its infinity cap formula or smooth-Y chart.

Closest frame control is C/285, the reviewed common normal-tube repair.
The cross-component retained-curve control in
`research/autonomous-20260923/row8c-fable-b-route-control-low/proof.md`
is respected: we do NOT transport the entire retained set through
crossings or claim that all inverse-component branching is cuspidal.
Fable advice §1.2(B) and bb2-r8c-B-cusp-monodromy §2 motivate the product,
but no unproved curve-cover assertion from them is an input.

## 1. Global normal form and the one marked tube

Write the polynomial normalization as (P(t),Q(t)), with degrees 2 and 3.
At a cusp both derivatives vanish at its preimage t0. Translate t0 to 0
and the cusp to the origin. Then P=a t², Q=b t³+c t² with a,b nonzero.
Rescaling and replacing Q by Q-(c/a)P is an affine target change, giving

    C: (x,y)=(t²,t³),       f=y²-x³.

Thus C has exactly this one finite singular point. This proof requires
actual coordinate degrees (2,3); a local Puiseux pair alone is insufficient.
The equivalent hypothesis that this marked global normal form has already
been supplied also suffices.

Use the explicit tube coordinates

    Phi(t,z)=(t²,t³+z),          t != 0.

For sufficiently small |z| relative to |t³| this is an embedded normal
disc tube on every compact subset of C*. Its derivative determinant is
2t, hence it is locally biholomorphic. The only possible double labels
have t'=-t and z'-z=2t³; choosing both radii <|t³| rules them out.
Choose radii continuously and sufficiently small on the compact annulus
and connector paths used below. No uniform tube at t=0 or over a
noncompact base is asserted.

Let B be the finite set of nonzero t with (t²,t³) on another component
of D. Choose small disjoint discs about B, an inner circle |t|=r enclosing
none of B, and an outer circle |t|=R enclosing all B. On the annulus
with these discs removed, shrink the tube to miss all components of D
other than its core C. Select the positive-real normal section
z=delta(t)>0, continuous, small, constant on each boundary circle.
It defines a single frame, a base point over t=R>0 (rotate the choice
if necessary), and connectors in this same tube to the inner circle
and to the crossing circles. The connector tau runs from the outer
base point to the inner base point in that section. Products of loops
are read using the convention which traverses tau first in
`tau h_p tau^-1`.

At each base point of C minus its cusp, the selected M has one point,
since M->C^nu is an isomorphism. The nearby sheets converging to that
point form a canonically selected e-letter cluster. Along a compact
path these clusters transport to one another: finiteness separates the
other points over the core, and disjointness distinguishes M from every
other missing prime, including other primes over C. Tube loops preserve
this cluster, and a normal meridian is one e-cycle on it. This is the
actual S_M, not a support selected after relabelling a permutation action.

## 2. Crossing loops are trivial on this cluster

Fix b in B and q in M above the corresponding smooth point of C. Choose
a sufficiently small source neighbourhood of q disjoint from every other
missing prime. Every branch divisor of pi in this neighbourhood is
contained in M: outside M the source lies in X, where pi is etale.
This remains true when other target components meet C tangentially.

Take the connected local finite component above a small target bidisc
about pi(q). Removing C gives a connected finite unramified cover of
the complement of a smooth disc. That complement has fundamental group
Z, generated by the C-meridian. Its transitive local action is therefore
one cycle. The generic residue-one ramification along M has index e,
so this connected local cover has degree e. The cyclic cover completes
uniquely normally as

    (s,w) -> (s,w^e)

in local coordinates with C={z=0}. Indeed the punctured cover is the
subgroup eZ of Z; the displayed normal finite map realizes it, and
normalization uniquely extends the isomorphism. In particular Y is
smooth at q. The other target components may pass through this bidisc,
but their inverse images in this local source component are unramified.
They are removed in the ambient complement yet can be filled for the
purpose of the restricted e-sheet cover.

The frame Phi is nonsingular on a full disc about b. A base circle
around b with its fixed positive small z extends across that disc in
the target complement of C. Its selected e-cover therefore has trivial
monodromy. This holds even if the spanning disc crosses D\C: the local
selected cover extends across it. Transporting to the outer base point
by the already chosen tube connector gives the identity on S_M.
No arbitrary or independently chosen conjugations occur.

Let lambda_R and lambda_r be the positive t-circles in the positive
normal section, the latter transported by tau. The based relation for
a punctured annulus expresses lambda_R as the inner circle and the
crossing circles, each whiskered by paths in this section. On S_M all
crossing factors are identities, hence

    rho(lambda_R)|S_M = rho(tau lambda_r tau^-1)|S_M.       (1)

This restricted identity does not assert a relation on the other sheets.

## 3. Compute the framing rather than suppressing it

On either circle |t|=a, the positively oriented weighted fibre is

    t=a exp(i theta),   z=epsilon a³ exp(3i theta),
    (x,y)=(a² exp(2i theta),(1+epsilon)a³ exp(3i theta)),

where epsilon>0 is small. On the peripheral torus in the Phi frame it
has base winding 1 and normal winding 3. Thus, writing m for the positive
normal meridian,

    h_a = lambda_a m³.                                  (2)

This is an equality of based peripheral classes, after adjusting the
positive section radius to epsilon a³ on that boundary. Fibre radius
changes through positive values give based homotopies and do not twist
the frame. The tube meridian transports with its complex orientation;
its class is central in the circle-bundle group over the annulus.
Therefore the SAME m occurs in (2) at both ends after tau transport.

For small a=r, this weighted orbit is the trefoil centre h_p. For large
a=R it is a regular (2,3) Seifert orbit parallel to the knot of C at
infinity. In the separated row-8c piece its peripheral slope is precisely
h_infty. This last identification is the explicit marking required in
the claim: changing to a different fibre slope is not permitted. The
weighted orbit has constant Euclidean norm, so it lies on an actual
sphere at each end; choose the tube small enough to avoid the other
link components at large radius.

Combining (1) and (2) gives the asserted equality of restricted monodromy.
The correction is +3 versus +3, hence zero. As an independent sign and
framing check, f(Phi(t,z))=z(2t³+z). On a constant small-z t-circle,
f has winding 3; on the weighted orbit it has winding 6. A meridian
has winding 1. Thus the difference is +3, agreeing with (2).
In particular replacing h_a by lambda_a would be incorrect, even though
at e=3 this particular correction acts trivially on S_M.

## 4. The local e=3 centre is trivial in the actual lens scope

The cusp is isolated from the rest of D by assumption. At q0 in M over
it, the reviewed local lemma gives a connected action of B3 on n=3+a
letters with meridian type (3,1^a). Its unique 3-cycle is exactly the
cluster S_M transported above; uniqueness follows from disjointness of
missing primes at q0. The centre has common cycle length c with
c|gcd(3,a), and

    5a = 3 + c(6-3 eps2-4 eps3-12g),

where eps2,eps3 are actual fixed-block counts, with the reviewed
congruences, and the lens condition is g=0 with at most two cone points.
If 3 does not divide a, the inequality forces a<=1, hence a=1.
If a>0 is divisible by 3, it forces a<=4, hence a=3, c=3 (c=1
violates the inequality). Then n/c=2 and eps3=2, so dividing the identity
by 3 gives 5=1+6-3eps2-8, impossible. Thus a>0 forces a=1 and c=1.
For a=0 the possibilities are c=1 or 3. With c=1, n'=3, the identity
forces eps2=3, eps3=0, g=0: three order-two cones violate the lens
condition. With c=3, n'=1 gives eps2=eps3=1 and g=0: the cones have
orders 2,3,3, again not lens. Hence a=0 is impossible as well.

We have proved a=1,c=1 without importing the old unreviewed global
budget or its a>=1 assertion. The local centre fixes every letter of
this four-letter local action, hence fixes the identical S_M. Section 3
therefore gives rho(h_infty)|S_M=identity.

## 5. The adjacent-piece conclusion and limitations

The missing peripheral torus associated to M has degree e=3 over the
target torus, since its residue degree is one. Its sheets are exactly
S_M; they already form one orbit under m. The fibre lift through a sheet
closes after the cycle length of rho(h_infty) on that sheet. This length
is 1. In a connected cover of a Seifert piece, centrality of the fibre
makes its permutation semiregular: transitivity carries an h-cycle to
one of the same length. Thus the adjacent piece has o=1 throughout.
This proves directly the orbit interpretation needed by the consumer,
without any cap-slope formula or independent relabelling.

The abstract degree-nine (N) leaf has e=3 and o=3 on this torus. It
cannot be the adjacent piece of this actual cuspidal marked source.
The nodal C1 case is untouched. Smooth-Y e=3 cusp cases were already
excluded by LC-smooth; the new content is transport for the singular-Y
lens possibility (e,a,c)=(3,1,1), including arbitrary crossings with
other components away from the cusp. It does not validate applying a
smooth-Y cap chart to singular Y, nor close the entire (N) configuration
without its actual cusp/normal-form and peripheral marking hypotheses.

The three-dimensional control has no normalization curve with this
punctured-annulus tube and trefoil peripheral fibre; the decisive input
is specifically a plane curve in a surface. The fold-cusp control has
e=2 and satisfies the transport mechanism; it is not excluded. The
cross-component control acts on retained sheets near a different missing
prime, while section 2 uses the SAME M over C; it therefore does not
contradict (1). C/285's arbitrary-conjugation countercontrol is avoided
by construction of one tube and one connector system.

No universal o=1 theorem, unrestricted JC2 result, global generation,
or retained-sheet product with omitted crossings is claimed. Fresh
independent review must check the local completion at crossings, the
same-cycle marking, and the equality of fibre slopes at both ends.
