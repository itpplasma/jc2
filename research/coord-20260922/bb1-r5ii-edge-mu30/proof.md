# R5(ii) edge, mu=30, (3,5)-type tuple (1,13,6,2,3,5,15,30): the w10r3
# meridian search does not scale to mu=30 — infeasibility certificate, not a verdict

| Card | |
|---|---|
| Claim | The w10r3 finite-group-free backtracking method (orbit-reduced meridian search in S_mu) that closed L4, L5, L7 at mu=10 is computationally infeasible at mu=30 by ~2.3*10^19 in wall-clock scale, for all five nonabelian (3,5) curves L4,L5,L7,L8,L9. No verdict on transitive rho: pi_1 -> S_30 (meridian cycle type 15+1^15) was obtained for any curve. |
| Status | OPEN (infeasibility certificate is AUTHOR-PROOF/exact arithmetic; existence question itself is untouched, not EXACT-COMPUTATION-SCOPED, not REFUTED). |
| Base | ecc349be91855339f073c4dffe4295cbe3fe2e0d. Writes only this directory. |
| Cell | R5(ii) edge, tuple (A,g,D,\|x\|,r,s,e,mu)=(1,13,6,2,3,5,15,30), outside the w9r2 window g<=8 (here g=13). |
| Mechanism | Exact GAP arithmetic (`scale.g`, no enumeration: `Size(ConjugacyClass(...))`, `Size(Centralizer(...))`) shows \|class(15+1^15) in S_30\| = 13,522,880,328,781,824,000 (~1.35e19) vs 6,048 at mu=10 (ratio ~2.24e15); centralizer order 19,615,115,520,000, giving a LOWER BOUND of 689,411 centralizer-orbit representatives for the second generator alone (mu=10 had 66). The w10r3 method's own workload (orbit-reps x full class, per curve) was 399,168 pairs at mu=10 (wall time <2s); the mu=30 analogue is >=9.32e24 pairs, a ratio of 2.34e19, i.e. an extrapolated >1.48e12 years at the same throughput (~100x the age of the universe). No brute-force or orbit-reduced enumeration reaches this in 120s. |
| Depends on | w10r3-edge-mu10-meridian-enumeration/{orbits_L4.g,search_L4.g,search_L7.g,search_L5.g} (method reused); pres_L4.g, pres_L7.g (w10r2-edge-r2-census); pres_L5.g (r3-tube-generation/review-opus); L8, L9 presentations (r1-edge-polynomial/out_L8.txt, out_L9.txt). |
| Registry check | l.59 (ECS, (3,5) edge classes, L8/L9 excluded mu=6,10, L4/L7 mu=6), l.60-61 — none cover mu=30; no duplicate. |
| Controls | Danielewski A^2->Y_(l+1): target not A^2, w10r1 (R1) fails independent of mu — unaffected by this feasibility finding. Fold cusp / Briancon: no mate, no S_F — vacuous, unaffected. C*xC: S_F smooth, (O) never starts — unaffected. 3D control (docs/control-normalization.md): the search method is dimension-free (pure S_mu combinatorics), so the 3D control has no bearing on feasibility; it fails at its own (R1) step regardless. RK maps: source chi!=1 — unaffected. |
| First gap | A non-enumerative existence test (class-algebra / Frobenius structure constants, or a rigorous probabilistic bound, or a combinatorial double-coset parameterization of the centralizer-orbit structure) for the word equations in the five presentations, since element-by-element search is 19+ orders of magnitude out of reach. |

## 1. What w10r3 did and why it cannot be repeated verbatim

w10r3 (mu=10, class size 6,048) computed, via GAP's `Orbits`, all 66 orbits of
`Centralizer_{S_10}(g_1)` (order 600) acting by conjugation on the full
conjugacy class of `g_1`, then backtracked `g_2` over these 66
representatives and `g_3` over the full 6,048-element class, pruning by the
cheapest (fewest-generator) relator first. This is exhaustive by the
completeness argument in w10r3 s.1 (global conjugation reduces `g_2` to one
representative per centralizer orbit without missing any solution class).

That method requires (a) enumerating the conjugacy class of `g_1` as a GAP
list, to run `Orbits` on it, and (b) iterating over that same class for
`g_3`. Both are elementary operations at size 6,048. At mu=30 the analogous
class has size 13,522,880,328,781,824,000 (`scale.g`, exact formula
`Size(ConjugacyClass(SymmetricGroup(30), g1))`, no enumeration performed).
Materializing a list of this size, or calling `Orbits` on it, is not a
"slow" computation — it is off the scale of anything executable: at
10^10 list operations/second it would take order 10^9 years merely to
touch every element once.

## 2. Exact scale comparison (`scale.g`, runtime < 1s, exit 0)

| quantity | mu=10 | mu=30 | ratio |
|---|---|---|---|
| conjugacy class size (cycle type e+1^(mu-e)) | 6,048 | 13,522,880,328,781,824,000 | 2.24e15 |
| \|Centralizer(g_1)\| | 600 | 19,615,115,520,000 | 3.27e10 |
| # centralizer orbits of class (mu=10: exact; mu=30: exact LOWER bound class/\|Cent\|, remainder != 0 so the true count is strictly larger) | 66 | >= 689,411 | >= 1.04e4 |
| orbit-reduced search workload (orbit-reps x full class), one curve | 399,168 pairs, wall time < 2s (search_L4.log) | >= 9,322,822,450,345,806,065,664,000 pairs | >= 2.34e19 |
| extrapolated wall time at the same throughput | 2s (measured) | >= 4.67e19 s = 1.48e12 years | -- |

Every number in this table is exact GAP arithmetic (`ConjugacyClass`,
`Centralizer`, `Size`) with **zero group elements enumerated**; `scale.g` is
in this directory and reruns in under a second.

## 3. Monte Carlo diagnostic (inconclusive by construction, reported for the record)

`montecarlo_L4.g` drew 300,000 independent random pairs `(g_2,g_3)` of cycle
type 15+1^15 in S_30 (via `MappingPermListList` on a random 15-subset, not a
group operation) and evaluated pres_L4.g's cheapest (2-generator) relator
`g_3 g_2 g_3 g_2 g_3 g_2 g_3 g_2^-1 g_3^-1 g_2^-1 g_3^-1 g_2^-1 g_3^-1 g_2^-1`.
Result: **0 hits in 300,000 samples**, runtime < 5s.

This is explicitly NOT evidence of non-existence. The pair space for this
2-generator relator alone is \|class\|^2 = 1.83e38; 300,000 samples cover a
fraction 1.64e-33 of it. Even if the true solution density matched mu=10's
8.3% survival rate scaled down by any plausible large-n decay (e.g. the
generic O(1/n)-type falloff for a fixed word landing on a specific target
in S_n), an absolute solution count in the thousands-to-millions range
would still show 0 hits in a sample of this size with overwhelming
probability. No inference about existence is drawn from this run; it is
reported only because the task's "explored fraction" instruction applies,
and the exact fraction here is 1.64e-33.

## 4. Verdict per curve (per task checkpoint instruction)

L4, L7, L5 (ngens=3, pres_*.g), L8 (ngens=2), L9 (ngens=3): for all five,
**no verdict** — neither existence nor non-existence of a transitive edge
`rho: pi_1 -> S_30` (meridian type 15+1^15) is established by this round.
The w10r3 method, run to completion, cannot execute within any bound
remotely close to 120s per curve; explored fraction of the true
orbit-reduced search space is 0 exactly (no orbit representative and no
class element beyond the Monte Carlo probes above was ever instantiated for
the actual relator-satisfaction check). L8's 2-generator presentation has a
smaller nominal search space (one free generator instead of two beyond the
fixed `g_1`) but the single remaining orbit count is still lower-bounded by
689,411, and even checking 689,411 group elements against two relators of
length 12-16 is feasible in isolation (~seconds) — but enumerating those
689,411 *representatives themselves*, without first materializing the
1.35e19-element class, is the actual open combinatorial problem (double
cosets `Cent(g_1) \ S_30 / Cent(g_1)`; GAP's `DoubleCosets` on index-1.96e13
subgroups of S_30 was not attempted here as almost certainly beyond 120s,
and was not run — no unverified claim is made about its runtime).

## 5. First gap and recommended next mechanism

The first gap is a *method* gap, not a proof gap: a non-enumerative
existence test is needed. Two live candidates for a future round: (i) exact
class-algebra structure constants (Frobenius formula) for the SHORTEST
relator of each presentation, computable from `CharacterTable("Symmetric",
30)` without touching individual permutations — untested here, time did not
permit a first attempt beyond the arithmetic in ss.1-2; (ii) a genuine
combinatorial parameterization of `Cent(g_1)`-orbits on the class by the
overlap pattern between two cycle-type-(15,1^15) elements (their 15-cycle
supports intersect in some k in [0,15]; orbits correspond to a bounded
combinatorial signature of that overlap, not to raw permutation identity),
which could replace `Orbits()` on an explicit list with a closed-form
enumeration of signatures. Neither was executed; this round stops at the
infeasibility certificate as its checkpoint.
