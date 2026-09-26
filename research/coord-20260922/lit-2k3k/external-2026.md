# External 2026 literature bearing on the frontier (coordinator read, 23 September 2026)

CORRECTION: the repository ALREADY records both works. docs/literature.md line 344 has Alpöge with Claude Fable 5, Tao and
Gao arXiv:2608.00222; the three-variable map is the repository control docs/control-normalization.md. docs/literature.md
line 102 and docs/state-of-art-and-novelty.md line 94 have Santibañez-Leal v0.32 (Zenodo 21740213). The literature
agent wrongly discarded the arXiv hits as this project's own output. Only two things below are NEW: (a) the Zenodo
v0.34 update (10.5281/zenodo.22834215, 18 Sep 2026; the repo had v0.32), and (b) the observation that the G44 cell's
reduced problem J(A,B) = -kappa x is the planar tangent-sweep object.

## Gao, arXiv:2608.00222 (31 July 2026): "Counterexamples to the Jacobian conjecture in dimensions greater than two"
Local copy: literature/gao-2026-jc-counterexamples-dim-gt-2.pdf (6 pp). It carries an AI disclosure: Claude Fable 5 assisted.
- JC(3) was refuted by Alpöge (19 July 2026). Gallagher gave an infinite family (20 July) and Speyer the "tangent sweep"
  mechanism (23 July). JC(2) is stated to be OPEN and untouched by these constructions.
- Mechanism (s.3): the planar tangent sweep S(gamma,w) = (p(w)+2 gamma, q(w)+gamma w), with q' = (w/2) p', has
  det J(S) = 2 gamma, a COORDINATE. The fibres are the roots of the tangency polynomial (projective duality; the generic
  count is the class d+1). A monomial twist in a THIRD variable cancels the factor gamma. This needs dimension >= 3.
- RELEVANCE: our G44 cell (research/final-assembly-20260921/20-*, row 8c b2) is reduced to a pair with J(A,B) = -kappa x,
  i.e. Jacobian a COORDINATE, which is exactly the planar sweep's intermediate object. Pairs with Jacobian equal to a
  coordinate EXIST (tangent sweeps, u-degrees (d, d+1)). So the (2k,3k) lemma must use the chart constraints specific
  to (22,33) and cannot follow from 'J = cx' alone. The decisive dimension-2 input is the ABSENCE of a third variable
  for the twist. That is the exact dim-2 property AGENTS.md asks every universal proof to identify.

## Santibáñez-Leal, Zenodo 10.5281/zenodo.22834215 (v0.34, 18 September 2026):
## "Planar Keller Maps after the Counterexample: Machine-Certified Newton-Polygon Exclusions, the Staircase Transport, and the Recalibrated Frontier"
Local copy: literature/santibanez-leal-2026-planar-keller-after-counterexample-v0.34.pdf. Only the abstract has been read.
- An independent exact-arithmetic planar program. It closes min deg <= 2 uniformly and forces perfect-power tops at
  bidegrees (2,n) and (3,n) (compare our QK, C3 and C_cop, and F5). It proves exclusion theorems for x-anchored Newton
  tops, a vertex dichotomy (x a vertex => P = x + f(y)), and staircase transport of the Keller constant.
- Its frontier: the B=16 normal form plus the single surviving pair (72,108) below 125. It gives exact slice results
  on (72,108) (determinantal strata, integer Bezout identities), explicitly NOT a full-family exclusion.
- RELEVANCE: compare its (72,108) data with our exact-chart-cell exclusion (G3 slope-one bridge, Luna IPWS). Its
  machine (Keller linear in Q for fixed P; eliminate, parametrize the consistency variety, complete, invert) is a
  ready CAS template for the G44 cell (88,132) and the (2k,3k) lemma. Its perfect-power-top results may prove
  F5-type statements at composite degree.
