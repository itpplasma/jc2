# Heuristic mining of reusable full-tail row certificates

This is proof search on already saved exact algebraic loci, not another
enumeration of first-component coefficients. It varies thirteen tail rows
while retaining all twelve effective Magnus columns and the fixed column.
No historical novelty, universal exclusion, or Keller candidate is claimed.

## Tested local result

The final pilot `pilot-final.json` trained on the configuration
(alpha,beta,a,b)=(7,9,1,1) and held out the entire (5,9,1,1) configuration.
It found the template

    1,2,3,4,5,6,7, beta,beta+2,2beta,3beta,4beta,5beta.

The corresponding 13-column minor is a unit on both saved exact nonzero
parameter factors, of degrees 141 and 146. The optimization took about
eight seconds and roughly 2,400 row exchanges. Runtime-dependent iteration
counts are not mathematical evidence. This is a fitted template with two
exact locus certificates, not a proof for arbitrary alpha,beta or arbitrary
high coefficients. This is configuration-separated evaluation, not blind
generalization: the fixed template priors were informed by historical axis5
work. The heldout matrices themselves do not enter the optimization score.

The separate checker regenerates the finite-algebra matrices and verifies
the stored inverse by direct matrix multiplication. It also verifies the
stored polynomial Bezout identity, independently re-expands three negative
Magnus powers by the binomial sum, rejects a corrupted inverse, and checks
that a singular thirteen-column matrix is not excluded. The clean pilot
passed two exact inverse replays and 78 independent coefficient checks.

The initially copied beta=11 `line-29.json` contains no nonzero linear
factor and is skipped; it is not heldout evidence. Earlier `pilot-axis5.json`
and `pilot-three-config.json` are implementation smoke tests. In particular
the latter predates the training-only learned-seed policy and is not clean
heldout evidence. The clean report supersedes it for that purpose.

## Algorithm and exact scope

`mine.py` loads completed saved loci with complete configuration metadata
and status PROJECTED_LOCUS_COMPUTED. Adapted compact inputs retain that
completed source status and its exact raw-file provenance.
It skips high-zero factors, incomplete/timeout records, and nonlinear or
unresolved parameter relations. It keeps the exact parameter polynomial
and its linear sy relation; it never replaces their roots by sampled scalar
values. Matrix arithmetic uses FLINT over F_p[T]/(q), including all its
factors and any nonreduced structure.

Configuration groups, not roots, primes or nearby points, are split into
training and heldout sets. Heldout groups enter only the final evaluation.
The starting inventory consists of fixed preregistered templates and saved
certificate templates from TRAINING source hashes only. At most eight loci
are selected round-robin across configurations by default. Distinct seeds
change the selection and the stochastic row-exchange path.

The objective rewards unit 13-minors, then partial unit-pivot rank, then
simple offsets. Greedy exchanges are mixed with an annealed acceptance rule.
Nonunit pivots are conservative failures to find a certificate, not proofs
of rank defect. Rank below thirteen never excludes a locus.

For the chosen template, the final replay stores an inverse over the finite
parameter algebra, a unit determinant and its Bezout identity with q. The
input SHA, factor index, configuration, prime, rows, compiler SHA and miner
SHA are recorded. `check.py` verifies those source identities and certificates.

The characteristic-zero consequence uses the existing good-reduction
argument: rational coefficient denominators are checked, q retains its
degree, and the sy denominator is a unit at the selected prime. A unit
minor in that finite reduction forces a unit minor over Q[T]/(q). Thus the
thirteen retained columns cannot satisfy the required affine Magnus
relation on ANY root of that exact factor. This is an exact fixed-locus
certificate, despite being found through modular heuristics. It does not
exclude a support family beyond its recorded parameter equations.

A prospective universal theorem would have to establish the same unit
minor under explicit generalized support and parameter conditions. Finding
it on more saved loci is conjecture mining, not that theorem. The finite
results do not justify discarding a nonlinear factor or replacing an
uncomputed locus by a nearby one.

## Local commands

Run from the repository root, using the existing FLINT-enabled interpreter:

```sh
research/cx-20260910/two-ended-falsify/.venv/bin/python research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/wave2/proof-miner/mine.py --input research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/exceptional-locus/axis5-lift.json --source-dir research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/wave2/proof-miner/inputs --output research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/wave2/proof-miner/pilot-clean-split.json --seconds 12 --max-loci 3
research/cx-20260910/two-ended-falsify/.venv/bin/python research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/wave2/proof-miner/check.py research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/wave2/proof-miner/pilot-clean-split.json
```

## Cluster launch and reproduction

The controller submitted sixteen workers: scluster job 2601265 (tasks 0–7)
and acluster job 21750242 (tasks 8–15). Submission records and source hashes
are in [the launch manifest](../launch.json). Submission is not completion
or verified mathematical coverage.

`run_task.py` enforces a hard 1,800-second subprocess budget, retains logs
and checkpoints, and records a receipt. Timeouts are unresolved. `task.sbatch`
allocates one CPU, 8 GB and 32 wall-clock minutes. It requires these existing
paths/environment settings:

* `JC2_PYTHON`: the native FLINT interpreter, for example
  `/home/ert/jc2-runs/20260910-continuation/venv/bin/python`.
* `JC2_PROOF_MINER`: this directory, retaining its location relative to
  `massive-specialized/exceptional-locus/full_tail_locus.py`.
* `JC2_PROOF_OUTPUT`: a new output directory.
* Optional `JC2_OLD_LOCUS`: defaults to
  `$HOME/jc2-runs/20260910-continuation/locus-runs`.

Raw transferred `inputs/` is ignored by git. `compact_inputs.py` extracts
only completed exact factors and their linear parameter relations, retaining
the raw source SHA and remote path. The two small reproducible inputs are in
`compact/`; the unsuccessful highzero-only beta11 extraction is explicitly
empty and contributes no evaluation locus. `pilot-final.json` and its
verification report use these compact inputs.

Array task indices supply independent seeds. Tasks read the old exact loci;
they do not rerun their eliminations. Preserve the remote bulk algebraic
inputs and archive input hashes rather than presenting their transfer as
new mathematical coverage. Final certificates require `check.py` replay
before integration; aggregate template fit remains exploratory.
