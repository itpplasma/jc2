# T123 signed balance: source collision consumer and exact controls

21 September 2026. **AUTHOR mathematics, pending independent review.**
Universal JC2 and universal T1/T2/T3 incompatibility remain OPEN.

## Main output

Read `04-collision-barrier-and-source-degree.md` first. For an ACTUAL
Keller source with COMPLETE irreducible nonproper divisor, its normalization
A1 must identify two finite points. Otherwise the curve is contractible,
Lin--Zaidenberg/Abhyankar--Moh--Suzuki puts it in monomial form, and its
actual local-group/source-Euler data contradict degree mu>1.

The existing arbitrary-singularity capacity inequality at that collision
then gives the new source consumer

    M <= floor(mu/2), d >= ceil(mu/2),
    sum Delta >= ceil(mu/2)-1,

where M is TOTAL missing sheet degree. This is not a statement about just
one component of a reducible divisor. Its missing-branch separation ancestor
and the actual-source applicability remain explicit review obligations.

It rules out the complete-source realization of the parallel
actual-gluing/08 exterior family, uniformly in its parameter:

    mu=10+12k, M=6+7k, hence 2M-mu=2+2k>0.

That does not refute the constructed exterior cover or S3 filling; it
supplies the additional finite-source obstruction which that construction
left open. The topological controls remain correct at their stated scope.

For a fixed canonical cap template, the parallel semilinear formulas give
mu=mu0+pqK and M=M0+(p+q)K. The source consumer yields

    [2(p+q)-pq]K <= mu0-2M0.

Unlike a bound on cap count or tail LENGTH, this bounds the actual aggregate
tail parameter and mu when the coefficient is positive. The positive cases
are p=2, q odd, and (p,q)=(3,4),(3,5). Exact template arithmetic leaves
possible degrees {4,6,12} and {6,10,15,30} for the last two pairs, still
under the unpromoted cap/source premises. A direct finite-action proof
excludes the p=2 calibration without enumeration. These are not asserted
new universal exclusions beyond the displayed scope.

## Other files

* `01-signed-global-balance.md`: independent derivation of the global
  balance and its sign conventions; the concurrent actual-gluing/07 is
  acknowledged as the upstream home of the same six-pattern reduction.
  The full-inherited-(p,q)-cone corollary is recorded explicitly.
* `02-degree-ten-signed-control.md`: actual connected exterior covers in
  degrees 10 and 6 with complete constructed S3 fillings, respectively
  negative and positive signed determinants. Neither is an actual source;
  both violate the source half-degree barrier.
* `03-residual-sign-and-regular-link-extension.md`: positive signed
  determinant forces one nonregular missing cap. The same transfer balance
  extends conditionally to complements of several REGULAR fibres of one
  whole positive Seifert fibration; no product-group assertion is used.
* `balance_core.py`, `check_global_balance.py`, `check_source_collision.py`:
  explicit integer/Fraction computations, cycle actions, full determinants,
  finite-pattern logic, and positive/negative/mutation controls.

## Synchronization and provenance

This is an additive **local** Git patch-staging repository, NOT a clone of
jc2. Remote main and changed dependencies were read repeatedly through the
GitHub connector, initially at c197f231, then 9200b4c7, 0e348a39, eb4ca495,
9d06a04a, f7109c64, 06fddb6c and fa596d8d. The concurrent actual-gluing/07, /08 and /09
were incorporated rather than overwritten or presented as our remote writes.
The new /09 already contains conditional high-branch cap bounds and the
same two degree lists; our distinct additional input is that a complete
irreducible source MUST have a finite normalization collision. Use /09 as
the home of its stronger cap classification, not these overlapping lists.
Our first derivation was locally committed before /07 was discovered;
independent derivation is not independent review or a priority claim.

GitHub write actions were unavailable in this session. The container's
`git ls-remote https://github.com/itpplasma/jc2.git refs/heads/main` failed
with DNS resolution error; no local git push or remote API commit is claimed.
The local checkpoint commits and complete additive patches preserve the work.
The authoritative PLAN and proof-graph are not modified; the scoped
`integration-proposal.yaml` provides a coordinator handoff, not a second
canonical graph. Refresh main and check for concurrently adopted files
before applying the patch.

## Replay

From this directory:

    python3 check_global_balance.py
    python3 check_source_collision.py
    python3 -m py_compile balance_core.py check_global_balance.py check_source_collision.py

Both JSON outputs are committed. The receipt records two actual executions,
byte-identical output comparison, hashes and scope limitations. Determinants
are checked by separately written Bareiss and rational Gaussian routines;
that is arithmetic cross-checking, not an independent mathematical referee.
No Sage/GAP, Lean, whole-repository gate, or kernel verification was performed.

## What still has to be proved

The half-degree barrier does not contradict the remaining case M<=mu/2.
The six cap patterns and the source Euler budget can still be numerically
compatible; for example negative-coefficient templates for (3,7) retain an
unbounded K range. No actual source is asserted for those numerical records.
Finite source groups, branch incidence, and actual retained-label gluing
must rule them out or lead to a different universal obstruction.

This packet does not cover arbitrary reducible nongraph geometry by a
componentwise application, and does not replace a multi-piece infinity link
by a single Seifert exterior. No final JC2 theorem is claimed.
