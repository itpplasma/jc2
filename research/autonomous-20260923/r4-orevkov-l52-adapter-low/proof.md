# Orevkov's equality lemma on the actual finite normalizer

Status: **AUTHOR-PROOF; independent review required.**
Owner: independent Astra Low adapter task, 23 September 2026.
Reader: the R4 coordinator and an independent mathematical reviewer.

The reviewed R4 carrier at degree eleven has a second missing prime E' with
ramification index two, residue degree one, and zero correction at every
finite point. Original Orevkov Lemma 5.2 applies directly to this carrier:
every selected analytic branch of its image D' is smooth. This removes
cuspidal branches from this carrier without using Theorem ZC. It leaves
self-intersections of smooth branches, including nodal D', open.

## Claim and inputs

Let F:U=A²_C -> T=A²_C be the original Keller map. Set R=C[P,Q],
S=C[x,y], L=Frac(S), A the integral closure of R in L, and
Y=Spec(A), with finite map p:Y -> T and the original open immersion U -> Y.
For a missing prime E, use the reviewed convention

    ell_z = dim_C O_(Y,z)/(m_(p(z)) O_(Y,z)),
    e = divisorial ramification index,
    k = local degree on the normalized image curve,
    b_z = ell_z-e*k.

**Adapter.** If z belongs to E and ell_z=e, the selected image branch at
p(z) is smooth. The assertion allows z singular in Y, arbitrary field degree,
other missing primes, and other branches through p(z).

**R4 consequence.** Under the exact scope of
`research/coord-20260922/bl1-review-bb6-r4f2-r1r2/review.md`,
E' has (e,f)=(2,1) and b_z=0 everywhere. Its map between the two
normalizations A¹ has degree one, so k=1 everywhere. Therefore ell_z=2=e,
and the adapter applies separately at every normalization point of D'.
The reviewed normalization map covers every such point. No assumption on
smoothness of Y is inserted.

The exact original carrier is U, Y and its proper resolution. The consumer
is the formerly ZC-dependent branch assertion of R2. The added information
beyond a finite flat local cover is that the resolution comes from the
original plane Keller map. The first meaningful checkpoint is equality of
the two finite normalizers and their multiplicities; both are proved below.

## Primary theorem and read depth

Primary source: S. Yu. Orevkov, *On three-sheeted polynomial mappings of C²*,
[author-hosted PDF](https://www.math.univ-toulouse.fr/~orevkov/jc86.pdf).
The exact downloaded bytes are retained in `sources/jc86.pdf`; hashes and
source-file pins are in `freeze.json`.

Read: opening assumptions; §2 construction and Lemma 2.1 with its proof;
§4 multiplicity definition and contracted carrier; Lemma 5.2 statement and
proof on printed pages 8–9; adjacent Lemma 5.3 to check the scope boundary.
Lemma 5.2 concerns an arbitrary finite point of the image of a component
of L_F where local mapping multiplicity equals generic component
multiplicity. Its conclusion is a smooth selected image branch and a
locally embedded parametrization. There is no N=3 restriction in this
lemma. The subsequent application specializes N; Lemma 5.3 has separate
irreducibility and numerical assumptions that we do not import.

The proof explicitly includes singular points of the contracted surface.
It obtains a cyclic source link-complement group from Lemma 2.1's terminal
chain, embeds this group with finite index in the target branch group, and
uses the plane-branch knot criterion. We invoke that published lemma with
its exact carrier, rather than reconstruct its topology on a changed pair.

## Same finite normalizer

Write V for Orevkov's smooth projective resolved original plane and
h:V -> P¹×P¹ for its resolved map. All modifications are over the original
source line at infinity, so U is its unchanged open subset. Put
W=h^(-1)(T), with h_W:W -> T. This is proper: it is the base change of
the projective morphism h. W is smooth, irreducible, and has field L.

Take the algebraic Stein factorization

    W --q--> Y_s --p_s--> T,

where q has connected fibers and p_s is finite. Its finite algebra is
B=Gamma(W,O_W), which is finite over R by properness and coherence.
It is a domain contained in L. The generic fiber of W -> T is Spec(L),
because the map is generically finite with function field extension L/K;
hence Frac(B)=L. B is integrally closed: an element of L integral over B
is integral over every local ring O_(W,w), hence belongs to each such ring
by normality of W, and is therefore globally regular. Consequently B=A.
Indeed B is integral over R, so B⊂A; every a∈A is integral over R⊂B,
so normality of B gives a∈B. Thus Y_s=Y canonically over T and in L.

This equality also identifies U literally. Restriction to U sends B=A
into S: elements of A are integral over R⊂S and S is integrally closed.
The induced map U -> Y is the original normalization lift. No different
source field, subcover, auxiliary cyclic cover, or newly chosen boundary
prime appears.

Orevkov defines his topological space V* by contracting the infinite
boundary to one point and each connected constant finite boundary curve
to a point. Over T only the second contractions occur. Every
positive-dimensional fiber of h_W is a union of constant boundary curves:
it cannot meet U in a curve since F is étale and therefore quasi-finite;
its irreducible curve components must lie in W\U. Conversely those
constant curves are contracted by h_W. A connected fiber containing curves
cannot also contain an isolated point as another connected component.
All remaining connected fiber components are individual points.

The fibers of q are exactly those connected components. Thus its point
identifications agree with Orevkov's contraction, including when distinct
connected components have the same target value. Proper surjective maps
of these complex algebraic spaces are closed quotient maps. Therefore the
affine part V*\{infinity} is canonically homeomorphic to Y, and the maps
to T agree. In particular the singular points considered in Lemma 5.2
are points of this same Y. This identification requires no assumption
that a singular point has already been made smooth.

At generic points q is an isomorphism on each noncontracted boundary
curve. Such curves correspond exactly to the missing primes of Y:
proper birationality onto normal Y preserves divisorial valuations, and
q is already the original open immersion on U. The component l of L_F
corresponding to E therefore has the identical divisorial valuation.

## Multiplicity dictionary

Orevkov's local multiplicity counts the largest number of equal-image
points arbitrarily near the selected source point. For a finite
holomorphic map from a normal complex surface to a smooth surface this
is the finite local degree, which equals ell_z even at a singular point.
Here is the algebraic and analytic justification.

A normal two-dimensional local ring is Cohen–Macaulay. The pullbacks of
two target parameters are a system of parameters, since p is finite;
they form a regular sequence. The finite local analytic algebra over the
regular two-dimensional target germ is consequently free. After taking
a small target neighborhood, split the finite map into its local
summands over the points of the central fiber. The summand at z has
rank equal to the central fiber length ell_z. Off its discriminant it
has exactly ell_z distinct points, all approaching z as the neighborhood
shrinks. No fiber can have more distinct points than its flat length.
These two inequalities identify the topological definition with ell_z.
Equivalently, the local monodromy orbit has this same cardinality.

At a generic point of E both surfaces and the image branch are smooth,
and the residue map is unramified. A small neighborhood isolates one
point on E, even when the global residue degree f exceeds one. Its
transverse map has degree e; hence the generic local multiplicity along
l is e. It is not e*f. Thus on the identified carrier

    mu_x(f*) = ell_z,             mu_l(f*) = e.

The equality ell_z=e is precisely the hypothesis of Lemma 5.2. Applying
that lemma proves the adapter. For E' the independent reviewed data give
ell_z=e*k+b_z=2*1+0=2 at every point, proving the R4 consequence.

## Controls and remaining scope

The finite normal double cover w²=x²-y³ has ell=e=2 and k=1 at its
singular point, yet its image branch is a cusp. It therefore refutes an
extension of this adapter to arbitrary finite normal covers. Its source
is not the Stein factor of the resolution of an original plane Keller
map with the unchanged A² open subset. In particular the retained
endpoint-pair hypothesis of the published lemma is absent. The adapter
never deduces that hypothesis from finite flatness or cyclic quotient
singularity type alone.

The smooth-plane cuspidal pair mentioned in the recent ZC review is also
not a substitute for Orevkov's contracted carrier. The proof above uses
the full proper map and its connected fibers to identify the carrier,
then invokes the original lemma. It does not infer a cyclic complement
from an arbitrary graph of a pair resolution. No judgment about the
independent validity of the stronger ZC theorem is needed here.

The three-dimensional control in `docs/control-normalization.md` does
not satisfy the surface resolution and plane-branch-knot input. The
normalizer identification alone extends to higher dimension, but it
cannot supply Lemma 5.2 there. Thus the argument does not claim that the
three-dimensional control is invertible.

Smooth selected branches do not imply injectivity of D'^nu -> D'. Distinct
normalization points may map to the same affine point, with smooth branches
of arbitrary contact. Nodal quartics and other immersed singular curves
are not excluded by this note. Nor does this note exclude mu>=12 or prove
unrestricted JC2. No computation or local scalar budget is offered as an
independent proof of the published topology; this is an actual-source
adapter awaiting fresh review.
