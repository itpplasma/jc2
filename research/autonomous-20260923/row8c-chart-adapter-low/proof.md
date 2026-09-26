# Exact full-source twig adapter for the quadratic (N) exclusion

23 September 2026. AUTHOR-PROOF; fresh independent review requested.
Owner: row8c_joint_mate_low. No authority edits or universal row-8c claim.

## Claim and precise carrier

Let S be a smooth projective SNC compactification of the ORIGINAL
plane X=A2, with full reduced complement D=S-X. Suppose D contains

    M(-1)--E1(-1)--E2(-2)--E3(-4)--N,             (T)

where M is a leaf, E1,E2,E3 have exactly their displayed neighbours
in the FULL divisor D, and ord_M(df wedge du)=2 for a source volume
form. Suppose the corner orders of an actual Keller pair are
ord_M(P)=ord_M(Q)=0 and pole orders (2,3) at E1.

Then the marked source chart needed by the reviewed joint-mate
quadratic exclusion is automatic. There are polynomial coordinates
(f,u) on the same X, a polynomial beta of degree <5 and c!=0, with

    x'=f, y'=c f^5u+beta(f),
    E1: f=z^-1, y'=lambda z^-2,
    E2: f=1/v, y'=1/(sv),
    M: lambda=l+zw, l!=0.

Scaling u absorbs c. Thus on the SAME M,

    u=(l f^2-beta(f))/f^5+f^-4 w.                (M)

P and Q remain polynomial on the original plane and both are regular
in this M chart. In particular (T) with z=(0,3,1) is impossible for
a Keller pair, by the reviewed joint-mate theorem. This removes the
extra chart proviso for the FULL algebraic twig (T).

The statement also applies after any specified finite sequence of
boundary-only blow-ups away from X, retaining the strict transform of
M, if reversing that sequence returns to (T). It does not assert
that every topological covering tuple called (N) admits this reduction.
No source chart is inferred from a plumbing determinant alone.

Original carrier: one smooth compactification of the original plane;
P and Q are never transferred to a new affine plane. Information beyond
the closest E1 control: explicit inverse blow-up coordinates attached
to the same marked M, including the otherwise unverified E1/E2 part
of the NQ source reconstruction. Consumer: the reviewed z=(0,3,1)
exclusion. First checkpoint: recover z=bc, lambda=c when contracting
the auxiliary line in the inverse elementary transformation.

## 1. Reuse of the reviewed source-coordinate producer

The Opus review of bb3-r8c-keller-leading-forms, sections 2 and 5,
independently reconstructs the following implication at precisely
scope (T). We reuse it, not its author's incorrect raw E1 ray:

    (T) => a boundary-only elementary transformation giving
    pi:S' -> P2, L'^2=1, pi|X=(f,c f^5u+beta(f)),
    L'=pi^-1(line at infinity), pi(E3)=Gamma={x'=0}.

The review expressly does NOT verify E1/E2 charts. That is the new
content of section 2 below. Its coordinate production uses the plane
embedding-line theorem (AMS) in its standard characteristic-zero form;
this packet preserves that already reviewed dependency and does not
claim a new literature quote-check of AMS.

For clarity, the geometric construction of pi is as follows. Contract
M, making E1 a 0-curve. Let p on this 0-curve be the image of M.
Blow up a free point q different from p and from E1 intersect E2,
creating H. Contract E1, then E2. H becomes the +1 curve L', and
E3 has square -3 and meets L' once. Exact full-divisor valence in
(T) makes L' a leaf; there are no hidden neighbours carried through
these contractions. Every operation is disjoint from X.

The +1 curve gives the asserted morphism without a base-point gap:
on the rational surface S', H1(O)=0 and
0 -> O -> O(L') -> O_P1(1) -> 0 gives h0(O(L'))=3.
The restricted sections generate on L', while its defining section
is nonzero off L'; hence |L'| is base-point-free. Its square is one,
so its image is P2 and the map has degree one. L' maps isomorphically
to a line and is exactly the inverse image of that line. E3 maps to
a line Gamma, and all other boundary components map to points of
Gamma. These are the data used by the existing coordinate producer.

As in the review, pi is an isomorphism over A2-Gamma: a nontrivial
complete exceptional fibre there could meet no boundary and would
be a complete curve contained in X=A2. The resulting embedded
A1 fibres and AMS make f=x' a coordinate. Equality of the two
Laurent polynomial cylinders then forces y'=c f^j u+beta(f).
Adjunction on the (-1) leaf M gives the canonical coefficient
of E1 as 1: -2+ord_E1(df wedge du)=-1. The new free blow-up
therefore gives H=L' coefficient 2. Thus L' has coefficient 2, and
ord_L'(dx' wedge dy')=-3, ord_L' f=-1, so
ord_L'(df wedge du)=j-3=2, giving j=5. The review already establishes
this source production; the explanation records its exact dependency.

Division of beta by f^5 and a polynomial shear of u remove its
terms of degree >=5. Multiplication of u by c absorbs c. These are
actual polynomial automorphisms of the same X. No negative power
of f is used for a source-coordinate change.

## 2. The missing marked charts, computed by inverse operations

Choose projective coordinates with L'={Z=0}, Gamma={X=0},
x'=X/Z and y'=Y/Z. Near their intersection use

    a=x'/y', t=1/y'.

Reverse the last contraction of E2. It is a blow-up of the corner
L' intersect Gamma. A chart containing generic E2 is

    a=s, t=sv.

Consequently x'=1/v and y'=1/(sv), with E2={s=0}. Later inverse
operations are at v=0, so this generic E2 chart remains valid.
In particular, for every nonzero polynomial R(f,u), substituting
u=v^4/s-v^5 beta(1/v) shows

    -ord_E2 R = deg_u R,

because the coefficient of the largest u-power is a nonzero
rational function of the transcendental residue v. This handles
all beta, with no toric monomial assertion at E1.

Reverse the contraction of E1: blow up the corner of the transforms
of L' and E2. Put

    s=b, v=bc; thus a=b, t=b^2 c.

Here E1={b=0} and L'={c=0}. Reverse the introduction of H=L':
contract this (-1) curve. The explicit blow-down chart is

    z=bc, lambda=c.

It gives

    x'=1/z, y'=lambda/z^2,

with E1={z=0}. The point q introduced in section 1 maps to
lambda=0. The E2 intersection is lambda=infinity. The original
point p is different from both by construction. Thus p has
lambda=l for some finite l!=0.

Finally reverse the contraction of the ORIGINAL M by blowing up p:

    lambda=l+zw.

The exceptional M is z=0 and w is its affine coordinate; its
intersection with the boundary E1 is w=infinity. Substituting
x'=f and y'=f^5u+beta(f) gives exactly (M). All formulas come from
the marked birational operations on S, not from identifying an
unmarked isomorphic model with the source.

The volume form is df wedge du=-z^2 dz wedge dw, consistent with
the required canonical coefficient 2. In particular this is the
same M, rather than another divisor carrying the same discrepancy.

## 3. Pair regularity, corner defects, and the exact consumer

An actual P,Q on X remain the same rational functions through the
boundary operations. Reversing the operations recovers their original
M valuations. Since they are regular at generic M, substitution in
(M) has no negative powers of z: each is a finite Laurent polynomial
in z,w and a negative-power coefficient could vanish generically
only if it were the zero polynomial in w. Thus both belong to
C[z,w], as required by the joint-mate theorem.

No horizontal intersection is discarded. In particular z1=0 gives
p2=2 from the exact divisor intersection equation; the E2 identity
then gives deg_u P=2. The corrected E1 leading face is a square
with its double root at lambda=l by the actual Jacobian equation
and the pole orders (2,3). At z=(0,3,1), the reviewed N/E3 valuations
and twig equations give deg A=8, ord_0 A>=5 and B(0)!=0 for
P=A u^2+B u+C. These are exactly section 5 of the already reviewed
joint-mate proof, with all its original-source hypotheses now met.
That theorem gives the contradiction for every polynomial mate degree.
The proof allows nonzero corner defects in general; it only applies
the specified P pattern and does not assume a defect-free Q face.

## 4. Boundary subdivisions and the precise remaining escape

Let S_tilde -> S be any specified sequence of point blow-ups supported
in D, so the open X is unchanged, and keep M's strict transform.
Polynomial P,Q on X are unchanged. Their divisorial valuations on
M are unchanged as well. Reversing this ACTUAL sequence recovers
(T) and its original marking, so sections 1-3 apply. This includes
arbitrarily many blow-ups at the M/E1 corner: those may lower M's
square and alter the written continued fraction, but do not create
a new source chart obstruction when the contraction sequence is given.
The pattern z=(0,3,1) here is measured on the recovered (T); it is
not transported numerically to a refined graph without recomputation.

By contrast, w9r3-jsj-missing-slope-chart section 3 supplies a local
covering tuple ((2,3),e=3,o=3,c=4,k=3b+4) and a filled solid-torus
leaf for arbitrary b. Its hypotheses record covering degrees, slopes,
and base Euler data. They do not produce a smooth compactification
with the exact full-divisor valences and self-intersections (T), or
a boundary-only contraction sequence to it. A topological leaf of
a filled JSJ decomposition is not, by definition, this algebraic twig.
Neither that producer nor a classification of every escaping algebraic
twig is established here. This is the explicit unresolved adapter,
not a proved impossibility and not a counterexample to the theorem.

Other numerical patterns z!= (0,3,1) also remain outside the quadratic
consumer even if their charts satisfy (T). The present result does
not change this separate obstruction. Thus general row 8c stays OPEN.

## Dossier and controls

The decisive new calculations are the inverse blow-up identities in
section 2 and their same-M composition with pair regularity. They
are exact symbolic equalities, not a finite search. No new external
literature theorem is claimed or quote-checked.

Inputs, frozen with this packet:
- research/coord-20260922/bb3-r8c-keller-leading-forms/review-opus/review.md,
  sections 2 and 5: independently reconstructed source producer;
- its proof.md: N/E3 valuations and complete twig intersection equations;
- research/autonomous-20260923/row8c-e1-face-low/proof.md and
  review-luna/review.md: arbitrary beta and corner-defect control;
- research/autonomous-20260923/row8c-joint-mate-low/proof.md and
  review-luna/review.md: scoped all-degree quadratic exclusion;
- research/coord-20260922/w9r3-jsj-missing-slope-chart/proof.md,
  sections 1 and 3: precise weaker covering-leaf data;
- docs/control-normalization.md: the three-dimensional control has
  no smooth rational surface boundary and no such elementary
  transformation; this surface-specific adapter says nothing about it.

The beta=f^4 E1 control is a positive check on the adapter:
u=-z+lambda z^3 follows exactly, so the false raw ray (-1,3)
is NOT recovered. The beta=l f^2 submersion control gives u=z^4w
on M and remains a valid non-Keller control. Both fit this adapter
without changing their reviewed conclusions.
