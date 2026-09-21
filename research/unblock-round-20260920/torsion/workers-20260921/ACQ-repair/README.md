# ACQ-repair (Fable/Claude REPAIR worker, 21 September 2026)

Repair of the FAIL-WITH-SCOPE author packet `../ACQ-no-stalling/` per its
independent review `../ACQ-no-stalling/review-luna-de0d5e6d/review.md`
(PLAN: "the exact Priority-2 repair target"). Written only inside this
directory; the author packet and its review are unchanged inputs.

## Files

* `01-target-and-bridge.md` -- EXACT TARGET (Theorems A0/A), point-by-point
  table review objection -> repair, FIRST UNSUPPORTED BRIDGE, falsification
  plan.
* `02-result.md` -- Lemmas 1--6A with complete proofs (exact overlap
  identity; forest credit with the disjoint-incident-block step; C/31
  fixed sets verbatim; NS-frame; exterior lemma; disk chain with H2--H5;
  corridor bundle over a relatively compact base; C/267 affine fibre
  surjection), Theorem A0 (core consumer), Theorem A (disk-chain
  acquisition, H1--H9, plus H10), geometric certificates (CC-slice,
  CC-transport, CC-bundle, AC', OC'), complete stalling definition,
  rebuilt instance table, SCOPE / CONSUMER / MUTATION CONTROLS / RESIDUAL /
  NON-CLAIMS.
* `acq_repair_finite.py` (sympy), `acq_repair_free.g` (GAP),
  `acq_repair_geometry.py` (mpmath) -- replays and controls; `receipt.txt`
  -- actual commands, versions, outputs, script hashes.

## Provenance

Live `refs/heads/main` at start: `f08caaf84a996abe37684d92c5462ccab5109f7c`
(read-only `git rev-parse HEAD`; no other git command). The git status
snapshot at start listed the C/307 source and review only as untracked
files (`??`); they are not consumed. Consumed files (git blob id prefix
computed from content with the blob hash formula; SHA-256 prefix):

| file | blob | sha256 |
|---|---|---|
| `research/unblock-round-20260920/torsion/workers-20260921/ACQ-no-stalling/01-target-and-bridge.md` | `b2e8a8e390f2` | `ec4deeaac537b4ee` |
| `research/unblock-round-20260920/torsion/workers-20260921/ACQ-no-stalling/02-result.md` | `ba7b31bad725` | `e324550ace1f014a` |
| `research/unblock-round-20260920/torsion/workers-20260921/ACQ-no-stalling/README.md` | `4c83ba69ecd6` | `22344d904630ff03` |
| `research/unblock-round-20260920/torsion/workers-20260921/ACQ-no-stalling/receipt.txt` | `3d1ec6ab3021` | `d08b44a2e68396e7` |
| `research/unblock-round-20260920/torsion/workers-20260921/ACQ-no-stalling/acq_finite_models.py` | `d2df1da1b1cc` | `17a6df54db83af7c` |
| `research/unblock-round-20260920/torsion/workers-20260921/ACQ-no-stalling/acq_free_group.g` | `eb683d100e17` | `d6c47f9056c006c1` |
| `research/unblock-round-20260920/torsion/workers-20260921/ACQ-no-stalling/review-luna-de0d5e6d/review.md` | `b11dd2a9dc5c` | `1853e42eb9c1b7ea` |
| `research/frontier-global-20260920/C/31-local-retention-and-source-euler.md` | `63a86c532c78` | `426f1de9af3536a9` |
| `research/frontier-global-20260920/C/126-luna-review-t123-branch-separation.md` | `ee7313cd1d7a` | `6bfe38cca99e767a` |
| `research/frontier-global-20260920/C/267-luna-review-one-fibre-r2-source-exclusion.md` | `721a66a19e41` | `7a9ba962565d6cf1` |
| `research/frontier-global-20260920/C/284-heavy-r1-tube-frame-repair.md` | `5b6ef6cfd829` | `0b8fd3a76e5f10bb` |
| `research/frontier-global-20260920/C/285-luna-review-heavy-r1-tube-frame-repair.md` | `3a7fc90f2db6` | `8b660150b97f41c1` |
| `research/frontier-global-20260920/C/287-intersecting-union-source-core-budget.md` | `0cdd83ccdd37` | `ec5748361dc1cc66` |
| `research/frontier-global-20260920/C/288-luna-review-intersecting-union-source-core-budget.md` | `db6f86eafde5` | `f4c1140baaa8bc2f` |
| `research/frontier-global-20260920/C/291-intersecting-union-section5-repair.md` | `6d8ba2ebfdd0` | `db20c4bf6adde035` |
| `research/frontier-global-20260920/C/293-deepest-ordered-corridor.md` | `8739f91af737` | `3eb992a3c0e5ce0a` |
| `research/frontier-global-20260920/C/294-luna-review-deepest-ordered-corridor.md` | `6b9be38913f1` | `cd97728324b6b37a` |
| `research/frontier-global-20260920/C/295-universal-local-core-control.md` | `3ba4fa73a422` | `40af2ae1c3a9e1ca` |
| `research/frontier-global-20260920/C/297-luna-review-rootunity-certified-marked-generation.md` | `7601270757a7` | `56e24fd8c6651c96` |
| `research/frontier-global-20260920/C/forest-local-core-source-euler-20260921.md` | `28381e280df3` | `bace602c578ce2d3` |
| `research/frontier-global-20260920/C/300-luna-review-forest-local-core-source-euler.md` | `5fe30b6d28ae` | `0ac4f9f64f388587` |
| `research/frontier-global-20260920/C/302-luna-review-same-tube-normal-closure-control.md` | `d4f56965bb52` | `3db068dd85ff70db` |
| `research/frontier-prompts-20260921/INFINITY-CORE/review-a4-real-ray-2438a849/review.md` | `040563827697` | `f7e2cbb99b2de2d3` |
| `research/frontier-prompts-20260921/INFINITY-CORE/review-braid-growth-39d5c5b2/review.md` | `9b7548e4f72e` | `365a29de0f8c7e07` |
| `research/unblock-round-20260920/torsion/workers-20260921/R1-clean-chain/02-result.md` | `bcbb119abed5` | `19abf8468b410c07` |
| `research/unblock-round-20260920/torsion/workers-20260921/RED-two-point-cycle/02-result.md` | `1ec515ff4143` | `ed9da56902a805b3` |
| `docs/agent/worker-preamble.md` | `7884479f8ad0` | `254bcb010ab56cc8` |

Evidence level: AUTHOR-PROOF for Lemmas 5', 5, 6, 6A, Theorems A0/A and the
Proposition; Lemmas 1--4 are elementary with exact replays; all frames,
counts, ledgers and the instance sources are consumed from the reviewed
files above. Standard topology cited without proof: Riemann mapping,
Schoenflies, van Kampen, Fadell--Neuwirth local triviality of punctured-
disk families, transversality. No authoritative file was edited.

## Handoff

    LIVE SHA: f08caaf84a996abe37684d92c5462ccab5109f7c (at start; unchanged during the work as far as read-only inspection showed)
    TARGET: repaired acquisition package: Theorem A0 (exact C/31-frame count + any transitivity certificate => mu=1) and Theorem A (based disk chain H1-H9 => charged cores generate G), with geometric certificates and a verified instance table (02-result.md)
    STATUS: AUTHOR-PROOF, frozen for independent review; all seven review objections answered point by point (01-target-and-bridge.md table); every control fails a named numbered hypothesis
    NEW RESULT: (i) Lemma 2(F) with the disjoint-incident-block step; (ii) Lemma 3 = C/31 (1) verbatim, only the inclusion cap A_j subset Fix(rho(H)) used; (iii) Lemma 6 corridor-bundle surjection with explicit (B1)-(B4) over a relatively compact base and Lemma 6A = C/267's direct monic affine surjection with a full proof (varying Cauchy-bound section); (iv) certificates CC-slice / CC-transport / CC-bundle / AC' (both paths in the acquired bundle) / OC' (h_j in K_j); (v) complete fibre interface H2-H5 and four-level stalling; (vi) instances: A4 real ray and C/293 corridor verified H1-H10; C/297 = Theorem A0 only; C/300, two-point cycle = count only; C/307, R1-nofold = NOT instances
    FIRST OPEN IMPLICATION: existence of H1-H10 data per head: H_A one clean chain (H2-H5) with one-tube connectors and (AC')/(OC') per heavy-R1 member; H_B a Lemma 6 bundle (B1)-(B4) for off-ray/complex special-infinity members; H_C forest-framed component-simple T with H7/H8 ((P3) explicit), eps uncontrolled for cycles
    DOWNSTREAM CONSUMER: Theorem A0 -> C/284-285 ((U)/(N)), C/300 (F), C/287 (3) (W), C/267 ((1pt)), C/273-274 ((W), c_i=1); Theorem A supplies (Cert) from H1-H9
    EXACT CONTROLS: L2Fm (overlapping incident blocks: Ovl=1<2), L3 (node: dropped equality {0,1} vs C/31 {1}), M9 (H=v-x, no D-free constant collar over A^1), M5 (AC' stem outside bundle: index infinity), M4 (own-bundle fibre smaller than U_j), M3 (dirty basis rank 4 index infinity), M2 (star index infinity vs disjoint arcs 1), M1 (C/285 S3, (13) notin N(L2)L1), W7, M11 (C/295 shared (12), S_{1234}), M8 (C/302 Stab(n)), M7 (7/300 rewhiskered forest data lose the sheet), L2Cy (228/300 eps>0, 74/300 empty), M10 (pure braid F_U != w^-1 F_U w)
    RESIDUAL CLASS: every member of H_A/H_B/H_C without constructed H1-H10 data (or a direct (Cert)); the package removes no member by itself; verified instances only reproduce the A4 real-ray, C/293 and C/297 exclusions
    FILES: research/unblock-round-20260920/torsion/workers-20260921/ACQ-repair/{01-target-and-bridge.md,02-result.md,acq_repair_finite.py,acq_repair_free.g,acq_repair_geometry.py,receipt.txt,README.md}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of 02-result.md Lemma 6 (steps (iii) Fadell-Neuwirth local triviality, (vii) general position across exceptional fibres, collar section), Lemma 6A (section-loop null-homotopy in Q_c, exceptional-fibre surjection), the Proposition's five certificates (especially CC-bundle's use of Lemma 5' and OC's h in K), and the instance rows (a) and (b) hypothesis by hypothesis against the frozen A4 review and C/293-294 (in particular (a) H7 step 1's convexity remark and the C/31-admissibility of the O(xi^2) cap balls)
