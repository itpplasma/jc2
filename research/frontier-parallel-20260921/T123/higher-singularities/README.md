# T123: higher singularities, capacity and source-end residue degrees

21 September 2026. User-assigned independent T1/T2/T3 work.

**Unrestricted JC2 and universal T1/T2/T3 incompatibility remain OPEN.**
The four mathematical packets here are AUTHOR-PROOF, pending fresh independent
review. Executable controls are scoped evidence, not a substitute for source
geometry, a T3 filling certificate, or a Lean proof.

## New mathematical checkpoint

1. `01-local-branch-budget.md` handles ARBITRARY finite analytic singularities
   under the actual finite-normalization and homology-boundary assumptions.
   Each missing local germ belongs to only one analytic target branch. With
   n_p actual retained local points and b_{i,p} analytic branch counts,

       Delta_p = sum_i b_{i,p} d_i - (b_p-1)mu - n_p
               = sum_(missing y over p) r_y >= 0,
       chi(X) = mu - sum_i (mu-d_i)chi(C_i) - sum_p Delta_p.

   Here C_i is the affine normalization of the complete target component.
   All-smooth-branch contacts have Delta=0, regardless of tangency order or
   number of branches. Intrinsically singular branches, including arbitrary
   Puiseux types, retain their nonnegative r_y correction.

2. `02-local-commutators-and-homology-end.md` shows that T1 and chi(X)=1
   supply the integral homology boundary needed in packet 01, through the
   actual connected compact core. This does NOT make its boundary S3.
   At every all-smooth-branch germ the finite local image is abelian.
   Therefore a separately verified abelian Orevkov quotient excludes such
   complete divisors, including reducible ones. The precise NN splice test
   is retained; no assertion that every infinity type passes it is made.

3. `03-capacity-and-immersed-irreducible-exclusion.md` proves the stronger
   IRREDUCIBLE immersed-normalization exclusion without an Orevkov, Nori,
   coprime-coordinate-degree or prescribed-infinity-type hypothesis. All
   finite branches are smooth, but self-intersections and arbitrary
   tangencies are allowed. The proof uses d=1 from Euler, local capacity,
   purity for the remaining mu=2 case, and AMS for the smooth embedded A1.
   Its precise general capacity condition is

       mu = n_p + Delta_p + sum_i b_{i,p}(mu-d_i).

   For irreducible D it forces defects AWAY from every collision:

       sum_(q!=p) Delta_q >= (b_p-1)(mu-d)-1.

4. `04-seifert-residue-degrees-and-sharp-controls.md` combines the earlier
   retained-deck theorem with actual whole-Seifert exterior data. If the
   regular fibre has actual boundary slope m^a ell^k, the missing residue
   degree f divides |k|. Unit longitudinal winding forces f=1. This is not
   the Chau coordinate multiplier m', and does not automatically apply to
   fibres of individual pieces in a graph-manifold exterior.

These are consequences for ACTUAL source data or for explicitly supplied
source interfaces. They do not reconstruct a Keller source from an arbitrary
finite passport. The original node-incidence packet supplied in chat was
not needed as an uncommitted dependency: the argument used here is restated
in packet 01 with its classical provenance and all retained/missing labels.

## The obstruction that has NOT been proved

For polynomial component normalizations, put

    Lambda=sum_i(mu-d_i)+sum_p Delta_p.

T2 requires Lambda=mu-1. A sufficient universal closing statement would be

    actual source hypotheses + T1 + mu>1 => Lambda>=mu,

or a separate T3 obstruction for every source record attaining Lambda=mu-1.
Neither statement has been proved here. Packet 04 gives a degree-five
numerical/local-action control satisfying Euler and all recorded local
capacity constraints. It is NOT a global cover or a source counterexample.
It prevents a false inference that these arithmetic constraints finish JC2.

The actual finite polynomial family (x,y)->(x,y^n+xy) also shows why the
higher correction cannot be suppressed: its missing divisor is smooth A1,
its missing residue degree is one, yet Delta=n-2. Its open source is
C* x C with Euler zero, not the affine plane.

The remaining irreducible case therefore has genuinely singular analytic
branches; after the separately supplied classical unibranch/link exclusion,
it also has finite multiple-branch points. Reducible mixed singularities
and infinity types outside the verified whole-Seifert or Orevkov scopes
remain at the universal frontier. Componentwise exclusion of a complete
irreducible divisor must not be applied to one component of a larger union.

## Exact checks performed

Run from this directory with Python and SymPy:

    python check_higher_singularities.py
    python check_capacity_and_end.py
    python -m py_compile check_higher_singularities.py check_capacity_and_end.py

Both checkers were run twice with byte-identical JSON outputs. The tested
local files match the REMOTE Git blob IDs. Receipt 05 records commands,
versions, SHA-256 digests, counts and non-claims.

Coverage includes 1914 tangency-relation instances; 617 multiple-point
central-product actions; 3000 local block models; 6000 general Euler
ledgers; polynomial degrees 3 through 12; 132594 capacity identities;
2633 torus identity/divisibility relations; and deliberate invalid inputs.
The topology proofs, purity and the classical curve theorems are NOT
verified by these finite calculations. No fresh independent mathematical
review, Sage/GAP run, Lean run or repository-wide gate is claimed.

## Remote-main checkpoints

| Commit | Output |
| --- | --- |
| `10fc6f8f` | Arbitrary local branch budget |
| `de8fbba4` | T1/T2 homology end and Orevkov consumer |
| `74ba6edc` | Higher-singularity checker |
| `a67b1bd9` | Capacity and all-immersed irreducible exclusion |
| `7c475454` | Missing residue degrees and sharp controls |
| `a350efda` | Capacity/end checker |
| `afeaceea` | Verification receipt |

All writes used GitHub contents-API commits to main, not a claimed local
`git push`. Main was refreshed at each mathematical/write checkpoint;
concurrent E6 and union work was inspected and preserved. No authoritative
PLAN or graph status was promoted by this lane.

## Main-coordinator integration handoff

The following are proposed AUTHOR-PROOF nodes for the existing canonical
graph, not a second authoritative graph or an independent review:

- T123_ARBITRARY_LOCAL_BRANCH_BUDGET: packet 01; parents actual C/03
  boundary, normal finite local covers, Hodge index and connected resolution
  fibres. Consumer: all finite singularity and reducible local filters.
- T123_T1_T2_HOMOLOGY_END: packet 02; parents actual completion/collar and
  duality. Output integral homology sphere, explicitly NOT S3.
- T123_SMOOTH_BRANCH_OREVKOV_EXCLUSION: packet 02; requires the exact full
  O(D)-abelianity/infinity test, not an unverified full-complement theorem.
- T123_IMMERSED_IRREDUCIBLE_EXCLUSION: packet 03; complete irreducible
  polynomial divisor, all analytic branches smooth; no infinity-degree
  restriction; uses the branch budget, AMS and purity.
- T123_SEIFERT_MISSING_RESIDUE_DEGREE: packet 04; depends on retained deck
  divisibility, actual whole-exterior surjectivity, peripheral torus marking
  and the missing-prime one-place property. Output f_j divides k_i.

Keep the universal source-labelled incompatibility and the new Lambda
inequality OPEN. The main coordinator retains PLAN/graph integration and
promotion after fresh review. Review priority is the branch-separation
source adapter and the arbitrary local-orbit formula; every later new
application depends on those, irrespective of a successful arithmetic run.
