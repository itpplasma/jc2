# Proposed coordinator integration — do not promote the universal parent

21 September 2026. Author: GPT-6 Astra Pro. Independent review: NOT STARTED.
These are proposed deltas only; PLAN.md and docs/proof-graph.yaml are unchanged
by this session. Being committed to main is not independent review.

## Exact target and result

Original target: C_20260921_HEAVY_R1_TUBE_FRAME_GENERATION, the entire canonical
R1 node-plus-unibranch class on the original complete Keller source.

Result delivered: a different original-source contradiction for the infinite
structural subclass whose normalization has a Chebyshev coordinate, in every
projection degree and every coprime larger coordinate degree. All complex
second-coordinate coefficients and every node-plus-unibranch profile admitted
by that projection are included. A corollary covers the entire r=2 or r=3
node-plus-unibranch scope. Status: AUTHOR-PROOF, independent review pending.
The unrestricted R1 producer remains OPEN.

## Proposed additive proof nodes

1. C_20260921_RETAINED_TREE_GAUGE
   status: AUTHOR-PROOF; review: pending.
   statement: For an ordinarily generating edge family on a rooted tree,
   retained-set comparisons belonging to their own edge groups can be aligned
   recursively without changing ordinary generation. A bad-edge deficit budget
   sum(n_e)=(k-1)d+1 and pointwise-retained smooth edges force a global fixed
   sheet. Includes k=0,d>=1.
   file: proof.md, Section 1.
   boundary: Does not produce an actual geometric tree for an arbitrary curve.

2. C_20260921_CHEBYSHEV_RETAINED_TREE_EXCLUSION
   status: AUTHOR-PROOF; review: pending.
   statement: An irreducible complete nonproper divisor of an actual degree-
   mu>1 polynomial Keller map cannot have coprime polynomial normalization
   degrees 2<=r<s with one coordinate affine-equivalent to T_r and all finite
   singularities nodes or unibranch. Coefficients of q are arbitrary complex.
   depends_on:
   - C_20260921_RETAINED_TREE_GAUGE
   - UNBLOCK_20260920_RETAINED_PERIPHERAL_ORBIT_C3
   - C_20260920_LOCAL_RETENTION_EULER
   - C_20260921_MISSING_BRANCH_SEPARATION
   - C_20260921_ACTUAL_KELLER_SOURCE_INTERFACE
   files: proof.md, realification.md, controls.md.
   scope: Includes higher A_(2h), simultaneous critical values, arbitrary
   ordinary nodes, and a smooth critical branch lying at an ordinary node.
   The local C/244--245 argument is reconstructed, not extended from its label.
   boundary: No arbitrary p, higher-multiplicity branch, nonordinary
   multibranch point, noncoprime infinity or larger complete divisor.

3. C_20260921_TRIGONAL_NODE_UNIBRANCH_COVERAGE
   status: AUTHOR-PROOF; review: pending.
   statement: Exclude the entire coprime r=2 or r=3 node-plus-unibranch scope,
   for every s>r, including one bad cusp and smooth projection-critical nodes.
   depends_on:
   - C_20260921_CHEBYSHEV_RETAINED_TREE_EXCLUSION
   - C_20260921_ONE_FIBRE_R2_SOURCE_EXCLUSION
   file: proof.md, Section 7.
   boundary: Coordinate-normalization degree r, not Keller field degree mu.
   The already reviewed two-cusp trigonal results are not a new claim here.

4. C_20260921_FULL_NODE_SEED_TRANSPORT_CONTROL
   status: AUTHOR-PROOF / EXACT CONTROL; review: pending.
   statement: The full four-generator Artin node relations can hold while a
   seed-to-seed half twist changes the ordinarily generated seed image from
   order 24 to order 12, in a transitive S5 full action. The actual local node
   retained-set sizes and count 1=2*3-5 hold as well.
   file: controls.md, Section 1; check_real_chamber_tree.py.
   boundary: Abstract braid-presentation control, NOT a polynomial curve,
   complete source passport, global Euler solution or Keller counterexample.
   Relation to concurrent work: strengthens the elementary commuting-pair
   warning in the other R1 author's correction. Does not claim priority for
   that correction or refute a polynomial theorem with additional premises.

## Proposed PLAN insertion AFTER independent review

"The same-tube R1 residual no longer needs coprime trigonal node-plus-unibranch
curves or any node-plus-unibranch curve carrying a Chebyshev projection. The
remaining universal producer must handle other r>=4 projections (including
higher critical multiplicity and higher-multiplicity unibranch germs), or
construct a full marked transport/tree theorem that actually covers them."

Until review succeeds, insert only a pending-review pointer, not that sentence
as established coverage. No source-coverage parent becomes green.

## First open implication and next mathematical step

Prove that every remaining actual canonical R1 source has a based retained
edge tree satisfying the geometric hypotheses proved here, or another
source invariant yielding the same fixed-sheet contradiction. A bare
ramification tree does not suffice: controls.md and C/295--296 retain the
conjugating paths. Normal generation does not suffice: C/302 still applies.
Do not claim that generic deformation makes p Chebyshev while preserving the
full bad profile. No such all-member deformation or termination is proved.

A concrete distinction to attack is the transition from a tree of labelled
normalization branches to ordinary generation in the original punctured-fiber
frame when some fiber punctures are nonreal. The new gauge lemma eliminates
only the comparison ambiguity INTERNAL to each edge group; it does not absorb
an arbitrary outside winding. Any replacement must supply that missing
geometric membership, not infer it from cycle types or conductor rank.

## Ownership, artifacts and review

All files are in R1-TUBE/session-astra-real-chamber-tree/. No edits to the
active session-astra-two-critical author, shared C/ files, authoritative
state, independent reviews, or unrelated lanes. Frozen revisions and source
blobs are provided in review-request.md. Novelty remains unresolved.
