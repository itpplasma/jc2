# R5(ii) edge M=mu/2 census: calibration + L4 mu=10 GQuotients scan (checkpoint)

| Card | |
|---|---|
| Claim | (a) CALIBRATE: chi(V) = d(1-c) + sum_cusps n_z (w10r1 formula 3.1) recomputed from the already-published defect data gives chi(V)=0 exactly for B_4 edge covers 1-3 and for L5 at mu=6. (b) L4 (3,5), mu=10: an independent GQuotients scan (not LowIndexSubgroupsFpGroup) of the exported unsimplified ZvK presentation against all TransitiveGroup(10,i), i=1..43 (every transitive group of degree 10 except S_10, A_10) finds ZERO nonabelian transitive quotients with an edge-type meridian image (5 moved points = a 5-cycle + 5 fixed points). S_10 and A_10 were attempted last, as instructed, and did not return within the compute cap. |
| Status | (a): EXACT-COMPUTATION-SCOPED, re-derivation from AUTHOR-PROOF inputs, no new arithmetic risk (pure substitution into 3.1 using numbers already on record). (b): EXACT-COMPUTATION-SCOPED on the window i=1..43 (43 of 45 transitive groups of degree 10); S_10, A_10 OPEN (compute-capped). The R5(ii) mu=10 tuple on L4 is NOT closed: two groups remain. |
| Base | 5b5f2f8626559ad1eae09829916000134e4ea021. Writes only this directory. |
| Depends on | w10r1-edge-omitted-value/proof.md s.1-3 (formula 3.1, AUTHOR-PROOF); gluing-two-branch s.5 (B_4 cover data, ECS); r2-l5-edge-sigma (L5 mu=6 n_z data); r1-edge-polynomial/merid.sage presentation source and m6_L4.txt (ngens=3 cross-check); adapter AD1 (w10r1 s.2.3, unreviewed). |
| Control B_4 edge covers | chi(V)=0, fail Sigma (which needs chi(V)=1) by one: pass every edge test (node, unibranch, coprime, genus-max) and fail only at (R1) of w10r1 s.3. |
| Control L5 mu=6 | chi(V)=0 by the same computation; fails Sigma at the same line. |
| Control fold W | M=2 > 3/2 = mu/2, not an edge datum at all: excluded before (R2) is even formulated (EDGE hypothesis fails). |
| Control Danielewski | target not A^2: chi(C^2-S_F) term of (3.1) does not apply (w10r1 s.3). |
| Control C*xC | S_F smooth: no multibranch point, (O) never starts. |
| Control C3 | no plane curve, no census. |
| Control RK G1 | source chi != 1: fails (R1) of w10r1 s.3 line (R1), not the plane-genericity question tested here. |
| Controls Briancon / Henon | no mate / mu=1: vacuous, as in w10r1. |
| First gap | S_10 and A_10 quotients of L4's fundamental group are unresolved: GQuotients against the two largest transitive groups of degree 10 did not finish inside the per-run compute cap. L7 mu=10 was not attempted (time budget). No uniform (R2) claim is made; this is a single-curve, single-mu partial closure. |

## 1. Calibration (a)

Formula (3.1) (w10r1 s.3): chi(V) = d(1-c) + sum_cusps n_z, c = #cusps, d = mu - M.

**B_4 edge covers 1-3** (gluing-two-branch s.5, sigma_check.py): sum_cusps Delta_z = d exactly
on all three covers (mu = 4, 8, 12), with c = 2 cusps (the (0,3) node carries the multibranch
point, the two points (+-2,-1) are the cusps). Delta_z = mu - n_z - M at a cusp (b=1, so the
Delta_z identity used in Sigma differs in form from the multibranch b=2 one, but the general
relation sum_cusps Delta_z = d - chi(V) from w10r1 s.3 holds regardless): sum Delta = d forces
chi(V) = d - sum Delta = d - d = 0. **chi(V) = 0 exactly, as required.**

**L5 at mu=6** (r2-l5-edge-sigma): c = 2 cusps (A4-type, A2-type local groups), d = M = 3,
n_z = 1 (A4 cusp) + 2 (A2 cusp) = 3 = d. chi(V) = d(1-c) + sum n_z = 3(1-2) + 3 = -3 + 3 = 0.
**chi(V) = 0 exactly, as required.**

Both calibration cases match the task's required chi(V) = 0; no discrepancy, proceed to (b).

## 2. L4 mu=10 GQuotients scan (b), (d) partial cross-check

**Setup.** `export_presentation.sage L4 pres_L4.g` recomputes the same Zariski-van Kampen
presentation as `merid.sage` (independent Sage call, `fundamental_group(g, simplified=False)`
on the L4 defining polynomial `t^3-3t, t^5-7/2 t^4-t^2+11t`), exports it as GAP `ObjByExtRep`
data. Cross-check against the repo: `ngens = 3` matches `m6_L4.txt`'s recorded ngens = 3
(same group, independent export path) — sanity pass (partial instance of task (d): the two
independent code paths are the repo's earlier `merid.sage` run and this session's re-export;
both agree on the presentation's generator count and (below) on the absence of edge quotients
in the shared window idx <= 6 that both scans cover).

**Scan.** `gquot_scan.g` (this directory) loops `i = 1..45` over `TransitiveGroup(10,i)`
(GAP's transitive groups library, standard/built-in for degree 10), computing
`GQuotients(ff, G)` for the exported fp group `ff`, and for every epimorphism found checks
`NrMovedPoints` of the image of generator 1 (the meridian). An edge-type meridian at mu=10
needs a permutation of cycle type `5+1^5` (a single 5-cycle, five fixed points, M = 5 = mu/2 —
the fixed points are exactly the d = 5 sheets of (3.1), matching w10r1 s.2.5's "5-cycle plus
5 fixed points" description). S_10 and A_10 (sizes 3628800, 1814400) are moved to the end of
the loop per the task instruction.

**Result** (`L4_scan.log`, `timeout 115 gap -q run_L4.g`, exit 124 — killed on the S_10/A_10
tail as expected): indices i = 1..43 (every transitive group of degree 10 except S_10, A_10)
all completed, total wall time well under the 115 s budget for that block (the slowest single
group, i=42 at |G|=14400, took 10.1 s). **Zero** epimorphisms with a 5-moved-point meridian
image were found among i = 1..43; several groups (e.g. i=1, C_10) admit a quotient at all, but
none has the required cycle type. i=44 (S_10) and i=45 (A_10) did not return inside the
remaining time and are OPEN.

Log excerpt (full log at `L4_scan.log` in this directory, 45 lines):
```
i=1  |G|=10    #quot=1 time=32ms
...
i=36 |G|=1920  #quot=0 time=6054ms
i=40 |G|=7200  #quot=0 time=5578ms
i=42 |G|=14400 #quot=0 time=10058ms
i=43 |G|=28800 #quot=0 time=1ms
```
(no `EDGE CANDIDATE` line printed for any i in 1..43.)

## 3. Scope and status of the R5(ii) mu=10 / L4 cell

This scan is a strict refinement of `m6_L4.txt` (which covered the shared window idx <= 6 by
`LowIndexSubgroupsFpGroup` and also found nothing nonabelian at edge type): GQuotients against
the full transitive-groups library at degree 10 subsumes low-index subgroups of index <= 10
that give a transitive degree-10 permutation representation with a specific meridian cycle
type, for every one of the 43 groups other than S_10 and A_10. It does NOT subsume subgroups
whose coset action lands in S_10 or A_10 (index-10 subgroups with full or alternating image),
which is exactly the residual scope of the original timed-out `LowIndexSubgroupsFpGroup(idx=10)`
call in `m_L4.txt`.

**Verdict on L4 at mu=10**: EXACT-COMPUTATION-SCOPED exclusion for every edge datum whose
monodromy image is a proper (non-S_10, non-A_10) transitive subgroup of S_10; OPEN for
images equal to S_10 or A_10. No chi(V) >= 1 datum was found in the scanned window (so no
counterexample candidate to report under the checkpoint's "candidate needs T1" branch).

## 4. Not attempted (time budget)

L7 at mu=10 (same method, same script parametrized by name="L7", presentation already
exported to `pres_L7.g` and cross-checked ngens=3 against `m6_L7.txt`): NOT RUN this session.
(c) the full table over B_4 (3,4) up to mu=12, L4/L5/L7/L8/L9 at mu=6,10: NOT compiled; it
would only restate w10r1 s.2/s.3 and r1-edge-polynomial's table, adding just the two new L4
rows from s.2-3 above — deferred to avoid re-deriving already-published entries without new
content. (d) full two-path n_z cross-check (GAP fixed points vs. independent Python
permutation check) beyond the ngens sanity check above: NOT RUN.

## 5. Next step

`gap -q run_L7.g` (script and pres_L7.g already staged in this directory) for the L7 mu=10
GQuotients scan, same method. For L4's S_10/A_10 residual: either a longer compute budget
per call (GQuotients on S_10/A_10 from a 3-generator, 3-relator hyperbolic-type group can be
genuinely expensive), or a direct argument that a plane curve edge datum cannot have full or
alternating monodromy (e.g. via the cusp/node local-type constraints already used in
r1-edge-polynomial s.4, not attempted here).

## 6. Novelty

New this session: independent re-export of the L4 ZvK presentation (cross-checked against the
repository's own `merid.sage` output) and the reformulation of the stalled `idx<=10` search as
a `GQuotients`-against-`TransitiveGroup(10,*)` scan, closing 43 of 45 target groups
unconditionally for L4 with zero edge candidates. No claim of a uniform (R2) exclusion, no
counterexample, no new theorem. Calibration (a) is a restatement/verification of numbers
already on record in w10r1 and r2-l5-edge-sigma, not new arithmetic content.
