# Independent Luna review: W16 source-to-chart coverage partition

25 September 2026. Fresh reconstruction of the frozen packet. Evidence only;
no queue, graph, proof, or promotion state changed.

## Frozen input and hash audit

- Intake base: `5a1877d61a98c03c7fc9576e70feede489051bda` (present in history).
- The recorded result digest recomputes to
  `7e2273e33f2cbc96062aa1c60a97e3a8eca06390d03d98b21b7b87d2a432be42`.
- All accessible local input digests in `freeze.json` recompute exactly:
  singular-chart proof and Luna review; both q=1 pilot reviews and result; and
  exact-J result and Luna review.
- The two W16-SOURCE-ADMISSION files are absent at the current worktree paths.
  At the recorded source commit `2fe2dca8281ace8e30327e7a5cc9634962337cf3`,
  their Git blob IDs and SHA-256 values both match the freeze record exactly.
  The freeze also discloses that the author snapshot reviewed by its Luna
  review differs from the preserved author file; this review uses the
  explicitly recorded frozen review scope and conclusions, not byte identity.
- Frozen current-worktree path patches are empty as recorded (empty SHA-256).
  Unrelated changes in the shared worktree were left untouched.

## Verdict

**PASS WITH SCOPE.** The packet is a correct complete partition of the
reviewed chart-witness parameter space and accurately identifies its first
remaining application gap. It fulfills the queue job as a completed
partition, not as source-wide coverage or a W16 exclusion. The exact
remaining predicate is: for every hypothetical source in scope, there exist
an actual missing prime `M_i` and an admissible original-source frame at that
prime for which `q_i=1`, `e_i=2`, and `beta_i(w)=w` (after the stated scalar
normalization); alternatively, a consumer must be proved uniformly over all
admitted primes and chart parameters with the field distinction respected.
No cited result supplies either bridge.

## Independent source and adapter check

I checked the repository literature index and existing scoped adapters first,
then checked the exact cited primary source, BGV arXiv:2609.05746v1, Theorem
11.2 and Corollary 11.4. The theorem's opening hypotheses are connected
affine normal surface with an open A2 and irreducible complement. It does not
assume regularity. Theorem 11.2(1) gives the fibration and infinity
multiplicity; (3a) gives the affine cover by line-bundle opens after the
normalized base change; (3c) permits the degree-q Kummer map in characteristic
zero. Corollary 11.4(1),(2) gives, separately for each actual boundary
component, its A1 property and an affine open retaining that component, with
at most one singular point on it. Thus the per-prime setup in the result has
the stated scope. A singular point omitted from one partial open must indeed
be checked through the partial open retaining its own component.

The reviewed smooth and singular chart adapters support the asserted
whole-chart construction. In both, the retained line-bundle open supplies
an actual morphism from A2_(c,u) to the same partial normalization; regular
pullback of P,Q makes their chart images polynomials. The singular adapter's
pole-coordinate repair, interior beta coefficient, and generic-DVR different
argument are present in its reviewed proof. The quotient analysis correctly
uses `g=gcd(q,{n-k:b_k != 0})`: for g>=2 the singularity is the cyclic
quotient `1/g(1,-e)` and the retained chart boundary map can have tangential
degree g. The earlier smooth adapter's degree-one boundary map corresponds
to g=1; it does not establish or subsume the g>=2 stratum.

The partition keeps two different degrees separate. The residue degree
`f_i=[C(M_i):C(pi(M_i))]` belongs to the finite map to the target divisor;
`g_i` is the stabilizer/tangential degree in the cyclic-cover chart. No step
identifies them. Likewise, for q>1 the chart is in
`K_source(w_i)=K_source(u_i)` with `[K_cover:K_source]=q_i`, while only
`u_i^q_i=1/x_i` is guaranteed in the source field. The literal normality
argument uses that power and does not descend an inverse or call the cover a
new Keller source. The q>1,g=1 and q>1,g>=2 rows are therefore correctly
separated from the q=1 same-field pilot.

The selected cell is narrower still. The exact-J result addresses only
q_chart=1, e=2, beta=w (n=3), and its terminal nondividing key-form case
remains open. Legal source shears in a fixed q=1,e=2 frame alter beta only
by `w^3 C[w]`; they do not force its low coefficients to the selected values.
The packet correctly treats prior exclusions and consumers as consequences
conditional on entering their cells, not as evidence that every actual
source has an entering prime/frame. Per-prime admission does not prove one
prime has the desired data, simultaneous compatibility, or boundary
irreducibility.

## Scope limits

This review validates the partition and its source/cover bookkeeping, relying
on the quoted BGV result and the cited reviewed adapters. It proves no
hypothetical counterexample exists, no universal selected-cell selector,
no all-parameter integrality result, and no universal W16 exclusion. The
selected exact-J terminal case remains open even conditional on its cell.
