# Dig: existing docs/*.md machinery that could bite the current open cells

Skim of all top-level `docs/*.md` theory files (first ~40 lines each, deeper on
hits) against row 8c, R6, R7, R4 f=2, and the five proposed mechanisms
(Hodge/VMHS/Gauss-Manin; valuative tree/log discrepancy; flat connection/Fuchs;
mod-p/Frobenius; symplectic/Floer/Stein). One line per find.

## Top finds

1. R5(ii)/R6/R7 shared mechanism | Stein-filling + Ozsvath-Szabo lens-space contradiction just CLOSED R5(ii) (one/mixed/all-singular H>=2); BP24 explicitly names this as the mechanism to push next | reviewed (R5(ii)) / recommended-next | docs/frontier-index.md (R5 lines); docs/strategy-review-20260921-bp24.md §1,§3 | R6/R7 "special/reducible ends" are the stated next target of the SAME Stein/Chern machine.
2. Mechanism (1)/(3) Gauss-Manin/Fuchs | Full local pole-space theorem for the Keller Brieskorn/Gauss-Manin module via Deligne lattice; exact residue matrix A_a controls finiteness; gap is A_a=0 unproved | AUTHOR-PROOF, gap open | docs/keller-gauss-manin-poles.md §"exact local pole space","unresolved implication" | R6 cable-end / R7 chain monodromy T_a=exp(-2pi i A) is literally this residue matrix; a partial vanishing result could shrink a live cell.
3. Mechanism (2) valuative tree/discrepancy | Exact resolved-map canonical/discrepancy identity R_q=K_W-3p*H_s+3q*H_t with explicit blowup recurrence (F3)-(F4), i.e. a ready-made log-discrepancy tree on the ACTUAL Keller resolution | PROVED HERE (self-audit) | docs/plane-boundary-and-fibers.md §4,§5 | Already the tool for boundary coefficients a_E; a skewness/centre argument on it could attack row 8c/R6 boundary strata directly instead of building a new valuative-tree apparatus.
4. R6 cable ends | Jennifer Hom bordered-HF: tau of a cable depends on companion's tau AND epsilon, not just p,q; epsilon propagation matters for iteration; flagged as needed but NOT yet supplied (missing oriented cable sequence/framing) | catalogued, unapplied | docs/strategy-review-20260921-bp24.md §6 (L2) | Directly the open R6 "cable ends gcd(m',j)>1" / "depth>=2" shape; the missing input is named exactly.
5. R6/row8c boundary ramification | Theorem QS: every boundary component is a smooth affine line even through singular points of X; singular-point analytic pair is a cyclic quotient with exact character q=-e mod n | AUTHOR-PROOF, foundational, in active use | docs/ramification-controls-normalization-singularities.md §1 | Supplies the exact local model for R6 special-infinity/cable-end quotient points and row 8c marked nodal o=3 attachment.
6. R6(a')/row 8c equality case | Zero-correction theorem: ell=e*k forces a SMOOTH cyclic germ on the boundary (extends Orevkov Lemma 5.2 from ell=e to ell=e*k) | PROVED HERE | docs/zero-correction-cyclic-germs.md §1 | Matches the R6(a') I=2 (4,6) mu=9 ledger-survivor shape and row8c AM-stuck equality cases; a numerics check could close a smallest instance.
7. R6(b)/R4 f=2 corner mechanism | Symplectic chart u=xy^2, v=1/y (Jacobian constant) already set up with the s-coordinate reduction generalized to a Laurent ring, isolating a genuine polar end v=0 | mechanism stated, nothing proved (H5) | docs/hard-blockers-20260914.md §5 (H5) | This is exactly the generic-infinity/Laurent shape named in R6(b)(iii) and R4 f=2; the chart already exists, only the m-1 equations remain.
8. R7(i) shared-end leading forms | Weighted-initial-form lemma: every polynomial coordinate of C[u,v] has pure-power weighted initial form for coprime weights d,e (RNS-survivor identification g=u+v) | PROVED HERE | docs/target-coordinate-minimum.md §"weighted initial forms" | Row 8c (N)/(1,9) and R7(i) "distinct vs equal leading forms" hinge on exactly this kind of weighted-initial-form control.
9. Mechanism (4) Frobenius caution | Characteristic-p momentum-frame/Weyl-PBW argument gives a division-index bridge but does NOT force mu=1; explicitly a partial, already-exhausted mechanism | tried, insufficient (bridge only) | docs/obstructions.md §(characteristic p center) | Warns any new mod-p attempt on R6(c)/R7 chains that this exact bridge already exists and stalls; a new attempt must add source-global info, not repeat it.
10. Mechanism (4)/(3) caution, D-modules | Zhang's characteristic-p unique-extension theorem does NOT hold in characteristic zero (multiple extensions there); holonomicity/finite length alone gives neither simplicity nor an inverse | QUOTED-CHECKED, negative for naive transfer | docs/literature.md (Zhang entry); docs/strategy-review-20260921-bp24.md §6 (L9) | Any Gauss-Manin/D-module (mechanism 1/3) or Frobenius-transfer (mechanism 4) argument must not silently import the char-p uniqueness this file explicitly forbids.

## Other relevant finds

11. Mechanism (5) named bank | `EN-01–12: actual ends/fillings` is an existing idea bank specifically for cable/Stein-filling end mechanisms | catalogued, some P2/P3 | docs/unorthodox-ideas.md §"Two separate banks", §"Scope filters" | Check EN-01..12 before re-deriving a Stein-end argument for R6/R7 cable/shared ends from scratch.
12. Mechanism (5) Stein/knot-trace tool | Mark-Piccirillo-Vafaee Stein-framing/tau inequality: canonical Stein map supplies nonvanishing knot-trace Spin-c class | QUOTED-CHECKED (literature) | docs/literature.md (Mark-Piccirillo-Vafaee entry); docs/strategy-review-20260921-bp24.md §6 (L1) | Same family as the R5(ii)-closing lens-space argument; a candidate trace inequality for R6/R7 shared-end fillings.
13. R6(a')/row8c budget tool | Theorem SR: e_j=2 forces E_j smooth=A^1, f_j=1, and a replicated per-branch budget ell_j=m(t)+1 | PROVED HERE, in active use | docs/simple-ramification-and-replicated-budget.md §1 | Matches R6(a') smallest I=2 (4,6) e=4 special-infinity computation; already the source of the "mu=9 ledger" numbers in coverage refresh §3.
14. Row 8c/R6 finite-algebra frame | Conductor-companion theorem: exact companion divisor C=div(d(P,Q))-sum e_j E_j on the same normalization, with T_F a finite Frobenius C-algebra | PROVED HERE | docs/conductor-companion-intersection.md §1, §"Frobenius" | A residue/trace bookkeeping frame already built on the exact carrier row8c/R6 attacks use; could supply the missing shared-end trace identity for R7(i).
15. Mechanism (1)/(3) adjacent | Coupled target-shear modules: flat one-parameter family with two commuting connection operators, but generic affine b_1 grows with shear degree, so the family is NOT finite over its base near parameter zero if mu>1 | AUTHOR-PROOF | docs/coupled-shear-rank.md (abstract, §"same normalization") | A ready Gauss-Manin-flavored rank-drop computation; could be redone at an R6/R7 shared-end shear instead of a generic target shear.
16. Mechanism (5) global obstruction, general | Corollary: no constant linear canonical coordinate change on ambient symplectic C^4 turns the whole graph of F into the graph of d(polynomial); concerns global generating-function graphs only | PROVED HERE, narrow scope | docs/paper-producer-obstructions.md §2 | Background symplectic-graph obstruction; not ends-specific but same mechanism family as (5), could seed an R7 sole-active symplectic argument.
17. Mechanism (4) monodromy-group tool | Corollary AF: sheet-permutation action cannot be Frobenius-type (AGL_d(F_p)-transitive) for mu>2; excludes such actions outright by orbit-support counting | PROVED HERE, in active use | docs/uniform-small-support-monodromy.md §"Corollary AF" | Could bear on R7 mu=6 H=S_3 datum / equal-kappa monodromy-group classification, though S_3 itself is not Frobenius-excluded by this corollary (check applicability first).
18. R6/row8c local frame, general | Theorem BUDGET / Theorem UR: unramified boundary components contribute exactly 1 to mu-1; all exceptional positive b_j(t) sit on RAMIFIED components only | PROVED HERE, foundational | docs/normalization-boundary-budget.md §1; docs/unramified-boundary-refinement.md §"Theorem UR" | Narrows any new row8c/R6 search to ramified components only, cutting the search space for j>=3 / general row-8c cells.

## Notes on what was and was not opened

Skimmed the first ~40 lines of all 71 non-index/registry files in `docs/*.md`
(everything except `PLAN.md`, `docs/frontier-index.md`, `docs/results-registry.md`,
`docs/repo-atlas.md`; `docs/route-ledger.md` was spot-checked for the log-discrepancy
hit since `frontier-index.md` names it as a control file, not a pure index).
Deeper reads (60-240 lines) were done only on direct mechanism/cell hits:
`keller-gauss-manin-poles.md` (full file), `plane-boundary-and-fibers.md` §1-6,
`strategy-review-20260921-bp24.md` (most of it), `target-coordinate-minimum.md`,
`ramification-controls-normalization-singularities.md`,
`normalization-boundary-budget.md`/`unramified-boundary-refinement.md`/
`simple-ramification-and-replicated-budget.md`/`zero-correction-cyclic-germs.md`,
`uniform-small-support-monodromy.md`, `conductor-companion-intersection.md`,
`obstructions.md`, `unorthodox-ideas.md`. Files skimmed but showing no
cell/mechanism-specific hit beyond generic background (b16-*, bp23-controls.md,
critical-review-*, c-topology-provenance.md, exact-chord-potential.md,
exact-plane-curve-obstruction.md, external-source-*, finite-boundary-carrier.md,
frontier-agent-prompt.md, full-normalization-ruling.md,
generic-fiber-mordell-weil.md, hc4-dc2-frontier-transfer.md, idea-triage.md,
irreducible-fiber-genus.md, jc2-assembly.md, jc2-universal-bridge*.md,
lifts-cannot-escape-jc2-20260922.md, literature.md (beyond the two entries
above), paper-frontier-checkpoint.md, projective-and-holomorph-exclusion.md,
proof-map-review-20260920.md, proof.md, r11/r12/r15-integration/synthesis
files, same-normalization-contact-compatibility.md,
same-normalization-infinity-balance.md, source-degree-ratio.md,
state-of-art-and-novelty.md, strategy-control-kflat-*.md,
strategy-review-20260920.md, strategy-review-20260921-bp22.md,
strategy-review-20260921-bp23.md, strategy-review-20260922-coordinator.md,
strategy-review-20260922-lane-a.md, target.md, literature-statements.yaml
(not Markdown, skimmed by grep only)) were not read past the header because
no title/opening line matched a current open-cell keyword or a mechanism
keyword; that is a negative result from skimming, not a proof of irrelevance.

`literature-statements.yaml` and `all-affine-target-sections.md` were checked
by grep for the five mechanism keyword sets and returned no hit beyond generic
"residue"/"exponent" project vocabulary already covered by the finds above.
