# Independent review of Ω transport and separate cubic-pair composition

VERDICT: **INDEPENDENT-PASS-WITH-SCOPE** for Theorem Ω and, separately,
for the complete literal shared-end two-(2,3)-cubic composition.
FIRST BAD BRIDGE: none load-bearing.

## Frozen inputs and evidence

The requested base and both proof headers name
`0ca981ca5228eb4310b478a2107fa0f99d3c490f`. The actual manifests are named
`omega-freeze.json` and `composition-freeze.json`, and instead record
`008ccc7c5b396f4910d3e938f1f2c3f15261c4b1`. This is a provenance-label
inconsistency, not an unreviewable proof: the exact patch hashes requested
and supplied agree:

- omega.patch: `2f35d53a4d7d0d2d46653b45bc9a9bb33fb150c699d5d381e9ad4c93e2374912`;
- composition.patch: `f7ab49bdfc899fdfe8f89ae808e46f85f1ec289739cabf48e144f8ac093c2bb1`.

The independent `oracle.py` verifies both patch digests and every file digest
in both manifests. This verdict pins those exact contents. Frozen author
files were not changed. The author checker replay passed. The independent
oracle and author replay each ran under `timeout 120`, exit 0.

The oracle uses the original plane equations and their tangent determinant:
at the rational anchor and three projection-artifact points, the ideal
(f1,f2,det df) is the unit ideal. It therefore checks actual transverse
intersection behavior rather than repeating the author's normalization
formula. Removing the discriminant guard admits the exact A4 point, where
that ideal is nonunit and contains the node (-1,0). Independently solving
the homogeneous implicit equations coefficient by coefficient recovers both
infinity jets; deleting e!=0 changes contact from six to seven at (2,0).
These are scoped exact corroborations and sensitive mutations, not finite
substitutes for the uniform argument.

## Reconstruction of Ω

The normalization of C1 is immersive everywhere; its only identification is
the pair w=±i. The cubic h has leading coefficient -2e. Its discriminant
-B²T/64 and its resultant with w²+1, A²/16, establish three simple roots
away from the identification. Evaluating f1 at the C2 node gives B/8.
Thus both own nodes are free and all three mutual intersections are smooth
transverse crossings. The plane resultant discriminant
-e²A²B²T/256 agrees. No critical-value ordering is needed.

At infinity both local equations have nonzero v derivative. Their branches
have contact three with v=0 and their difference starts at 2e u^6.
The contact tree is therefore (3,3,6). Successive blowups of the shared
infinity sections resolve this tree uniformly; its last separating
coefficient stays nonzero. At finite nodes, locally labeled branch sections
and the three distinct intersection sections give the same relative
resolution construction. This provides a proper smooth family with a
relative normal-crossing divisor over each sufficiently small parameter
neighborhood. Component labels and complex meridian orientations persist.
A compact path needs only finitely many such neighborhoods; monodromy may
permute mutual points but cannot exchange the labeled curve components.

For precision, one need not claim that an arbitrary isotopy upstairs
literally descends through blowdown. The complements upstairs and downstairs
are canonically isomorphic since all blowup centers lie in the divisor.
Relative isotopy upstairs therefore supplies precisely the full affine
complement isomorphism and marked meridian conjugacy classes used here.
This is also the formulation justified in the corrected Delta review.
The stronger embedded equisingular-pair formulation follows from the same
local smooth-branch resolution construction, but is unnecessary to the
consumer. No bounded-cylinder group is substituted for the full group.

Any complex line through two points of Ω is not contained in the excluded
hypersurface and meets it in finitely many points. Its punctured complement
connects those points. The rational anchor belongs to Ω, so Ω is nonempty
and path-connected. Full marked complement transport is now valid across
all the old projection artifacts.

## Exact anchor and actual-source adapter

I read and reconstructed the certified analytic N3 proof and its Luna review,
the original N3 Lemma N and review, and corrected Delta Section 1 with its
review and v2 addendum. At the deck point (2,0), the three quotient graphs
have contacts at -2,-8/5,-1,0,2. The successive simple crossings force
[a,b], [a,c], [b,c]; the intermediate order-two transport conjugates both
members simultaneously. The quotient complement is exactly Z³. Taking
the parity double cover and filling the lifted zero section kills the
first basis element e_E² and gives Z². Compact nodal isotopy gives a nearby
bounded-base Z²; generic-fibre generation surjects it onto the full group,
whose independent two winding numbers surject onto Z². These surjections
are isomorphisms. The reviewed projection-regular transport then reaches
(1/3,2/5). Thus the anchor does not depend on the older guarded numerical
braids or on the new Ω theorem: there is no circularity.

S6 kills all inactive meridians and factors the full actual sheet action
through the two-component complement. The two local meridians at C1's free
node are conjugate component meridians and hence equal in Z². The original
plane source OB rule gives disjoint supports along their common local
path. Equality and disjointness force the common permutation to be trivial,
contradicting activity. All sheets are retained in this argument; no fixed
sheet is declared to lie in the original source. Extra inactive decorations
are allowed precisely at the reviewed S6/OB scope.

## Separate composition audit

The five cells are disjoint and exhaustive by first testing ABT=0, then
the two equations e=0 and 3b+2=0. On e=0 the discriminant vanishes exactly
at b=0,-1,-2,-4/3, leaving precisely U5 after the cusp value is removed.
On b=-2/3 the three substitutions in the proof give the two exceptional
nonzero squared values 27e²=-1,-2; the other nonzero values are exactly M.
At their intersection e=0, X=x+2/3 gives L at a=2/3, with a nonzero.
The pairwise A/B/T intersections agree with the corrected Delta exception
list; none needs to be assigned an abelian group. The origin is the single
nodal curve, as explicitly handled by Delta.

Consumers checked at their exact reviewed scopes:

- corrected Delta proof and Astra review/addendum: all ABT=0, including
  the exceptional intersections and coincident origin;
- analytic N3 proof/review and Lemma N: all U5, with inactive decorations;
- mixed-line M proof and Opus review: e!=0 and 27e² outside {-1,-2};
- L proof, Opus/Luna reviews: a!=0 at every degree, with inactive curves;
- bb6 normal form and Luna review: every literal shared-end pair outside
  III*, via its reviewed SE hypotheses;
- V theorem and Opus review: the two vertical cusp translates at every
  degree, using its three based mutual-node conditions and S6.

The normal-form reduction is faithful. A nodal component has α!=0 and
scaling over C makes α=1; the III* equation gives c1=1+3b/2, exactly the
five-cell family. If both components are cuspidal, α=c1=0 and III* forces
b=0. Distinctness leaves e!=0, exactly V. No remaining parameter case is
silently discarded. Neither the mixed-line exceptional points nor L are
being covered by a generic abelianity assertion.

## Scope and controls

This excludes the complete active support consisting of two distinct literal
shared-end (2,3) polynomial cubics, at every nontrivial Keller degree, with
arbitrary inactive decorations at the cited source scopes. Ω additionally
has the asserted Z² full complement. The A4 node-tangency point is outside
Ω and remains nonabelian; the composition excludes it through Delta's
reviewed exceptional-source argument. Tangencies cannot be added to Ω by
ignoring the simple-root test. The e=0 contact mutation likewise prevents
an unjustified constant-tree extension.

Unnecessary inputs for Ω: Euler budgets, finite permutation censuses, and
new braid calculations. The composition still uses the budgets where its
previously reviewed exceptional consumers require them. The argument is
plane-specific through curve complements and original-plane OB; it has no
application to the three-dimensional normalization control.

NON-CLAIMS: unrestricted JC2, arbitrary R7 admission, other singular
partners, separated ends, or three or more active components.
REOPENING CONDITION: a change to a decisive source interface, anchor,
contact tree, or cited consumer scope. No authority or git writes made.
