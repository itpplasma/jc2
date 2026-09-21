# Review: uniform ADE actual-source marking adapter

Date: 2026-09-21.  Independent proof-audit; no repository or Git state
changed.

## Verdict

**PASS, with an explicit conditional boundary.**  Sections 2--5 of the
frozen adapter correctly transfer a fixed oriented ribbon model to the
actual node curves of the noncoordinate pencil, provided the actual
connected ADE configuration and the reviewed 05/03 inputs are supplied.
The transfer is genuinely geometric and based; it does not promote an
arbitrary incidence graph or a homology diagram.

The E6 suffix is also **PASS conditional** on the exact C235--C241 chain and
the reviewed C31/C126/C201/C202 source interfaces.  The E8 word/carrier
consumer is **not promoted**: its separate packet remains at the reviewed
repair boundary, exactly as the candidate states.  No first invalid bridge
was found in the reviewed adapter or in this conditional E6 composition.

## Frozen inputs

* Candidate `astra-uniform-ade-marked-source-adapter.md`: SHA-256
  `1878a71585d28f500ce4ea0a8a6b783bdeb305ccae5ab4dc6e276b02779d6f3c`.
* Connected actual-template composition C250:
  `e3c9c4622166043ee85d61347d4879dfcdd4d966c7c2ba29223f964b4f3e2f73`.
* C235 producer `f55c4a0d946444db1c2e549d233309a8e70bdfdbd835c79d47de1ca54f306306`;
  C236 repair `2913682e7c1b2198bac09be2c12d768df73b6f825fa097ef828eae222294b5d8`;
  C237 geometry review `d44ff9e0613b611a977656c70c0662a505e8cf07cb3b23cc8bd273ef965166d1`;
  C238 collar review `7de27af3ad4e0655fb069ab781bb524dbbb37dd35bfde9458d0bd69092e01d27`.
* C239 algebra/source review:
  `dfbce14c69975ae55698c8b8865f9641cc92b698eecb797d5c0d02c5bcd6864c`;
  C240 certificate `8031aca1c3b905f4618ec100f6d52baa74910e20aab01b916c4b864d3d391b86`;
  C241 composition `be941df00009e46fb23f5f8716d6be3ecb111198c804213ed1fc018b245acae3`.
* Conditional E8 producer/review, not used to promote an E8 consumer:
  `d79f34e40d84044d1baec18bec350f92bda6413123114f91c0acfa2183da207f` and
  `8bf81e7427998cf519f9a220814ba22298dcfa8ddcd5e1a4981046c74ae482a3`.

The target's 05/03/C224 dependencies are consumed at the exact hashes
listed in the candidate and their independent reviews; C250 supplies the
actual connected ADE graph.  No framed-openbook or arbitrary source-action
route was used.

## Adapter audit

### 1. Actual ribbon uniqueness, not abstract graph promotion

For the actual node systems, C250 gives one connected tree with one crossing
per indicated edge, no multiple crossings, and no same-colour intersections.
Because the incidence graph is a tree, orient one core and recursively orient
its neighbours so every ordered (colour 0, colour 1) crossing is positive.
The only remaining choice is simultaneous reversal of all core orientations.

All ADE trees in scope have no trivalent curve (even paths) or exactly one
trivalent curve (E6/E8).  Degree-one and degree-two cyclic orders are unique;
the two degree-three cyclic orders are exchanged by that simultaneous
reversal.  Thus the labelled, oriented ribbon structure is unique up to the
allowed colour exchange and graph automorphisms (including the equal-arm
exchange in E6).  Positive crossing rotations then determine the local
ribbon gluing.  Oriented strips have no extra twisting invariant.

This argument is deliberately limited to these ADE trees.  It would be
false for arbitrary graphs with multiple trivalent circles, where relative
cyclic orders are extra data.

The union of `m` circles in a tree with `m-1` crossings has
`chi=1-m` and its circle cycles are an integral `H1` basis by leaf
induction.  With `m=2N`, C224 makes their map to the actual genus-`N`
one-boundary page an isomorphism.  The intersection form is consequently
nondegenerate, forcing the regular neighbourhood to have genus `N` and one
boundary.  Its complement in the page is an annulus, and the ribbon graph
has one face with the outer collar.  Hence a model ribbon homeomorphism
extends over the annulus to the whole page and carries all model face tails
and one common basepoint coherently.

No arbitrary ADE graph has been declared actual in this step: the input is
the actual C250 curve configuration, and the homeomorphism is built from its
actual signed cyclic orders.

### 2. Affine section and simultaneous collar marking

The 05 resultant bound gives `R0` such that `H_y` is nonzero on every root
with `|x|>R0` over a disk containing both critical values, the reference
value, and the distinguished paths.  At a fixed `x_b` outside that radius,
the finite root cover over the simply connected disk splits; one branch is
an actual affine section `b(tau)`.  A larger vertical truncation gives a
proper compact family with boundary, one boundary circle per regular fibre,
and no boundary critical point.  The section lies in its product end collar.

After deleting small node polydisks, the remaining family is a proper smooth
submersion over the entire critical disk, including the nodal parameter.
For each selected node end, the section

    e(epsilon)=(epsilon/v0,v0),   |v0|=rho,

and the common outer section `b` can be included simultaneously in one
relative disk trivialization.  Parametrized isotopy extension in disjoint
endpoint collars supplies the required relative trivialization even when
the chosen face paths themselves cross.

The swept path square identifies the endpoint branch meridian literally
with the same section meridian `s` (or `t`), not merely with an unspecified
conjugate.  In `uv=epsilon`, with the positive local `u`-circle `q`,

    q=m_u m_v^(-1),   m_u=s,   m_v=q^(-1)s.

The left-tail convention selects the `u`-small endpoint, since the interior
of a positive `u`-circle is on its left.  Holomorphic base rescaling keeps
positive winding.  The construction is simultaneous for all nodes of a
colour and uses the exact model-derived tails, so no branchwise conjugators
or point-pushing factors remain.

### 3. Based transfer and generation

The annular extension maps the fixed model tails to actual tails ending at
the selected midpoint sides.  Shrinking node collars keeps their interiors
off the finite tails.  Treating the two critical values in their separate
disks, the relative collar trivializations preserve the common section,
tails, and endpoint sides.  Thus positive local transport is exactly the
product of positive node twists, and the model inverse-transport insertion
table becomes a literal identity in the actual based fibre group.

The actual fibration over `C\{c0,c1}` has the fibre basis supplied by C224.
A disk containing both punctures carries the full free base group, and the
section supplies lifts `s,t`; the homotopy exact sequence therefore gives
generation of the actual complement group by the fibre basis and `s,t`.
This uses no global algebraic section, Artin presentation, quotient action,
or kernel-killing assertion.

## E6 conditional composition

For an actual E6 configuration, the oriented-ribbon homeomorphism identifies
the actual page with the C235 model (central colour may be exchanged first).
The C236/C238 repair supplies the six literal pairs

    (s,Z^-1s),(s,A^-1s),(s,D^-1s),
    (t,P^-1t),(t,B^-1t),(t,C^-1t).

C240 validates the unchanged free-basis/table algebra, while C239's
triangular support proof uses only its five displayed relations, conjugate
positive pairs, and C126 disjoint moved supports.  It therefore applies to
the original transitive Keller sheet action, not to a quotient.  C31/C126
retained labels and the complete-divisor C201/C202 interface then give the
original-source Euler identity.  For three nodes on each irreducible
`A^1`-normalized component, it yields `d0+d1=mu+1`, while the support result
gives `d0+d1<=mu`, contradicting `mu>1`.

This is exactly C241's conditional composition and does not require the
quartic polynomial itself: the E6 ribbon/table is the same actual based
configuration after the adapter.  It excludes only the complete divisor
case under the stated source hypotheses; degree one and other source
sectors remain outside scope.

## E8 boundary and nonclaims

The geometric adapter in §§2--5 applies to an actual E8 curve configuration
as well, but the E8 based-word/carrier packet is not a promoted premise here.
Its independent review found a local support-proof omission and supplied a
repair; the actual E8 polynomial/source consumer still requires acceptance
of that repaired carrier and this adapter.  No E8 source exclusion is
claimed.  The same caution applies to any A-even consumer not separately
reviewed.

**FIRST BAD BRIDGE:** none in the reviewed adapter or conditional E6 chain.

**REOPENING CONDITIONS:** reopen if the connected graph is only an abstract
incidence graph rather than actual curves with one transverse crossing per
edge; if the 05 end trivialization cannot supply the finite affine section;
if endpoint sections cannot be included in one relative collar
trivialization; if left-tail orientation does not select the positive
`u`-end; or if the E6 pairs are only independently conjugate rather than
the literal common `s`/`t` pairs. These are all explicit interface checks,
not silently assumed source markings.
