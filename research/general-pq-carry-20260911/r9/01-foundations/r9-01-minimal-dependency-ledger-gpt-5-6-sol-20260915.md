# R9/01 minimal dependency ledger

Status: AUDIT / AUTHOR ASSEMBLY LEDGER. This file proposes no status promotion and edits no shared graph/dashboard.

Frozen main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-01-foundations-20260915`.
Current main was re-read after the assembly proof and remained at the same SHA.

The purpose of this ledger is to identify the **minimal logical chain**, not inherit all transitive dependencies of historical graph nodes whose files also contain optional d=4/H5 dictionaries or corner-sieve material.

| ID | Arrow / fact actually consumed | Evidence status in this assembly | Exact source / scope | Hidden hypotheses explicitly excluded |
|---|---|---|---|---|
| D0 | Original target is unrestricted plane JC2 with four separate polynomial inverse identities | FROZEN TARGET | `docs/target.md` | no degree bound, properness, genericity, one-sided inverse |
| D1 | If counterexamples exist, a least positive degree-gcd B is attained | PROVED IN R9/01 | `r9-01-front-end-bminimal-common-power...md` | no degree-sum minimality |
| D2 | B-attaining counterexample -> degree-preserving prepared standard polynomial `(m,n)` pair, `1<m<n`, gcd=1, rectangles, strict upper successor | EXTERNAL QUOTED-CHECKED + reviewed H6 reconstruction | H6 section 1; `controller-uniform/reviews/h6-astra.md`; GGV v3 Prop. 4.7, Prop. 5.20, Cor. 5.21 | no nonlinear untracked transport; no arbitrary earlier corner preservation |
| D3 | Prepared pair remains a counterexample and `kappa!=0` | PROVED IN R9/01 | explicit `F'=T o F o U` inverse transport in front-end note; checker P6 finite regression | no assumption that an affine normalization preserves a face chosen before normalization |
| D4 | Same prepared pair has an actual starting corner with primitive `(rho,-h)`, `rho>h>=1`, positive weight, native lower endpoint `r0>s0>=0`, simultaneous leading faces | EXTERNAL QUOTED-CHECKED at reviewed scope | H6 sections 1-2 and H6 review; GGV Prop. 6.1 / Def. 6.2 as audited there | `A0=T` forbidden; no finite-table completeness |
| D5 | Starting faces are common powers `a_m R^m`, `a_n R^n` | PROVED IN R9/01 | UFD/Euler proof in front-end note | no squarefree/generic-root assumption; no eigenform inference |
| D6 | Strict upper successor forces the pure highest-y row used by translated endpoint | REVIEWED consequence of D2 | H6 section 1 + R7 bridge review, sub-result 3 | no deeper successor chain, no Cor. 7.13 equality |
| D7 | Actual source pair <-> exact marked H6 Laurent pair; exponent inverse, all marks/zero strata, bracket multiplier | INDEPENDENTLY REVIEWED at section-3 scope | `h6-uniform-coverage-astra-20260914.md` section 3; `controller-uniform/reviews/h6-astra.md` | deck invariance alone is insufficient; no narrow-chart descent |
| D8 | Fixed source translation supplies constant polar endpoint and invertible binomial source marks on SAME pair | INDEPENDENTLY REVIEWED | `docs/jc2-universal-bridge.md`, CP/TP; `controller-uniform/reviews/r7-jc2-universal-bridge-opus.md` | old original-chart endpoint prescription remains conditional and is not used |
| D9 | Complete high/low root projections and full residual/moment window, every rank/zero stratum | INDEPENDENTLY REVIEWED at U1 sections 2,3,5 | `u1-universal-laurent-r4...md`; `controller-uniform/reviews/u1-astra-opusreview.md` | no finite prefix, no generic rank, no H5/d4 dictionary |
| D10 | Universal adapted collapse for every complete marked atlas point | **OPEN H9** | exact terminal claim of `packets/r3-h9-universal-pole-lemma.md`, reconciled to translated endpoint by R7 bridge; current graph boundary says universal AS/collapse open | reviewed source-face/contact consequences are not substituted for H9 |
| D11 | Under H9, complete marked residual system has no `kappa!=0` solution for every corner and coprime pair | **OPEN H10** | exact terminal claim of `packets/r3-h10-universal-endgame.md`; current graph boundary says universal residual emptiness open | no H5/B16 fixed system, no leading-order prefix, whole G/both endpoints required |
| D12 | No counterexamples -> every Keller pair yields all four polynomial identities | PROVED IN R9/01; independent reviewed suffix available | `r9-01-two-open-arrow-assembly-four-identities...md`; `docs/proof.md` Thm.2 and `finite-packet-and-suffix-independent-review.md` | `mu=1` is not an extra premise; if used in the reviewed suffix it is derived after automorphy |

## Facts audited but deliberately not load-bearing

### Eigenform

GGV Theorem 2.6 / the auxiliary eigenform is useful for corner arithmetic and several H9/H10 proof attempts. It is **not in the hypothesis signature** of the two-open-arrow assembly above. Once H9 is assumed in its terminal universal form on every marked H6 corner, the assembly never invokes an eigenform endpoint, multiplicity bound or scalar ODE. Consequently the independent-review gap of the unregistered R8 eigenform reproof cannot become a hidden third hypothesis here.

### Deeper successor chain and numerical corner sieve

GGV 6.4--6.9, 7.6--7.11, Corollaries 7.12--7.13 and the finite corner tables provide valid necessary narrowing at their audited scopes. They are unnecessary for this assembly because H9 and H10 quantify over **every marked corner of the atlas**. In particular:

- no global successor-power chain is needed;
- no equality specific to B=16 is extrapolated;
- Theorem 7.11's small-corner alternative is not needed;
- Remark 7.14's unproved lists are not used;
- the unregistered R8 small-corner/ramified notes are not admitted.

The only successor fact consumed is the **strict upper successor of the prepared standard pair**, already part of D2 and used solely in D6.

### Old narrow polynomial charts

H6's historical terminal claim attempted to feed every corner into pre-existing narrow R4/R5 charts. The H6 review correctly found `CD/ADAPT` unsupported. D7 instead consumes the independently reviewed **larger exact marked Laurent atlas**, and D8-D9 work there. Thus the unsupported narrow adapter is not an assembly premise.

## Graph-scoping warning for integration

The current proof graph's full `direct-h6-marked-laurent-atlas` node lists historical dependencies on d=4/corner-table/bridge nodes because the source file contains both the general atlas and optional/narrow-chart material. The H6 independent review, however, explicitly proves sections 1--3 at their stated scopes and identifies section 7 as unsupported. Likewise the full U1 node contains d=4/H5 dictionary dependencies, while the R7 bridge consumes only independently reviewed U1 sections 2,3,5.

A controller integrating this R9 result should therefore **not** mechanically inherit the full-node transitive dependency sets. Prefer scoped graph nodes, e.g.:

- `h6-prepared-witness-reviewed-scope` for section 1;
- `h6-exact-marked-atlas-reviewed-scope` for section 3;
- `u1-general-high-low-moment-reviewed-scope` for sections 2,3,5;
- `r7-translated-same-pair-bridge-reviewed-scope` for the translated endpoint and mark inverse.

This prevents already-audited general facts from depending logically on optional B16/narrow-chart material.

## External-source provenance boundary

The direct arXiv re-fetch attempted during this run returned HTTP 503. The GGV imports D2/D4 are therefore admitted through the existing independent H6 review, which states that it checked the cited GGV v3 propositions/corollaries against source excerpts/TeX and records their exact hypotheses. No fresh primary-source verification is claimed here.

## Adversarial hazards from the latest triage

None of the following is used in D0--D12:

- the lost GPT-5.6-Sol norm-support checker;
- the nonexistent half-band replacement note;
- any of the nine PROVED-labelled nodes without a review field;
- the repaired/contested H5 Mobius `Omega` formulas from the R9 adversarial audit.

Thus those current evidence defects do not infect the conditional assembly theorem.

## PERSISTENCE DECISION

FOLLOW THROUGH. Reason: the ledger exposes only H9 and H10 as open research arrows and removes overbroad historical graph dependencies from the logical chain. Next executable step: prepare a controller-facing registration/review proposal, then perform a final adversarial read-back of every R9/01 file and branch commit before declaring the assigned assembly deliverable complete.
