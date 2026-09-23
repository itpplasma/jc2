# R4: the selected-cap cone filter and its exact stopping point

23 September 2026. AUTHOR-PROOF of a necessary condition, not an R4
exclusion. Owner: r4_f2_full_gluing_low. Base:
84550a44c4b7052c750156719160d9b5553439f2.

## Implication and carrier

Import the independently reviewed smooth-cap adapter in
`../r4-f2-cap-adapter-low/proof.md`, with its Luna review. Select an actual
e=3,f=2 missing prime of an original plane Keller source. Suppose its
target boundary torus is adjacent to a specified Seifert piece with
primitive fibre h=t m+ell. Set B=t-c, g=gcd(3,2B+1). Let W be the ACTUAL
connected lifted Seifert piece incident with this selected torus, with
orientable base of genus G and exceptional orders a_1,...,a_s, all >=2.
This hypothesis supplies a piece, not a Seifert structure on the entire
target or source exterior. Other pieces and missing primes stay present.

Then, with kappa=|2B+1|/g:

* G=0;
* s + [kappa>1] <= 2;
* when the resulting list of exceptional orders has length two, its
  entries are coprime.

In particular, when B is outside {-2,-1,0,1}, W has at most one
exceptional fibre; if it has one of order a, gcd(a,kappa)=1.
When B is in that four-element set, the cap is regular and W has at most
two exceptional fibres, coprime if there are two.

The extra input beyond the degree-12 finite-map control is the embedding
of the entire actual capped piece in the original source S3. The consumer
is a full piece-cover enumeration, retaining every adjacent piece and
every actual filling. This is a small new specialization of the reviewed
T123 coarse Seifert-submanifold criterion, not a new universal topology
theorem. It supplies no original-plane contradiction by itself.

## Proof with all complements retained

The cap adapter gives the primitive source fibre

    h_* = (2B+1)/g m_M - 3/g lambda.

Its distance from the actual disk-cap meridian lambda is kappa.
The numerator 2B+1 is odd and nonzero, so the cap is never a fibre
filling. Therefore the Seifert structure extends across THIS cap. Its
base genus stays G, and the new core is regular when kappa=1 and
exceptional of order kappa otherwise. Call this actual union W'.

Every remaining boundary component of W' stays attached to its original
complementary piece. The cap adapter places W' inside the same source
S3 after all those complementary pieces are restored. Apply the coarse
criterion of `research/frontier-parallel-20260921/T123/actual-gluing/
01-actual-complement-rigidity.md`, section 2, independently checked in
that directory's `review-opus/review.md`: an orientable-base Seifert
submanifold of S3 has base genus zero, at most two exceptional fibres,
and coprime orders if two. This criterion does not replace any complement
by a solid torus. Its proof kills all boundary subgroups, producing the
closed-base orbifold quotient; positive genus, three cones, or two
noncoprime cones give a nontrivial quotient incompatible with S3.

If W' has no boundary, it is the whole connected source S3. The same
closed-base orbifold quotient proves the same restrictions. This covers
the final-cap case without invoking a boundary theorem on an empty
boundary. Finally kappa=1 iff 2B+1 is one of -3,-1,1,3, giving the
displayed four-element exception set.

## Cheapest falsifier: an actual six-sheet collar cover with S3 filling

The claimed filter cannot be strengthened to an exclusion using only
the selected lattice, a fibre, and S3 filling. Here is an explicit
topological cover, using exactly the degree-12 control's local constants
c=8,t=15,B=7:

    T_source x I -> T_target x I,
    matrix in bases (m_M,lambda), (m,ell):
                     [3 -15]
                     [0  -2].

This integer torus covering has degree six and extends by the identity
on I. The primitive fibre is 5m_M-lambda and maps to 2(15m+ell), so its
fibre degree is two and its annular-base degree is three. Both pieces
are genuine T2 x I with regular annular Seifert structure. Fill the
first source boundary along lambda. The result is a solid torus whose
Seifert base is a disk with one cone of order five. Fill the remaining
source boundary along m_M. The two filling meridians have distance one,
so the completed manifold is S3. No source boundary piece is dropped.
The cone filter admits this record: s=0 and kappa=5.

This is only a collar cover and two actual topological fillings. The
second filling is NOT asserted to have an actual retained/missing prime
marking or to extend over a prescribed target piece. It is neither a
full polynomial-target cover nor Keller data. Precisely those missing
global extensions prevent this easy record from killing the full route.
It rigorously kills the weaker implication “selected lattice plus S3
filling already excludes f=2”.

For the polynomial degree-12 hostile control itself the reviewed adapter
also gives B=7, g=3, kappa=5. Its etale source complement has boundary
S1 x S2, not S3. The filter's original-plane embedding premise therefore
fails, and the control remains admissible. No actual global piece cover
of this polynomial control was computed here; its cone count is not
invented from the scalar lattice.

## First missing bridge and finite checkpoint

The filter does not force W to have forbidden cones. Zero-cone and
one-cone pieces survive, and the collar example realizes a zero-cone
case with the precise hostile-control constants. The first missing
bridge is production, from the FULL actual target decomposition and its
covering cocycle, of either a forbidden cone list or incompatible actual
meridians on the other boundary tori. A generic graph-manifold slogan
cannot supply it: the older row-8c graph-manifold control already permits
S3 and fibre degree two with full JSJ gluing in a different marked scope.

A finite checkpoint is now well-defined for each supplied target piece
and degree cutoff N. The selected fibre degree is q=6/g (two or six),
the selected boundary has base degree g (three or one), and the base
degree d of W satisfies d<=floor(N/q). Enumerate connected orbifold-base
covers of those degrees with the selected boundary cycle of length g;
compute genus and exceptional orders and apply the filter. Keep the
full remaining boundary lattices and test fibre-extension arithmetic
before gluing to other pieces. Then impose the actual retained/missing
fillings and the entire source group, not merely H1=0. At N=12 this
means d<=6 when q=2 and d<=2 when q=6. This is a finite necessary-filter
checkpoint, not a theorem bounding the actual Keller degree.

No single target piece presentation is supplied by the general R4
hypotheses, and no degree bound is proved. Therefore no such global
census, full gluing obstruction, or unrestricted exclusion is claimed.
The dimension-two input is the actual source three-sphere and its
Seifert submanifolds; it is absent for the three-dimensional control.

No computation is load-bearing. No authoritative files were changed.
