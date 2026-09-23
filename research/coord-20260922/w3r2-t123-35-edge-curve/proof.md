# (3,5) cusp+A_4+node: label-free C3P/T1/F1-F3 scan of all 13 low-index actions

| Card | |
|---|---|
| Claim | All 13 transitive index<=8 actions of G=`G_rigid_3_5_11_12_full.g` fail: 9 have Fix(sigma)=empty (no retained sheet, fails budget filter F3, vacuous); of the remaining 4, none has a union R of Gamma=C(sigma)-orbits on Fix(sigma) passing exact C3P and T1 together (1 of the 4 passes C3P for some R, none of those R also passes T1). No counterexample-candidate survivor. |
| Status | EXACT-COMPUTATION-SCOPED. Single GAP run, deterministic (LowIndexSubgroupsFpGroup + Centralizer + AbelianInvariants), not yet independently cross-checked by a second method — flagged, not claimed as reviewed. |
| Base commit | e9067c9a |
| Depends-on | edge-scan-graph-duals/{README.md,proof.md,scan_35.g,scan_35_out.txt} (source of the 13-action count and the conjugacy fact used to justify sigma=F.1 as representative); torsion/19-universal-theorem-state.md (T1, C3P, Gamma=C(sigma) def); torsion/37-...enumeration.md section 4.1 (curve def); torsion/sage/G_rigid_3_5_11_12_full.g (group). |
| Controls | Briancon (no mate): not applicable, not exercised. C*xC punctured-plane pair: not exercised here (reused conclusion from gluing-two-branch Section 6, not re-derived). C3 control (docs/control-normalization.md): not exercised — this stays fixed-dimension-2, no dimension-free step attempted. Henon maps: not applicable, no Henon map entered this scan. RK control factory (unconventional/ideas.md sec.3): not exercised, out of scope. B_4 regression (note 19 sec.4, exact_R_general.g on B_4): reused unmodified, not re-run here; already shows no (H,R) passes exact C3+T2+C4 to index 13. Fold-cusp positive control W=(z^3+wz,w): NOT constructed/run in this checkpoint (blocked by time budget, see First gap). |
| Where controls fail | B_4 regression control (reused): fails Sigma at chi(source)=1 exactly, matching gluing-two-branch/proof.md; not exercised fresh here. Fold-cusp W control was not run at all this round, so this scan's F1-F3 filter is UNVALIDATED against the one control designed to catch a too-strong filter (W must pass F1,F2 and only fail the Keller count). This is the main scope gap, see below. |
| First gap | (a) F2 as literally specified in the task ("H modulo the normal closure of all lifted meridian powers lying in H") was not separately implemented; what was run instead is note 19's own T1 test (quotient of H by conjugates of the meridian G.1 landing at the retained sheets R), which is closely related but not identical to the task's F2 wording — flagged as a naming/scope gap, not silently substituted. (b) The fold-cusp positive control was not run, so a false-exclusion risk from an over-strong filter is open. (c) Step 2 (explicit (3,5) polynomial parametrization, exact singularity check, independent sirocco pi_1, and cross-check of the index<=8 action count against 13) was not reached this round. |
| Survivors | None. |
| Flag | claimed-exclusion (scoped: excludes exactly the 13 low-index<=8 transitive actions found so far for this one group presentation, by the joint F3 + C3P + T1 filter; not a claim about higher-index actions or about JC2). |

## 1. What was computed

`scan_c3p_t1.g` loads the exact presentation of `G_rigid_3_5_11_12_full.g` (3 free
generators F.1, F.2, F.3, 3 relators, torsion note 37 section 4.1) and re-runs
`LowIndexSubgroupsFpGroup(G, 8)`, filtering to the 13 transitive images already
found in `edge-scan-graph-duals/scan_35_out.txt` (reproduced independently here,
same count 13, same index list 2..8 — this re-derivation is itself a light
cross-check of the earlier scan's action count, though not of its cycle-type
table).

For each transitive action on `[1..mu]` with generator images `g1,g2,g3` in the
image group `P = Group(g1,g2,g3)`:

- `sigma := g1` (the image of F.1). Since all three generators are globally
  conjugate in every one of the 13 actions (recorded in
  `edge-scan-graph-duals/README.md` section 3: identical cycle type for
  g1,g2,g3 in every action), which generator is picked as "sigma" cannot change
  whether some R passing C3P+T1 exists — conjugating sigma just relabels the
  domain and conjugates Gamma and every orbit by the same element. This is the
  label-free property the task asks the filters to have.
- `Fix(sigma)` := fixed points of sigma on `[1..mu]`.
- `Gamma := Centralizer(P, sigma)`, computed directly by GAP in the coset-action
  image group (no B_k braid-centralizer formula assumed, unlike
  `exact_R_general.g`, since this G is not a known braid group).
- `H := ` the point stabilizer (the LowIndex subgroup itself). `b1(H) :=`
  number of infinite (rank) invariant factors of `AbelianInvariants(H)`.
- **F1**: `AbelianInvariants(H)` has no finite (nonzero, torsion) part.
- **F3** (budget): `Fix(sigma)` nonempty (a retained sheet exists at all).
- Orbits of Gamma on Fix(sigma): `orbs`. For every nonempty union R of these
  orbits (capped at 64 unions, matching `exact_R_general.g`'s convention; no
  action here has more than 6 orbits so the cap never bites):
  - **exact C3P**: `b1(H) = ` number of orbits selected (note 19 section 4:
    "exact C3 reads b_1(H) = number of Gamma-orbits contained in R").
  - **T1**: lift each point of R to a group element taking sheet 1 to it, form
    `x * G.1 * x^-1` for each such lift `x`, and check that `H` modulo the
    normal closure of these lifted meridian conjugates (via an Fp presentation
    of H and its abelian invariants) is trivial — note 19's own T1/C4 test,
    reused verbatim from `exact_R_general.g`'s method, adapted to a directly
    computed Centralizer instead of the B_k formula.

## 2. Result

```
total transitive actions: 13; actions with some R passing exact C3P: 1; actions with some R passing C3P and T1: 0
```

Per-action detail (`scan_c3p_t1_out.txt`, 13 lines):

- Actions 5-13 (mu = 2,3,4,5,6,7,8,6,5): `Fix(sigma)` is EMPTY. No retained
  sheet exists at all for the chosen meridian, so F3 (budget) fails outright
  and C3P/T1 are vacuous — these 9 actions are excluded before the R-search
  even starts. (F1 recorded anyway: true for 7 of these 9, false for actions 6
  [mu=3] and 13 [mu=5], i.e. `AbelianInvariants(H)` has torsion there too, an
  independent second reason those two fail.)
- Action 1 (mu=6): `|Fix(sigma)|=3`, 1 Gamma-orbit, `b1(H)=2`. No R (only the
  single nonempty union, all 3 points) has `b1(H) = 1` orbit selected vs.
  `b1(H)=2`, so C3P fails for the only candidate R. F1 true.
- Action 2 (mu=6): `|Fix(sigma)|=2`, 1 orbit, `b1(H)=3`. Same shape: C3P fails
  (2 orbits available is not the issue — only 1 orbit, needs b1=1, has b1=3).
  F1 true.
- Action 3 (mu=5): `|Fix(sigma)|=1`, 1 orbit, `b1(H)=2`; C3P fails (b1=2 != 1).
  F1 FALSE (H has torsion in its abelianization) — a second, independent
  reason this action cannot be a Keller source.
- Action 4 (mu=6): `|Fix(sigma)|=1`, 1 orbit, `b1(H)=1`; here C3P DOES hold for
  the one candidate R (b1=1=number of orbits selected) — the single action
  reaching the "any_R_passes_C3P=true" line — but T1 fails for that R (the
  quotient Q has nontrivial abelian invariants), so the joint test still
  excludes it. F1 is FALSE here too (independent second failure).

So every one of the 13 actions is excluded, by F3 alone (9 actions) or by the
joint C3P+T1 test (4 actions, one of which also independently fails F1).

## 3. Scope and what remains open

This is a real, reproducible exclusion of the 13 actions found so far, by
tests that use only the global centraliser orbits (label-free, as the task
requires) — it does not need the meridian-to-singular-point correspondence
that blocked the earlier `edge-scan-graph-duals` attempt, and it answers the
first half of the task's disjunction ("every action fails T1 ... or exact
C3P") affirmatively for this action set.

It is NOT yet:
- Validated against the fold-cusp positive control W (task's explicit
  requirement that the filter must pass F1, F2 on W and only fail the Keller
  count) — not run this round, so a false-positive-exclusion risk from an
  over-strong C3P/T1 combination is open and should be the very next step.
- Independently cross-checked by a second computational method (e.g. a Sage
  run against the same presentation, or the actual sirocco ZvK group from an
  explicit polynomial (p,q) as step 2 of the task asks) — this GAP run is the
  only method applied so far.
- Extended to F2 exactly as worded in the task (normal closure of lifted
  meridian *powers*, not just conjugates) — what was run is note 19's T1 test,
  which is related but not a verified match to that wording.
- Extended past index 8, or past this one action count (should this group's
  low-index set be re-derived by a different tool and disagree with the 13
  found by `edge-scan-graph-duals`, this proof's scope would need revisiting).

Next checkpoint (not started): build the fold-cusp control group, re-run this
same `scan_c3p_t1.g`-style filter on it and confirm it survives F1/F2 while
failing only the Keller/T2 count; then attempt step 2's explicit (3,5)
parametrization and independent sirocco pi_1 cross-check.
