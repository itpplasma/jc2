# Unblock round, 20 September 2026 (author packets; Luna review pending)

Coordinator: Claude (Fable 5.1). Companion to the strategy review uploaded as ed7c4 and its repository response (docs/reviews/critical-review-response-20260920.md, docs/reviews/ed7c4-audit-20260920.md). Everything here is AUTHOR-PROOF or EXACT-COMPUTATION unless a Luna review file says otherwise. The two files named `*-referee-*-opus.md` are adversarial reports by Opus agents commissioned by the coordinator; they are recorded as evidence and are NOT Luna reviews.

## Contents

| file | content | status |
|---|---|---|
| 00-framework.md | notation, classical inputs, the passport, three identities marked (F): the hypothesis-free Euler identity (E1), the fibrewise Riemann-Hurwitz identity (FIB) and the escape identity (ESC); the admissibility filter and standing controls | framework note; (F) items are author derivations, tested in the packets below |
| 01-quasihomogeneous-nonproper-set-and-abelian-complement.md | Theorem F1 (quasi-homogeneous nonproper set forces an automorphism) with its post-review status; Corollary F1.1; Corollary F1.2 (abelian complement group forces an automorphism); section 5 states the necessary conditions (C1)-(C5) on the monodromy of the complement cover for an arbitrary nonproper set | F1: correct, INDEPENDENT-REDERIVATION of a special case of Chau 2003 Corollary 3 (novelty none); F1.2: INDEPENDENT-PASS-WITH-SCOPE after Luna review; (C1)-(C5): necessity is author-proof, the uniform statement is OPEN |
| 01-referee-mathematics-opus.md | step-by-step re-derivation, two routine repairs, four controls (including the Kulikov surface and (x, y^3 + xy)), subsumption by Chau 1999/2003 | evidence |
| 01-referee-replication-opus.md | exhaustive enumeration of transitive trefoil-group representations for degree 2..6, first Betti numbers and torsion of the covering subgroups computed four ways (CW complex, Reidemeister-Schreier, sympy, GAP), controls against the Alexander polynomial and a mutation; literature collision report | evidence |
| 02-luna-review-abelian-complement.md | independent reconstruction of the abelian-complement corollary, transfer step, fixed-sheet argument, controls and scope boundary | Luna PASS-WITH-SCOPE |
| check_trefoil_covers_replication.py | the enumeration script; `python3 check_trefoil_covers_replication.py` prints the table and `VERDICT: ALL CHECKS PASS` (sympy 1.14.0; GAP optional) | exact computation |
| check_trefoil_covers_referee.py | the mathematics referee's independent smaller check | exact computation |

Packets from the executed idea round (framework seeds S01-S12 and the screened inventor ideas) are in `packets/` with their scripts, the eight Opus verifier reports in `verifier-reports/` and the idea and screening files in `ideas/`; the verification stage was stopped at the user's request after all executors finished, so nineteen packets are unverified author packets. The round report is `99-round-report.md`.

## What this round established

1. The nonproper set of a Keller map cannot be quasi-homogeneous (rederived; known by Chau 2003 since it cannot even be simply connected). The rederivation is kept because it isolates the plane input: a finite cover of the complement of a quasi-homogeneous curve is a compact 3-manifold whose first Betti number is at least its number of boundary tori, while the actual cover is a curve complement in A^2 whose first Betti number equals its component count; escaping sheets add tori without adding components. The argument fails on the Kulikov surface exactly because its second homology is nonzero.
2. If the complement of the nonproper set has abelian fundamental group, the map is an automorphism (new; strengthens R30_Y2_CYCLIC_COMPLEMENT_RAMIFIED_SHEET_OBSTRUCTION and recovers R25_FORCE_SECOND_BRANCH_COMPONENT).
3. The general monodromy problem of the MONO lane is stated as five finite necessary conditions, including torsion-freeness of the covering subgroup's abelianization and a rank identity for the covering boundary of the compact model.

## How this relates to the live plan

The PLAN lanes MONO and COUPLE consume this directory: MONO imports Chau 1999 Theorem 1.1 and Orevkov's lemmas before any pilot (agreed; the cusp is a calibration, not a target), and the conditions (C1)-(C5) are the "meridian words, retained versus missing fixed points, infinity data and subgroup-filling relators" the plan asks to specify. COUPLE's corrected fibre identity `d_C = chi(C) + E_C + R_aff` is (FIB) with the affine ramification term, as the repository's audit required.

## Controls reused

Identity and shear automorphisms; F_m = (x, xy^m + y) (non-Keller, keeps the affine ramification term); (x, y^3 + xy) (finite, cuspidal quasi-homogeneous discriminant, positive control for the 3-manifold counting); the Kulikov surface (unramified degree-3 map to A^2 from a factorial simply connected surface: the plane hypothesis fails there); the three-variable counterexample of Alpoge (July 2026; docs/control-normalization.md) as the dimension-three control.

Graph nodes registered for this round: 17 `UNBLOCK_20260920_*` records (three for the coordinator packet, fourteen for the executed round), all AUTHOR-PROOF or REFUTED with review pending.

## Torsion lane (same evening)

`torsion/` holds the first computations toward the lemma: resolution and plumbing presentation (01), cover homology for four nodal families with no survivor of the plane rank identity (02, regenerated with receipt), and the coordinator synthesis correcting the mechanism from torsion to the intersection-form rank and stating condition (C6) (03). Reviewer guide in `torsion/README.md`.
