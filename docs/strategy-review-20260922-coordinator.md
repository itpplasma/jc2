# Coordinator strategy: the genus-drop core and non-numerical obstructions

22 September 2026, evening. Coordinator: Claude (user-appointed). This note
supersedes `docs/strategy-review-20260922-lane-a.md` as the current route
selection. Strategy is not evidence; exact proofs and scoped reviews govern.
Base: `aeebf746`.

## 1. Where the target now sits

Choose a Kaliman target direction u (lawful target automorphism, every
affine u-fibre smooth and irreducible; reviewed restart). Then:

* JC2 for the pair is equivalent to: no finite fibre of u has a compact
  genus drop ([no-slack theorem](../research/coord-20260922/no-slack-genus-drop/proof.md),
  Sonnet pass; Chau 2012 and Friedland 1999 for the classical halves).
* Genus 0 and 1 are excluded; a counterexample needs g>=2 and total drop
  at least g+1 ([genus-drop budget](../research/coord-20260922/genus-drop-attack/proof.md),
  Theorems A-E, Sonnet passes).
* The finite normalizer X=C^2 ∪ Z is a rational homology manifold, every
  missing curve Z_i is an A^1, and mu-1=sum m_i+excess (Orevkov Lemma 4.2).
* Drop sites are exactly points of Sigma_0 and tangencies of target lines
  with branches pi(Z_i) of multiplicity m_i>=2
  ([drop-site criterion](../research/coord-20260922/drop-sites-target/proof.md), Sonnet pass).

This is the classical core. The reduction is sharp: the hypothetical
counterexample is a precisely described failure object.

## 2. What cannot work (proved, not merely failed)

1. Connection finiteness as a soft intermediate lemma: it is equivalent to
   V=0. It remains a legitimate terminal formulation, fundable only for a
   named Keller-specific new ingredient.
2. Local site exclusion: excluding tangency sites is equivalent to JC2; the
   A_(m-1) local model satisfies every local Keller datum and drops genus.
3. Counting over target lines, in any coordinates: every such count is a
   combination of chi(X)=1+s, Riemann-Hurwitz for F^{-1}(L)->L and for
   w∘nu_i ([no-squeeze theorem](../research/coord-20260922/coordinate-squeeze/proof.md), Sonnet pass).
4. Mate-free no-drop arguments: Briançon is a submersion with all fibres
   irreducible, genus 1, drops to genus 0 at c=0 and c=-16/9, and has no
   mate ([exact control](../research/coord-20260922/briancon-drop-site/README.md)).
5. Bare Hodge index: for fibre classes F,G with F.G=mu the inequality
   D^2<=2(D.F)(D.G)/mu is automatic. A proof must name the boundary divisor
   and derive its Keller-specific coefficients.

## 3. What a proof must add

Information invisible to Euler characteristics and line counts, and using
the full plane (it must fail on C* x C sources, Briançon and the C3
control). Admissible kinds:

* **Covering-space rigidity (top priority).** F is a mu-sheeted covering
  C^2 \ F^{-1}(S_F) -> C^2 \ S_F: a transitive rho: pi_1(C^2 \ S_F) -> S_mu
  with prescribed meridian cycle types (fixed points plus m_i-cycles) whose
  filling is the simply connected C^2, with S^3 at infinity. S_F is a union
  of singular polynomial curves without line components. This is
  Orevkov's method, extended; the Stafford38 analogue is to prove this
  failure object cannot exist. Lin-Zaidenberg/Palka enters through the
  topology of image components, not injectivity.
* **Polynomial realizability.** Newton polygons at infinity of both outputs
  (Abhyankar-Moh, Heitmann gcd>=16, GGV shapes) coupled to degrees and
  multiplicities of S_F branches and missing-curve degrees; a lower bound
  on mu against the upper bound from CHAU04-T1.
* **Same-source coupling.** W16 A1 chart coefficients, normalized boundary
  covering data (Z_i -h_i-> normalization of Gamma_j -nu_j-> Gamma_j), and
  genus-drop sites, via an exact dictionary.
* **A1 fixed degree.** The common-face congruence against the fixed
  original-source degree; the first checkpoint is an all-order lower bound
  on the forced source correction degree (series growth alone is not one).

## 4. Allocation

| Rank | Task | Model | First checkpoint |
|---|---|---|---|
| 1 | pi_1 covering obstruction | Opus author, Opus review | Exact covering theorem; recover Orevkov mu=3 inside it |
| 2 | Degree realizability / mu lower bound | Opus | Strongest exact inequality vs (star) |
| 3 | W16-boundary-drop coupling | Opus | Exact dictionary theorem with scope |
| 4 | A1 fixed degree | Opus | All-order lower bound or exact control |
| 5 | Global inequality on the normalized compactification | Opus (running) | Named divisor with Keller coefficients |
| hedge | F mixed-algebra submersions; realize numerically consistent configurations | Sonnet | One exact submersion outside every class |
| support | Literature full reads (Lê-Weber, Neumann-Norbury, Chau, Orevkov, Domrina) | Sonnet | Quoted statements on genus drop and pi_1 |

Parked with reopening triggers: fixed-direction two-map/triad and C
reflection (reopen only with a coverage argument into a Kaliman direction);
connection denominators (reopen only with a Keller-specific monodromy
ingredient); A1 oversized-root scalar searches. Lean work continues only
for reviewed load-bearing results.

## 5. Gates

* Tests T1-T5 of the [playbook](../research/coord-20260922/unblock-lessons/playbook.md)
  are answered before a mechanism gets a second packet.
* Every general step names the line where it fails on the controls.
* Decisive theorems get a fresh Opus reconstruction before promotion;
  Sonnet reviews suffice for calibrations and controls.
* Three no-gos on one mechanism within a day pause it for a written
  "what grew" note. A fresh Opus strategist rewrites this note after each
  substantive batch.
* Push each finished packet; integrate authoritative status in PLAN and
  the proof graph.
