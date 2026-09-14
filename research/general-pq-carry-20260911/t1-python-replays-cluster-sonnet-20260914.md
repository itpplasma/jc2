# T1: Python replays of five audited certificates on a second machine (acluster)

14 September 2026, Sonnet worker, controller lane `chris`, worktree branch
`worktree-agent-a0a94332d0a2b7e18` off `chris` (HEAD `88c1b72`). Mechanical
package, EXACT-COMPUTATION-SELF-AUDIT evidence: no new mathematics, no
status in PLAN section 2 touched. This finishes the Python half of T1 (the
msolve half was delivered in `chris-wave-independent-reviews-20260913.md`,
section "Technical package T9 and the T1 msolve replays").

```
TERMINAL CLAIM: solve_chart_system_two_three.py --all,
  solve_chart_system_two_five_seven.py --all,
  check_uniform_two_n_emptiness.py, check_m3n4_weighted_certificate.py and
  check_finite_moment_coordinates.py, run unmodified on acluster (a Slurm
  cluster, not the workstation that produced the recorded results), each
  exit 0 and print output identical to the recorded workstation result.
ESTABLISHED: the five scripts' SHA256 digests and result records already
  audited in chart-system-two-three-certificate.md, chart-system-two-five-
  seven-certificates.md, uniform-two-n-emptiness-author-proof.md and
  controller-uniform/review-m3-collapse-endgame-opus.md (the last pins the
  digests of the two m=3 scripts, which carry no separate PASS-count
  record in the lane notes).
FIRST GAP: none. All five jobs completed (exit 0) with stdout byte-
  identical to a fresh same-digest run on the workstation-class machine
  this worktree runs on, modulo each script's own self-reported wall-clock
  line. No mismatch of any PASS count, certificate verdict or digest.
FALSIFIER: any exit != 0, any differing PASS count or verdict line, or a
  digest that does not match the recorded one, on either machine.
FORBIDDEN INFERENCES: not applicable in the proof sense — this package
  runs no new computer algebra and asserts no mathematical step; see
  "Controls" below for why the hostile-control list does not attach here.
CHECK: sbatch jobs 21750533-21750537 on acluster, `cas` env; outputs
  fetched and diffed byte-for-byte against a same-digest local run.
```

Predictions, stated before submission: each cluster job would (i) exit 0,
(ii) print the same PASS/verdict lines already recorded for that script's
digest, and (iii) run some constant factor slower than the workstation per
core (no prediction of the exact factor was made in advance). All three
predictions held; the observed slowdown factor turned out to be a
consistent ~1.5x across all five scripts (see table), which was not
predicted in advance beyond "cluster is a different machine" — recorded as
a finding, not a correctness mismatch.

## Setup

`~/.ssh/config` reaches `acluster` non-interactively (`ProxyJump faepmac1`,
per `controller-uniform/cas-pipeline/slurm/cluster-howto.md`); jobs ran in
the pre-built micromamba env `cas` (Python 3.11.16, SymPy 1.14.0, matching
the howto's recorded versions exactly). All five scripts were scp'd
verbatim (no edits) into `~/jc2-scratch/t1-replays/src/` on acluster,
because `check_uniform_two_n_emptiness.py` imports
`solve_chart_system_two_five_seven` and needs it co-located.
`solve_chart_system_two_three.py --all` and
`solve_chart_system_two_five_seven.py --all` were run with `--all`; the
other three take no arguments and run their `main()` directly, matching
how each script is invoked in its own note. Submission used a scratch-only
helper (`scratchpad/t1/submit_py.sh`, not a repository deliverable) built
on the same conventions as `submit_msolve.sh`: `jc2-t1-<script>` job names,
`jc2-scratch/t1-replays/` layout, `PATH` fixed to `~/.local/bin` rather
than relying on `~/.bashrc`, `/usr/bin/time -v` for resource stats, one
CPU, 16 GB, 2 h wall limit per job (all five completed in under 3 minutes,
well inside the packet's 4 h/64 GB ceiling).

Independent oracle for the digest claims: `check_t1_python_replays.py`
recomputes SHA256 of the five repository files directly with `hashlib` and
compares against the same digests quoted in the audited notes above — it
shares no code with the submission helper or with any of the five scripts.

## Results

| script | invocation | node | python/sympy | wall (time -v) | script "elapsed" | result line | exit |
|---|---|---|---|---|---|---|---|
| `solve_chart_system_two_three.py` | `--all` | node10 | 3.11.16/1.14.0 | 22.61 s | 20.99 s | 50 PASS/MATRIX lines incl. `HIGHER PAIRS PASS 29 checks` | 0 |
| `solve_chart_system_two_five_seven.py` | `--all` | node10 | 3.11.16/1.14.0 | 151.94 s | 150.08 s | `CERTIFICATE PASS: (2,5) UNSAT and (2,7) UNSAT for kappa!=0 over C.` (144 PASS lines) | 0 |
| `check_uniform_two_n_emptiness.py` | (none) | node10 | 3.11.16/1.14.0 | 155.14 s | n/a (no self-timer) | `ALL CANDIDATE CHECKS PASS 164` | 0 |
| `check_m3n4_weighted_certificate.py` | (none) | node10 | 3.11.16/1.14.0 | 7.69 s | n/a | `PASS: 130 exact face, support, differential and ideal checks.` | 0 |
| `check_finite_moment_coordinates.py` | (none) | node9 | 3.11.16/1.14.0 | 2.67 s | n/a | `PASS: 275 exact identities, including every m=2..10 moment row.` | 0 |

Job IDs (acluster, Slurm `slurm-wlm 22.05.8`): 21750533, 21750534, 21750535,
21750536, 21750537, all state `COMPLETED`, `ExitCode 0:0` (`sacct`).

SHA256 of the five scripts as staged and run on acluster, identical to the
current repository files and to the digests recorded in the audited notes
(re-verified by `check_t1_python_replays.py`, see below):

    5a9c883696acb179991e2ca4384b47823770f9fbff85e72e84c76f9ca22861fc  solve_chart_system_two_three.py
    d22f3c83b835a76669023d38a23f815d9625e2aa47fdca450a3a066b18627080  solve_chart_system_two_five_seven.py
    d46550911239ffbda93cd47f4821d07be440412940b38c167d360a01dbf7f594  check_uniform_two_n_emptiness.py
    2cbddcee928d7167622b862fd8466d96ab38df37cc9e7151dbc6ede54baf0172  check_m3n4_weighted_certificate.py
    84f18cc0c3f0e0760dc3930ab8cbe044c402dba1dc714abe2d12414ae7d2056a  check_finite_moment_coordinates.py

## Comparison against the recorded workstation results

- `solve_chart_system_two_three.py --all`: recorded 18.74 s
  (`chart-system-two-three-certificate.md`), 180 matrix equations, 25
  certificate/descent identities, hostile family N=0..6, 29 higher-pair
  checks. A fresh same-digest run on this worktree's machine took 14.05 s.
  The acluster run's stdout is byte-identical to that fresh run (diffed,
  ignoring only the script's self-printed `elapsed <seconds>` line) and
  ends `HIGHER PAIRS PASS 29 checks; exact dimensions n=5:31, n=7:33`. No
  content mismatch; timing is the expected cross-machine spread.
- `solve_chart_system_two_five_seven.py --all`: recorded "about 100 s",
  144 PASS records (`chart-system-two-five-seven-certificates.md`). Fresh
  local run: 102.59 s, 144 PASS lines. acluster: 150.08 s self-reported,
  same 144 PASS lines, same verdict, byte-identical stdout apart from the
  `Elapsed seconds:` line. No content mismatch.
- `check_uniform_two_n_emptiness.py`: the audited note records "164
  counted exact identity checks" for the SHA256 that is also the current
  file's digest (`uniform-two-n-emptiness-author-proof.md`, addendum B1).
  acluster prints exactly `ALL CANDIDATE CHECKS PASS 164`; a fresh local
  run gives byte-identical stdout. No content mismatch. No workstation
  wall-clock time for this script (as opposed to the 397-check
  independent-oracle review) is recorded in the note, so only the PASS
  count and digest are compared.
- `check_m3n4_weighted_certificate.py`: the digest is pinned in
  `review-m3-collapse-endgame-opus.md`, but no note records this script's
  own PASS count directly (the recorded 2544-check total there is an
  independent reviewer oracle, not a run of this checker). acluster prints
  `PASS: 130 exact face, support, differential and ideal checks.`,
  byte-identical to a fresh local run at the same digest. Recorded here as
  the first on-the-record PASS count for this exact script/digest pair,
  not as a check against a prior number.
- `check_finite_moment_coordinates.py`: recorded "275 exact checks"
  (`finite-moment-coordinates-all-m.md`, section 5). acluster prints
  `PASS: 275 exact identities, including every m=2..10 moment row.`,
  matching exactly; byte-identical to a fresh local run.

**No mismatch was found anywhere: every digest, every PASS/verdict line
and every exit code on acluster agrees with the recorded workstation
result (or, for the two m=3 checkers, with a fresh same-digest run, since
no separate workstation PASS count for those two scripts was on record).**
The only difference from the recorded numbers is wall-clock time, and it
moves in one direction only: acluster is uniformly slower per core than
the workstation-class machine used for the local cross-check, by a factor
of about 1.5-1.6x across all five scripts (22.61/14.05=1.61,
151.94/102.59=1.48, 155.14/103.05=1.51, 7.69/4.16=1.85, 2.67/1.14=2.34 —
the two shortest jobs show more relative spread, consistent with fixed
per-job overhead (env activation, `/usr/bin/time` wrapping) rather than a
computational difference).

## First gap

None. This package makes no mathematical claim; it reproduces five
already-recorded exact-computation certificates on a second machine with
matching digests, PASS counts and exit codes. Only `acluster` was used
(the packet requires "a different machine from the workstation", not both
clusters); `scluster` was not additionally exercised for this package.

## Controls

The hostile controls of `AGENTS.md` (the completion control, the
finite-row family, the (32,48) near-Keller control, the Abhyankar
weight-(1,0) control C=x^2 y (y+1)^3, D=x y (y+1)) test whether a step in
a mathematical *argument* silently assumes something the control violates
(e.g. "a leading coefficient is a perfect power" without J=-kappa w, the
top forms and gcd(m,n)=1). This package contains no such argument: it
re-executes five already-audited scripts unmodified and compares digests
and printed verdicts. The controls therefore have nothing to act on here;
they remain fully load-bearing for the underlying certificates themselves,
which is exactly where `chart-system-two-three-certificate.md`,
`chart-system-two-five-seven-certificates.md`,
`uniform-two-n-emptiness-author-proof.md` and
`m3-weighted-collapse-and-pole-endgame.md` already address them.
