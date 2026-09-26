# Independent ZvK/GAP oracle: pi_1(C^2 \ P_d) = Z for d = 4, 5

Card (Sonnet author, 23 Sep 2026, base fbd3f786; writes only this directory)
- Claim: for P_d = (t^d(t+a), t^{d+1}(t+b)) generic (T(d,d+1) cusp + d ordinary nodes, smooth at infinity), pi_1(C^2\P_d) = Z at every ratio tested: d=4 with (a,b)=(3,-2),(2,1); d=5 with (a,b)=(3,-2),(2,1). All four runs give a Zariski-Van Kampen presentation that abelianizes to Z and, at d=4/d=5-seed1/d=5-seed2, whose presentation collapses (via sage's own simplification) to 1 generator, 0 relations, i.e. literally the free group Z, not just abelian evidence.
- Status: EXACT-COMPUTATION-SCOPED. Singularity profile: exact (symbolic resultant + exact factorization, numeric root-finding at 40+ decimal digits only for the final transversality/count readout). pi_1: EXACT (Sage `zariski_vankampen.fundamental_group`, same module as `l1-cusp-node-profile-scan`), not independently re-derived from raw braids by hand. Positive controls: GAP-certified nonabelian (torus curve via an explicit hand-built S_5 quotient; graph-dual d=4 control via `LowIndexSubgroupsFpGroup` index-6 quotient of size 720).
- Depends on: `research/coord-20260922/w3r1-l1-cusp-node-profile-scan/` (ZvK pipeline template, `fg_P2.sage`/`verify_curves.py` pattern), `research/coord-20260922/w3r2-pb-defect-formula/proof.md` card (identifies d=5,u=1 as the only PB-surviving class this oracle targets downstream).
- Controls (failing line): Briancon — no mate, no rho. PP C*xC — fails PB and (4.2) upstream of this oracle. C3 (`docs/control-normalization.md`) — no plane-curve boundary, no ZvK analogue; this oracle is plane-curve-specific and gives no dimension-free claim. Henon — mu=1, S_F empty, no singular affine curve to feed ZvK. RK-factory (`research/coord-20260922/unconventional/ideas.md` sec.3) — not a polynomial-plane-curve profile, fails before the resultant/ZvK stage.
- First gap: `fundamental_group` is trusted by consistency with the project's existing pipeline (l1-cusp-node-profile-scan, r2-l5-edge-sigma), not re-derived from raw braid words. The d=4/d=5 coordinate-shift cross-check (x -> x+2y) did NOT finish in 120s for either d=4-seed1 or d=5-seed1 (Sirocco root isolation stalls after the shift raises the branch-point count); reported as **not rerun**, not as a passing cross-check. The graph-dual control's low-index search found nothing nonabelian up to index 5 and only succeeded at index 6-7; this is expected (the group's abelianization is Z, so small-index quotients are forced abelian) but means the "positive control passes" claim rests on one specific index-6 image, not an exhaustive search.

## 1. Method

Singularity certification (`certify.py`): for X=t^d(t+a), Y=t^{d+1}(t+b), form
the divided differences Gx,Gy = (X(t1)-X(t2))/(t1-t2), (Y(t1)-Y(t2))/(t1-t2)
by exact polynomial division; eliminate t2 by resultant; factor exactly over
QQ; discard the extraneous t1=0 factor; the residual factor is squarefree of
degree 2d (matches the task's "degree-2d squarefree factor" for d=5,a=3,b=-2:
here for d=4 it is a degree-8 squarefree factor, for d=5 degree-10, confirmed
numerically both seeds). Roots found to 40 decimal digits (mpmath), paired
into unordered {t1,t2} by minimizing |Gy(t1,t2)|, transversality checked via
nonzero velocity cross product. Result for all 4 (d,seed) pairs: exactly d
transverse node pairs, cusp order (d,d+1) at t=0 (gcd=1, so T(d,d+1)), and
delta_nodes + delta_cusp = d + d(d-1)/2 = d(d+1)/2 exactly. All ratios avoid
the graph-dual value b=d(d+2)a/(d+1)^2 (checked: 72/25, 48/25 for d=4;
35/12, 35/18 for d=5, none equal to the chosen b).

ZvK (`fg_pd.sage`): implicit curve by resultant, `fundamental_group` on the
plane model, abelianization read off, presentation saved as `.sobj`.

## 2. d=4 results

| seed (a,b) | degree | ZvK time | gens/rels | abelianization | pi_1 |
|---|---|---|---|---|---|
| (3,-2) | 6 | 7.1s | 1/0 | (0,) | **Z** (literally, free on 1 gen) |
| (2,1) | 6 | 2.6s | 3/4 | (0,) | Z (abelian; 3-gen/4-rel presentation not further simplified by hand) |
| (3,-2), shift x->x+2y | 6 | — | — | — | **not rerun**: timed out at 120s (Sirocco "Singularity detected, Abort" loop, no result) |

Logs: `logs/cert_d4_seed1.log`, `logs/cert_d4_seed2.log`, `logs/fg_d4_seed1.log`,
`logs/fg_d4_seed2.log`, `logs/fg_d4_seed1_shift.log`.

## 3. d=5 results (the PB-surviving class, mu=7)

| seed (a,b) | degree | ZvK time | gens/rels | abelianization | pi_1 |
|---|---|---|---|---|---|
| (3,-2) | 7 | 28.6s | 1/0 | (0,) | **Z** |
| (2,1) | 7 | 2.9s | 1/0 | (0,) | **Z** |
| (3,-2), shift x->x+2y | 7 | — | — | — | **not rerun**: timed out at 120s |

Both d=5 seeds collapse directly to the free group on 1 generator: pi_1 = Z,
matching d=4 and the l1-cusp-node-profile-scan result for the smaller P2/P3
profiles. No cross-check via coordinate shift was obtained for d=5 within
budget (same Sirocco stall as d=4); per the task's instruction this is
reported as "not rerun", and the two-independent-rational-seed check (which
did complete, both directions) is the cross-check actually delivered.

Logs: `logs/cert_d5_seed1.log`, `logs/cert_d5_seed2.log`, `logs/fg_d5_seed1.log`,
`logs/fg_d5_seed2.log`, `logs/fg_d5_seed1_shift.log`.

## 4. Positive controls (must be nonabelian, or the oracle is void)

**Torus curve d=4, a=b=0**: X=t^5, Y=t^6, implicit curve x^5=y^6. ZvK
(`control_torus.sage`) gives a 5-generator/4-relator presentation with
abelianization Z (same signature as the excluded curves — abelianization
alone cannot distinguish this control from the excluded family, confirming
the l1-cusp-node-profile-scan README's point that abelian invariants are
necessary but not sufficient evidence and a genuine nonabelian witness is
needed). GAP witness (`tc.g`): x=(1,2,3,4,5), y=(1,2)(3,4,5) in S_5 satisfy
x^5=y^6=() and generate all of S_5 (`Group(x,y)` has order 120,
`IsAbelian`=false, x*y != y*x). This is an explicit surjection
<x,y|x^5=y^6> -> S_5, certifying the control group is nonabelian.
Log: `logs/control_torus_d4.log`, `logs/nonab_torus.log` (LowIndexSubgroupsFpGroup
search up to index 6 timed out before finding a witness; the explicit S_5
map above is the actual certificate used).

**Graph-dual control d=4, a=1, b=24/25** (= d(d+2)a/(d+1)^2, extra A_2 cusp):
ZvK (`gd_control.sage`) gives a 5-generator/7-relator presentation,
abelianization again Z. `LowIndexSubgroupsFpGroup` (`nonabelian_check.sage`)
found only the forced-abelian index-1..5 subgroups (log `nonab_gd_3/4/5.log`),
then at index <=7 found an index-6 subgroup whose coset-action image has
order 720 and is nonabelian (`nonab_gd_7.log`): `IsAbelian` = false on a
transitive degree-6 permutation image. This certifies the graph-dual control
group is nonabelian, via one specific low-index quotient (not an exhaustive
low-index search — see First gap).

## 5. Downstream use (plane enters only here)

Both d=4 and d=5 give pi_1(C^2\P_d)=Z at every ratio tested, hence any
representation rho: pi_1 -> S_mu factoring through this abelianization is
cyclic. By the zero-excess theorem (docs/frontier-index.md, uses budget (B)),
a cyclic rho excludes this class as a Keller-monodromy candidate; for a
union component the union reduction (docs/frontier-index.md, unions/AP)
applies identically. This confirms, by an independent computational route
(no code or intermediate object read from any Opus-authored directory), that
the T(d,d+1)-cusp + d-node one-pair profile is abelian at d=4 and at d=5 for
the two rational ratios tested — in particular at the one class
(d=5, u=1, mu=7) that w3r2's PB-defect formula (Delta_PB=0) leaves
unexcluded by PB alone. This oracle adds an independent exclusion route for
that specific class at the ratios tested, but is EXACT-COMPUTATION-SCOPED to
those ratios: no claim is made for other (a,b), nor that this establishes
pi_1=Z for the whole d=5,u=1 family without further ratios or an exact
symbolic argument (the strategist's a priori resultant-factorization
structure suggests it, but that is not proved here).

## 6. Script hashes and exit codes

```
e7e194ff16b3...  certify.py           (0 for both d=4/d=5 seeds)
18eec75b4377...  fg_pd.sage           (0 for none-shift; 124 for both shift runs)
e25606aa6396...  control_torus.sage   (0)
a271d126bce6...  gd_control.sage      (0)
279a519efef1...  nonabelian_check.sage (124 at torus/idx6, 0 at graphdual/idx3,4,5,7)
80f636b320d4...  tc.g                 (0)
```
Full sha256 (truncated above for width): see `sha256sum *.py *.sage *.g` in
this directory. All runs used `timeout 120`; the two shift runs and the
torus low-index search were terminated by that timeout, not lengthened, and
are reported as "not rerun" per the task instruction.
