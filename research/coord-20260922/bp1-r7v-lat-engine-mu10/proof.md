# Seven-sheet 5-cycle cusp obstruction, all admissible exponents

24 September 2026. STATUS: AUTHOR-PROOF on exact finite computations;
independent mathematical review pending. Repair base:
`be65ff358a3070c3ecc68ad72def222ebc061f30`.

## Claim and scope

Let a,b be 5-cycles whose union of supports has seven elements. If they
satisfy the T(2,n) meridian relation for odd n>=3, the connected seven-sheet
branched cover M_n of S^3 has finite H1 and

    dim_F2(H1(M_n) tensor F2) = 2.

Thus its H1 is noncyclic. No such germ can occur in an actual plane Keller
normalizer: reviewed componentwise MLAT makes every local discriminant
group cyclic. This is independent of ambient permutation degree and uses
only one cusp. For n=7, H1=(Z/2)^2; the precise integral group for arbitrary
n is not asserted.

Consumer: each of the three recorded PRE-LAT orbits in
`../hpc-monodromy/item2/out/h_10_3_5.txt.flt` (7978,8073) and
`../hpc-monodromy/item2/out/h_11_3_5.txt.flt` (1805) admits only the recorded
budget pair `7.7.7+7.7.7`. Each such profile is therefore impossible for an
actual Keller source. Completeness of that upstream census is not proved
again here; this packet does not assert a new unrestricted mu=10/11 theorem.

## 1. Exhaustive reduction to twenty pairs

Conjugate a to (01234), discard all sheets fixed by both, and label the two
remaining support elements 5,6. Enumerate every 5-cycle b in S7: choose its
five-element support and all 4! cyclic orders rooted at its least element.
No conjugacy class or pair is omitted by this reduction. Since their supports
intersect in three points, the two cycles generate a transitive action on
all seven points.

With multiplication applying the left factor first, put c=ab. For every
pair compute ord(c)=o and test c^k a=b c^k for 0<=k<o. The exhaustive
certificate `all_n.py` finds exactly twenty pairs with any residue, all
having o=7 and k=3 mod7. Hence n=7+14m, m>=0. GAP independently enumerates
all pairs and checks the same residue statement.

An ambient fixed 5-cycle in S_mu has 20*binomial(mu-5,2) such pairs: 200
at mu=10 and 300 at mu=11. Local pair coverage, rather than choosing an
arbitrary Hurwitz representative, is the reason the local result applies
to every reported cusp of this type.

## 2. The chain complex and the all-n step

Use the two-meridian knot presentation with alternating words w_a,w_b of
length n and relator w_a w_b^-1. The connected seven-sheet cover of its
presentation complex has seven vertices and fourteen edges. Lift the
relator at every vertex and attach a meridian disc for each cycle of a
(including its two fixed points). These discs impose the branched-cover
filling relations; the connected boundary cover is the cover of the knot
exterior with these meridian slopes filled. Abelianizing gives precisely
H1 of M_n. The integer matrix D_n consists of those lifted relator and
disc columns. Since im D_n is in ker d1 and im d1 has rank six,

    dim_Fp H1(M_n;Fp) = 8 - rank_Fp D_n.

The cokernel of D_n has the same torsion as H1 and six extra free factors.
The engine `lat_common.py` implements this cellular computation; `all_n.py`
retains its integer matrix before Smith reduction.

For each fixed pair, D_(7+14m)=D_7+m E exactly. Indeed, write n=2k+1,
k=3+7m, so w_a=(ab)^k a and w_b=(ba)^k b. Both ab and ba have order seven
in the permutation action. In a lifted word each additional block of seven
pairs is therefore a closed walk with the same edge-count vector; endpoint
permutations stay fixed. The two positive word chains and their inverse
concatenation are affine in m. Meridian-disc columns are constant. This
argument proves affinity for every m; the observed second difference at
m=0,1,2 is only an implementation check.

For every one of the twenty pairs the exact certificate finds:

- rank_F2 D_7 = rank_F2 D_21 = 6;
- rank_F3 D_7 = rank_F3 D_21 = rank_F3 D_35 = 8.

Affinity makes these checks exhaustive for m modulo 2 and modulo 3.
The second line gives rank_Q D_n>=8; im D_n is in the eight-dimensional
cycle space, so equality holds and H1 is finite. The first gives mod-2
H1 dimension two for every m. A finite cyclic group has mod-2 dimension
at most one, proving the claim.

Independent behavioral oracle: `route_gap_census.g` uses the knot group,
preimage of a sheet stabilizer, Reidemeister-Schreier, killing conjugates
of the appropriate meridian powers, and AbelianInvariants. It computes
[2,2] for all twenty pairs at each n=7,21,35 (sixty computations). It shares
no chain-matrix implementation with Python. The all-n argument above is
mathematical, not an inference from those sixty cases.

## 3. Actual-source consumer and dependencies

For an actual plane Keller normalizer, the connected seven-sheet local
orbit gives a normalizer point with link M_n. Its nonzero finite H1 makes
it singular. Reviewed Theorem A supplies pairwise disjoint missing curves
and rational homology sphere links. Reviewed componentwise MLAT embeds each
finite local discriminant group in Q/Z, regardless of other missing curves.
The discriminant group is H1 of this link, which is noncyclic by section 2:
contradiction. No placement of two cusps on the same curve is needed.

Sources read at repair:

- `../bm3-r7v-sole-active-r3-mu8-4cycle/proof.md`, sections 2–4:
  original U=5 method (the new U=7 calculation is supplied here).
- `../../autonomous-20260923/lat-multiple-missing-low/proof.md` and its
  `review-luna/review.md`: reviewed componentwise cyclicity.
- `../genus-drop-attack/proof.md` and `review-theoremA-sonnet/review.md`:
  Theorem A, at its actual-source scope.

Controls: `positive_control.py` reproduces the U=5 noncyclic example;
`negative_control.py` returns cyclic groups for the six-sheet type-6a
examples n=3,9,15. The dimension-three control in
`docs/control-normalization.md` has no surface boundary lattice or cusp
3-manifold link, so the MLAT application does not transfer. An abstract
seven-sheet branched cover is allowed; the obstruction uses the original
plane source. No broader diagonal U=9 or U=11 pattern is claimed.

## 4. Repair history and reproducibility

The original packet incorrectly jumped from n_min=7 to arbitrary actual
cusp exponents. Section 2 repairs this gap. It also described Python as
sampling forty pairs, although its cutoff counted distinct H1 values and
therefore actually visited every pair in these runs. The cutoff is removed.
GAP's original six-pair samples are replaced by all twenty reduced pairs.
H1 is not generally determined by the triple (U,o,n): this packet establishes
the required invariant separately for all pairs in its precise class.

Run each command under `timeout 120`, from this directory:

    python3 all_n.py
    gap -q route_gap_census.g
    python3 route_python_census.py 10
    python3 route_python_census.py 11
    python3 positive_control.py
    python3 negative_control.py

Fresh logs are in `logs/`; `route_a_python.py` is a historical unsuccessful
representative-extraction attempt, not a certificate. No claim beyond the
stated local family and conditional recorded-orbit consumer is made.
