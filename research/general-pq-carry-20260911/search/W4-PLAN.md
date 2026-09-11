# W4 compute plan — exact-discriminator campaign (live task record)

11 September 2026. Computational lane only; the paper lane (author proofs,
mechanism selection, promotion) remains separate. This file is the
restart-relevant task record for local execution under `PLAN.md` priorities.
Cluster launch instructions below are retained as historical operational notes;
the current controller has no cluster access and must use local calibration.

## Standing verdicts (do not repeat)

1. **Random modular sampling is saturated.** Wave 3 (33,408 + 4,089,600
   samples, prime 1009, truncated rows) established full rank `p+q-3`
   generically and found only the sparse `(6,9,3,2)` family
   `D=t^3+ct, L=t^2+c, E=0`, refuted in exact characteristic zero at order 25
   (`-7/384`). More sampling at equal depth/prime yields ~zero information.
2. **Truncation trap.** Any oracle that stops at `p*beta-2` rows or uses one
   prime can classify truncated-tail artifacts as survivors. The next
   instrument must (a) probe the full tail to order >= 2*p*beta and (b)
   cross-check at >= 2 primes before reporting any "consistent" record.
3. **No more** broad finite-field rank sweeps, fixed affine line replays, or
   6,9 remainder-degree enumeration: all have diminishing returns.

## What compute now feeds the paper proof

Ideal workflow per the controller: exact small system -> factor/eliminate ->
spot universal identity -> paper proof. Deliverables below are oracle/data
tasks, each run as ONE big job per cluster (not hundreds of small jobs).

### Lane E-data — tail-to-digit-defect map (terminal leverage C/E)

Build the general `(p,q,beta,s)` block-defect generator needed to test the
candidate p,q-independent syzygy before it is relied on:

- for every tuple in `two-ended-digit-defects.md` (2:3 chain d=3..8 plus the
  even 4<=p<=16, p<q<2p grid), compute the two-ended square-convolution
  defects Psi_k EXACTLY (char-0, fraction-free or Fraction) for all admissible
  full D-adic digit states, first on a structured basis (sparse supports
  `D=t^beta+ct^j+d`, `L=t^s+...`, family `D=t^3+ct, L=t^2+c` swept densely in
  `c`), not uniform random sampling;
- oracle depth = full tail (2*p*beta), two primes (1009 and 10007), and a
  per-tuple flag `model_agrees` (truncated vs deep classification);
- required calibration gate before trusting the corpus: reproduce the
  beta=3 order-25 (`-7/384`) exact failure and the (9,16)-family reductions;
- primary consumers: the `[N,Q]-2[H,R]=(8/3)J` defect-vanishing producer
  (Priority C) and the universal tail-to-digit-defect theorem (Priority E).

### Lane A1 — marked zero-end even resultant valuation (Priority A1/A2)

For the closed/intermediate-band shape `R = c t^beta + c0` (and the
perfect-square overlaps `R=c10*t^10`, `R=c*(t^5-tau)^2`), compute
`ord_x Res_t(H,R)` exactly with the marked-root correction when `G(0)=0`, to
check the parity hypothesis `d*Delta*r` even and its complement branches
(`G(0)=0`, `Res=0`) on the closed strata: beta5 s=10..13, beta7 s=11..13.
This tests `primitive-zero-lambda-resultant-square.md` and
`primitive-zero-lambda-resultant-endpoint-parity.md` without assuming them.

### Lane A2 — scalar-R descent bank (Priority A2/A3, SCALAR-DESCENT support)

For every surviving stratum (first: beta5 s12 r5 e2; then singular r10/r15
cases): decide by EXACT elimination whether `R = c t^beta + c0` with
`deg R = beta` forces `R` constant, `R = 0`, or a lower-degree Keller pair
`[N,Q]=(8/3)J`. The descent conclusion is only admissible with an explicit
minimality/lift certificate (AGENTS.md rule: descent is not terminal without
it). Track the four relevant top equations E0/E2/E3/E4 per case; do not let
saturation drop v1=0/v2=0 (frozen controls).

### Lane A3 — coefficient recursion continuation (Priority A3)

Continue the beta-step top-integral ladder
`(g/3) C_j + 2 r c [t^(h-j)] H = K_j` two or three coefficient levels per open
case (`(beta,s)` = (5,12), (5,13), (7,13) with the listed r/e splits), to test
whether the next equations keep the triangular pattern. A positive answer
becomes a conjectured general recursion the paper agent can then prove; a
negative answer (a genuinely non-triangular step) must be recorded with the
first unsupported implication.

### Lane B — lambda!=0 and nonprimitive calibration (Priority B/D)

One exact `p=8,q=12,beta=5` calculation retaining the single `A^(1/2)` mode
(lambda=1 deformation of `A^(3/2)`, then an additive `A^(1/2)` in B), to decide
whether the square system deforms into another finite identity or becomes
genuinely worse; and a few exact nonprimitive `G=J^e` examples (e=2,3) to see
which perfect-power identities appear in the D-adic digits. Small exact
scripts, not sweeps.

## Execution conventions

- Clusters: sCluster (20 nodes, EPYC 9455) preferred; aCluster for overflow.
  Submit through the bounded batch runner
  `/home/ert/jc2-runs/20260910-continuation/wave3/batch/batch.py`
  (`--workers`, `--shards`, per-task receipt + SHA-256 sidecar contract,
  `--time 08:00:00`). Few big jobs (~30-45 min each), never hundreds of small
  jobs; no cross-host mounted paths; rsync the tool bundle into a fresh
  immutable root `~/jc2-runs/<date>-<name>` on each host, verify receipts,
  then stream-reduce with a streaming reducer (`aggregate_stream.py` pattern)
  and rsync back only the bounded merged summary; raw compressed order vectors
  stay in the cluster run roots, referenced by the launch JSON in git.
- Local timing calibration precedes scaling: run one representative task per
  instrument; size tasks to the measured per-case cost; keep the same
  calibration data as controls.
- Report format for the paper agent: per (p,q,beta,s,mode): count of exact
  full-tail survivors (expected generically zero: any survivor is a candidate
  counterexample to the frozen mechanism), per-column first-nonzero order
  histograms and digests, and `model_agrees` rates.
- Promotion rule: passing replay never promotes a theorem; results feed the
  paper agent's first-gap choice only.

## Open TODO (execution order)

- [x] `tail_search_w4.py` draft exists (deep-tail + dual-prime + strata) and
      passes the local CLI calibration below.
- [x] Build `check_w4_oracle.py`: (a) bicornial-recurrence cross-check vs an
      independent char-0 series path; (b) controls = beta=3 family reproducing
      the order-25 failure; (c) local calibration. Gate passed: the checker
      reproduces the archived c=1,2,3,5 controls, with truncated-only
      survivors, no deep survivors, agreement at primes 1009 and 10007, and
      an independent rational recurrence audit.
- [x] Run the corrected CLI locally on the exhaustive beta=3 box `box=1`:
      184 records, 4 truncated-only survivors, 0 deep survivors, 4 model
      disagreements, and 0 cross-prime disagreements.
- [x] Repair the modular power accumulator, summary boolean aggregation, and
      the exact checker-side truncation/symbol-assumption defects found during
      the local audit.
- [x] Run the exact endpoint-window arithmetic replay over all eight recorded
      2:3 tuples: `check_endpoint_quantization.py`.
- [ ] Lane E-data instrument (`defect_map.py`): per-tuple two-ended defect
      computation over structured digit states; single manifest task list;
      ~45 min sCluster job + smaller aCluster mirror shard.
- [ ] Lane A1/A2/A3 instrument(s) (`sq_core.py` style): exact stratum solver
      per (beta,s,r,e) case; emit per-case first-unsupported-implication
      report for the paper agent.
- [ ] Lane B calibration scripts (lambda!=0 8,12; nonprimitive G=J^e e=2,3).
- [ ] Streaming reducer + merged `w4` summary JSON + this folder's README
      update; one integration commit per wave.

## Historical capacity snapshot (11 Sep 2026, ~19:00 CEST)

- sCluster: 20 nodes mixed/alloc, ~928/1824 free CPUs, ~785 TB-scale RAM
  headroom (free per node >= 785 GB); BeeGFS `/home` 133 TB free; queue
  empty for this user.
- aCluster: 6 fully idle nodes + 14 mixed (~770 free CPUs), ~229 GB free
  RAM on login node check; older EPYC 7452 lane, use as mirror/overflow.
- Neither cluster currently carries a JC2 job; W3 roots intact
  (`20260911-general-pq-massive` on both hosts; 107 MiB retained).
