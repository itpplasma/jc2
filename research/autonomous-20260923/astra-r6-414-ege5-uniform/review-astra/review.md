# Independent Astra audit: (4,14), I=1, remaining indices

23 September 2026. Fresh reviewer, not the author.

VERDICT: PASS
STATUS: INDEPENDENT-PASS-WITH-SCOPE
REVIEWED SCOPE: All eleven residual e>=5 cells in the actual complete irreducible plane Keller nonproper-divisor profile with birational polynomial normalization degrees (4,14) and intrinsic finite branch excess I=1. Composition with the unchanged reviewed small-gcd, e=3, e=4 exclusions and C414 ceiling closes this entire profile.
FIRST BAD BRIDGE: none.

## Frozen evidence

Base: `4e601b78827b83f23b7fc3112a83a352ccf6854a`.
Candidate patch SHA256: `94b06076fcdbd7cc47d68f6d42016fe1dbc9b5f053a735d25283d58b97c27ca0`.
Proof SHA256: `e4dff32fc1f0cba1c6a35c499d2b72efcc47d471bb51040e529602dc65981a2e`.
Oracle SHA256: `f33701c08d0e79bcc55919918e04f241f3d74598e63d0c739bfda4e5a47067ec`.
Result SHA256: `6a50abd1d17ef8941c269d34e5a6d477cf39af95984564360be2e074e22061e7`.

Every candidate and dependency hash in freeze.json matched on review. Running `timeout 120 python3 oracle.py` from the candidate directory's path exited zero; stdout was byte-identical to oracle-results.json. These hash checks establish input identity, not mathematical validity. I inspected the checkout and fetched origin. No authoritative edits, commit, push, or index changes were made.

## Source applicability and imported scope

The reviewed repaired source-bridge Theorem A applies at every odd 1<=j<4s; its scope is broader than its two-level exclusion corollary. At s=7, C414's odd 1<=j<=21 meets it. Its node-free alternative is excluded separately. Otherwise SP1/SP3 supplies the same smooth finite normalizer, unique missing residue-one A1, normal index e>=2 and mu=2e. CAP-SI and the literal collar repair then supply the same source S3 cap and the actual cable C_(2,28-j)(T(2,7)), retaining every sheet, companion and filling. The failed old signed-consumer Theorem C entrance is not imported.

I read the repaired source theorem and its scoped review, Bridge B and its scoped review, the signed consumer and its conditional review, C414 sections 1--3 and their review, and the complementary small-gcd/e=3/e=4 reviews. The structural companion and cap equations in conditional Theorem P were reviewed without a G<=2 restriction; G<=2 enters only its final contradiction. Thus their reuse at larger G is legitimate. C414 section 4's old conditional transplant is unnecessary.

C414 gives ceilings e<=12,11,9,8,7 at j=1,3,5,7,j>=9. Its reviewed proof uses an independently reconstructed polynomial-algebra oracle, including the strongest j>=9 ceiling. This review reuses that unchanged theorem; it does not claim a fresh rerun of its computer algebra. Intersecting those ranges with e>=5 and gcd(e,17-j)>=3 gives exactly (1,8),(1,12),(3,7),(5,6),(5,8),(5,9),(7,5),(11,6),(17,5),(17,6),(17,7).

## The potentially dangerous same-orbit bridge

The fibre-order argument is valid, but only for the distinguished edges counted by L_i. Bridge B section 3 puts the missing e-cycle inside a single transitive cable-group orbit O_*. Its central h_C acts there with exact cycle length N=e/gcd(e,17-j). For a point y=gx in O_*, h_C^d y=y iff h_C^d x=x, by centrality. Hence the exact order is N at every point of O_*.

Why do all the relevant edge lattices meet O_*? Bridge B section 4 proves that every nondistinguished cable vertex becomes a one-boundary retained solid-torus leaf. The actual S3 incidence graph is a connected tree. Each companion vertex therefore has exactly one edge to C_*: none disconnects its leaf-only component, while two create a cycle. After restoring its retained leaves, its sole boundary is precisely that C_* edge. Thus every L_i in the sums is a boundary component of the same connected C_*, and its torus orbit is contained in O_*. Separate retained-leaf edge orbits are not assigned order N.

On that actual torus, the stabilizer Lambda_i is shared by both adjacent restrictions. Since Z^2 is abelian, its orbit is Z^2/Lambda_i, of size L_i. The exact h_C order N consequently divides L_i. The companion fibre has its own constant exact order n_i on its connected companion action; n_i h_0 and N h_C both lie in this same Lambda_i. With h_C=(28-j,2), h_0=(14,1), their determinant has absolute value N n_i j. The generated rank-two lattice is contained in Lambda_i, so L_i divides N n_i j; cancelling n_i in L_i=n_i q_i gives q_i|Nj. No identification of fibre slopes, global centrality or independently chosen peripheral bases occurs.

## Companion and filling census

Embedded S3 homology forces genus zero and at most one cone of each prime order 2 and 7 on each restored companion. The rational equation is

    1-epsilon2/2-6epsilon7/7 = -5(q+r)/14+r,

hence 9r=5q+14-7epsilon2-12epsilon7. The full sheet equations D=n(q+r), L=nq, sum D=2e and sum L=N(G+k) retain all companion sheets and restored leaves. Ordinary r=0 forces q=1; its full D-cycle is a square x^2=h_0, so D is odd.

For B nonzero, genus zero and the mod-2 homology restriction give 2(t-1)+v=G-k, v<=1, with v=0 for nonzero even A. For B=0, the separate reviewed van Kampen argument kills the cable fibre, forces genus/cones to vanish, and gives D*=2(e-t+1). It yields 2(t-1)=G-k at N=1,G=e. There is no division by B or zero-order cone.

The bound D_i<=2e<=24 is theorem-derived. Solving the four congruences by their q residues modulo 9 gives the progressions starting (q,r)=(1,0),(4,3),(5,3),(8,6), each increment (9,5). The complete q+r<=24 list is exactly the seven records displayed by the author; further increments exceed 24. This is a finite proof, not an empirical cutoff.

For the nine cells other than (5,6),(5,8), the two divisibility conditions and degree budget leave only ordinary companions. At (5,9), the only possible nonordinary q=5 requires 3|n, giving D>=24>18. At other levels no nonordinary q in the seven-record list divides Nj within the budget. The ordinary sums force k=G and then t=1,v=0. The sole D=2e companion violates odd parity.

At (5,6), the sole possible nonordinary record is (q,r,n,L,D)=(5,3,1,5,8), occurring at most once. It gives sum(D-L)=3, whereas the even cap A=2 requires k even and sum(D-L)=6-k even. With no such record the ordinary contradiction applies.

At (5,8), N=2 rules out every ordinary record because L would be odd. The only remaining records are (5,3,2,10,16) and (10,5,1,10,15). Two exceed total degree 16. With t=1 the cap permits only k=4 or 3 and therefore total L=16 or 14, unlike L=10. This independently reconstructs all eleven contradictions.

## Oracle and controls

The oracle enumerates D and its fibre divisors n, then checks the rational orbifold identity for cone indicators. This is an independent formulation relative to the hand progression proof; it is not a second copy of the integer congruence list. It exhausts unordered companion multisets, all cap profiles and both sheet sums. I inspected these loops and replayed their exact output. This review's mathematical reconstruction above, rather than agreement between programs, establishes arithmetic completeness.

Before edge filtering there are three scalar stars: at (1,8), (5,8), (11,6). Determinant divisibility leaves precisely the (5,8) star k=1,t=2,v=1, with two (q,r,n,L,D)=(5,3,1,5,8) companions. Each edge has size five but would require an element of exact order two. Hence N|L rejects it. This is a useful mutation control; it is not an actual S3 cover or a Keller source. The raw (4,3) companion of ratio 7/4 is correctly retained, so no false 5/3 bound enters.

## Scope, novelty and limitations

The added restriction is exact fibre order on every distinguished same-source edge, beyond determinant divisibility. It excludes the residual scalar star and, with the reviewed ceiling and complementary exclusions, closes precisely the complete irreducible (4,14), I=1 profile. Most residual scalar systems were already empty; no priority is claimed for those earlier arithmetic facts.

The plane-specific input is the actual filled source S3 and its marked torus decomposition. The three-dimensional normalization control has neither this boundary nor these actual edge covers, so no dimension-free inversion conclusion is inferred.

REPLACEMENT ARGUMENT: none needed.
CONDITIONAL SUFFIX THAT SURVIVES: the arithmetic exclusion also holds abstractly for any data satisfying all stated necessary star and edge conditions; this does not realize a source.
UNNECESSARY DEPENDENCIES: C414 section 4's conditional G-lemma; the old failed actual-source Theorem C; global knot-group fibre centrality; additional companion filling obstructions.
NON-CLAIMS: no exclusion at I>=2, other degree profiles, reducible support, deeper arbitrary cables, or unrestricted JC2; no Lean assembly or new general compactification theorem.
REOPENING CONDITION: a concrete defect in an imported scoped theorem, changed literal source/edge admission, or changed frozen decisive proof bytes. A scalar passport lacking shared edge covers is not a counterexample to this result.
