# R1-no-fixed-sheet (BP21-02) worker packet

Fable/Claude frontier worker, 21 September 2026, task BP21-02 (PLAN BP
priority 3, lane H_A heavy R1). AUTHOR level; no authoritative file edited;
no git command run (handed to the coordinator).

Provenance: live main at start `834f1b8d65b724958dbf5e7f7c1b2f77d891afd7`
(prompt named `33a89022`; the descendant was read, including the BP21-01
review `77102108` and Astra `source-equality` `91c947be`). Dependency blob
ids: `deps_blobs.txt`. Script SHA-256 sums: header of `receipt.txt`.

Files:

* `01-target-and-bridge.md` — EXACT TARGET, FIRST UNSUPPORTED BRIDGE,
  falsification log, contract.
* `02-result.md` — Theorem 1.1 (pure counting, one `A_{2h}` + nodes),
  Lemma 2.1 (path-independent tube count), instance (I) `A_6` two-critical
  curve: `G = Z`, excluded; instance (II) `(3,8)` `A_2+A_8`: same-tube joint
  generation `Index(G,H) = 1`, excluded in every degree; SCOPE / CONSUMER /
  MUTATION CONTROLS / RESIDUAL / NON-CLAIMS.
* `local_model_enum.py` — exhaustive abstract local models, `mu <= 8`
  (`single`, `mut`, `pair` modes).
* `bm_curve.sage` — generic braid-monodromy + pieces driver (used for `A6`,
  `A6swap`, `C295`; its full-braid Artin-action relators do not terminate on
  the `(3,8)` member). `bm_k38_direct.sage` — pieces-relator driver (used for
  `K38n` and the `A6p` cross-check). `k38_profile.sage` — exact singularity
  profile of the normalized `(3,8)` member. `k38_normalize.log` — the
  target-automorphism normalization (sympy).
* `nfs_test.g` — no-fixed-sheet / ledger test for one bad point (used on
  `A6_data.g`). `cyclic_test.g` — exact Tietze cyclicity test + low-index
  profile. `pair_test.g` — two-bad-point ledger, node and fixed-point tests.
  `gen_test.g` — coset enumeration of the chain-based joint group.
* `*_data.g` — GAP inputs written by the Sage drivers (`A6`, `A6swap`,
  `A6p`, `C295`, `K38n`). `receipt.txt` — every command with its output
  (`make_receipt.sh` assembles it from the gitignored `.log` files).

Not run / limitations: `sage bm_curve.sage` on the `(3,8)` member (four
attempts, 600 s timeouts each: original, sheared, normalized, `y`-projection)
— the bottleneck was Sage's Artin action of the `s^9` braid, not sirocco;
`FixedPointTest` beyond index 8 (LowIndex 9 timed out at 400 s; redundant
after GEN). No independent second braid-monodromy implementation was
available; all group inputs are sirocco presentations.

## Handoff

    LIVE SHA: 834f1b8d65b724958dbf5e7f7c1b2f77d891afd7 (start; no commits made)
    TARGET: BP21-02 weak no-fixed-sheet obstruction for the two hard R1
      survivors (two-critical A_6 curve; rigid (3,8) A_2+A_8 member), with the
      finite (mu,d,e,cycle-type) list from source-faithful counting.
    STATUS: both named survivors EXCLUDED at author/evidence level:
      (I) G = Z -> reviewed abelian-complement consumer; (II) same-tube joint
      generation Index(G,H)=1 -> C/284-285. Theorem 1.1 gives the exact finite
      counting residual for one A_{2h} point + nodes (mu = 2e, 2e-1 | 2h+1).
    NEW RESULT: 02-result.md sections 1-4.
    FIRST OPEN IMPLICATION: for a nonabelian one-bad member, (B1): no
      transitive degree-2e action with e-cycle meridians, disjoint node
      supports and |Fix rho(K^(j'))| = 1 (finite, path-independent per curve);
      universally, the R1-nofold tube model (1.1) and CLEAN-CHAIN existence
      remain unreviewed/open.
    DOWNSTREAM CONSUMER: UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (I);
      C/284-285 Theorem (4.1) with R1-nofold (1.1) (II); torsion/47 residual 1
      and PLAN section 3 "R1" lose both named templates.
    EXACT CONTROLS: local_model_enum.py mutations (drop LEDGER/NODE/GATE, wrong
      h; BRANCH inert); C/295 curve non-Z through the same pipeline; A_6 curve
      Z through both projections and both relator constructions; per-rep
      ledger on all 46 reps of degree <= 8 of the (3,8) group (0 survive; 2 with
      ledger dropped); coset limit 4,096,000 insufficient, 4*10^7 sufficient.
    RESIDUAL CLASS: one-bad heavy R1: nonabelian members with a transitive
      degree-2e action, 2e-1 | 2h+1, e-cycle meridian, node-disjoint, one
      K-fixed sheet; two-bad: no counting bound, per-curve GEN/ledger; next
      survivors: (4,7) vertical-tangent templates, higher r.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/R1-no-fixed-sheet/
      {01-target-and-bridge.md, 02-result.md, README.md, receipt.txt,
      deps_blobs.txt, local_model_enum.py, bm_curve.sage, bm_k38_direct.sage,
      k38_profile.sage, nfs_test.g, cyclic_test.g, pair_test.g, gen_test.g,
      make_receipt.sh, *_data.g}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna: (a) reconstruct Theorem 1.1 against Astra
      04b870fa (5.1)/(6.3) and Lemma 2.1; (b) replay cyclic_test.g on
      A6_data.g / A6swap_data.g / A6p_data.g and confirm the abelian consumer's
      hypotheses for the two-critical curve; (c) replay gen_test.g on
      K38n_data.g (Index 1) and audit the R1-nofold (1.1) identification of
      K_i^(3) as tube-whiskered images; (d) optionally recompute one braid
      monodromy independently.
