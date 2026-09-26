# Independent review: based m=9 nodal monodromy

**Verdict: PASS WITH SCOPE.** The target-complement presentation and its stated
source-transfer limitation are correct. The actual-source adapter remains
open, and the result gives no m=9 exclusion or JC2 conclusion.

## Freeze verification

The candidate SHA-256 is `82219811e372ed3aa1ec27d3869f52f02fa24ff63f8f7e95c3a70196bc66fab2`;
`candidate.patch` hashes to the pinned `979fd96d234c3344e92c852f7a9b8b649bc58f328901a2f9a1e61845a3c28fa1`.
All 20 listed input files match their pinned hashes. The declared base is
`286aa91d74e69f8725c4f5f8ad7f40e85d690210`. `result.md` is absent at that
commit (the patch adds it as a new file); therefore there is no base blob hash
to compare, but the exact candidate and supplied add-file patch both match.
Unrelated working-tree changes were left untouched.

## Mathematical audit

The normalized pencil has critical points ((1,0),(1/3,0)), critical values
(0,-4/27), and smooth common infinity section. The two real access intervals
collapse adjacent branch cuts. The lifted vanishing cycles intersect once, so
their Dehn twists obey the braid relation. The displayed free-group automorphisms
preserve ([a,b]); direct substitution verifies
\(\phi_0\phi_-\phi_0=\phi_-\phi_0\phi_-\). The homology matrices have the
same braid identity. The base \(\mathbb C\setminus\{0,-4/27\}\) has free
fundamental group on the two meridians; a free quotient splits the extension.
Thus the target-open semidirect presentation is consistent. The braid identity
is an equality of fibre automorphisms, not a relation between base meridians.
Trivial fibre-group action allows arbitrary base-meridian permutations, as
claimed.

The same-prime degree-three rational curve control has index three at both
marked values and satisfies the degree-three genus-zero ramification total
(R=4). It is correctly described only as a target-curve/cover control.
The retained-prime adapter and complete RH accounting allow either one retained
prime carrying both marks or two retained primes carrying one each; neither
case yields an upper bound or contradiction. The missing-prime tree argument
cannot be applied to retained primes.

## First unsupported bridge and surviving suffix

The first missing source bridge is exactly the one stated: no based inclusion
or complete van Kampen presentation for \(U=\mathbb A^2\setminus S\) is given,
and \(U\) deletes additional active curves on which \(H\) is nonconstant.
Consequently the target-open fibre automorphisms do not establish relators in
\(\pi_1(U)\), and the marked residue cycles have not been identified with
actual labelled sheet actions along the same based paths. No actual-source
permutation constraint follows.

The exact pencil, the common-fibre Picard–Lefschetz braid action, the distinction
between that action and base-sheet permutations, and the conditional retained
RH alternatives all survive. No claim of an actual Keller source, m=9
exclusion, or unrestricted JC2 result survives or is made.

**Disposition:** accept as a target-level theorem with open source adapter;
retain the stated first gap. No corrective edit is needed.
