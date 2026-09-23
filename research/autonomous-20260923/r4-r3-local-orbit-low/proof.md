# R4 vertical degree three: the strengthened orbit route is false

23 September 2026. AUTHOR-PROOF / exact finite counter-model; independent
review pending. Owner: r4_r3_local_orbit_astra_low. Frozen inputs: freeze.json.
No actual Keller source or exclusion is claimed.

## Exact question and answer

The reviewed VOB carrier has two cusp meridians a,b acting on a common
8-sheet summand with type 3²1², fixing the other three sheets. The r
partner meridians are transpositions. Its r<=2 contradiction would extend
to r=3 if <a,b> could not be transitive on the eight sheets.

That proposed implication is FALSE, even after imposing the cusp relation
aba=bab. Explicitly, with right-to-left composition, take

    a=(1 2 3)(4 5 6),  b=(2 7 5)(3 4 8).

Both have the required cycle type. Both aba and bab have one-line values
(7,5,2,3,4,8,6,1). The orbit of 1 contains {1,2,3} by a, contains 7 and 5
by b acting on 2, contains 4 and 6 by a acting on 5, and contains 8 by b
acting on 4. Thus it contains all eight labels. This is a complete exact
counterexample; the exhaustive search is discovery evidence, not needed
for the proof.

Extend a,b by fixing 9,10,11. Add tau1=(1 9), tau2=(1 10), tau3=(1 11).
The resulting group is transitive on eleven letters. Consequently the
common-summand, meridian-type, cusp-braid, and r=3 orbit-count constraints
are simultaneously consistent. These permutations do NOT assert a
representation of a complete D union D' complement group, much less a
finite normalizer or a Keller source. Extra global relations remain a
possible obstruction.

## Independent algebraic construction

On the eight nonzero column vectors of F3² use matrices

    A=[1 1;0 1], B=[1 0;2 1].

Direct multiplication gives ABA=BAB=[0 1;2 0]. Each matrix has order
three and fixes exactly two nonzero vectors (respectively y=0 and x=0),
so each acts with type 3²1². The action is transitive: starting with
(1,0), powers of B reach (1,1),(1,2); powers of A on these give all six
vectors with y!=0; applying B to (2,1) gives (2,2), and applying B once
more gives (2,0). Together with (1,0) these are all eight vectors.
(The intermediate repetition does not affect the argument.)

This independently proves existence without reliance on a permutation
search or its composition conventions. The exact checker additionally
generates the 24 matrices and verifies the eight-element vector orbit.
No classification of finite groups is imported.

## Closest hostile control: C3 already realizes the local phenomenon

Section 7 of docs/cubic-ramification-and-residue-cover-bound.md, m=2,
gives the genuine finite map of smooth planes

    (u,v) -> (r,s)=(u²-2uv³-v⁶/3, uv),
    Jac(r,s)=2(u+v³)².

Its sole critical prime is u=-v³; there r=(8/3)v⁶ and s=-v⁴.
Thus its branch curve is the cusp r²+(64/9)s³=0. The map has degree eight,
its origin fibre is concentrated at one point of length eight, and the
residue degree on the critical prime is two. Generic cusp meridians
therefore have type 3²1². The source complement of the critical curve and
its other branch preimages is connected, so its degree-eight unbranched
cover has transitive monodromy. A generic s-fibre has precisely two cusp
punctures and generates the complement group by VOB Lemma 1. Thus those
two meridians already act transitively in a genuine finite-map control.

This is corroboration of the counterexample's geometric relevance; no
identification of this map's labelled monodromy with the displayed pair
is needed or asserted. The map is not Keller: its Jacobian is nonconstant.
C3 explains why it has no dense original A² open inside its unramified
locus. It has no 3-sheet complementary summand; adjoining three fixed
letters above is only an abstract permutation construction.

If D' passes through the cusp, the two chosen VOB meridians need not
satisfy the bare cusp braid relation in the whole-union complement:
extra punctures can modify the presentation. This cannot save the
proposed intransitivity lemma, since the counterexample already satisfies
the additional relation. No automatic braid-relation adapter is assumed.

## Verification, scope and next gap

check.py exhausts all 8! possible b with a fixed as printed, filters by
cycle type and braid, and finds 18 transitive partners. It independently
constructs the F3 matrix action, checks the eleven-sheet transitive
extension, and includes an equal-generator intransitive positive-braid
control and an inverse-b mutation that fails braid while retaining type.
All arithmetic is exact over integers or F3; there are no cutoffs beyond
the complete finite S8 specification. results.json records the actual run.

Retire only: 'two type 3²1² cusp meridians must be intransitive on eight
sheets, hence VOB excludes r=3.' Preserve VOB's reviewed r<=2 exclusion.
R4 r=3 remains OPEN. A next useful attempt must use extra same-source
geometric information or relations involving the three partner meridians,
not the two cusp meridians' types and braid relation alone.

This is a local/permutation no-go, not a universal inversion argument;
no dimension-three conclusion follows. No authority file, commit, index,
or remote branch is modified by this packet.

## Source-pinned inputs

- research/autonomous-20260923/r4-vertical-orbit-bound-low/proof.md:
  full proof read; Lemmas 1/2 and concluding threshold used.
- Same directory review-luna/review.md: scoped review read; actual eight
  sheet marking and r>=3 open scope retained.
- docs/cubic-ramification-and-residue-cover-bound.md: full text read;
  section 7's explicit finite control used; C3 scope from
  docs/audits/cubic-ramification-luna-20260923.md, full review read.

Dependencies are hashed in freeze.json. The elementary counterexample
itself depends on none of the imported universal source theorems.
