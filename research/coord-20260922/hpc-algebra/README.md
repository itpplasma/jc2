# hpc-algebra: Slurm campaigns A, B, C (23 September 2026)

Evidence status: every run is a GF(p) computation (p = 1000003 unless stated) and
counts as a HINT until replayed. A verdict here is at most EXACT-COMPUTATION-SCOPED
for its prime, and a finite search is not a proof. The status fields in the results
are those of the engine, not graph statuses. Base: origin/main 7a64bc9b, which is the
cluster checkout `~/proj/jc2-hpc` (pull only). This directory is rsynced to
`~/jc2run/hpc-algebra` on both clusters by `sync.sh`. Runs go to `~/jc2run/runs/`.

## Layout

| path | role |
|---|---|
| `env.sh` | PATH (jc2cas env: msolve, Singular, python-flint), PYTHONPATH = `lib/` + `cex-shape-search/` + `cas-2k3k-cascade/` of the cluster checkout |
| `lib/msolve_io.py` | msolve backend: Rabinowitsch GB over GF(p) (`-g 2 -e #w`); `1 in I` means an empty branch |
| `lib/wcascade.py` | Lemma-S cascade with a weighted degree `dw` (needed for C42/C45, whose (2,1)-top is monomial) |
| `lib/families.py` | shapes: `cell88`, `cell88e2`, `cell88s4` (slope-4 ANSATZ), `c48/c45/c42` (d=24 chart cells), `h_M_N_U_V` ([ALG] homogeneous shapes), `ctl_*` (engine controls) |
| `lib/hstep.py` | one layer for one branch: square (J=0) split, J != 0 inequation at the J layer, msolve refinement; name-based state serialisation |
| `lib/runner.py` | in-process layered run with per-parent checkpoints (smoke tests, controls) |
| `lib/oracle_hpc.py`, `lib/regression.py` | behavioural oracle (explicit Keller pairs, squares) and regression against `tree.py` |
| `A/start.sh`, `A/layer.sh`, `A/task.{py,sbatch}`, `A/merge.{py,sbatch}` | chain: per-layer array over the open branches, then a merge job. The merge job solves small layers (at most 60 parents and 3000 cpu-s) inline and submits the next array otherwise |
| `A/launch.sh`, `B/launch.sh`, `B/shapes.tsv` | campaign A chains (acluster) and campaign B chains (scluster) |
| `C/fullspace.py`, `C/oracle_c.py`, `C/array.sbatch`, `C/launch.sh`, `C/tasks.tsv` | campaign C |
| `A/smoke.sbatch`, `C/smoke.sbatch` | one-node smoke tests. `SMOKE_PASS` is required by every launch script |
| `A/collect.py`, `C/collect.py`, `collect_all.sh` | compact status |
| `manifest.tsv` | job ids launched |

## Campaign A: G44 cell (88,132), acluster

Engine: Lemma S (`cex-shape-search/proof.md` s.1), same exact rule solver
(`solver2.py`), ported as follows.

- Each layer is a Slurm array with one task per open branch, capped at 1000 tasks
  (above that, round robin) and an explicit concurrency cap per chain (default `%8`). A dependent merge job
  writes `ck/L{L}.jsonl.gz` and submits the next layer.
- msolve: every branch with residual equations gets a Rabinowitsch GB of its
  connected variable block. GB = 1 kills the branch, and linear or small quadratic
  GB elements are fed back to the rule solver. A system that timed out (120 s) is not
  retried until it changes. Singular is no longer called. The msolve GB is taken mod p
  (no lift), because the whole cascade runs mod p. Lifting a finished certificate to Q is a
  replay task.
- Square split (the J=0 locus): with q the smallest prime dividing r, P = F^q exactly
  when every negative-exponent coefficient of P^(1/q) of relative degree >= -deg P
  vanishes. Then P - F^q is a polynomial of negative degree, so it is 0, and J vanishes on
  F=0. The first nonzero defect, taken in a fixed monomial order, splits each 'open'
  branch disjointly. The all-zero 'open' branch dies after deficiency deg P/kappa (88 for
  cell88). At the J layer (110) the J coefficient becomes an inequation, so from then on
  a branch dies once J is forced to 0.
- Four chains: `cell88` (full cell, split on), `cell88_nosq` (full cell, split off,
  which controls the split), `cell88e2` (lines 1,2 empty), and `cell88s4` (ANSATZ,
  derived by no one: the GGV chain (11,33)->(19/4,8) read as a first upper-left edge
  of slope 4 at (22,66), so supp P lies in {b <= 4a-22}. This excludes every
  point with a <= 5, so it is conditional). Every chain runs to the last layer, 218.
  "Reach 110, then decide J != 0" is built in: from layer 110 on, J != 0 is part of every
  branch, and the final verdict is the msolve emptiness of the J != 0 locus.
- Context: G44 is already excluded by the reviewed E1 pole return
  (C_20260923_ROW8C_G44_E1_POLE_RETURN_EXCLUSION). This campaign is an independent
  second route and a test of the engine's scale.

## Campaign B: shapes with 100 < max degree <= 150, scluster

`B/shapes.tsv`, 15 shapes. It has the d=24 chart cells C48 (96,144), C45 (90,135) and
C42 (84,126) from `bn1-chart-d24-cell-list-pole-return`. Their envelope a<=24,
b<=48+a is the cell88 E1 transfer at d=24 and was not reviewed. C45 and C42 are
supersets, using the (2,1)-top x^24 y^(2G-24). B also has every ratio-2:3 [ALG] row
(GGHV tables, as transcribed in that packet's `cells.py`) with maxdeg in (100,150].
Each of those is a homogeneous shape: top (x^a y^b)^2 with A0=(a,b), full triangle
support, both translations normalised, constant term 0. (72,108) is the GGHV22
frontier. (80,120) is published-excluded and is kept as a control at scale.
Same chain code as A, `%25` per chain, square split off. The split multiplies
branches about 50x at L=2 on a full triangle. J=0 branches die at the J layer instead.
Checkpoints are per parent branch and flushed at once, which is finer than hourly.
One parent step without output can last longer than an hour only when the factorisation of
one polynomial does.

## Campaign C: (2k,3k) full completion space, acluster

`C/fullspace.py` puts every coefficient of A (deg 2k, top S^2) and B (deg 3k, top S^3)
in as an unknown, with S=y^3(y-x)^(k-3) and target J(A,B)=x (c=1 is WLOG over
GF(p)-bar). Two exact gauges are applied: y->y+b and B->B+lam A. At each depth the
new layer's unknowns are linear with constant coefficients. Pivots are substituted,
kernel directions stay symbolic, and cokernel rows become polynomial constraints,
which are simplified exactly. The verdict has three steps. EMPTY comes from a constant
constraint or from msolve GB = <1> of the final system. Before that, a random
specialisation search (j coordinates fixed, j = n-1..1) looks for a NONEMPTY
certificate. If it finds no certificate, msolve decides with a 17-day limit. There are
27 tasks: k=3..11 x p in {2000003, 1000003, 7919}.

## Smoke tests (one node, required before launch)

At launch, A passed its oracle, controls, regression and family smoke on
acluster. C's first smoke (`21754038`) failed: the exact equation oracle passed,
but the random msolve search timed out on the known nonempty `xk, k=3` control.
The full-depth `g44, k=3` system also timed out. The repaired C gate checks an
explicit target-`c=1` polynomial witness for `xk, k=3`, the solver's `xk, k=2`
positive control, affine invariance, and full depth for both `k=3` systems.
An `UNKNOWN(TIMEOUT)` remains unknown; it is never promoted to emptiness.
The repaired gate passed at 00:20 CEST on 24 September. C arrays `21758230`
(k=3..8) and `21758231` (k=9..11) were submitted on acluster and initially
queued for priority; their exact progress is in the remote `C/jobs.tsv` and
`C/*/result.json` files.

## Jobs, runtimes, resume

Initial job IDs are in `manifest.tsv`; each chain records later arrays and
merges in its remote `jobs.tsv`. Campaign C is launched only after its repaired
smoke writes `SMOKE_PASS`.

Resume after preemption, node failure or a STOP.
- A/B: `rm RUNDIR/STOP RUNDIR/DONE; bash $HPC/A/start.sh RUNDIR FAMILY`. It restarts at
  the first layer that has no `ck/L*.jsonl.gz`. Finished parents in `work/L*/t*.jsonl.gz`
  are skipped, and a torn gzip tail is truncated. Missing parents are retried twice. The
  third merge proceeds without them, records them in `stuck/L*.jsonl.gz`, and counts
  them as `unresolved` in `summary.jsonl`. `touch RUNDIR/STOP` stops a chain after its
  current layer.
- C: resubmit the array index, e.g.
  `sbatch --array=IDX --cpus-per-task=8 --mem=64G $HPC/C/array.sbatch`. `fullspace.py` resumes from
  `state.json.gz`, and a finished task exits at once because `result.json` exists.
- All array tasks use `--requeue`.

## Collect

From the workstation, run `bash research/coord-20260922/hpc-algebra/collect_all.sh`
(about 30 lines). It prints one line per chain (layer, branches, live variables,
residuals, unresolved, checkpoint size, DONE/verdict) and one line per C task (verdict,
depth, free parameters). On a cluster: `python3 $HPC/A/collect.py $RUNS/A/*`,
`python3 $HPC/A/collect.py $RUNS/B/*`, `python3 $HPC/C/collect.py`.
Storage guard: a chain stops (DONE = STORAGE CAP) once one layer checkpoint exceeds
1.5 GB. Only the last two layers are kept.

## Enforced resources (October 1, 2026)

The aCluster/sCluster `CR_CORE` configuration does not reserve memory as a
consumable resource. A request alone did not constrain the JC2 jobs: active
8–16 GiB requests reached roughly 372–540 GiB peak RSS. See
`RESOURCE_INCIDENT_20261001.md`; the runaway jobs and their dependent merges
were cancelled, and checkpoints retained. The affected A chains have STOP
files and are not resumed by this repair.

Every algebra batch entry sources `resource_limits.sh` through `env.sh`.
It requires explicit memory, reserves at least one CPU per 8 GiB, and enforces
a kernel address-space limit per process plus aggregate RSS monitoring of the
batch process tree. The budget is 90% of requested memory; exceeding it is a
resource failure, never an algebraic verdict. New A tasks default to 8 CPUs,
64 GiB, and eight concurrent tasks. C uses 8 CPUs/64 GiB or 12 CPUs/96 GiB,
with array concurrency four or two. Existing A/B configuration values also
receive the CPU floor before submission.

Run `python3 -m unittest discover -s lib -p test_memory_limits.py -v` for
behavioral allocation checks before deployment. Site-wide memory enforcement
would additionally require Slurm administrator configuration; this repair
works without it and changes no system settings.
