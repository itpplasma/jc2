# Cluster job ledger, 14 Sep 2026 (T9 helper)

Ledger of every acluster/scluster job named in the T9 packet, as observed
via `sacct` and `fetch.sh` from this machine. Local copies are under
`~/data/jc2-scratch/cluster/<jobid>/` unless noted (the two cascade913
191 MB `.ms` files were left on the cluster; sha256/size only, per the
packet's "do not download" instruction, and the same applies to
`2712054.result`, 5.7 GB).

| Cluster | Job ID | Name | Input (sha256) | State | Elapsed | Result / verdict | Local copy |
|---|---|---|---|---|---|---|---|
| acluster | 21750498 | jc2-full_m3n4_fp | full_m3n4_fp.ms (`1b50fe84...0f140c`) | RUNNING (>9.8 h) | 09:49:40+ | pending; this is a computational-confirmation-only run (workstation OOM'd twice on the same system before), no status change follows either way | n/a (running) |
| acluster | 21750499 | jc2-collapsed_m3n7_fp | collapsed_m3n7_fp.ms (`6aa72579...60658b7`) | COMPLETED | 05:10:21 | `[-1]:` = EMPTY variety, **mod-p replay/evidence only** (msolve default prime field) | `~/data/jc2-scratch/cluster/21750499/` |
| acluster | 21750509 | jc2-d5_c0_v2 | d5_c0_v2.sing (`d6f1eb04...9ea2c6d3`) | TIMEOUT @ 6h | 06:00:14 | Singular liftstd cofactor search did not finish; **no verdict** | n/a |
| acluster | 21750516 | jc2-d8_c0_cluster | d8_c0_cluster.sing (`b590343b...bc5453b`) | RUNNING (>8.6 h) | 08:37:57+ | pending | n/a (running) |
| acluster | 21750517 | jc2-generic_m5_n7_res_residual_fp | generic_m5_n7_res_residual_fp.ms | TIMEOUT @ 30 min | 00:30:29 | msolve residual probe, **not resubmitted per packet instruction** | n/a |
| acluster | 21750518 | jc2-generic_m5_n7_res_residual_p1073741789 | generic_m5_n7_res_residual_p1073741789.ms | TIMEOUT @ 30 min | 00:30:21 | msolve residual probe, **not resubmitted per packet instruction** | n/a |
| acluster | 21750519 | jc2-cascade913 | cascade_913.py / cascade.py (script, not `.ms` input) | COMPLETED | 00:11:31 | cascade stalled at `v^-5`, 1 new equation, 308 residual equations live; **evidence only** (a stall, not a proof of anything); wrote 2 large `.ms` files (sha256 below, not downloaded) | `~/data/jc2-scratch/cluster/21750519/` (result json + slurm log only) |
| acluster | 21750545 | jc2-sing-res4 | res4.sing | TIMEOUT @ 6h | 06:00:xx | Singular liftstd cofactor search did not finish; **no verdict** | n/a |
| acluster | 21750567 | jc2-d5_c0_v2_retry | d5_c0_v2.sing (same file) | 24 h / 64 G | running | resubmission of 21750509 (was 6 h / 32 G) | n/a |
| acluster | 21750571 | jc2-sing-res4_retry | res4.sing (same file) | **submitted this session**, 24 h / 128 G | just started | resubmission of 21750545 (was 6 h / 100 G) | n/a |
| scluster | 2712054 | jc2-d6_c1_cluster | d6_c1_cluster.sing (`2f05f880...2ac19e32b9`) | COMPLETED | 05:44:00 | result file `2712054.result` (5.7 GB, sha256 `b69dd6df...a9e9fa2c6d3`... see note below), format `DEG0 0`, `LEADCOEF <58k-digit integer>`, `NGEN 23`, 23 cofactors; **VERIFIED** — see verification section below | `~/data/jc2-scratch/cluster/2712054/2712054.slurm.log`, `2712054.verify.txt` (constants truncated to 40 digits; sha256 of the full untruncated file recorded below) |
| scluster | 2712055 | jc2-d6_c0_cluster | d6_c0_cluster.sing (`4593d00f...609d19872`) | TIMEOUT @ 6h | 06:00:01 | Singular liftstd cofactor search did not finish; **no verdict** | n/a |
| scluster | 2712064 | jc2-generic_m7_n10_res_residual_fp | generic_m7_n10_res_residual_fp.ms | TIMEOUT @ 1h | 01:00:24 | msolve residual probe, **not resubmitted per packet instruction** | n/a |
| scluster | 2712065 | jc2-generic_m7_n10_res_residual_p1073741789 | generic_m7_n10_res_residual_p1073741789.ms | TIMEOUT @ 1h | 01:00:24 | msolve residual probe, **not resubmitted per packet instruction** | n/a |
| scluster | 2713947 | jc2-sing-res5 | res5.sing | TIMEOUT @ 6h | 06:00:xx | Singular liftstd cofactor search did not finish; **no verdict** | n/a |
| scluster | 2717129 | jc2-verify-2712054 | verify_2712054.py (attempt 1) | FAILED (bug: 4096-byte header too short for a ~58k-digit LEADCOEF, then Python's int-string-digit cap) | 00:00:01 | script bug, fixed, resubmitted as 2717144 | n/a |
| scluster | 2717142 | jc2-d6_c0_cluster_retry | d6_c0_cluster.sing (same file) | 24 h / 128 G | running | resubmission of 2712055 (was 6 h / 32 G) | n/a |
| scluster | 2717144 | jc2-verify-2712054 | verify_2712054.py (attempt 2, fixed) | **COMPLETED**, 6 h / 128 G budget, actual elapsed 1174.8s | PASS: `sum_k T[k]*I[k]` == `LEADCOEF` exactly (58472-digit constant) — see verification section below | `~/data/jc2-scratch/cluster/2712054/2712054.verify.txt` |
| scluster | 2718876 | jc2-sing-res5_retry | res5.sing (same file) | **submitted this session**, 24 h / 128 G | just started | resubmission of 2713947 (was 6 h / 100 G) | n/a |

cascade913 `.ms` outputs (not downloaded, sha256 computed on acluster):
- `generic_m9_n13_res_residual_p32003.ms`, 191214047 bytes,
  sha256 `0aec9c0d4ad0b0436784f9e4e3c5295b04538d2d0bac32c6927cd486b2494ae3`
- `generic_m9_n13_res_residual_p1073741789.ms`, 191214052 bytes,
  sha256 `600b199e60a39b72ff3ca28e9eb92fbbd88e19bb1cc1c7d6a4d84853ad9e9fa2`

`2712054.result` sha256 (computed on scluster, file not downloaded):
`b69dd6df79a53fa9d404b1628087eb7a5fac9bfa8c78640105f332b3b460b575`

`2712054.verify.txt` sha256, full untruncated file on scluster (117590
bytes; the local copy under `~/data/jc2-scratch/cluster/2712054/` keeps
only the first 40 digits of each of the two 58472-digit numbers, to keep
this repo's checked-out tree free of a needlessly huge blob):
`5214c5dc37484bff903e78dabd6f9ed5d58035211a566b819ae1a8c4a620b2a3`

## Verification of the 2712054 cofactor certificate

The claim in `2712054.result` is a Singular `liftstd`-style Nullstellensatz
certificate: 23 cofactors `T[1..23]` such that `sum_k T[k]*I[k]` collapses
to the nonzero constant `LEADCOEF` for the ideal `I` in
`d6_c1_cluster.sing`'s ring `R = 0,(a2..a12,c3,c2,mu3,mu2,mu0,t),dp`. A
mod-p `[-1]` elsewhere in this ledger is replay/evidence only; this is the
one row in the table with a genuine char-0 cofactor identity to check.

The result file is 5.7 GB as text, but nearly all of that is the digit
length of a handful of huge integer coefficients: each of the 23 cofactors
has only on the order of a few dozen additive terms (confirmed: the first
cofactor block is ~2.7 MB but contains only 47 `+`/`-` signs). This makes
independent verification by direct term-by-term expansion tractable
without needing python-flint or Singular's own parser on the whole file at
once (Singular's own reader was expected to be capable but was skipped: a
second engine reading the same 5.7 GB grammar bought nothing over reading
the numbers directly in Python).

**Method used: independent pure-Python exact-rational (`fractions.Fraction`)
recomputation**, not Singular and not python-flint. The verifier
(`jc2-scratch/jobs/verify_2712054.py` on scluster) parses the ring/ideal
directly from the `.sing` file and the cofactors directly from the
`.result` file (23 semicolon-terminated blocks after `NGEN 23`), multiplies
each `I[k]*T[k]` as a sparse dict of `Fraction` coefficients keyed by
exponent tuples, sums all 23 products, and checks the result is a single
nonzero constant term equal to `LEADCOEF`. It never imports anything from
Singular's own computation. Two bugs were found and fixed while building it
(a 4096-byte header window too short for the ~58,000-digit `LEADCOEF`, and
Python 3.11+'s default 4300-digit cap on `int`<->`str` conversion,
raised via `sys.set_int_max_str_digits`) — both caught by a local
self-test with a tiny synthetic 2-variable ideal/cofactor pair before the
real run, including a deliberately-wrong LEADCOEF case to confirm FAIL
detection works.

Job **2717144** (scluster, 6 h / 128 G budget) ran this check: it
**PASSED** in 1174.8 s actual elapsed. The independent recomputation
found `sum_k T[k]*I[k]` collapses to a single nonzero constant with no
other monomials, and that constant equals `LEADCOEF` from the file
**exactly** (both are the same 58472-digit integer). Per-generator term
counts along the way: `|I[k]|` ranged 2-28 terms, `|T[k]|` ranged
29-6332+ terms, accumulating to tens of thousands of intermediate
nonzero monomials before the final cancellation to one constant term —
i.e. this was a real, nontrivial exact-arithmetic cancellation, not a
vacuous check. Full output (with the two 58472-digit numbers truncated
to their first 40 digits for the checked-out copy) is at
`~/data/jc2-scratch/cluster/2712054/2712054.verify.txt`; sha256 of the
untruncated 117590-byte file on scluster is recorded above.

**This makes 2712054 (`d6_c1_cluster`, 23 generators, ring
`R = 0,(a2..a12,c3,c2,mu3,mu2,mu0,t),dp`) a verified char-0
Nullstellensatz certificate that the ideal is the unit ideal for that
fixed `.sing` input** — the strongest of the three verdict tiers in this
ledger (mod-p replay < char-0 exact-for-this-file < verified certificate).

## Status (chris, 14 Sep, T9 helper)

**Certified (exact, checker-independent):** **2712054** (`d6_c1_cluster`)
— cofactor certificate verified PASS by job 2717144, independent
pure-Python exact-rational recomputation, constant == LEADCOEF exactly.

**Evidence only (mod-p replay or a stalled search, not a certificate):**
21750499 (`collapsed_m3n7_fp`, mod-p `[-1]`), 21750519 (`cascade913`,
stalled at `v^-5` with 308 residual equations live).

**Pending (still running or resubmitted, no verdict yet):** 21750498
(`full_m3n4_fp`, running >9.8 h, confirmation-only regardless of outcome),
21750516 (`d8_c0_cluster`, running >8.6 h), 21750567 (`d5_c0_v2_retry`,
24 h/64 G, resubmission of 21750509 which timed out at 6 h/32 G), 2717142
(`d6_c0_cluster_retry`, 24 h/128 G, resubmission of 2712055 which timed
out at 6 h/32 G), 21750571 (`sing-res4_retry`, 24 h/128 G, resubmission of
21750545 which timed out at 6 h/100 G), 2718876 (`sing-res5_retry`,
24 h/128 G, resubmission of 2713947 which timed out at 6 h/100 G).

**Timed out this round, resubmitted (see above):** 21750545 (`sing-res4`,
acluster) and 2713947 (`sing-res5`, scluster) both hit TIMEOUT at 6 h.

**Not resubmitted, per packet instruction:** the four msolve residual
probes that timed out (21750517, 21750518 on acluster; 2712064, 2712065 on
scluster) — these are exploratory residual searches, not the cofactor
searches the packet asked to extend.

## Addendum, 14 Sep 2026 ~21:33 CEST: H5 order-27 stratum (T9 helper, lane t9h5)

Inputs and evidence classes: `../../../t9-h5-order27-system-20260914.md`
(hashes in `../h5-order27/h5_order27.manifest.json`; files under
`~/data/jc2-scratch/cluster/h5-order27/`). Local `msolve -t 16` mod 32003:
TIMEOUT at 10 min (first degree-3 F4 round, 8.0 GB), no verdict.

| Cluster | Job ID | Name | Input (sha256) | Budget | State at submission |
|---|---|---|---|---|---|
| acluster | 21750572 | jc2-h5_order27_p32003 | h5_order27_p32003.ms (`b19542d2...296be803`) | 32 thr, 12 h, 300 G | RUNNING |
| scluster | 2720052 | jc2-h5_order27_p1073741789 | h5_order27_p1073741789.ms (`4c398476...0555639`) | 32 thr, 12 h, 300 G | PENDING -> RUNNING |
| acluster | 21750573 | jc2-h5_order27_Q | h5_order27_Q.ms, char 0 (`874495dd...1112fc`) | 32 thr, 12 h, 300 G | RUNNING |

`h5_order27_Q.sing` (liftstd cofactor script, `0310e09b...5e22040`) is
prepared, NOT submitted: no modular run has returned the unit ideal.

## Addendum, 15 Sep 2026 06:51-07:19 CEST: (R4.9)-family probes at (2,5), (2,7), (3,7) (T9 helper, lane t9h10x)

Inputs, hypotheses and evidence classes: `../../../t9-h10-exceptional-systems-20260915.md`
(hashes in `../h10-exceptional/h10c_<key>.manifest.json`; files under
`~/data/jc2-scratch/cluster/h10-exceptional/`). **msolve 0.10.1 cannot read the
three corner inputs**: `int32_t` term index of its input reader overflows at
nterms x nvars > 2^31 (measured boundary on synthetic inputs, note section 5.1);
the nine corner jobs FAILED at parse time (exit 11 / rc=139, 9-26 s, empty
`.out`). Only `25_edge` (1.25e9 entries) is readable; it was run locally
(`msolve -t 16` mod 32003, 10-minute cap, see the note) and submitted.

| Cluster | Job ID | Name | Input (sha256) | Budget | Outcome |
|---|---|---|---|---|---|
| acluster | 21750707 | jc2-h10c_25_corner_p32003 | h10c_25_corner_p32003.ms (`92af4f8d...7f7a84f`) | 32 thr, 12 h, 300 G | FAILED exit 11 at parse |
| scluster | 2749860 | jc2-h10c_25_corner_p1073741789 | h10c_25_corner_p1073741789.ms (`004ece62...f1c85e29e`) | 32 thr, 12 h, 300 G | FAILED exit 11 at parse |
| acluster | 21750708 | jc2-h10c_25_corner_Q | h10c_25_corner_Q.ms, char 0 (`69fbb8f1...459144c8`) | 32 thr, 12 h, 300 G | FAILED exit 11 at parse |
| acluster | 21750709 | jc2-h10c_27_corner_p32003 | h10c_27_corner_p32003.ms (`8a4f8bb3...b76429345`) | 32 thr, 12 h, 300 G | FAILED exit 11 at parse |
| scluster | 2750113 | jc2-h10c_27_corner_p1073741789 | h10c_27_corner_p1073741789.ms (`bcb76472...d899339a`) | 32 thr, 12 h, 300 G | FAILED exit 11 at parse |
| acluster | 21750742 | jc2-h10c_27_corner_Q | h10c_27_corner_Q.ms, char 0 (`af6f9ae5...8d3488d2`) | 32 thr, 12 h, 300 G | FAILED exit 11 at parse |
| acluster | 21750743 | jc2-h10c_37_corner_p32003 | h10c_37_corner_p32003.ms (`993ebf13...89c61070`) | 32 thr, 12 h, 300 G | FAILED exit 11 at parse |
| scluster | 2750823 | jc2-h10c_37_corner_p1073741789 | h10c_37_corner_p1073741789.ms (`2f0d32f6...75c50d4d`) | 32 thr, 12 h, 300 G | FAILED exit 11 at parse |
| acluster | 21750744 | jc2-h10c_37_corner_Q | h10c_37_corner_Q.ms, char 0 (`2291380b...4b946ea1`) | 32 thr, 12 h, 300 G | FAILED exit 11 at parse |
| acluster | 21750745 | jc2-h10c_25_edge_p32003 | h10c_25_edge_p32003.ms (`a9b9484b...5da8e3a1a`) | 32 thr, 12 h, 300 G | submitted 07:19 |
| scluster | 2751308 | jc2-h10c_25_edge_p1073741789 | h10c_25_edge_p1073741789.ms (`61748fc2...06e723a89`) | 32 thr, 12 h, 300 G | submitted 07:19 |
| acluster | 21750747 | jc2-h10c_25_edge_Q | h10c_25_edge_Q.ms, char 0 (`a5b234e1...4bb28cb429`) | 32 thr, 12 h, 300 G | submitted 07:19 |

Nothing was cancelled or resubmitted. The four `.sing` liftstd scripts are
prepared, NOT submitted (no modular unit ideal). `submit_msolve.sh` gained the
`SCP_TIMEOUT` environment override (default unchanged, 120 s) for the large inputs.

## Addendum, 15 Sep 2026 09:03-09:19 CEST: the same six systems with `msolve-int64` (T9 helper, lane t9ms)

The 64-bit-term-index build of msolve (`../msolve-fork.md`: fork
<https://github.com/itpplasma/msolve> branch `int64-exponent-index`, commit
`726aa95`; patch `../msolve-int64-exponent-index.patch`) was installed on both
clusters as `$CONDA_PREFIX/bin/msolve-int64` (`-O3 -march=native -mtune=native`,
static `libneogb`/`libmsolve`, the stock `msolve` untouched; binary sha256
acluster `db10de3b...42f53b`, scluster `a3ceb99e...c23dc7`) and verified on
each login node with the synthetic 1.035 x 2^31-entry input (`-g 2` basis equal
to the input, seconds to two minutes). `submit_msolve.sh` gained the
`MSOLVE_BIN` environment override (default `msolve`, unchanged) and now logs
the binary path, its sha256 and its `-h` banner in every `.slurm.log`. Runs and
evidence classes: `../../../t9-h10-exceptional-systems-20260915.md` section 8.
Budgets: 24 h each; 32 threads / 300 G where the exponent array fits (4 bytes
per term x variable: 50 GB at `25_corner`, 21 GB at `27_edge`, 60 GB at
`37_edge`); most of a node for the two large corners (220 GB at `27_corner`,
650 GB at `37_corner`), with the node's core count as thread count because
both schedulers allocate by cores only (`CR_CORE`), so a full-core request is
the only way to keep other jobs off the node's memory. Two-minute `lscpu`
probe jobs (acluster 21750763, scluster 2755801, 1 core / 1 G) established
that login and compute nodes share the CPU generation (Zen 2 / Zen 5).

| Cluster | Job ID | Name | Input (sha256) | Binary | Budget | State at 09:21 |
|---|---|---|---|---|---|---|
| acluster | 21750764 | jc2-h10c_25_corner_p32003 | h10c_25_corner_p32003.ms (`92af4f8d...7f7a84f`) | msolve-int64 | 32 thr, 24 h, 300 G | RUNNING (node31); parsed, two degree-2 rounds done |
| acluster | 21750765 | jc2-h10c_27_edge_p32003 | h10c_27_edge_p32003.ms (`c9760c52...f1bf1236`) | msolve-int64 | 32 thr, 24 h, 300 G | RUNNING (node4); parsed |
| acluster | 21750766 | jc2-h10c_37_edge_p32003 | h10c_37_edge_p32003.ms (`45cada12...317a6ef4`) | msolve-int64 | 32 thr, 24 h, 300 G | RUNNING (node4); parsed |
| acluster | 21750768 | jc2-h10c_27_corner_p32003 | h10c_27_corner_p32003.ms (`8a4f8bb3...b76429345`) | msolve-int64 | 64 thr, 24 h, 600 G | RUNNING (node18); parsed |
| acluster | 21750770 | jc2-h10c_37_corner_p32003 | h10c_37_corner_p32003.ms (`993ebf13...89c61070`) | msolve-int64 | 64 thr, 24 h, 900 G | RUNNING (node24); parsing |
| scluster | 2756204 | jc2-h10c_25_corner_Q | h10c_25_corner_Q.ms, char 0 (`69fbb8f1...459144c8`) | msolve-int64 | 32 thr, 24 h, 300 G | RUNNING (node7); parsed, degree-3 round |
| scluster | 2756236 | jc2-h10c_27_edge_Q | h10c_27_edge_Q.ms, char 0 (`dd9964ba...75394ba6`) | msolve-int64 | 32 thr, 24 h, 300 G | RUNNING (node5); parsed, degree-3 round |
| scluster | 2756366 | jc2-h10c_37_edge_Q | h10c_37_edge_Q.ms, char 0 (`a464309a...b8409e6b`) | msolve-int64 | 32 thr, 24 h, 300 G | RUNNING (node5); parsed |
| scluster | 2756575 | jc2-h10c_27_corner_Q | h10c_27_corner_Q.ms, char 0 (`af6f9ae5...8d3488d2`) | msolve-int64 | 64 thr, 24 h, 600 G | RUNNING (node19); parsed |
| scluster | 2756890 | jc2-h10c_37_corner_Q | h10c_37_corner_Q.ms, char 0 (`2291380b...4b946ea1`) | msolve-int64 | 96 thr, 24 h, 1100 G | PENDING (Priority; needs a whole node) |

Every input sha256 above was read back from the job's own `sha256:` line and
equals the export table. Nothing was cancelled; the three stock-msolve
`25_edge` jobs of the previous addendum (21750745, 2751308, 21750747) keep
running. Fetch with `./fetch.sh CLUSTER JOBID`, interpret with
`./check_msolve_result.py`.

## Addendum, 15 Sep 2026 ~18:20 CEST: outcomes of the msolve-int64 lane and the d=7/d=8 ideal jobs

Read back from `squeue`/`sacct` and the jobs' own `.slurm.log` files on both
clusters. Nothing was cancelled by hand.

FINISHED, COMPLETED:

| Cluster | Job ID | Name | Elapsed | MaxRSS | Result |
|---|---|---|---|---|---|
| acluster | 21750701 | jc2-t9-resj-d7cert | 00:17:07 | 5.28 GB | `CERTIFICATE d=7 N=3: status NOT-IN-EXACT, rank 2379, support 4759, height_bits 99119, free_row 4758` — the `b^3 not in I_7` certificate is EXACT, confirming the graph's provisional entry |
| acluster | 21750702 | jc2-t9-resj-d8sing | 00:36:58 | - | Singular, mod 30071, root 22256: `dim 0`, `vdim (colength) 43133`, socle weight 49, HF at socle weight 468, `b^3 in I: 0`, `b^4 in I: 1`, `b^5, b^6 in I: 1` |

The d=8 run is new evidence beyond what `docs/proof-graph.yaml` records (it had
colength 43133 and s(8)=49 with "spanning of weights 50..57 in progress"). Two
things are now read off directly: `dim 0` gives `V(I_8) = {0}` MODULO 30071 at
that root, and the b-nilpotency index at d=8 is exactly 4 (`b^4 in I_8`,
`b^3 not in I_8`). Both are MODULAR, so they are evidence, not proof, and no
node is promoted on them. The socle weight 49 agrees with the predicted
truncation point `s(8) = 49`, an independent consistency check on the
Froeberg-truncation prediction.

FINISHED, FAILED — the whole msolve-int64 H10 exceptional-corner lane:

| Cluster | Job ID | Name | Elapsed | Budget | Exit |
|---|---|---|---|---|---|
| acluster | 21750764 | jc2-h10c_25_corner_p32003 | 08:57:31 | 32 thr / 300 G | 137 (SIGKILL) |
| acluster | 21750766 | jc2-h10c_37_edge_p32003 | 06:55:51 | 32 thr / 300 G | 137 (SIGKILL) |
| acluster | 21750770 | jc2-h10c_37_corner_p32003 | 06:34:15 | 64 thr / 900 G | 137 (SIGKILL) |
| scluster | 2756366 | jc2-h10c_37_edge_Q | 08:36:56 | 32 thr / 300 G | 137 (SIGKILL) |

Exit 137 is 128+9, an out-of-memory kill, in every case after six to nine hours
of real work (all four had parsed and entered the degree rounds). The 900 G
corner job died as readily as the 300 G edge jobs, so this is not a budget that
one more doubling fixes: the exceptional-corner bases blow up super-linearly in
the exponent array. Still RUNNING at the time of writing: the three stock-msolve
`25_edge` jobs (21750745, 21750747, 2751308), `25_corner_Q` (2756204),
`27_edge_p32003` (21750765), `27_edge_Q` (2756236), `27_corner_p32003` (21750768),
`27_corner_Q` (2756575), `37_corner_Q` (2756890), and the T9 Route-B and
d9 lanes (21750703, 21750749-51, 21750757, 2751492, 2751523).

Consequence for the plan: direct Groebner/msolve attack on H10's exceptional
corners is not a route to the universal endgame. It remains useful for the
small calibration corners only. See PLAN.md section 1, the 15 September
replan.
