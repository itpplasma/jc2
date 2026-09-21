# RED-overlap-credit (BP21-04, H_C cycle lane) — provenance and handoff

Fable/Claude frontier worker, 21 September 2026. Scratch evidence and
author-level statements only; nothing here is reviewed or promoted.

## Provenance

Live main at start `33a8902282dc00f423fcc29098fcdb0e02bf5510`; refreshed
before the mathematics to `834f1b8d65b724958dbf5e7f7c1b2f77d891afd7`
(merge of `fa17f8cb` UNION-CORE ramification core, `9edaecca` T123 polar
tail, `77102108` BP21-01 review; none touches this target). Consumed
dependencies, by blob id at `834f1b8d`:

    b6e9c782  research/big-picture-20260921/BP21-ea118a91/meridian-support-and-defect.md (BP21-04, section 7)
    1ec515ff  research/unblock-round-20260920/torsion/workers-20260921/RED-two-point-cycle/02-result.md (W3)
    20a72ca3  research/unblock-round-20260920/torsion/workers-20260921/RED-cycle-bridge-X/02-result.md (W4)
    c4576e15  research/unblock-round-20260920/torsion/workers-20260921/RED-cycle-linking/02-result.md (W5/W6b)
    0cdd83cc  research/frontier-global-20260920/C/287-intersecting-union-source-core-budget.md (sections 2-4)
    28381e28  research/frontier-global-20260920/C/forest-local-core-source-euler-20260921.md (sections 3-5)
    5fe30b6d  research/frontier-global-20260920/C/300-luna-review-forest-local-core-source-euler.md
    24c46362  research/frontier-global-20260920/C/299-luna-review-immersed-source-extension.md (Delta = 0 immersed)
    91c6eb73  docs/literature-statements.yaml (CHAU07-LINECOMP, CHAU99-THMC)

Also read: `docs/target.md`, `docs/agent/worker-preamble.md`,
`docs/agent/research-workflow.md` sections 2-4, 7, `PLAN.md` 1-120,
`research/final-assembly-20260921/cross-model-review-union-budget-chain-fable-20260921.md`
section 4 (P1-P4), `docs/proof-graph.yaml` nodes `R19_EULER_ARITHMETIC`,
`UNBLOCK_20260920_*`.

## Files

    01-target-and-bridge.md      EXACT TARGET, FIRST UNSUPPORTED BRIDGE, contract
    02-result.md                 Theorem 1 (identity), Theorem 2 (leak = component
                                 incidence), Prop. 3 (etale intersections; where the
                                 Jacobian enters), Lemma 4 (capacity + LINECOMP residual
                                 sharpening), Prop. 5 (generic-line count, evidence),
                                 SCOPE/CONSUMER/CONTROLS/RESIDUAL/NON-CLAIMS, first open
                                 implication
    check_overlap_identity.py    exact finite replay of Theorem 1 + controls
    check_residual_profiles.py   residual profiles per mu after purity, Theorem S, Lemma 4
    check_generic_line_count.py  sympy replay of Prop. 5 with ramification correction
    receipt.txt                  commands, environment, outputs, file digests

## Handoff

    LIVE SHA: 834f1b8d65b724958dbf5e7f7c1b2f77d891afd7 (start 33a89022)
    TARGET: overlap credit from actual source intersections for cycles (BP21-04):
      exact identity Ovl = sum(c_i-1)e_i + Ovl_Phi - L with per-closing-edge leak,
      geometric form of the leak, and the Keller input bounding it.
    STATUS: identity proved (AUTHOR-PROOF, exact replay); leak bound NOT proved;
      residual sharpened by Lemma 4; W5's mu=5 residual profiles excluded.
    NEW RESULT: (1) Theorem 1: |cap A_y| = 1 + r + e_0 + Ovl_Phi - L for every incidence
      graph (e_0 = C/287 (1) nonincident credit), closing edges charged l_iy <= e_i instead of e_i (consumer C/287 (3),
      C/300 (F)); (2) Theorem 2: for immersed two-component D, L = 1 - [all selected
      source points on the retained component Gamma(p_1)], so T = T_Gamma has zero
      leak; (3) Prop. 3: distinct components of F^{-1}(C_i) meet only at source
      points over intrinsic multibranch points (Controls I/II violate exactly this:
      A.B = 2 over smooth C_1); (4) Lemma 4: 2e_i <= mu for every immersed component
      (capacity + CHAU07-LINECOMP), so {e_1,e_2} balanced, N_i >= 1, n_z = mu - 2e_i;
      the ((1),(2,1)) and ((2,1),(1)) profiles at mu=5 are excluded; smallest
      residual mu=6 ((2,1),(1,1)); (5) Prop. 5 (evidence, novelty unverified):
      2g + n_inf = 2 - mu + sum_i N_i (e_i - m_i) for F^{-1}(generic line), hence
      sum_i N_i(e_i - m_i) >= mu - 1 in every direction.
    FIRST OPEN IMPLICATION: for mu=6, ((2,1),(1,1)) immersed nodal two-node
      sources, with Gamma_1 smooth and pairwise-disjoint components (n_z = 0):
      Gamma(p_1) contains p_2 or Gamma'(p_1) contains p_2 (02-result.md section 7).
    DOWNSTREAM CONSUMER: C/287-288 (3), C/300 (F) with closing edges charged l_iy;
      then P3 joint generation and C/273-274. Lemma 4 feeds the cycle-lane residual
      (W5 section 5) and BP21-04.
    EXACT CONTROLS: Control I/II (L = 1, Prop. 3(ii) fails), #14/#15 (ledger fails,
      ledger-free identity holds), C/300 S5 datum (L = 1), ledger mutation, non-tube
      connector (separation void), H_k = (x, x y^k - y) for Prop. 5 (branch term = k),
      (x, xy) and (x, y + x^2).
    RESIDUAL CLASS: immersed nodal D = C_1 u C_2, mu >= 6, {e_1,e_2} =
      {floor((mu-1)/2), ceil((mu-1)/2)}, N_i >= 1 intrinsic nodes with n_z = mu-2e_i,
      1 in Sigma(a^(1)) and 1 in Sigma(a^(2)), not all indices one,
      sum_i N_i^dir (e_i - m_i) >= mu-1 in every direction, both X_i^E failing
      with S_2 - S_1 = 1 = S'_2 - S'_1. Counts per mu = 6..10: 2, 3, 10, 8, 34.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/RED-overlap-credit/
      {01-target-and-bridge.md, 02-result.md, README.md, receipt.txt,
       check_overlap_identity.py, check_residual_profiles.py, check_generic_line_count.py}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of (i) Theorem 1 (c)-(d) and the closing-edge
      transport hypothesis, (ii) Lemma 4's use of CHAU07-LINECOMP at the immersed
      scope and of C/287 section 2 capacity, (iii) Prop. 5's primitivity and
      Kummer-place steps and its novelty against Chau 1999 sections 4-5; do not
      promote Prop. 5 without the novelty check.
