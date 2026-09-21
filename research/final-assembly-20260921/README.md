# final-assembly-20260921 (PLAN lane 5)

Author: Fable/Claude lane-5 agent (PLAN "Fable handoff: lanes 5-7").
Date: 2026-09-21. Research HEAD when started:
`a785a0c69bd8d3961820d587183dfcd6e1d677bc` (working tree carried uncommitted
Codex edits to `PLAN.md`, blob `8fe4cf33ce53696dfa1f19f7531a39c299487a75`, and
`docs/proof-graph.yaml`, blob `ed2a465ed0a8db26e27be0194225981aa43b38b3`;
those working-tree versions were read). Nothing in this directory is
promoted; no authoritative file was edited; no commit was made.

Files:

* `01-coverage-tree.md`: explicit case tree for the complete reduced
  nonproper divisor `D` of a Keller map with `mu>1`; every leaf is matched to
  a reviewed node at its quoted scope or marked RED with its owner (A, B, C);
  exhaustiveness gaps G0 (A1-normalization interface node), G1 (C/290 member
  transfer vs multibranch profiles), G2 (standalone id of the `pi_1=Z`
  consumer); leaf table at the end.
* `02-multibranch-consumer.md`: author theorem (aligned-core budget) extending
  C/284--285, C/287 (3) and C/300 to selected intrinsic multibranch points:
  one aligned branch per component per selected point is free, each other
  branch costs `e_i`, payable only by unselected defect slack. First bad
  bridge for a cost-free selection: the branch-comparison holonomy.
  `check_aligned_core_budget.py`: finite-set replay of inequality (3.1) with
  a mutation control (counting only; output recorded in `02` section 5 and
  `04`).
* `03-conditional-assembly.md`: hypotheses H_A, H_B, H_C as exact
  statements; conditional theorem `(Keller, mu>1) + reviewed nodes + H_A +
  H_B + H_C => contradiction`; suffix through `DEGREE_ONE_FOUR_IDENTITIES`
  (CONDITIONAL-REVIEWED-CANDIDATE); status table; RED list; gaps found.
* `04-integration-proposal.yaml`: proposed records `FA_20260921_COVERAGE_TREE`,
  `FA_20260921_MULTIBRANCH_CONSUMER`, `FA_20260921_CONDITIONAL_ASSEMBLY`
  (status AUTHOR-PROOF) for Codex integration after fresh review.
* `05-keller-to-divisor-interface.md` (added later on 21 September by the
  lane-5 coordinator): author packet closing gap G0 at author level (Keller,
  `mu>1` => nonempty nonproper curve with A1-normalized components of one
  common coprime type `(d,e)` and one point at infinity; Lemmas 1--4 with the
  Chau frame bookkeeping; Jelonek 1993 Theorem 15 and Chau 2004 Theorem 1 read
  at theorem level in the local PDFs), and recording that gap G2 is closed by
  citation of `UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM`.

Dependency blobs read (git hash-object at the time of reading):
C/284 `5b6ef6cfd829196cf6b0be27109cab67eb2967c1`, C/285
`3a7fc90f2db6bde6ed054361d7d7de2bfe991e02`, C/267
`721a66a19e4136996b14c0d12f7315cc60c3e074`, C/263
`a3dc20882c381eb874cc9de830015c14787290fa`, C/287
`0cdd83ccdd375743d361b5ec4d14ff4182b9513d`, C/288
`db6f86eafde5aef79f1e3ad05f3a415339578f3e`, C/292
`e02df786190d897e5906609113822c9fb9f617cc`, forest note
`28381e280df342cbd66c8d8d96e10e89ce57b405`, C/300
`5fe30b6d28aedef256e9fe74fa76fbdbf31cbe6a`, C/299
`24c463620b20a35b297c4cc26b86df91350c8a13`, C/126
`ee7313cd1d7a4da094d91d0278128519ec0edad7`, C/202
`e6c763738a67c59bb47d75887cf32fa24b9e2dea`, C/290
`3d82be650c61b140a878b2fa974f5f14572ba66b`, C/276
`84ff0181b462de9ca73df53f4730d7b6bcc0305c`, C/274
`7871c62607bd70df74821a8112b975f3a5f467fc`, r15/06
`3b67bb290dd18fa89ceb018ae8b2e1aaf57ce802`, literature registry
`ca805239bd2022dd6fdfc79ffd4a05fe2d38414e`, one-fibre unions (Astra, author)
`b093a98f71a48383c9c7443a3185fceaa947bc6b`. Other records were read through
`scripts/proof_context.py` and targeted `sed`/`grep` of the review files
named in the texts; no whole-file dumps.

Non-claims: no proof of JC2; no closure of any RED leaf; no review of any
author packet (including the Astra unions note, which lane 7 reviews
separately); no execution claims beyond the recorded checker run; no
literature read beyond the registry entries quoted. Torsion notes 38--39 are
cited only for their definitions, at author level.

Related concurrent packet (different author): Astra's
`research/frontier-prompts-20260921/COVERAGE-ASSEMBLY/branch-normal-41532917-astra/`
(source-side proof that every component of the complete nonproper divisor is
A1-normalized, proposed node `C_20260921_ACTUAL_COMPONENT_NORMALIZATION_A1`,
which repairs G0 without Chau's frame; and a branch-normal common-sheet
theorem `C_20260921_BRANCH_NORMAL_COMMON_SHEET` generalizing `02`). The two
G0 proofs are independent routes to the same interface statement; a
cross-model review of Astra's packet is in
`cross-model-review-astra-coverage-assembly-fable-20260921.md` when present.
