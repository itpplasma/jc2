# UNION-CORE: orbit-index checkpoint

Author: GPT-6 Astra Pro, 21 September 2026. **AUTHOR-PROOF / review pending.**
Scope: this `orbit-index-e02e8a88-astra/` subdirectory only. Shared PLAN.md
and authoritative proof graph remain coordinator-owned.

## Source and synchronization

Initial actual main: `41532917e118acf92b36458a76da0586e16f6b2e`.
Refreshes: `e02e8a88e913590d9f8dde0e253f47ea50be5f7b`,
`fa51a86f7c9ba8a3c564ae187a7512dd4e6ac45b`,
`19609ce84f4c3dbb87d4bd5205d5e5db6dbba400`.
The first proof was committed through the contents API to remote main as
`de646b58cb9eb8169fb73809d2ef7e67a30221fb`; main was then resolved to that
same commit and the remote proof blob matched the local bytes. This was an
API commit, not a claimed local git push.

Incoming Fable aligned-multibranch work and the separate branch-normal
COVERAGE-ASSEMBLY sublane were read and preserved. This result uses orbit
counts and inertia indices; it does not duplicate their fixed-sheet theorem.

## Exact new result

Keep the ORIGINAL polynomial Keller source, complete D, finite normalizer Y,
missing primes M_j, original mu-sheet action, branches and connectors.
Let a_j be the normal index, f_j the residue degree, k=#missing primes,
ell_i=sum_(j over i)f_j, w_i=e_i-ell_i, and
eta_y=sum_i b_(i,y)ell_i-#(missing points over y).
The paper proof establishes eta>=0 and sum_y eta_y=sum_i ell_i-k.

For a partial branch-incidence forest, let v_i count aligned edges and
u_i the remaining branch occurrences. In the actual forest frame:

    #orbits(<rho(K_y): y in T>)
      >= 1+k+sum_(S minus T)(Delta_y+eta_y)
                        +sum_(v_i=0)w_i-sum_i u_i w_i.

This works for arbitrary finite intrinsic singularities, mutual contacts,
complex coefficients and noncoprime coordinate degrees at the stated source
interface. It need NOT give a fixed sheet: a checked five-sheet example has
no common fixed sheet but exactly two orbits. Optimal forest cost is the
weighted feedback-edge cost, computed by maximum-weight Kruskal, with
parallel intrinsic branches retained.

A second theorem actually supplies generation: on any fibre u=a of a finite
coordinate projection of D, the local groups with vertical-fibre stems
jointly generate by monic affine van Kampen. Hence every nontrivial source
must satisfy

    sum_i(c_i-1)w_i >= k+sum_(S minus T)(Delta_y+eta_y),

where c_i=#distinct normalization roots of p_i-a. In particular immersed
unions with every missing normal index <=2 and some fibre with all c_i<=2
and at least one c_i=1 are excluded, without assuming joint generation.
These source restrictions are not asserted universally.

## Evidence and controls actually executed

`python /mnt/data/union_core/check_orbit_budget.py > /mnt/data/union_core/checks.json`
then `python -m py_compile /mnt/data/union_core/check_orbit_budget.py`.
Python 3.13.5, SymPy 1.14.0, both exit 0. Checker output is in checks.json.
It tests 6,088 partition-refinement instances, 432 literal inertia cycle
instances, 1,296 weighted multigraphs against 38,416 forest subsets,
4 exact residue-polynomial controls, and 8,000 restricted-corollary
regressions. Named mutation controls drop alignment, replace k-1 by k,
erase parallel branches, drop subgroup containment, or ignore f>1.
The paper arguments, NOT the finite checks, supply universal quantifiers.
No independent review, repository-wide gate or Lean run is claimed.

Frozen proof blob: `e416381eeda443d1c75d4c9d98492df1c54e089a`.
Proof SHA-256: `8da9f920c4d5dcadedaa0d60dd1156d21977dcc3450768916cb22cdd5e6ca9e5`.
Checker SHA-256: `4b103fb5e7c3c1f73472717f1e119f2adc8aa78f21703877382c50e6f63ae6b8`.

## First gap and next mathematical step

The orbit bound is a stronger consumer, not universal production. For an
arbitrary intersecting nongraph divisor we still must produce jointly
generating groups IN the budget-compatible frame, or show that some genuine
finite-coordinate fibre violates the necessary inequality. High-inertia
and large-normalization-fibre cases remain open. No abstract control is a
Keller counterexample. No torsion of K_Y has been proved.

Next: attack that high-inertia/transport boundary rather than re-proving the
concurrent fixed-set forest theorem; independently review the new residue
ledger and local orbit-excess bridge. Keep the universal parent RED/OPEN.
