# CI-04 review-repair note

Date: 21 September 2026. This note records implementation only; it does not
promote the packet or edit any registry.

## Review inputs and reconciliation

The Luna review in `review-luna-20260921/review.md` accepted repairs for the
component correspondence in Theorem E, bounded Riemann extension, sequential
properness and Stein-factor/Zariski-main-theorem step, the generic local-order
scope, the full Chau branch hypothesis in Lemma C, the minimal-`P` adapter,
the local-disc scope of (E.4), and the all-`b,m` proof of Proposition D(iv).

The independent Fable review at commit `f208c637` is stronger on E.2's scope
and therefore controls the reconciliation. The retained E.2 statement is:

* `E` meets one reduced adjacent component and is a leaf in the minimal
  `P`-model;
* if `j >= 0` counts the node blow-ups after `E`'s creation, then
  `lambda_{E'} = -(j+1)n_E - 1` and
  `n_{E'} = (j+1)n_E + rho_{E'} >= n_E`;
* equality of pole orders, `E^2 = -1`, and nonresonance are not claimed
  without an additional reduced-node hypothesis.

This deliberately retracts the stronger local-Luna wording
`n_{E'} = n_E` and `rho_{E'} = 0` in general. The residual uses only
`n_{E'} >= n_E`.

## Implemented repairs

`02-result.md` now contains:

1. a path-avoidance lemma for a closed analytic curve in a connected complex
   surface, identifying each component of `U` with one covering component;
2. bounded Riemann extension of `w = Q^{-1/n_i}`, including the identity
   `1/psi = w^{n_i}` and its zero set;
3. a sequential compactness proof of properness for `rho`, followed by the
   finite-birational Stein factor and analytic Zariski main theorem argument;
4. generic-versus-exceptional local order language in (A.4);
5. an explicit invocation of the full transported `CHAU04-C2` relation in
   the converse direction of Lemma C;
6. the minimal-`P` contraction/leaf adapter and the weaker E.2 order formula;
7. the finite-disc scope and non-global limitation of (E.4);
8. the identity
   `S(zeta) = zeta int_0^1 (1-u^b)^(m-1) du != 0` for every `b,m >= 2`,
   making Proposition D(iv) unconditional for that family; and
9. narrowed P-only and residual R1--R4 language, including the conditional
   genus clause and the source-faithful status of R4.

No change was made to `PLAN.md`, `docs/proof-graph.yaml`,
`docs/route-ledger.md`, the review files, or unrelated worktree edits.

## Validation

The existing packet checks and the independent repair mutation were run after
the edits.

* `python3 -B .../check_local_orders.py`: 53 PASS, 0 FAIL, exit 0.
* `python3 -B .../check_graph_ledger.py`: 12 PASS, 0 FAIL, exit 0.
* `python3 -B .../check_controls.py`: 35 PASS, 0 FAIL, exit 0.
* `python3 -B .../review_fable_theorem_E_check_20260921.py`: 57 PASS,
  0 FAIL, exit 0. This includes the hostile E.2 mutation
  `(x+y^2, y+(x+y^2)^2)`, the etale/D2 boundary controls, and exact
  `S(zeta)` checks for `2 <= b <= 6`, `2 <= m <= 5`.
* `python3 /Users/ert/code/prompts/scripts/check-headings.py` on this note,
  `README.md`, and `02-result.md`: PASS.

The three packet scripts retain their original SHA-256 values; no verifier was
edited. The independent mutation confirms why the weaker E.2 inequality is
required and why Proposition D(iv) is valid for the full stated family.

The repository gate was also run as `python3 scripts/gate.py` without
`--freeze`; it exited 1 only because the shared repository's drift check
reported unrelated missing files and unreviewed AUTHOR-PROOF nodes. The gate
did not freeze or promote this packet. Its checker runs refreshed ten
unrelated receipt JSON files in the shared worktree; those files were left
untouched under the shared-checkout policy. Lean was not run.
