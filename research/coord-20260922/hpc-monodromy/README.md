# HPC monodromy campaign (23 Sep 2026): exhaustive rho searches on acluster and scluster

Scope: the rho searches of the FA/21 RED set that local runs could not finish. Status here is
EXACT-COMPUTATION-SCOPED evidence only: no review, no graph change, JC2 OPEN.
Cluster root on both machines: `~/jc2-hpc-mono/` (a copy of this directory plus `out/`, `logs/`).
Environment: `~/opt/mamba/envs/jc2cas` (GAP, python3); Sage 10.6 with sirocco was installed on
scluster only, as `~/opt/mamba/envs/jc2sage` (job 2873629), for the new ZvK presentations.

## Engines (engine/)
- `rhoenum.c`: all transitive rho: G -> S_mu of an fp group, one per conjugacy class (Sims
  standardized coset tables, Felsch deductions over all cyclic conjugates of the relators, lex-min
  canonicity with partial pruning). It runs on the Tietze-simplified presentation and maps the
  original meridian generators as words. Optional exact prunes, each a necessary condition of the
  postfilter: `-s` budget (B) core sum_K supp(meridian_K) <= mu-1 (VL8 K3); `-b` the same with rank;
  `-n` the K1 node condition (no point moved by both local meridians of a LOC node, Theorem A (*));
  `-k` K0. Split: the i-th node at DFS depth SPLIT belongs to task i mod NT. A "C i" checkpoint line
  is written after each finished subtree.
- `postfilter.g` (PF): REL (relators hold), TR, K0, BW, K1, K2, K3 (VL8 filter.g semantics), F1
  (NormalClosure(Im, Stab(1)) = Im and Im not nilpotent), and BWL (B_W with local terms, reported).
  Lines passing REL, TR, K0, K1, K2, K3 and F1 are written as `SEED` (or `SEED-NOLOC` without LOC data).
- `run_task.sh` (array worker), `mkjobs.py` (job tables), `collect.py` (summary; any SEED line is
  printed under a banner of `!!!`), `writepres.g`.

## Validation (smoke tests, all reproduced before launch)
- rhoenum class counts equal GAP LowIndexSubgroupsFpGroup: order-4 point [3,7,30,97] at index 2..5
  (bm1/bm2: 138 subgroups <= 5); V_c1 419 classes <= 9 and 527 <= 10; L 239 <= 10.
- The postfilter reproduces bb7 `filter.g` exactly: V [527,369,0,0,0], L [239,151,8,8,0] at maxmu 10
  (acluster job 21753997, `~/jc2-hpc-mono/smoke`). The pruned run gives the same survivors.
- The `-s`/`-b` prunes match brute-force counts with the budget relaxed by 2 and 4 (mu 5..8).
- The split into 7 tasks at depths 2, 4, 6 gives the unsplit total (97).
- Item 2's `hurwitz.c` at mu=8 gives 470 classes and 8 braid orbits (= bm3 hurwitz_b.py). Its only
  pre-LAT survivor is the SA8 orbit: 40 classes, P an 8-cycle, periods 8 | 24.
- An independent Python brute force gives the mu=9 counts: 51840 transitive triples with g1 fixed,
  108 classes, the same pair types.
- Item 1: the new presentations of the order-4 point (two projections) reproduce [3,7,30,97].

## Item 1: R7 nodal III* E points, order-4 point, isolated Z^2 points (rho searches mu <= 24)
Points: `item1/zvk_table.py` has 35 points. They are the 34 E points of bm2 `eset.sage`, minus (0,0)
(where C1 = C2), plus (-5,5) and (-16/3,4). `localbm_points.sage` (scluster, jobs 2873727, 2873824,
2873905) writes the unsimplified ZvK presentation with LOC local meridian pairs at two generic
projections (chg 1, 2 = two engines), in `item1/pres_pts/p<i>_c<j>.g`.
- `pi1_table.txt` (exact Tietze): both projections simplify to <a,b | [a,b]> at points 0,1,4,5,7-12,
  14-19,21,22,25,26,31-34, including **(-5,5) = p33 and (-16/3,4) = p34: Z^2 certified by two
  projections**. The non-abelian points are 2,3 (MT n N2) and 23,24 (MT n N1), both closed by LG;
  27-30 (b=-2/3, closed by M*); and the open **6 (N2, b=-2, e0=0), 13 (order-4), 20 (N1, b=-1, e0=0)**.
- Searches use flags `-c,-k,-n,-s` over mu = 2..24:
  - acluster: points 0-16. scluster: points 17-34 and p12. Job ids are in the log at the end.
  - Controls on acluster (`controls/`, V/L strata, mu 11-16): Thms V and L require 0 seeds.
- Expected runtime: every Z^2 point takes seconds. The order-4 point grows by 2.3-2.9 per mu, about
  1e9 nodes at mu 20 and 6e10 at mu 24 (split into 64 tasks); all done within about a day.
- Scope: filters K0, K1 (nodes of LOC), K2, K3 (budget (B), VL8 form), F1. Braids that are not
  local (nonlocal_braids in the file header) and higher-contact points give no LOC filter. They
  weaken the filter, not the exhaustiveness.

## Item 2: R7(v) sole-active supports (acluster jobs 21754039-21754063, one per line of jobs_h.txt)
`item2/hurwitz.c` computes every transitive r-tuple of one cycle type up to conjugation, its braid
orbits, product type, adjacent-pair types (U.o.nmin, or D for disjoint) and rot periods. `hfilter.py`
applies MG, CB, CUSP+(D), budget (B), COL, GEN and INF (bl1 s.3), then F1 (GAP). Survivors are
`PRE-LAT SEED`: LAT/MLAT on the cusp-pair link H_1 is not computed here.
- r=3, mu=9, 4-cycle (u=0): 108 classes, 4 orbits. The 6a pairs (6.3.3) occur only in orbit 82,
  which fails INF (all periods divisible by 3). The two survivors admit only the cusp pair
  6b+6b = 6.5.5+6.5.5. SA8 excludes (6b,6b) at mu=9 [Opus IPWS], so **no mu=9 datum survives**
  (ECS, one C engine plus the Python brute-force oracle; INF and COL inputs as in bl1/bm3).
- r=3, mu=10..14 (CB table types): pre-LAT survivors at mu 10, 11 admit only 7.7.7+7.7.7;
  mu 12-14 admit several combinations (see `.flt`). mu=14 types 7, 6, 5+2, 4+3 are heavier
  (7-cycle: about 1.7e8 classes, --mem 60G).
- r=4, mu 6..10: counts only. No local-structure filter is derived for r >= 4, so these are not seeds.

## Item 3: row 8c (a) (N)/(1,9) j=2 leaf at mu > 54: NOT LAUNCHED
The files define no mu-indexed multi-piece enumeration and no bound 216. Every existing enumerator
(bb3 wk_enum/oracle/keller_scan, bb4 check_knotslope) is single-piece (mu = 54), and all of them
finished. FA/22 records no global bound on the number of T-lifts, and bb4 s.3 says (U0) "is not yet a
finite check". Launching needs a derived two-level enumerator: P1 pieces with several T-lifts filled
by lower-level regions, H_1 = Z, then the F lambda / q mod 13 / b' tests, with a proved degree bound.

## Item 4: R6(a') index-9 census on the E strata (scluster)
`item4/r6a_points.sage` takes 2 generic samples per stratum id (E13_final.sobj, s=1, off the other 12
polynomials). It computes ZvK at 2 shears (0, 1/3) with sirocco's meridian dictionary (MERW) and
writes `pres_pts/id<i>_s<j>_h<k>.g`. id0 (s=0) has no s=1 point. `postfilter_r6.g` checks FA = F1 (not nilpotent, stabilizer normal closure = image), FB (a
meridian fixes a point) and FC (unreviewed ledger: meridian type 2^2 1^5 or 3 1^6 at mu=9).
`SEED` = FA+FB+FC; `CAND-AB` = FA+FB only (reported, not loud). Reference `pres_ref/cm12.g` (c=-12)
must give classes [1,1,1,1,2,2,1,1,1] and no seed. Census job ids: see the log at the end.

## Resume and collect
- Resume: resubmit the same `sbatch --array=... engine/run_task.sh <table> <stride>`. Finished lines
  are skipped; a partial line is truncated after its last "C" checkpoint and continued with `-r`.
  For item 2, run `submit_h.sh` again. For stage A, resubmit `gen_pres.sbatch`, which skips
  existing files.
- Collect, on each cluster: `bash ~/jc2-hpc-mono/collect_all.sh`. It runs
  `engine/collect.py` in smoke, controls, item1 and item4, and `item2/collect_h.py`.
  Any surviving rho prints a `!!!` banner with its permutations.

## Job log
acluster (`ssh acluster`, root `~/jc2-hpc-mono`):
- smoke 21753997; item 2 21754039-21754063 (25 single jobs; mu=14 types 5,2 / 4,3 / 7 are the
  long ones, hours, 16-60G).
- item 1 points 0-16: phase 1 21754137 plus rerun 21755295; mu 15-24 21755137 (stride 2; the p3_c2
  lines are blanked, see below).
- controls 21754298 plus rerun 21755079; sweepers 21756708 (p1), 21756709 (p2), 21756710 (ctrl).
scluster (`ssh -J faepmac1 scluster.tugraz.at`, root `~/jc2-hpc-mono`):
- Sage install 2873629; item 1 stage A 2873727, 2873824, 2873905.
- Item 1 points 17-34: phase 1 2873906 plus rerun 2874409; mu 15-20 plus p12 2874411 (stride 2);
  mu 21-24 2877117 (stride 3; p27-p30 split into 64 tasks); sweepers 2877324-2877326.
- Item 4: stage A 2873852 and 2875700; census 2875703 and 2876202; filter rerun after the
  cycle-type sort fix 2877427 and 2877428.
Cost notes:
- p3_c2 (MT n N2, a closed control, 2nd projection) grows by x6.4 per mu (253 s at mu=13). It is
  stopped at mu=14; p3_c1 covers the same group to mu 24.
- p27/p28 (b=-2/3 controls) grow by about x3.8 per mu: about 9 h at mu 20, split at mu 21-24.
- The open points 6, 20 grow linearly (seconds). Point 13 grows by about x2.5 per mu.

## Results at 22:40 (collect_all.sh; no SEED line anywhere)
- Item 1: no surviving rho through mu <= 20 at any of the 35 points on either projection. The
  exceptions still running are the b=-2/3 controls p27, p28, p30 at mu 17-20. The open points 6 and
  20 are done through mu 24; the order-4 point 13 is done through mu 22 (mu 23-24 running). The
  V/L controls give 0 seeds so far.
- Item 2: 26 PRE-LAT orbits at mu 8-14 (listed in `.flt`; the former 25 was a count error).
  mu=8 is the SA8 orbit. mu=9 admits only
  (6b,6b), which SA8 excludes, so it is closed modulo the INF/COL inputs. mu 10-11 admit only
  7.7.7+7.7.7. mu=14 types 5+2 and 7 are running.
- Item 4, all ids at 2 samples x 2 shears (index 9):
  - ids 1-7 and 9-12: the only index-9 class is the cyclic C9, which FA (F1) excludes.
  - id8 (c=3 and the second sample): 25 classes at index 9, the same as the local GAP run. 10 pass
    FA+FB and all fail FC, so the exclusion rests on the unreviewed ledger.
  - id3 is nonabelian (2, 3, 4 classes at index 4, 6, 8) but has only C9 at index 9.
  - Constancy along each stratum is not proved (two samples each).
