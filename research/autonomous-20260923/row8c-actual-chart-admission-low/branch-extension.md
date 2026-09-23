# Side branches of the short boundary stub

23 September 2026. AUTHOR-PROOF, conditional on the separately frozen
short-stub coordinate theorem; independent review required.
The frozen singleton proof is unchanged.

Assume the full source completion and short stub M(-1)-E1(-1)-E2
of `short-stub-coordinate.md`. Remove E2 from the full boundary graph.
Besides the component M+E1, call the remaining connected components T_i.
Each T_i is attached to E2 by one edge. No component is discarded.

## Exact lattice constraint

Every T_i has negative-definite unimodular intersection matrix B_i.
Indeed Z=M+E1 is nonzero isotropic in the boundary lattice of signature
(1,n). The span of T_i is contained in Z-perpendicular and meets the
span of Z trivially, since all boundary classes form a basis. This
proves strict negative definiteness, in particular nonsingularity.

Schur-complement elimination of all B_i changes only the E2 diagonal
in the remaining three-vertex M,E1,E2 matrix. That matrix has determinant
one for EVERY E2 diagonal, because its M,E1 principal block has
determinant zero. Therefore

    det(full boundary) = product_i det(B_i).

The left side is ±1 and every factor is an integer, so each factor is
±1. This is stronger than a determinant identity on a selected twig;
it includes every component beyond the marked corridor as well.

These two lattice properties by themselves allow the negative E8 Cartan
tree. They do not by themselves imply a sequence of smooth blowdowns.

## Additional geometry excludes E8

The short-stub theorem supplies a morphism q:S->P1, with E2 a section,
and a GLOBAL coordinate f=q|X. Each T_i lies in one finite fibre.
Distinct T_i lie in distinct fibres: each meets the section once, and
the section maps isomorphically to P1. The remaining part of that
fibre is the closure R of the affine coordinate line f=c. There is
exactly one such retained component, with multiplicity one. Thus the
complete fibre is

    F=R+sum_C m_C C,  C in T_i,  m_C positive integers.

Its canonical degree is K_S.F=-2. If T_i is nonempty, connectedness of
the fibre implies R meets T_i, and F.R=0 gives R²<0. Adjunction for
the integral projective curve R gives
K_S.R=2 p_a(R)-2-R²>=-1. If every C in T_i had C²<=-2, adjunction
would give K_S.C=-2-C²>=0, since these original boundary curves are
smooth rational curves. This contradicts K_S.F=-2. Consequently T_i
contains a (-1)-curve. In particular an entire negative E8 tree, whose
vertices are all (-2)-curves, is IMPOSSIBLE as T_i of this actual source.
This is a source-faithful exclusion; no Keller realization is fabricated.

## Contracting a whole side branch on the source

One can continue until T_i disappears, while fixing X and every other
fibre. At any stage T_i has negative-definite intersection matrix:
contracting a (-1)-curve replaces its remaining matrix by its negative-
definite Schur complement. The retained component R still has
multiplicity one, and if T_i is nonempty the same fibre intersection
gives R²<0. Hence K.R>=-1. Since K.F=-2, at least one component C of
T_i has K.C<0. For ANY integral component, adjunction and C²<0 give

    K.C=2 p_a(C)-2-C²<0

only when p_a(C)=0 and C²=-1. An integral curve of arithmetic genus
zero on a smooth complex surface is a smooth rational curve. Thus
Castelnuovo contraction applies at every stage. This argument does not
assume the intermediate boundary remains SNC, or that every intermediate
component remains smooth before it is selected.

Each selected curve is contained in a fibre, so q descends through its
contraction by the same local descent argument as in the singleton
proof. Each is entirely outside X; the image point remains in the image
of the full boundary, because a nonempty path still connects it to E2.
Thus the original affine open is unchanged. All other fibres and their
components are untouched. Once T_i is empty, its fibre is the reduced
curve R with R²=0 and K.R=-2; adjunction makes R a smooth P1. The
boundary near it consists of the smooth section E2. The resulting full
boundary is again SNC, and the affine open is still exactly X=A2.
The outer boundary remains S3, either by inverse boundary modifications
or directly by the unchanged affine open and the final SNC completion.

In particular any selected side branch off a marked M-to-N corridor
can be removed while preserving M,N and all valuations on other
components. E2's self-intersection changes as dictated by these actual
contractions; this theorem does not assign its final number from an
abstract cable datum.

## The separate target-morphism condition

Let phi:S->P2_target be the resolved actual Keller map. The source
contraction pi:S->S0 constructed above admits a target factorization
phi=phi0 composed with pi if and only if phi is constant on T_i.
Necessity follows from pi(T_i) being one point. For sufficiency use the
affine-neighbourhood and pi_*O_S=O_S0 descent argument in the singleton
proof. Connectedness makes the images of individually contracted
components the same point.

This target condition has NOT been derived for general reducible T_i.
The singleton proof had canonical order -1 on its only extra curve,
which excluded both affine-target and infinity-target domination.
After two free source blowups, first on E2 and then on the new leaf,
one already obtains a unimodular branch with weights (-2,-1) and
canonical orders (-1,0). It is an actual allowable boundary modification,
so order -1 does not persist across all components of a reducible branch.
This example is reversible and does not refute target descent; it only
shows why the singleton canonical-order argument cannot simply be copied.

The coordinate theorem and its E1 degree estimate require no contraction
and therefore avoid this separate target question entirely. General
row-8c admission still requires the short algebraic stub itself. All
claims here use surface intersections, a rational pencil, and the plane
embedding theorem; they make no assertion about the three-dimensional
normalization control.
