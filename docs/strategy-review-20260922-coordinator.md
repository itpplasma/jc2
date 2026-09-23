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

## 4. Allocation (revised after round 7, base `ce1fc59f`)

Every numerical lane has now closed with an explicit consistent witness:
the compactification relations admit a mu=3, g=2 coarse datum; the degree
inequality (G) admits (a,b)=(72,108), mu=6, g=2; the W16 dictionary leaves a
gcd>=16 configuration with reducible S_F; the A1 fixed-degree bound does not
exist. Numbers alone cannot finish JC2. The only mechanism that excludes
configurations the counts allow is the covering-space route, and its base is
the existing torsion programme (`research/unblock-round-20260920/torsion/`,
notes 19 and 47): a counterexample exists iff some (H,R) passes T1
(pi_1 of the filled cover trivial), T2 (chi=1) and T3 (Z_can=S^3).

| Rank | Task | Share | First checkpoint |
|---|---|---|---|
| 1 | Covering route on the note-47 residual list: reducible unions, graph duals B_(r+1), non-ordinary members, m'>1 | 60% | Decide T1-T3 on the reducible-S_F survivors produced by other lanes (gcd>=16 dictionary case, (72,108) mu=6 tuple); then a universal statement for unions of graph duals |
| 2 | Algebraic input for the covering route: links at infinity of unions of polynomial curves, Lin-Zaidenberg, rational cuspidal curve theory | 15% | Literature statements plus one restriction on reducible S_F topology that non-algebraic (Vitushkin) configurations violate |
| 3 | Realization of full survivors | 10% | Any configuration passing every test is a counterexample candidate: attempt algebraic realization; failure names the missing algebraic input |
| 4 | Filters from numerical lanes | 10% | Feed MU, (G), CUSP, (B), drop-site criterion into the covering search space; no new numerical packets |
| support | Repository atlas and literature sweep; reviews | 5% | `docs/frontier-index.md` complete against every research directory and literature statement |

Parked with reopening triggers: degree realizability, compactification
inequalities and A1 fixed degree (all closed with consistent witnesses);
blind F searches; fixed-direction two-map/triad and C
reflection (reopen only with a coverage argument into a Kaliman direction);
connection denominators (reopen only with a Keller-specific monodromy
ingredient); A1 oversized-root scalar searches. Lean work continues only
for reviewed load-bearing results.

## 5. Gates

* Tests T1-T5 of the [playbook](../research/coord-20260922/unblock-lessons/playbook.md)
  are answered before a mechanism gets a second packet.
* Every general step names the line where it fails on the controls.
* At most one reviewer per result: a fresh Opus reviewer for a decisive
  theorem, a fresh Sonnet reviewer otherwise. Strategy, literature and
  computation-only packets get no review; their checks are their oracle.
* Three no-gos on one mechanism within a day pause it for a written
  "what grew" note. A fresh Opus strategist rewrites this note after each
  substantive batch.
* Push each finished packet; integrate authoritative status in PLAN and
  the proof graph.

## 6. Efficiency rules for agents

* Startup reading: `docs/frontier-index.md`, then only the files named in
  the task; read the first 20 lines of any other file before reading more.
* Every new packet opens with a card of at most 15 lines: claim, status,
  base, depends-on IDs, controls and failing lines, first gap. Keep
  `proof.md` under about 150 lines; long derivations and logs go to an
  appendix file.
* Tasks stop at their first checkpoint and report; continuation is a new,
  explicitly assigned task.
* The coordinator updates `docs/frontier-index.md` with each integration,
  one line per result.
* Temporary Lean or review checkouts in /tmp are removed by the run that
  created them (`git worktree remove`, then delete package caches). On
  22 September 45 GB of stale jc2-formal copies filled the 48 GB /tmp.
* Compute budget: no single script run over 2 minutes (hard `timeout 120`).
  Specialize generic parameters to random rationals or a prime field and
  check two values; shrink cases; prefer python/sympy or Singular to full Sage
  function fields; never poll in a loop for a slow job. A check that cannot
  be made fast is reported as not rerun.
* Time budget: first-checkpoint tasks aim at 15 minutes for Sonnet and 25 for
  Opus; write the card first, then fill in only what the checkpoint needs.
* HPC (user, 23 September): heavy computations go to Slurm on acluster and scluster (the CAS env jc2cas: msolve,
  Singular, GAP), as massively parallel arrays, including jobs that run for days. The 120-second cap applies to local
  runs only. Campaign packets: research/coord-20260922/hpc-algebra/ and hpc-monodromy/. Never use faepop* or faepcr*.
* Literature tasks read docs/literature.md and docs/state-of-art-and-novelty.md FIRST. On 23 September a literature agent dismissed arXiv:2608.00222 as 'project output', although docs/literature.md already recorded it.
* No-go proofs are deliverables (user, 23 September). When an attack fails, return a counter-model or an
  equivalence proof showing why the route cannot work, and record it in docs/route-ledger.md. Every brief asks
  for this.
* Fable (user, 23 September): Opus is usually stronger and always cheaper. Use Fable sparingly, only for
  one-off consultations that need broader background or different knowledge, such as an independent
  strategy check or a literature sweep. Never use it as a routine worker or reviewer.
* Workflow harness: every agent in a workflow receives the user message that
  triggered the launch, ranked above its computed task. Launch workflows only
  from turns whose user message is a work instruction (22 September: a status
  question hijacked five round-3 agents).
