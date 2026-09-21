# CI-04b: joint pole-section incompatibility -- target and first bridge

21 September 2026. Fable/Claude frontier worker (Opus 5). Live SHA at start:
`bcf5756e13a2082aba2ad3ee6405ab617a98e853` (main, shared checkout).
Author level only; nothing here is promoted. Scratch:
`/mnt/storage/claude-scratch/jc2/CI-04b/`.

## EXACT TARGET

Let `(P,Q)` be a polynomial Keller pair over `C` (any degrees, no
genericity), `F = (P,Q): A^2 -> A^2`, `mu = [C(x,y):C(P,Q)]`, `D` the
complete nonproper divisor. Let `X~` be a smooth projective surface with an
open embedding `A^2 subset X~` whose boundary `B = X~ \ A^2` is an SNC tree
of rational curves, such that `F` extends to a MORPHISM
`F~ = (phi, psi): X~ -> P^1_U x P^1_V` (a joint resolution of the
indeterminacies of `P` and `Q`; it exists by blowing up boundary points).
Write `H_U = {U = oo}`, `H_V = {V = oo}`, `A = F~^* H_U = phi^*(oo)`,
`B_Q = F~^* H_V = psi^*(oo)` (the letter `B` alone is the boundary),
`K = K_X~`, `R` the ramification divisor of `F~`.

Claim to decide: **the joint numerical/combinatorial structure of `B`
forced by Theorem E for `P` AND for `Q` (pole sections of both fibrations,
their attachment to the corner tree, the D-type dicriticals, the pullback
identities `A^2 = B_Q^2 = 0`, `A.B_Q = mu`, `K = -2A - 2B_Q + R` with `R`
effective and supported on `B`, `K.E = -2 - E^2`, `K^2 = 10 - #B`, the
genus identities `K.A = 2g - 2`, `K.B_Q = 2g' - 2`, the resonance
inequalities of CI-04 (A.2), and the tree/basis structure of a
compactification of `A^2`) is inconsistent for every `mu > 1`.**

Quantifiers: for every Keller pair and every joint SNC resolution. Source
frame: original ring `C[x,y]`; Chau's linear source change is used only
through the QUOTED-CHECKED imports `CHAU04-T1/C2` ((D1),(D2)) and
`CHAU99-THMA`. The claim concerns the COMPLETE divisor `D` (all D-type
dicriticals, all components) and the complete boundary tree.

Consumers: `R19_FIBRE_AT_INFINITY` (pole behaviour of every fibre, now for
both fibrations jointly); H_B (`hb-universal`) and the H_A frontier nodes
(the abstract configuration is the exact residual they must realize or
exclude); CI-07 resonance ledger (the corner tree carries the joint
`(m_E, n_E, lambda_E)` data). If the claim succeeded, JC2 would be closed
and every other route unnecessary; if it fails at the numerical level, the
surviving abstract configurations are the exact residual class for the
special-infinity lane.

## Inputs frozen (path, blob id at `bcf5756e`)

    CI-04 02-result.md                (Theorems A,B, Lemma C, Theorem E, Prop. D)
    CI-04 review-fable-theorem-E-20260921.md (Theorem E PASS; (E.2) repaired)
    research/final-assembly-20260921/05-keller-to-divisor-interface.md
    research/literature/bgv-2026-endomorphisms-dossier.md (L11.1, T11.2, C11.4)
    research/frontier-global-20260920/C/immersed-source-extension-20260921.md s.4
    docs/literature-statements.yaml: CHAU99-THMA, CHAU04-T1/C2, JEL93-T15

Blob ids are listed in `README.md`.

## FIRST UNSUPPORTED BRIDGE

Everything up to and including "the boundary decomposes into corner tree,
pole sections of both fibrations, D-type dicriticals and private
contracted clusters, with the stated adjacency and multiplicity rules"
(Theorem S below) follows from reviewed material (Theorem E, Lemma C,
(A.1)-(A.4), the tree property, SNC, Zariski connectedness) by short
arguments given in `02-result.md`. The first unsupported implication is

    (S) => (no unimodular signature-(1,r-1) weighted tree carrying such a
           role assignment with mu > 1 satisfies all numerical identities)

i.e. the passage from the combinatorial skeleton to a contradiction. This
is attacked by exact enumeration (mu <= 6, trees with <= 10 components)
before any universal proof attempt, as the preamble requires.

## Falsification plan (executed first)

1. Automorphism controls `(x + y^2, y)` and `(x + y^2, y + (x + y^2)^2)`:
   explicit joint resolutions from `P^2` by a chart-level blow-up engine
   (`blowup_engine.py`, `check_controls_models.py`); verify (a)-(d) and
   every identity with `mu = 1`.
2. Localized Keller control `(-x^{-a}/a, x^{a+1} y)` on `G_m x A^1` and the
   non-Keller `F_2 = (g^2 + y, g^3)`, `g = x^3 y + x`: name the violated
   hypothesis and show the identity that breaks.
3. Abstract search (`abstract_search.py`): enumerate role-labelled weighted
   trees with <= 10 components, `mu = 2..6`, all identities; report the
   surviving configurations (the residual) or their absence.
