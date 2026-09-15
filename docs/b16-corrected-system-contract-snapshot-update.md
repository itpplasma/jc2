# Latest-main addendum to the corrected B16 contract

15 September 2026. Contract source snapshot: 62278980268ee769e6295d32f57037064457132f.
Synchronization snapshot of main and max: bc99dc608707671148e51aa5d6648812dfd5574c.
The controller advanced main by 18 commits during this worker's task. No write
by this worker targeted main or max. This addendum records new evidence without
silently changing the pinned mathematical definitions or semantic seal.

After this reconciliation was prepared, the controller merged the completed
packet through 3d4b086 into main at 5d318ba7f4a2e9122596464bc1573449ae78a9a3,
with the merge message explicitly retaining AUTHOR PROOF status, and removed
the worker branch. This worker restored its own branch at 3d4b086 solely to
commit this addendum. The controller merge is not an independent review of
the new s1/s3 proofs, and was not performed by this worker.

The canonical YAML semantic SHA256 remains
706d4c4cc8394d6b44f11beeceb863b25f6626cf02817761a9c78ee0c9b1d94b.
The two new Opus reviews below were read at the synchronization snapshot;
their verdicts and boundaries are imports, not a new independent referee run.
Uniform (Res_j), C_d and origin-only support for every d>=4 remain OPEN.

## 1. Newly reviewed R6 inputs

`research/general-pq-carry-20260911/controller-uniform/reviews/r6-resj-origin-support-astra-opus.md`
(blob ea7274b58ba4fa73fdfd7f3cde847dbcddd858ea) is CONDITIONAL-PASS at its
stated support, grading and asymptotic scopes. It retains the actual d=3
c-axis exception and the d>=4 hypothesis for the unit c^2 coefficient.
Here its c is our m, not the Route B jet eta. The fully tied grading face
is not excluded. For a weighted-homogeneous ideal, in_(t*w)(I)=I; excluding
other initial faces does not exclude a finite collection of weighted torus
orbits. No uniform origin-only theorem is supplied by this review.

Its item 10 must be read as an obstruction to the full-component spanning
mechanism, not to all possible b-specific identities with fixed exponent.
A nonzero component in weight N(2d-1) need not contain a nonzero class of b^N.
The exact counterfamily K[u,v]/(u^2,v^(d^2+1)), wt(u)=2d-1, wt(v)=1, b=u,
has unbounded socle-to-b-weight ratio but b^2=0 uniformly. This repairs the
potential overreading of the phrase "no fixed exponent N works uniformly";
it does not refute the review's precise counting inequality.

`research/general-pq-carry-20260911/controller-uniform/reviews/r6-mixed-moment-duality-astra-opus.md`
(blob 9bda9633c7caed88a992a2e87161167b3e0e13a1) is CONDITIONAL-PASS for exactly
one simple q-contact, one simple-A noncontact and one regular noncontact,
at three distinct nonzero locations, both m strata and both leading roots,
with the specified arbitrary noncontact multiplicities. Other root patterns
and b*eta!=0 are not excluded. This does not subsume the cyclic three-term
proofs supplied by the present worker.

The review's opening warning distinguishes a full reconstruction from
"E=0 and the ICs alone". Under this contract's FIVE corrected ICs and ALL
coefficients of E=0, reconstruction is in fact a consequence, not an extra
hypothesis: section 3 constructs polynomial p2,p1,q0,p0 with all three
kernel constants and proves the exact last-bracket defect. At eta=0,
section 4 then gives T_rec=(1-C/(4A))/(2y). Thus the review's warning is
needed for incomplete or printed ICs and for independently prescribed T,
but it must not split the complete corrected locus into an extra,
uncharacterized "reconstructible" stratum. No division by m is involved.

## 2. Updated finite-computation ledger

Read at bc99dc6:
`research/general-pq-carry-20260911/t9-resj-variable-powers-20260915.md`,
sections 0-2 and 9-10 (blob 9591a232f0ed062c584b46bd78b855ad0d6525c3),
and the updated `t9-resj-module-membership-20260915.md`, sections 4-7.
These are reported exact/modular computations, not rerun by this worker.

The variable-powers note's section 9 now reports job 21750752 FINISHED:
exact full-support functionals at every weight 14..39 for d=7, with hashes
in the retained transcript. In particular a nonzero degree-39 monomial
class, together with the previously certified spanning above 39, supplies
the characteristic-zero socle lower bound: s(7)=39 at the scope of that
reported certificate. This updates the older pinned ledger's pending
socle-lower-bound status; it does not alter the residual system.

The same result does NOT by itself certify b^3 nonmembership. The target
b^3 is a linear combination of monomials of weight 39; a functional nonzero
on each monomial can still vanish on their combination. The updated
module-membership table continues to label b^3 out at d=7 as modular.
An exact functional evaluated nontrivially on b^3, or another exact rank
certificate for that target, is still needed before promoting that claim.

For d=8, the retained ledger reports socle 49 and colength 43133 modulo
30071 at both roots. Exact upper spanning at weights 50..57 was not yet
complete in the synchronized source: only 50..53 were reported complete.
For d=9, the modular fingerprint was checked only through the weights
reported reached, not through the predicted socle 61. These are not new
uniform certificates. No fresh cluster-job status is asserted here.

## 3. Scope and handoff

The newer notes' wording identifying origin-only V(I_d)={0} with (Res_j)
must not replace the canonical target b in radical(I_d). Origin-only is
sufficient for b-rigidity; a converse requires an additional argument.
The actual d=3 cubic axis shows why this distinction cannot be removed
across the full d>=3 contract. No d>=4 counterexample to either target is
claimed by this observation.

The branch inventory in the main audit is the starting snapshot, not a
claim that later R7 workers did not appear. A final branch-list read found
new R7 workers; the two newly merged B16 reviews and the updated T9 ledger
are reconciled here. Unmerged later worker claims are not imported.

All four local checkers were replayed at finalization: 29+15+22+49=115 PASS,
0 FAIL, including 21 rejected semantic mutations. New algebraic repairs and
s1/s3 family proofs remain AUTHOR PROOF pending independent review. Imported
corner theorems retain their reviewed assumptions. The remaining arbitrary-
support b-rigidity arrow is unchanged. No main/max write or merge was made
by this worker.
