# T123 actual gluing: joint source/end constraints and the unclosed universal step

21 September 2026. Independent T123 author work, not independent review.

**Unrestricted JC2 and universal T1/T2/T3 incompatibility remain OPEN.**
All mathematical packets in this directory are author proofs pending fresh
review of both their arguments and actual-source applicability. Exact
arithmetic checks do not certify the geometric premises or a Keller source.

## Current source-forcing checkpoint

Read 07, 08 and 09 after the source/cap/corner contracts in 02, 04 and 05.
The latest work couples the complete actual filling, rather than choosing
independent slopes for its boundary pieces.

* **07-global-transfer-and-six-cap-patterns.md.** Homological transfer gives
  sum(m_j)=mu*h/(pq) in the actual N=1 exterior cover. With the actual cap
  slopes a_j*m_j-alpha_j*h, this fixes the simultaneous signed determinant.
  Combining it with base-cover Euler and canonical ramification leaves six
  possible cap-count/order patterns. For fixed coprime p,q it bounds
  missing-cap count by floor((p+q+2)/2), new cone orders by less than 2(p+q),
  and each finite tail's length by its new cone order. It does not bound
  tail weights, source degree, or all JC2 geometries.
* **08-semilinear-tails-and-exterior-survivors.md.** For fixed cap order a,
  all canonical parameters have e=e0+(p+q)k and alpha=alpha0+a*k. The
  negative tail has a fixed suffix and only its first weight grows. The
  degree has form mu=mu0+pq*sum k_j. A weighted-tree construction gives an
  ACTUAL infinite family of (3,4) knot-exterior covers with mu=10+12k,
  one missing meridian cycle e=6+7k, d=4+5k fixed cycles, trivial deck group,
  canonical cap parameters, and a topological S3 filling. Its retained-only
  filling group is a trefoil group. It is NOT a cover of an actual target
  curve complement or a T1/Keller counterexample.
* **09-finite-branch-source-forcing.md.** Adding the actual finite-point
  capacity mu=n_z+Delta_z+b_z*(mu-d) forces

      b_z*(p+q-1)<=pq.

  If b_z*(p+q)>pq, there is only ONE missing cap. For A=1 or one existing
  cone order dividing p or q, its exact parameters are

      a=p+q+A, mu=pq*r/A, e=((p+q)*r-1)/A,
      A*(n_z+Delta_z)=b_z-r*(b_z*(p+q)-pq),
      1<=r<=floor(b_z/(b_z*(p+q)-pq)).

  This is a finite-source consequence, not another end-only test. It rules
  out the entire exterior family of 08 at ANY finite multiple-branch point:
  mu-2e=-2-2k<0. Lower branch counts and intrinsically unibranch singularities
  do not satisfy the strict threshold and are not excluded by this theorem.

These three results retain all actual-cap hypotheses. The complete divisor
must be irreducible with coprime normalization degrees, and the whole
exterior must carry the marked torus-knot/Seifert structure. They do not
apply a central fibre of one graph-manifold subpiece to the whole group.

## Earlier source interfaces, still required

1. **01-actual-complement-rigidity.md.** A genuine embedded torus-boundary
   piece in S3 has a solid complement at a boundary when its quotient by all
   other boundary-torus groups is noncyclic. The two-cone application fixes
   actual, not merely reembedded, cap slopes. Glued trefoil exteriors guard
   against inferring S3 from separate embeddability and vanishing H1.
2. **02-minimal-source-caps-and-meridians.md.** At Borisov's precise minimal
   plane-source scope, finite arms are linear. The relative source/collar
   argument identifies the actual solid caps. Their primitive meridians are
   alpha*d-(b0*alpha-beta)*h0. Actual collar maps, residue degrees and signs
   are required. Relative cap exhaustivity is a load-bearing review target.
3. **03-complete-seifert-filling-test.md.** The exact test includes every
   genus, existing cone count and fibre/non-fibre slope. For non-fibre caps,
   genus zero, at most two genuine cones and determinant of absolute value
   one characterize S3. Three-cone homology spheres are not accepted.
4. **04-canonical-ramification-slope-coupling.md.** The literal marked corner
   and full-tail adjunction give e*a=alpha*(p+q)-1 and
   lambda=a*h0-alpha*h. A regular cap forces e=alpha*(p+q)-1 and at most
   one finite tail component. Corner/fibre marking is not a degree passport.
5. **05-coprime-infinity-corner-producer.md.** For the complete irreducible
   coprime divisor, the actual tube, retained-deck Euler and pulled-back
   Keller volume form produce that corner. Finite singularities are not
   restricted, but special m'>1 and reducible divisors are not included.

The source chain is: actual minimal source -> actual caps and collars ->
marked corner -> actual signed filling -> global transfer -> finite branch
capacity. The new arithmetic does not remove the unreviewed geometric
premises at the beginning of this chain.

## Exact verification

For the newest checkpoint run with the Python standard library:

    python check_global_cap_patterns.py > global-validation-replay.json
    python check_finite_branch_transfer.py > branch-validation-replay.json
    python -m py_compile check_global_cap_patterns.py check_finite_branch_transfer.py

Receipt 10 contains the outputs, command history, code and proof hashes,
remote blob read-back checks, and the exact non-claims. Both scripts ran
twice with byte-identical outputs and compiled successfully. Coverage:
169974 six-row comparisons; 19448 tail/corner templates; 2200 integral
filling and section-change checks; 81 explicitly constructed exterior
covers; 348126 finite-capacity remainders; 42526 cap-positivity cases;
501 exterior-family multiple-branch exclusions; and 23 negative controls.
These bounded counts do not prove the universal mathematical statements.

Earlier check_actual_gluing.py and gluing_core.py remain unchanged. Receipt
06 records their prior runs: 106722 collar/section checks, 3505 canonical
corners, 3969 two-cone determinant cases, 4000 general fillings, 1089 plumbing
presentations, 250 Laurent Jacobians and negative controls. Use its own
historical receipt, not the newest runs, as the source for those claims.

No fresh independent mathematical reviewer, separate checker agent,
Sage/GAP, Lean, or repository-wide gate was run in the newest checkpoint.
Repository access used the connector; no full local checkout was present.

## Remaining universal theorem and integration boundary

A successful source proof must still exclude every actual degree-mu>1
record passing T1, source Euler, and the actual end test. The high-branch
threshold in 09 closes only a stated part of that problem. Below it the
finite-source kernel and retained incidence remain unclosed. Special
infinity and reducible nongraph links also need their actual multi-piece
interfaces or a different universal source argument.

Packet 08 proves that even exact topological sphere fillings with the
canonical cap arithmetic leave unbounded exterior families. Packet 09 then
shows how finite-source information can reject such a family. Neither
statement supplies an actual polynomial source or a universal exclusion.
Do not restore missing primes in the affine source merely because the end
construction fills their boundary tori.

This README is an evidence handoff, not a second authoritative proof graph
or task queue. The universal parent stays OPEN. Receipt 10 proposes four
AUTHOR-PROOF nodes for coordinator integration; no promotion is requested.
Review the 02/05 source-collar and fibre conventions, the transfer sign and
integral determinant, and higher-singularities/01's branch separation before
using 09 on an actual source. Authoritative PLAN/graph status remains with
the coordinator, and concurrent geometry/strategy changes were preserved.

## Remote-main checkpoints

Earlier proof/code commits are 55c5b72e, 4c4a229e, 40483be3, 2c021290,
34322435, 0153e24e, 66d4ac9d and a5b500d9, detailed in receipt 06.

| New commit | Output |
| --- | --- |
| 87cac18a | Global transfer and six cap patterns |
| 651d7cc3 | Semilinear tails and infinite actual exterior covers |
| 565e2826 | Exact cap-pattern and exterior checker |
| bbd92856 | Joint finite-branch source forcing |
| 772cff99 | Exact finite-branch checker |
| fa596d8d | Remote-byte verification and integration receipt |

These are contents-API commits directly on remote main. No local git push,
force update, independent proof promotion, or final JC2 completion is claimed.
