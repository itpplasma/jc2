# Atlas slice: research/unblock-round-20260920/ (other subdirs + torsion notes 20-48)

Base b2b8e751. Method: git log, README/status files, first ~25 lines of main
notes, grep of docs/proof-graph.yaml and docs/route-ledger.md. Torsion notes
1-19/47 and their citation in frontier-index.md were already indexed
upstream; this file covers what that pointer leaves out.

## MISSING (relevant to the live frontier, not named in PLAN.md or docs/frontier-index.md)

1. **`boundary-torsion/`** (16 notes, 20 Sep, IPWS-heavy). Its C3P theorem
   (`06-retained-peripheral-orbit-theorem.md`, reviewed IPWS in `07-luna-review-retained-peripheral-orbit.md`,
   node `UNBLOCK_20260920_RETAINED_PERIPHERAL_ORBIT_C3`) is a **load-bearing input**
   to the live T1/T2 tests: `torsion/19-universal-theorem-state.md` and
   `torsion/20-peripheral-subgroup-is-the-half-twist-centralizer.md` cite C3P
   by name and by definition ("the reviewed C3P definition"), and
   `torsion/21-t1-is-normal-generation-by-c-half-twists.md` is proved "given
   the reviewed C3P and note 20". Yet `docs/frontier-index.md`'s BASE
   PROGRAMME pointer names only `torsion/`, not the sibling `boundary-torsion/`
   where C3P actually lives — a reader following the index would miss the
   directory that supplies a cited hypothesis. PLAN.md does not mention it
   either. Fix: add `boundary-torsion/06` (C3P) as an explicit input line
   under the T1-T3 BASE PROGRAMME entry.
2. **`torsion/48-deepest-level-separation-directions.md`** (21 Sep, AUTHOR-PROOF,
   unreviewed, JC2 open). Direct continuation of note 47's residual item 4
   ("deepest special infinity"): shows the separation space `V_inf` of
   Astra's (also unreviewed) `C/infinity-separation-conductor-20260921.md`
   sits inside the note-42 deepest-level direction space `L_0`, cut by finitely
   many tail conditions. This is the most current open thread in the
   consolidated geometry-to-group coverage and is not named anywhere in
   PLAN.md or frontier-index.md (only notes 19 and 47 are cited by number).
3. **Note 47 residual items 1/3/5** (`torsion/47`, section E) — rigid heavy
   `(3,8) A_2+A_8` template, exceptional monodromy (Chebyshev/`A_4`
   quartic/`PSL(2,q)`), and union escape-level residuals (last `r-1` levels,
   non-generic position, `m>=3` components) — are only paraphrased by
   frontier-index's one line "non-ordinary members, m'>1, REDUCIBLE UNIONS
   OPEN". Anyone picking up that residual should be pointed at `torsion/47`
   section E directly rather than re-deriving the item list.

## Programme table

| programme | path(s) | dates | claims / status | stopped at | in index | relevance |
|---|---|---|---|---|---|---|
| Torsion notes 20-48 (peripheral group -> geometry-to-group coverage) | `torsion/20-48*.md`, `torsion/sage/`, `torsion/braid/` | 21 Sep | Author theorems: C3P->half-twist centralizer (20-21); universal-space machinery (Lemma S/L, 25-26); universal-group-Z theorems for cusp cells/maximal-cusp/special-infinity/unions (27-36,45); rigidity structure Thms R/P/T (38-39); trigonal/general-r templates (41,43); non-ordinary member adapter (40); deepest-level normal form (42); decomposable-p reduction (46); consolidation (47). All AUTHOR/exact-computation, **none Luna-reviewed**. | Note 47 residual list (5 open items) + note 48 (deepest level, still open) | partial — 19 & 47 named in frontier-index; 20-46,48 not individually | HIGH — direct BASE PROGRAMME of the covering-route T1-T3 attack |
| `torsion/workers-20260921/` | 29 sub-task dirs (ACQ-*, ADM-*, CHART-*, CI-03/04*, CUBIC-*, CW-*, ONE-PRIME-*, R1-*) | 21 Sep | Granular scratch experiments (cycle-bridge lemmas, no-fold refutation, two-point cycle producer refuted, etc.) feeding the note 38-48 repairs; each has its own README/receipt, author-scope. | Individually various (see each `receipt.txt`) | not indexed (correctly — fully absorbed into note 47's consolidation) | LOW standalone / already folded upstream |
| `boundary-torsion/` | `01`-`16*.md` + `check_boundary_torsion.py`, `exact-receipt.json` | 20 Sep | C1: plane boundary H1 rank (IPWS); LF: meridional-link filling obstruction, all degree (IPWS); NC: nodal-cubic all-degree torsion calc (AUTHOR); QP: quadratic-projection-sector exclusion (AUTHOR, depends on LF); CB: cyclic-braid adapter (IPWS); C3P: retained-peripheral-orbit theorem (IPWS, see MISSING #1); noncyclic-degree3, universal-marked-braid-adapter (IPWS); filled-end-sphere candidate (conditional, no source adapter); two-component torus-link subclass + all-k (IPWS); peripheral-saturation obstruction (IPWS). | Handover target ("every admissible peripheral cover violates C1-C5") NOT proved; general multi-component divisors and complements outside the excluded classes remain open (per its own README) | NOT mentioned in frontier-index.md or PLAN.md by directory name | HIGH via C3P (see MISSING #1); README's own headline claim is superseded by `torsion/03-coordinator-synthesis.md`'s rank/S^3 reformulation (route-ledger.md:5771) |
| Top-level `00`-`99*.md` (framework + 8 Luna-reviewed packet promotions) | `research/unblock-round-20260920/*.md` | 20 Sep | `00-framework.md` sets up ESC/FIB/E1-E2/K1 etc.; `02-luna-review-*` promote 8 of the 23 packets below to IPWS (escape-defect, trace-residue-bridge, passport-enumeration, cusp-filling, puncture-unit-dictionary, monodromy-generation, mu-degree-inequality [superseded, see below], affine-boundary-discrepancy, a1-fibre-rigidity, abelian-complement, b0-equilibrium-route [retired], monodromy-basic-conditions, fibre-escape-identity, integral-torsion-filter); `98-handover.md`, `99-round-report.md` close the round. | Round explicitly stopped by user request before full verification (`packets/README.md`) | Individual reviewed nodes ARE in docs/proof-graph.yaml (`UNBLOCK_20260920_*` ids) but the directory/round as such is not named in frontier-index.md | MEDIUM — these are the reviewed ancestors of concepts (ESC, escape identity, abelian-complement theorem) now used implicitly downstream; `UNBLOCK_20260920_MU_DEGREE_INEQUALITY` is a weaker predecessor of the newer `R/degree-realizability/` node (G) already in frontier-index and can be treated as superseded |
| `ideas/`, `packets/`, `verifier-reports/` | `ideas-INV-*`, `screen-INV-*`, `P-<key>-*.py/.md` (23 packets: S01-S12 + 11 surviving INV ideas), `V-*` (4 Opus adversarial verdicts) | 20 Sep | Raw pre-promotion layer: idea -> hostile screen -> executed packet -> (for 4 of them) Opus verdict -> (for 8 of them, see row above) Luna review/graph node. `packets/README.md` gives the full per-packet verdict table (PROVED-HERE/EXACT-COMPUTATION/PARTIAL/CONJECTURE/REFUTED). | 15 of 23 packets remain unverified author-only; `INV-D-construction-8` explicitly REFUTED as a route (Nousiainen 1981 priority) | Superseded/subsumed by the top-level `02-luna-review-*` promotions; correctly not indexed separately | LOW standalone — this is scaffolding for the row above, not new live mathematics |

## Notes

- `docs/route-ledger.md` (lines ~5200-5800) already carries a detailed
  retirement/consolidation narrative for boundary-torsion and the top-level
  packets; frontier-index.md is the gap, not proof-graph.yaml or the ledger.
- No git writes were made; this file is the only output.
