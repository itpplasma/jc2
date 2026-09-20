# E-SPECIAL integration proposal and finite review contract

20 September 2026. **AUTHOR-PROOF handoff; no independent pass asserted.**
This file is an integration proposal, NOT a second canonical proof graph. It does not edit PLAN.md, AGENTS.md, the canonical graph, the route ledger or shared literature records.

Pre-write main: `42f6235bce4fc6b8fb67df10d618f833f824d8d1`.
The preceding `62c14f2b25fcfcd7a3f01ca06a46ee31ecf01e12` added E-GENERIC note 02, which was read. The final comparison adds only D0 note 02; it does not change this proof's dependencies.

## 1. Frozen author packet

| File in this directory | Creation commit | Git blob SHA |
|---|---|---|
| `01-extension-defects-and-euler-replacement.md` | `883c64bc4d8e53466a22bdbf7e1605c97372c829` | `65bf7496d0cb823520a435f8b104b49c693742bf` |
| `02-finite-monodromy-keller-consumer.md` | `52a8ef04c880e50d637ef9ae34dcad4b21f93bf3` | `5592ae43321eec051fd2cfce8f4ccb3b997c64ba` |

Both writes were made through the exposed GitHub contents API directly to main and remotely read back at their returned commit SHAs. The git-commit API confirms the first parent as `76bd9de6aee4be9c1b97cc2e342a0fe964fc8a8d` and the second parent as `f75267aac48e56b897dedabbc36a7f326c94c24a`. These agree with their refreshed pre-write refs. There was no force push, branch replacement or overwrite of an existing file.

Packet 01 isolates the affine denominator, local logarithmic-ideal and global splitting defects, with exact controls. Its Section 6 deliberately leaves a special-fiber input open. Packet 02 supplies that input by corrected finite-degeneration theory and proves the source-global replacement. Read packet 01 as the intermediate checkpoint it is; its then-open input is not an additional gap in packet 02.

## 2. Mathematical outcome to review

**FM:** a polynomial submersion P:C^2->C with every closed fiber irreducible and finite GEOMETRIC local monodromy at all finite bifurcation values is a polynomial coordinate.

**GL:** on this original-plane submersion/irreducible-fiber class with generic genus at least two, a regular complete-boundary-preserving generic lift of d/dt cannot exist.

The proof runs

    complete generic logarithmic lift [CONDITIONAL INPUT]
      -> pointed holomorphic local triviality away from finitely many values
      -> finite geometric local monodromy at every excluded value
      -> special-fiber trichotomy on the ORIGINAL affine source
      -> chi(A^2)=1 forces an A^1 fiber on the high-genus branch
      -> embedded-line rectification -> P coordinate -> contradiction.

For the broader genus-zero part of FM, the trichotomy supplies the all-fiber genus-zero hypothesis of Chau's theorem. The genus-one one-puncture corner is handled by the s-1 bound in Zaidenberg's theorem, not omitted from the quantified result.

The localized odd-n control survives because its whole-source Euler characteristic is zero. No field is multiplied to clear a parameter denominator. No bad value disappears from the Euler sum. No ramified derivative is substituted for d/dt. There is no common-invariant-cycle assertion.

## 3. Proposed canonical graph changes, ONLY after fresh review

A staging form for two new nodes is:

```yaml
- id: R30_E_SPECIAL_FINITE_MONODROMY_COORDINATE
  status: AUTHOR-PROOF
  review: pending
  lane: R30-E
  statement: >-
    A nonconstant polynomial submersion C2->C whose every closed fiber is
    irreducible is a coordinate if every finite bifurcation has finite
    puncture-preserving geometric monodromy.
  boundary: >-
    Uses the corrected Zaidenberg finite-degeneration theorem, actual-plane
    AMS rectification and Chau's all-fiber genus theorem. Finite action on
    cohomology alone is not sufficient input. Fresh Luna review is pending.
  files:
  - research/frontier-parallel-20260920/E-SPECIAL/02-finite-monodromy-keller-consumer.md

- id: R30_E_SPECIAL_GENERIC_LIFT_CONSUMER
  status: AUTHOR-PROOF
  review: pending
  lane: R30-E
  depends_on: [R30_E_SPECIAL_FINITE_MONODROMY_COORDINATE]
  statement: >-
    On the original-plane submersion/all-irreducible-fiber class of generic
    genus at least two, a regular generic lift of d/dt preserving the COMPLETE
    affine boundary is impossible. If supplied conditionally by E-GENERIC,
    it yields a contradiction without a special-value lift-extension theorem.
  boundary: >-
    Generic lift existence is not produced. This is a source-faithful
    consumer, not proof that the distinguished Keller jet class vanishes.
    It does not assert extension of an arbitrary selected generic field.
  files:
  - research/frontier-parallel-20260920/E-SPECIAL/01-extension-defects-and-euler-replacement.md
  - research/frontier-parallel-20260920/E-SPECIAL/02-finite-monodromy-keller-consumer.md
```

The suggested shortened terminal dependency set is

    R30_IRREDUCIBLE_FIBER_GENUS_FILTER
    R30_E_GENERIC_KELLER_COMPATIBILITY
    R30_E_SPECIAL_GENERIC_LIFT_CONSUMER.

Keep the reviewed E1 jet/lift equivalence transitively through the generic producer. Retain the existing `R30_E_TERMINAL_CONSUMER` as a valid alternative sufficient consumer. Remove `R30_E_ALL_FINITE_VALUE_EXTENSION` from the REQUIRED terminal chain if the new proof passes; do not label the literal stronger extension claim proved or refuted by this substitution.

The broad statement that every generic logarithmic field on an actual Keller plane extends is refuted by P=x,Q=y,V=partial_x+(y/x)partial_y. The uniquely lifted high-genus situation is different: it is excluded by GL, not repaired by choosing a different field. The proper product model after coordinate descent supplies a good lift without identifying it with an arbitrary bad field.

**First universal gap, unchanged:** actual reduced polynomial Keller source => zero complete generic jet obstruction / existence of the complete generic lift. The present package does not certify JC2, a counterexample, or a new unconditional class beyond the stated hypotheses.

## 4. Concurrent E-GENERIC reconciliation

At `f75267aac48e56b897dedabbc36a7f326c94c24a`, E-GENERIC note 01 supplies an AUTHOR-PROOF full-space affine-exhaustion theorem and source-velocity equation. These narrow the generic producer but are not used in FM or GL.

At `62c14f2b25fcfcd7a3f01ca06a46ee31ecf01e12`, E-GENERIC note 02 independently pursues a DIFFERENT author mechanism for the same conditional endgame: polynomial motion of the complete nonproper locus, total collisions, a source-normalization product argument off the collisions, and C* special fibers. Its opening reference to the still-open input of E-SPECIAL packet 01 is chronologically correct for that checkpoint; E-SPECIAL packet 02 now supplies a corrected primary finite-monodromy route to the input.

The two author mechanisms should be compared, not merged into a circular dependency. FM/GL do not assume affine exhaustion, finiteness of the nonproper projection, the normalization product lemma, or the total-collision theorem. Conversely the E-GENERIC source-explicit route need not assume Zaidenberg's finite-degeneration structure theorem. Neither author packet is an independent review of the other. Preserve their distinct applicability and failure criteria during fresh Luna review.

## 5. Finite Luna obligations

No local-model referee is requested. These are exact fresh-Luna mathematical obligations on the frozen files.

| Obligation | Acceptance test |
|---|---|
| L1 — corrected primary theorem | Read Z88 Proposition 4.10 and Theorem 5.3 plus the COMPLETE Z92 erratum. Confirm primitive smooth-affine-surface hypotheses, geometric rather than homological monodromy, the component-multiplicity covering degree, and the s-1 bound. Explicitly reject any use of Theorem 6.4, Proposition 6.5 or the old acyclic-plane characterization. |
| L2 — original special-fiber adapter | Starting with P a whole-plane submersion and every fiber irreducible, rederive (SF). In case III show extra components disappear and the covering degree is one. In the g=1,s=1 case exclude C* using the bound, not an assumption that all special fibers have the generic genus. |
| L3 — all-value Euler consumer | Derive 1=a+(a+b-1)d with d=2g+s-2 from the original A^2. Check k=0, k=1, k>=2 when d>=2 and separately d=1. Allow zero-Euler-defect exceptional values. Check genus-zero FM invokes Chau only after EVERY fiber's genus is known. |
| L4 — generic spreading and compact flows | Construct a compactification resolving only outside the original plane. Prove the regularity/tangency bad locus has finite proper image; include vertical components, boundary ramification and intersections. Obtain flows of WHOLE compact fibers, including the complete boundary. The finite set is auxiliary, not omitted from the final argument. |
| L5 — geometric monodromy | From the pointed local flow trivializations and finite Aut(C0,S0), derive finite mapping classes of the ACTUAL affine P-family about every exceptional value. Do not substitute finite action on H^1, finite sheet monodromy of F, or a common invariant class. |
| L6 — source adapters and inverse | Verify Kaliman's target automorphism and its inverse preserve the original source while changing P-data. Rectify the A^1 fiber using AMS in C^2, use reducedness to get P-c=lambda X, and verify all four identities for G and then G0. Check W_good=A^1 x P^1 has the displayed original-plane embedding and good horizontal field. |
| L7 — poles and mutations | Recompute the three local logarithmic ideals from packet 01. Replay the odd-n localized control symbolically for every odd n>=5, including s=n+1 and chi(X)=0. Preserve the actual-Keller nonunique V_bad control, the reducible-fiber P=x+x^2y control, and the e=1 omitted-puncture mutation. |
| L8 — evidence and integration | Keep imported theorems distinct from author adapters. Reconcile the live E-GENERIC files without circularity. Only after fresh review record its exact file/commit and update canonical dependencies/literature. Run the relevant repository gates in the real checkout and report limitations rather than assigning invented receipts. |

L1-L6 are proof/applicability checks, not questions that a finite CAS test can decide. Optional CAS replay for L7 should be exact and mutation-sensitive; the all-odd-n identity requires its symbolic proof even if n=5,7 are also tested. No acceptance is claimed in this handoff.

## 6. Literature integration staging

The exact URLs, editions, theorem locations and actual read depth are recorded in packet 02 Section 9. Add the following records to the canonical literature files only through coordinator integration, preserving existing matching entries instead of duplicating them.

* **ZAI88-FINITE-DEGENERATION:** Zaidenberg, Math. USSR-Izv. 30:3 (1988), 503-532, DOI 10.1070/IM1988v030n03ABEH001027. Primary-text checked: Section 1.2, Proposition 4.10, Theorem 5.3 and case-III proof. Import only with the correction record below. Does not assert a generic Keller lift, a regular all-value lift, or an acyclic-surface rectification theorem.
* **ZAI92-CORRECTION-GUARD:** Zaidenberg, Math. USSR-Izv. 38:2 (1992), 435-437, DOI 10.1070/IM1992v038n02ABEH002208. Complete primary erratum checked. Register the corrected SH exhaustion and exclude the retracted propositions listed in packet 02. This is part of the import, not optional background.
* **AMS-PLANE-LINE / PALKA15-TB:** Palka, arXiv:1405.5391v2, 9 February 2015, Theorem B and Section 3. Primary research theorem and separate proof checked. A closed embedded A^1 in C^2 is rectifiable by polynomial coordinates. No analogous statement about every acyclic surface is imported. Reuse the repository's classical AMS bibliography entry as appropriate.
* **Chau 2012, Theorem 3:** confirm the existing canonical entry against arXiv:1005.3866v2 p.1. The quantifier is every fiber, and genus means geometric genus of desingularization. It is not a generic-isotriviality theorem.
* **Kaliman 1993:** confirm the existing target-change entry against the published scan pp.45 and 48-50. This is a target automorphism for each Keller pair, not a source localization and not preservation of old RNS normalization.

Proof status: AUTHOR-PROOF for the new adapters and consumers. Bibliographic read status: PRIMARY-TEXT-CHECKED at the locations stated. Novelty status: classical ingredients, no priority claim for the resulting formulation; publication-level novelty remains unresolved. The 1988 abstract's broad characterization must not be used without its erratum.

## 7. Live synchronization and reading record

Initial resolved main was `f18ef30dd71a1b213d1c99669025e546682a2992`. Read AGENTS.md, PLAN.md, docs/target.md and docs/agent/research-workflow.md; the four E notes and their integration manifest; docs/irreducible-fiber-genus.md; the relevant canonical graph nodes; route-ledger controls; the canonical literature, statement format and novelty records.

At `9d8922f51444cbec57d43263654a24e8b815a77f`, the comparison showed changes to AGENTS.md, PLAN.md and the workflow; their relevant content was reread. At `76bd9de6aee4be9c1b97cc2e342a0fe964fc8a8d`, the comparison showed a D0 packet and unorthodox-ideas addition, not a changed E dependency. Packet 01 was then written and verified.

At `f75267aac48e56b897dedabbc36a7f326c94c24a`, the comparison showed E-GENERIC note 01 and an unrelated endpoint review/integration. Read the new generic note and the live E terminal slice of the graph, as well as the existing genus-filter Luna review. The graph blob was `36a12a734ae06b7a019a4b494e2bd0f052be4b5c`; the genus-filter review blob was `643f56f14ee9db227132da5b392e20cf73e5ca88`. A second main refresh returned the same SHA immediately before packet 02's write, which was remotely verified.

At `62c14f2b25fcfcd7a3f01ca06a46ee31ecf01e12`, read the newly added E-GENERIC source-global Euler consumer. At `42f6235bce4fc6b8fb67df10d618f833f824d8d1`, the comparison added only D0 note 02. That unrelated scope was preserved; no mathematical dependency was restarted or overwritten.

All writes in this lane create new UTF-8 files through the actual exposed write tool. This integration note's returned commit and the final main refresh are to be reported in the session delivery; no future hash is guessed in its own contents.

## 8. Execution limits

Actual operations: live GitHub ref/file/directory/compare reads, direct contents-API commits, remote readback and git-parent verification; primary-paper web reading and specified PDF visual inspections.

Not performed: a local repository checkout, CAS runs, a repository gate, Lean, independent Luna review, external-model consultation, or any background task. Therefore there is no new computational/review receipt to attach. The direct AMS-hosted Kaliman PDF returned 403; the published scan was read from its mirror. One Zaidenberg p.517 screenshot redirected to HTML; the theorem was read in the primary parsed text and the case-III proof page was visually inspected.

The output is a complete author argument with explicit classical imports and a finite review contract. Its first open universal implication remains E-GENERIC, not a hidden special-value compactification assumption.
