# Citation check of docs/b16-proof/b16-proof.md (14 September 2026)

Mechanical check of file paths, graph node ids/status, quoted note text,
and checker citations against `docs/proof-graph.yaml`,
`scripts/frozen-checks.yaml`, and `research/general-pq-carry-20260911/`.

## 1. File paths named in the document

| Path | Result |
|---|---|
| `docs/proof-graph.yaml` | OK |
| `scripts/frozen-checks.yaml` | OK |
| `research/general-pq-carry-20260911/` (dir) | OK |
| `docs/audits/b16-two-route-audit-20260914.md` | OK |
| `PLAN.md` | OK |
| All 25 individual note files cited (`bridge-lemma-b-greater-than-20.md`, `ggv-literal-chart-corner-theorem.md`, `ggv-family-literal-chart-opus-20260914.md`, `squarefree-cubic-leading-data-d4.md`, `h4-uniform-descent-support-opus-20260914.md`, `type-one-pole-exclusion-moving-chart.md`, `chart-polygon-consequences.md`, `uniform-chart-reduction-and-n5-witness.md`, `h2i-rcollapse-family-opus-20260914.md`, `h2i-rcollapse-family-astra-20260914.md`, `u2-universal-pole-lemma-gpt-6-astra-pro-20260914.md`, `s-coordinate-reduction.md`, `finite-moment-coordinates-all-m.md`, `h2ii-general-m-endgame-opus-20260914.md`, `h2ii-family-equality-endgame-opus-20260914.md`, `m3-weighted-collapse-and-pole-endgame.md`, `h2ii-family-uniform-fable-20260914.md`, `h2ii-family-resj-astra-20260914.md`, `h2ii-family-res-certificates-sonnet-20260914.md`, `ggv-b16-ode-opus-20260914.md`, `r3-resj-uniform-astra-20260914.md`, `ggv-ode-all-d-astra-20260914.md`, `u4-ode-dense-termination-astra-20260914.md`, `r3-resj-uniform-astra-c1-20260914.md`, `all-polar-window-and-effective-root.md`) | OK (25/25 exist under `research/general-pq-carry-20260911/`) |
| `research/h2ii-family/certificates/{res4.ms,res5.ms,res4_msolve_gb.txt,res5_msolve_gb.txt}` (implied by section 7 item 1) | OK |
| `itpplasma/jc2-formal` / `B16/README.md` / Lean modules | Not checked (explicitly a different, external repository; out of scope for this worktree) |

Result: **25/25 local file citations OK**, 0 MISSING.

## 2. Graph node ids and status/review

| Node id cited | Exists | Status quoted in doc | Actual `status:` | Review/boundary text quoted | Match |
|---|---|---|---|---|---|
| `direct-h2ii-resj-ggv-dictionary` | OK | PROVED-HERE-scoped-independent-review | PROVED-HERE-scoped-independent-review | "under (Piv_j) (reviewed on main), r-collapse and the audited chart inputs for the chart implication" | OK |
| `direct-s-coordinate-reduction` | OK | PROVED-HERE-scoped | PROVED-HERE-scoped | "controller derivation with checker (15 blocks, symbolic D_j)" | OK |
| `direct-ggv-ode-all-d-support-and-germs` | OK | PROVED-HERE-scoped-independent-review | PROVED-HERE-scoped-independent-review | quoted result summary | OK |
| `direct-ggv-ode-dense-middle-block` | OK | PROVED-HERE-scoped-independent-review, "as an OPEN-status record" | PROVED-HERE-scoped-independent-review, review says "PASS ... as an OPEN-status record" | OK | OK |
| `direct-resj-route-b-separated-sector-exclusion` | OK | PROVED-HERE-scoped-independent-review | PROVED-HERE-scoped-independent-review | "CONDITIONAL-PASS ... under the reviewed GGV inputs" (doc elides the parenthetical list) | OK |
| `direct-h2ii-family-equality-endgame` | OK | PROVED-HERE-scoped-independent-review | PROVED-HERE-scoped-independent-review | Section 7 item 3 quoted the boundary as "(Piv_j) and (Res_j) for all j are unsupported" | **MISMATCH (fixed)** — actual boundary says "(Piv_j) is proved for every j ... and (Res_j) for all j is OPEN"; the quoted phrase does not occur anywhere in `docs/proof-graph.yaml` |
| `direct-h2ii-family-pivots-uniform` | OK | PROVED-HERE-scoped-independent-review; "(Piv_j) PROVED HERE for every j >= 2" | PROVED-HERE-scoped-independent-review; result records (Piv_j) holds for every j>=2 | OK | OK |
| `t9-family-residue-constraints-j4-j5` | OK | EXACT-COMPUTATION-SELF-AUDIT; "Nullstellensatz cofactors ... PENDING"; "not an independent certificate under the repository standard" | EXACT-COMPUTATION-SELF-AUDIT; same boundary text verbatim | OK | OK |
| `direct-bridge-lemma-b-greater-than-20`, `direct-ggv-literal-chart-corner-theorem`, `direct-ggv-family-literal-chart`, `direct-h4-descent-ring-adapted-chart`, `direct-type-one-pole-exclusion`, `direct-all-polar-effective-root`, `direct-unrestricted-active-gcd-obstruction`, `direct-chart-polygon-consequences` (section 1.1 evidence block) | all OK | statuses/review fragments as quoted | all match `docs/proof-graph.yaml` verbatim | OK | OK |

Result: **12/13 node/status citations OK, 1 MISMATCH (fixed in b16-proof.md)**.

## 3. Quoted statements checked against notes (representative, not exhaustive — see note below)

| Quoted fragment | Attributed to | Result |
|---|---|---|
| "for m>=3, F=s^m + ...", "I_1'=b, I_2'=a, I_j'=0 ...", "If M is a cubic, this forces a triple root ...", "This implication is now proved for ALL m ..." | `finite-moment-coordinates-all-m.md` §§2-3 | OK, verbatim, correct sections |
| "a = -kappa/M^2 = -kappa v^-6, b = ...", "I_2 = kappa/(5 v^5) + const, so ord(I_2) = 5 ...", "Not all of I_1^loc, ..., I_(m-1)^loc vanish", "for every tied index d_i = (m-i) lambda = ord(D_i) is an integer ...", Theorem 6.2 block quote, set R definition, Remark (GGV) | `h2ii-general-m-endgame-opus-20260914.md` §§3,4,6 | OK, verbatim/exact, correct sections |
| Definition ((Res_j)) block quote, Theorem 4.3 | `h2ii-family-equality-endgame-opus-20260914.md` §4 | OK, verbatim |
| "every D_i lies in C[1/v]" (Lemma 2.1) | `h2ii-family-equality-endgame-opus-20260914.md` §2 | **MISMATCH (fixed)** — note's Lemma 2.1 reads "every D_i lies in C[v^-1]", not "C[1/v]" |
| "Dropping the lower modes would therefore prove the claim in one line; they cannot be dropped" | same note, Lemma 3.3 area | OK (paraphrase of the sentence at line 183; substance matches) |
| TERMINAL CLAIM block, "(Res_j) at both leading roots <=> (C_(j+1))" (14), "has a polynomial converse, so its coefficient rigidity does not conceal a smaller family of ODE solutions" | `h2ii-family-resj-astra-20260914.md` | OK, verbatim |
| Theorem (literal-chart corner theorem) block quote, "all thirteen squarefree leading strata ... excluded" | `ggv-literal-chart-corner-theorem.md` | OK, verbatim |
| Theorem 3 generator set "at d=4 exactly C[r, rw+c, w(c+rw), w^2(c+rw)]" | `h4-uniform-descent-support-opus-20260914.md` §4 | OK (constructed from the general Theorem 3 formula plus the stated d=4 specialization "g_0=r, g_1=rw+c, g_2=w(c+rw), g_3=w^2(c+rw)"; not a single verbatim run but faithful) |
| Corollary 5 "If v_0(R)>=0 ... then F,G in C[r,w] ..." | same note | OK, verbatim |
| "Complete author proof" / "Under the actual Type I hypotheses in the packet, with arbitrary even p,q and actual active g=2, the coefficient a in the full effective root is zero" | `type-one-pole-exclusion-moving-chart.md` | OK |
| "the same statement" (Route A/Route B identification) | graph `result:` of `direct-h2ii-resj-ggv-dictionary` | OK, verbatim |
| "NOT just mu0=0" | `r3-resj-uniform-astra-20260914.md` | OK, verbatim |
| "the Nullstellensatz cofactors ... PENDING", "not an independent certificate under the repository standard" | graph `boundary:` of `t9-family-residue-constraints-j4-j5` | OK, verbatim |
| "R_e=0 (2j+2<=e<=4j)", "V(R_(2j+2), .., R_(4j))" | `h2ii-family-uniform-fable-20260914.md` §5 | OK |
| "All R_e vanish iff E=0" | `h2ii-family-resj-astra-20260914.md` (Corollary) | OK, verbatim |
| GGV dichotomy paraphrase, "Non-invertible cannot be omitted" example (P=x+y^16, Q=y+P^2, gcd=16) | `docs/audits/b16-two-route-audit-20260914.md` §1 | OK (not inside quote marks; content matches the audit's "degrees 16, 32, and degree gcd 16") |
| "a weighted support-semigroup condition necessary for any polynomial solution ...; formal solutions at the origin with mu0 != 0 for every d ..." | `ggv-ode-all-d-astra-20260914.md` | OK (condensed with "..."; matches Lemma 1 "necessary support", S(q) semigroup, and Lemma 3 origin germs with mu0!=0) |
| "the all-degree exclusion reduces to one statement: the middle residual R of the note's (3) is nonzero whenever b c != 0, uniformly in d, on the full high-row/initial-condition matching locus" | `u4-ode-dense-termination-astra-20260914.md` | OK, matches the note's stated FIRST GAP |

Many further short quotes (status-line fragments, PLAN section 1/2 paraphrases, evidence-class glosses) were spot-checked and matched; a small number of long block-summary sentences that mix ellipses across several source sentences were judged acceptable summaries rather than checked as literal strings, per the task's own note that quotes are "quoted from the notes and cited" but the document explicitly paraphrases discrepancy narrative in section 7.

## 4. Checker citations vs `scripts/frozen-checks.yaml`

All 29 distinct checker script names cited in the document (`check_bridge_lemma_b_gt_20.py`, `check_ggv_literal_chart_corner.py`, `check_ggv-b16-translation-and-ode.py`, `check_ggv_family_literal_chart_opus.py`, `check_h4_uniform_descent_support_opus.py`, `check_h4_uniform_descent_support.py`, `check_general_effective_root.py`, `check_type_one_pole_exclusion.py`, `check_chart_polygon_consequences.py`, `check_uniform_chart_reduction.py`, `controller-uniform/check_s_coordinate_reduction.py`, `check_h2i_rcollapse_family_opus.py`, `check_h2i_rcollapse_family_astra.py`, `check_u2_universal_pole_lemma.py`, `check_finite_moment_coordinates.py`, `controller-uniform/review-m3-opus/review_oracle.py`, `check_h2ii_general_m_endgame_opus.py`, `check_h2ii_general_m_endgame.py`, `check_h2ii_family_equality_endgame_opus.py`, `check_h2ii_family_resj_astra.py`, `check_h2ii_family_uniform_fable.py`, `check_h2ii_family_res_certificates.py`, `check_ggv_b16_ode_opus.py`, `check_ggv_ode_all_d.py`, `check_r3_resj_uniform_astra.py`, `check_u4_ode_dense_termination.py`, `check_r3_resj_uniform_astra_c1.py`, `oracle_r3_resj_uniform_astra_b_opus.py`, `check_ggv_b16_ode_certificates.py`) were found in `scripts/frozen-checks.yaml`, each attached to a node entry with `result: PASS`.

Result: **29/29 OK**, 0 MISSING, 0 with a non-PASS result.

## Summary

- File paths: 25/25 (+5 supporting) OK.
- Graph node ids/status: 12/13 OK, 1 MISMATCH.
- Checker citations: 29/29 OK, all PASS.
- Quoted note text: broadly OK on the sampled/checked set; 1 MISMATCH (a
  single-character notation difference, `C[1/v]` vs `C[v^-1]`).

Two mechanical errors were found and corrected directly in `b16-proof.md`:

1. Line ~430: quoted Lemma 2.1 text corrected from `"every D_i lies in
   C[1/v]"` to `"every D_i lies in C[v^-1]"` to match
   `h2ii-family-equality-endgame-opus-20260914.md` verbatim.
2. Section 7, item 3: the claim that the graph node
   `direct-h2ii-family-equality-endgame` "still says '(Piv_j) and (Res_j)
   for all j are unsupported'" does not match the node's current
   `boundary:` field, which already records "(Piv_j) is proved for every j
   ... and (Res_j) for all j is OPEN" — i.e. this discrepancy is already
   resolved in the graph and the item was stale. Reworded to state the
   current (matching) boundary text instead of the stale, incorrect quote.

No mathematics was rewritten; both fixes are wording/quote corrections only.
