# T123 cross-lane packet: below-threshold coupling of the single-cap family

Provenance: Fable/Claude lane-6 cross-lane agent (PLAN lane 6, user
authorized cross-lane work), 21 September 2026, shared checkout
`/home/ert/proj/jc2` at `git rev-parse HEAD` =
`7a7100a644b125e1c174f2f2f0f4a48c0e5cf35a`. No file outside this directory
was edited; nothing was committed. The independent T123 owner's directory
`research/frontier-parallel-20260921/T123/` was read only.

Status: AUTHOR-PROOF evidence, no independent review, no promotion
requested. The universal T1/T2/T3 exclusion and JC2 remain OPEN.

## Files

| File | Content |
| --- | --- |
| `01-below-threshold-coupling.md` | contract, imported statements with scopes, Theorems A-F, non-claims |
| `check_below_threshold.py` | stdlib checker: threshold classification, families, ADE profile filters, local monodromy search, controls |
| `check_below_threshold.log` | actual stdout of the run (exit 0, 41.8 s, Python 3.14.7) |
| `receipt.json` | machine-readable results, feasibility table, controls, command, script sha256 |

Command actually executed (from this directory):

    python3 check_below_threshold.py > check_below_threshold.log 2>&1

SHA-256 after the final run: script
`0ba0bdf9d7607d06aee644e44f0aa4647f6550e3ade5309f91bd205ce0fff6ec`,
log `67ccbcc1a1a02533fcb31fed9575be93b6310cca6a746cd0f6a835944719a124`,
receipt `b4014de52fdad3b710fc1ad5fc227df78e52b71bd0ba161d600f5471d83810c6`.

## Consumed packets (git hash-object blob ids at HEAD 7a7100a6)

| Blob | File | Used as |
| --- | --- | --- |
| 09b38197 | T123/actual-gluing/09-finite-branch-source-forcing.md | single-cap family (P),(D),(B); author |
| 15ad30ca | T123/actual-gluing/07-global-transfer-and-six-cap-patterns.md | covered-base Euler identity behind 09; author |
| ccb73dd0 | T123/actual-gluing/05-coprime-infinity-corner-producer.md | H-deg1 (missing prime birational to D); author |
| 530f68f7 | T123/higher-singularities/01-local-branch-budget.md | orbit decomposition, smooth-branch lemma; author (s1-s3 reviewed via C/126) |
| 7c28cb7d | T123/higher-singularities/03-capacity-and-immersed-irreducible-exclusion.md | capacity consequences; author |
| 60ae5e30 | T123/retention-separation/03-fixed-cusp-ramification-control.md | sharpness control for Theorem B |
| 3951f971 | C/02-luna-review-nori-nodal-exclusion.md | Nori cost E_fin >= p+q-1; reviewed |
| ee7313cd | C/126-luna-review-t123-branch-separation.md | orbitwise (L); reviewed |
| b27e6b50 | C/128-luna-review-ordinary-coprime-exclusion.md | node/cusp exclusion; PASS (SCOPED) |
| 5f07ad10 | C/251-unibranch-local-saturation-euler.md | source Euler identity, n_w>=1 |
| 10488086 | C/252-luna-review-unibranch-local-saturation.md | review of C/251; PASS at actual-source scope |
| 721a66a1 | C/267-luna-review-one-fibre-r2-source-exclusion.md | d<mu, nontransitivity at every point |

## What was proved (author level, exact scope in the note)

* Theorem A: strict-threshold triples (p,q,b) are exactly b=p-k with
  (p-1)(p-k)/k <= q < p(p-k)/k; 09's single-cap family exists only there.
* Theorem B: every local defect obeys r_y <= (mult(beta)-1)(e_y f_y - 1),
  hence Delta_w <= (m-1)(mult_w - b_w); smooth branches give zero.
* Theorem C / Corollary D: unibranch cap Delta_w <= d-1 from C/251-252 and
  the global bound d-1 <= (e-1)(delta_fin - b0(b0-1)/2).
* Theorem E: at an A_{2k} point the local group T(2,2k+1) must act
  transitively on e+Delta_w sheets with meridians of type (e,1^Delta_w);
  Lemma E.2 (trefoil overlap one impossible), Lemma E.3 (e=2 forces
  Delta<=1 and k=1 mod 3); decided feasibility table for k<=4, e<=8.
* Theorem F (conditional on 09's chain and H-deg1): the p=3 families reduce
  to (3,4) mu=6 with A1+A4, (3,4) mu=4 with A2+A3, (3,5) mu=6 with A3+A4,
  2A2+A3 or A1+A2+A4, and four undecided (3,5) mu=30 profiles. The (3,4)
  mu=12, (3,5) mu=15 and (3,5) mu=10 families have no surviving ADE profile.

## What remains open

The surviving records above; realizability of their profiles on actual
(3,4)/(3,5) polynomial curves; Theorem E for E6/E8 and multibranch singular
points and for the mu=30 search; the p>=4 threshold pairs beyond Theorems
A-D; every (p,q) without a strict-threshold point (multi-cap case); and all
geometric premises of T123/actual-gluing/02-07. No universal statement.

Consumer: T123 universal exclusion (T123/README.md residual) and PLAN lane 6.
Coordinator integration and any proof-graph node remain with Codex.
