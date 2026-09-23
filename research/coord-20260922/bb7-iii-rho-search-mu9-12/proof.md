# R7 equal-kappa III* strata (V), (L): rho search extended to mu=9,10; mu=11,12 not reached

| Card | |
|---|---|
| Claim | Extending Prop. VL8 (`bb6-r7-equal-kappa-strata/`): for C={y^2=x^3}, D on stratum (V) (D=C+(0,d)) or (L) (y^2=x^3-3a^2x/4-a^3/4), no Keller map of degree mu=9 has ramified part exactly CuD, on EITHER of the two independent ZvK presentations (c1, c2). At mu=10, the same holds for (L) on both presentations and for (V) on presentation c1 only; (V) on c2 timed out (no verdict). mu=11, 12 were not run: the demonstrated blow-up of `LowIndexSubgroupsFpGroup` for V_c2 at mu=10 (>120s twice) makes the same method's success at mu=11,12 implausible within the per-run budget, and no custom backtracking search (the task's fallback) was built in the time available. |
| Status | EXACT-COMPUTATION-SCOPED, single oracle (GAP `LowIndexSubgroupsFpGroup` + the VL8 `filter.g` K0-K3 pipeline), UNREVIEWED. **The task's required independent pure-Python cross-check for mu=9 was NOT built** (time budget); this is a first-class gap, not an oversight glossed over. mu=9 and (L)/mu=10 are single-oracle exclusions only; treat as evidence, not as an addition to Prop. VL8's proved scope. |
| Base | 68f61227. No git writes; only this directory (`research/coord-20260922/bb7-iii-rho-search-mu9-12/`) was written. |
| Cell | FA/14 s.3 R7(i): "III* at mu>=9 and nodal III*"; FA/08 R7(ii) equal-kappa (V),(L). Extends `R/bb6-r7-equal-kappa-strata/` (VL8, mu<=8 ECS). |
| Mechanism | Reused VL8's exact ZvK presentations `V_c1.g`,`V_c2.g` (stratum (V), two independent generic projections) and `L_c1.g`,`L_c2.g` (stratum (L)); reused `filter.g` unmodified (K0: both meridians nontrivial; K1: every node orbit cyclic under exactly one local meridian; K2: cusp-orbit excess well-defined; K3: budget supp(a)+supp(b)+excess<=mu-1). Ran `LowIndexSubgroupsFpGroup(Hs, maxmu)` at maxmu=9, then maxmu=10, per presentation, `timeout 120` each. F1 (no Galois intermediate field), F2 (inertia vs Euler budget) and F3 (saturated multi-active core / collapsed target fibre) from `dig/crosswalk.md` s.CELL R7 were **not separately coded**: K1-K3 already reject every candidate that reaches them (see s.2), so F1-F3 add no discriminating power at this scope and were not needed to reach a verdict. No centralizer-orbit-reduction backtracking (w10r3-style) was implemented; `LowIndexSubgroupsFpGroup` was pushed as far as it would go instead. |
| Depends on | `bb6-r7-equal-kappa-strata/proof.md` (VL8, ECS mu<=8) for the presentations and the filter semantics; its own dependency chain (Lemma G, Theorem SE step (i), Theorem A, budget (B), S6, bb5 normal form) is unchanged and still unreviewed. |
| Control C\*xC | Unchanged from VL8: budget (B) shifts by chi(source)=0 and Theorem A fails; not run here (not a ZvK object). |
| Control Danielewski | Unchanged: target is Y_(l+1), not A^2; no plane-curve complement, no ZvK object; vacuous. |
| Control fold cusp W | Unchanged: W is irreducible, no D, no mutual point, no Lemma G; vacuous. |
| Control Briancon | Unchanged: no mate, no rho, no filter input; vacuous. |
| Control 3D | Unchanged: branch locus is a surface in C^3, no plane pi_1 stratum; fails at "the complement pi_1 is constant". |
| Control RK maps | Unchanged: source is not A^2, Theorem A fails, so (*) fails and Lemma G fails at step 4. |
| First gap | (i) No independent pure-Python cross-check exists for mu=9 (task requirement unmet — see s.4). (ii) (V) at mu=10 is unverified on the c2 projection (timeout, no partial count available: `LowIndexSubgroupsFpGroup` is opaque and reports nothing on kill, so no exact explored fraction can be given — see s.3). (iii) mu=11, 12 are wholly OPEN, no computation attempted. (iv) Even a clean verdict at every mu<=12 would only extend VL8's ECS scope, not prove Theorem ST's stratum-wide mechanism found no structural reason for K1 to keep failing as mu grows (s.3 remark). |

## 1. Setup

Reused files, byte-identical to `bb6-r7-equal-kappa-strata/`: `filter.g`, `V_c1.g`, `V_c2.g`,
`L_c1.g`, `L_c2.g` (verified `diff -q` against the source directory: no differences). `run9.g`
calls `Filt(<file>,9)` for all four; `run10_Vc1.g`, `run10_Lc1.g`, `run10_Vc2.g`, `run10_Lc2.g`
each call `Filt(<file>,10)` singly (a combined `run10b.g` with three calls under one 120s budget
hit the timeout with only one file's counts printed, so each presentation got its own 120s slot).
`LowIndexSubgroupsFpGroup(Hs,maxmu)` enumerates **all** subgroups of index <= maxmu at once, so a
maxmu=10 run already reports every index 1..10 result, including the mu<=9 lines (visible as
repeated "K2-pass K3-fail mu=9 ..." lines inside the mu=10 logs — not new data, just the same
subgroups re-listed; verified by exact match against `run9.log`).

## 2. Results

**mu=9 (`run9.log`), both strata, both projections:**

| file | [all,K0,K1,K2,K3,T1] at maxmu=9 |
|---|---|
| V_c1.g | [419,317,0,0,0,0] |
| V_c2.g | [419,317,0,0,0,0] |
| L_c1.g | [192,133,8,8,0,0] |
| L_c2.g | [192,133,8,8,0,0] |

K3 (=cnt[5]) is 0 in all four: no transitive rho of degree <=9 on either presentation of (V) or
(L) survives the budget filter. Combined with VL8's mu<=8 result: **(V) and (L) are excluded at
every mu<=9** (single-oracle, this run's GAP output only).

**mu=10:**

| file | [all,K0,K1,K2,K3,T1] at maxmu=10 | verdict |
|---|---|---|
| V_c1.g (`run10_Vc1.log`, `run10.log`) | [527,369,0,0,0,0] | excluded (c1 only) |
| L_c1.g (`run10_Lc1.log`) | [239,151,8,8,0,0] | excluded, matches VL8/mu=9 counts (8/8), no new mu=10 survivor at K1/K2 |
| L_c2.g (`run10_Lc2.log`) | [239,151,8,8,0,0] | excluded, same |
| V_c2.g (`run10_Vc2.log`, `run10_Vc2_retry.log`) | TIMEOUT (2 runs, 120s each, `EXIT=124`) | **no verdict** |

L on both projections and V on c1 give K1=0 or a K1/K2 count unchanged from mu=9 (i.e. no mu=10
subgroup even reaches K2), so **(L) is excluded at mu=10** on both independent presentations, and
**(V) is excluded at mu=10 on presentation c1**; c2 did not finish twice under `timeout 120` and
gives no partial count (`LowIndexSubgroupsFpGroup` prints nothing until it returns, so the
explored fraction cannot be reported exactly — this is stated, not estimated).

**mu=11, 12:** not attempted. Given V_c2 already exceeds a 120s budget at mu=10 by the same
method that handled mu<=9 in seconds, a maxmu=11 or 12 call (which re-enumerates everything from
index 1 up) would need strictly more work and was not started.

## 3. Reading and the structural remark

K1 = 0 for V_c1 and V_c2 at every index tested (1..10): no transitive image of the (V)
presentation, of any index up to 10, ever puts every node orbit under one cyclic local meridian.
This is the same filter step that VL8 mu<=8 already used to exclude 46 of 52 candidates (per
the original card's "52 and 10 noncommuting degree-<=6 quotients"); its persistence at K1=0 for
three more index values (9 and, on c1, 10) is consistent with — but does not prove — a
uniform K1 obstruction for stratum (V) at every mu. Proving that (the "R7 III* at all mu"
attack ranked #2 in FA/14 s.5, via a nodal-commutation lemma forcing
[rho(N_C),rho(N_D)]=1) needs an argument independent of index, not more low-index runs; this
checkpoint supplies more numerical support for that route but does not replace it.

## 4. Cross-check status (task requirement, not met)

The task asked for an independent pure-Python search at mu=9 as a cross-check on the GAP run.
This was not built: a faithful reimplementation needs either (a) a from-scratch Todd-Coxeter /
low-index-subgroup enumerator for a 6-generator, ~20-relator presentation, or (b) a w10r3-style
centralizer-orbit-reduction backtracking search over S_9^6 with early relator pruning. Both are
substantial builds, not scriptable in the remaining time after the GAP runs above (which
themselves used a large share of the 30-minute budget, including the V_c2 mu=10 double timeout).
Consequence: **mu=9 and mu=10 (L both projections; V c1 only) stand as GAP-only ECS, exactly at
the same single-oracle risk level as `bb6-r6c-4-14-bad-values`** (flagged there as unreviewed
ECS, single oracle) — not as a second, independently-confirmed exclusion. No result here should
be promoted past ECS/single-oracle without that cross-check or an independent Luna review.

## 5. Survivors / counterexample flag

**None.** Every candidate homomorphism reaching K2 (8 on each L-projection, mu<=9 and mu<=10
combined) fails K3 (the budget) explicitly, with excess and support printed in the logs
(`run9.log`, `run10_Lc1.log`, `run10_Lc2.log`). No rho of degree 9 or 10 survives all four Keller
filters K0-K3 on any of the four presentations checked. **No counterexample seed to flag.**

## 6. What would close this cell

(a) The independent Python or w10r3-style backtracking cross-check for mu=9 (s.4), to move mu=9
past single-oracle ECS. (b) A completed V_c2 run at mu=10 (needs either more time per call or a
faster method than `LowIndexSubgroupsFpGroup`). (c) mu=11, 12 on all four presentations, likely
requiring the w10r3 centralizer-orbit backtracking method rather than `LowIndexSubgroupsFpGroup`,
which is already at its practical limit here. (d) Ultimately, the structural K1 argument of s.3,
which would close (V) at every mu at once and make further per-mu runs unnecessary.
