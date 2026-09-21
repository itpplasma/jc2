# ACQ-no-stalling (Fable/Claude worker, 21 September 2026)

Cross-head lane, user priority 2 (PLAN "Fable/Claude worker allocation on
the BP21 stack", Priority 2). Universal source-faithful acquisition /
no-stalling theorem for based local cores, tested against the listed
controls, with every passed direct construction shown to be an instance.

## Files

* `01-target-and-bridge.md` — EXACT TARGET, FIRST UNSUPPORTED BRIDGE,
  falsification plan.
* `02-result.md` — Lemmas 1--5, Theorem A (acquisition), definition of
  stalling at fibre/frame/credit level, Proposition (AC)/(OC), instance
  table (A4 real ray, C/293 corridors, C/300 forest, two-point cycle,
  C/307 rotational, C/297 root-unity, R1-nofold chain), SCOPE / CONSUMER /
  MUTATION CONTROLS / RESIDUAL per head / NON-CLAIMS.
* `acq_finite_models.py` — sympy permutation replays (lemmas L1--L4,
  controls C1--C3); `acq_free_group.g` — GAP free-group models (star
  control, pure-braid conjugation, NS-frame loss).
* `receipt.txt` — actual commands, versions and outputs.

## Provenance

Live `refs/heads/main` when work started: `33a8902282dc00f423fcc29098fcdb0e02bf5510`
(the SHA line in 01-target-and-bridge.md is this one). Main advanced during
the work to `834f1b8d65b724958dbf5e7f7c1b2f77d891afd7` (BP21-01 review PASS-
WITH-SCOPE, CYCLE-LEAKAGE signed-sum packet, T123 polar tail, R1
ramification-index identity, UNION-CORE normalizer budget); none of these
changes a file consumed here, and PLAN now lists this lane. Consumed files
(git blob id prefix computed from content; SHA-256 prefix):

| file | blob | sha256 |
|---|---|---|
| `research/frontier-global-20260920/C/284-heavy-r1-tube-frame-repair.md` | `5b6ef6cfd829` | `0b8fd3a76e5f10bb` |
| `research/frontier-global-20260920/C/285-luna-review-heavy-r1-tube-frame-repair.md` | `3a7fc90f2db6` | `8b660150b97f41c1` |
| `research/frontier-global-20260920/C/287-intersecting-union-source-core-budget.md` | `0cdd83ccdd37` | `ec5748361dc1cc66` |
| `research/frontier-global-20260920/C/288-luna-review-intersecting-union-source-core-budget.md` | `db6f86eafde5` | `f4c1140baaa8bc2f` |
| `research/frontier-global-20260920/C/forest-local-core-source-euler-20260921.md` | `28381e280df3` | `bace602c578ce2d3` |
| `research/frontier-global-20260920/C/300-luna-review-forest-local-core-source-euler.md` | `5fe30b6d28ae` | `0ac4f9f64f388587` |
| `research/frontier-global-20260920/C/267-luna-review-one-fibre-r2-source-exclusion.md` | `721a66a19e41` | `7a9ba962565d6cf1` |
| `research/frontier-global-20260920/C/293-deepest-ordered-corridor.md` | `8739f91af737` | `3eb992a3c0e5ce0a` |
| `research/frontier-global-20260920/C/295-universal-local-core-control.md` | `3ba4fa73a422` | `40af2ae1c3a9e1ca` |
| `research/frontier-global-20260920/C/297-luna-review-rootunity-certified-marked-generation.md` | `7601270757a7` | `56e24fd8c6651c96` |
| `research/frontier-global-20260920/C/302-luna-review-same-tube-normal-closure-control.md` | `d4f56965bb52` | `3db068dd85ff70db` |
| `research/frontier-global-20260920/C/306-luna-review-stable-letter-boundary-obstruction.md` | `b7bf9f7f3429` | `d56f91c412149016` |
| `research/frontier-global-20260920/C/307-luna-review-deepest-rotational-multicore.md` | `94553f1f19ef` | `add640e4854f4144` |
| `research/frontier-global-20260920/C/deepest-rotational-multicore-20260921.md` | `9ae96a3fae43` | `763c94fec3da678e` |
| `research/frontier-prompts-20260921/INFINITY-CORE/review-a4-real-ray-2438a849/review.md` | `040563827697` | `f7e2cbb99b2de2d3` |
| `research/frontier-prompts-20260921/INFINITY-CORE/review-braid-growth-39d5c5b2/review.md` | `9b7548e4f72e` | `365a29de0f8c7e07` |
| `research/final-assembly-20260921/cross-model-review-same-tube-chain-fable-20260921.md` | `a22ee853f0ae` | `e8a4dbb956c66e93` |
| `research/final-assembly-20260921/cross-model-review-union-budget-chain-fable-20260921.md` | `57464b2ddb8b` | `5b2f011db2e49963` |
| `research/unblock-round-20260920/torsion/workers-20260921/R1-nofold/02-result.md` | `41b3549da9b6` | `0204a5d80ca92b74` |
| `research/unblock-round-20260920/torsion/workers-20260921/R1-clean-chain/02-result.md` | `bcbb119abed5` | `19abf8468b410c07` |
| `research/unblock-round-20260920/torsion/workers-20260921/RED-two-point-cycle/02-result.md` | `1ec515ff4143` | `ed9da56902a805b3` |
| `research/unblock-round-20260920/torsion/workers-20260921/SI-deepest-residual/02-result.md` | `57a6c56939fe` | `5f192dd7a0328110` |
| `docs/agent/worker-preamble.md` | `7884479f8ad0` | `254bcb010ab56cc8` |

Evidence level: AUTHOR-PROOF for Lemmas 3--5 and Theorem A; Lemmas 1--2
are elementary set identities with exact replays; all frames, counts and
ledgers are consumed from the reviewed sources above. No authoritative
file was edited. No git command that changes state was run.

## Handoff

    LIVE SHA: 33a8902282dc00f423fcc29098fcdb0e02bf5510 at start; 834f1b8d65b724958dbf5e7f7c1b2f77d891afd7 at freeze
    TARGET: universal acquisition/no-stalling theorem for based local cores (02-result.md Theorem A)
    STATUS: AUTHOR-PROOF, frozen for independent review; hypotheses verified against every listed control (no control satisfies them)
    NEW RESULT: exact overlap identity |cap A| = mu - sum|Omega\A_j| + Ovl with forest credit sum(c_i-1)e_i and cycle credit e_i-eps (Lemma 1-2); NS-frame transfer lemma h in N_G(K)H => <H,h^-1Kh>=<H,K> with geometric sufficient conditions (AC) acquired corridor / (OC) own corridor via the collared disk-bundle Lefschetz lemma; van Kampen chain lemma; Theorem A: (i) Fix(rho(H)) cap R = cap A_j exactly, (ii) H=G and |cap A_j|>=1 => mu=1; three-level definition of stalling (fibre / frame / credit); seven passed constructions are instances
    FIRST OPEN IMPLICATION: existence of acquisition data per head: H_A one clean geometric basis (connected transported-disk overlaps + one-tube paths with (AC)/(OC)) per heavy-R1 member; H_B a collision-free corridor bundle for off-ray/complex special-infinity members; H_C forest-framed component-simple charged points with (CC_j)+(NS_j), i.e. (P3) made explicit; for cycles a bound on eps
    DOWNSTREAM CONSUMER: C/284-285 (tube), C/300 (forest), C/287 (3) (weighted, cost sum|Omega\A|-Ovl), C/267 (|T|=1), C/273-274 (c_i=1)
    EXACT CONTROLS: C/295 S5 (frame-stalled, full credit, ledger fails), C/285 S3 ((13) notin N(L2)L1), R1-nofold star (F_3 index infinity, S_3 image order 2), F_3 W7 whisker through unacquired puncture (index infinity), pure-braid F_U != w^-1 F_U w, C/302 Stab(n) normal closure, C/300 s5 rewhiskering (17/300 lose the sheet), two-point cycle eps>0 (231/300), shared-meridian credit |supp rho(m)| < e_i
    RESIDUAL CLASS: every member of H_A/H_B/H_C for which no acquisition datum (disks with connected overlaps, stem connectors, (CC_j), (NS_j) via a collared corridor bundle, forest or eps-certified frame) has been constructed; the theorem removes no member by itself
    FILES: research/unblock-round-20260920/torsion/workers-20260921/ACQ-no-stalling/{01-target-and-bridge.md,02-result.md,acq_finite_models.py,acq_free_group.g,receipt.txt,README.md}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of 02-result.md Lemmas 3-5 and Theorem A (especially Lemma 5's general-position/section argument and the (OC) direction h in K), the instance table rows (a),(b),(e),(f) against the frozen packets, and whether the three-level stalling definition matches the exact failure in R1-clean-chain's dirty basis (fibre level) and C/295 (frame level)
