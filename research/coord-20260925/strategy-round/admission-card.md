# Strategy round 2026-09-25: admission card for a higher-level mechanism

Controller card. Base commit `b0a75568590c51ad77e8bad553e75a6602b5c758` on `main`.
This card is the frontier packet every strategist receives. It selects no
route and promotes nothing. Mathematical status lives in
`docs/proof-graph.yaml`; the queue is `docs/lane-queue.yaml`.

## Why this round exists

The 25 September replenishment consumed 86 job outcomes across five lanes
(`docs/proof-graph.yaml` `metadata.last_replenishment`). Not one produced a
mechanism uniform across profiles or carriers. Every reviewed result is a
compatibility statement at its scope or a scoped no-go. The recurring
pattern is the same in every lane: local, formal, valuative, ramification,
different/Fitting, Picard, lattice and monodromy data of a hypothetical
Keller pair are all satisfiable by a hostile control that is not a Keller
pair. Each packet ends with the same sentence in different words: only full
polynomiality of the original source pair distinguishes the control.

The queue is therefore a good falsifier and a poor discoverer. This round
asks for a mechanism that passes the bar below, or an argument that none of
the named shapes can.

## Frontier packet

```text
TERMINAL CLAIM: docs/target.md, verbatim. For every P,Q in C[x,y] with
  P_x Q_y - P_y Q_x = kappa in C*, construct g1,g2 in C[r,s] with the four
  polynomial inverse identities, or exhibit exact P,Q with a rigorous
  noninvertibility certificate. No degree bound, no genericity, no
  properness, no Galois or grading hypothesis. mu=[L:K] is field degree.
  R=C[P,Q] subset S=C[x,y], K=Frac(R), L=Frac(S), A = integral closure of R
  in L, X=Spec S subset Y=Spec A. B is the Keller-lift image, not A.

ESTABLISHED (only what this round uses; all reviewed unless marked):
  E1 All-chart gluing: the source-field intersection of the admitted W16
     charts is exactly A; with nonempty missing boundary, A is strictly
     smaller than S. (W16/inverse-consumer/multichart-gluing-20260925)
  E2 All-tail nonintegrality: for every pair in the selected carrier with
     J=kappa!=0, 1/s is not integral over R. Consequence: no route can
     derive integrality of a reciprocal for a pair that exists; only a
     same-pair inconsistency proof excludes. (W16/all-row-algebra/
     continued-tail-bound-20260925, review accepted as scoped theorem)
  E3 Moskowicz arXiv:1810.08202v2 Thm 2.6/2.7 excludes G=gcd(d,deg rho)
     in {1,2} for nonconstant rho and every pair with one partial degree 2;
     the live q=1 source class has G>=3. (W16_MOSKOWICZ_SOURCE_DEGREE_FILTER)
  E4 UFC: k_D0=e0-1<=mu-1 is reviewed; every linear, pointwise, lattice,
     Picard and monodromy mechanism is retired by scoped no-gos; the
     consumer reduces to one missing theorem: divisorwise sign q_E<=M_E on
     H_P and p_E<=M_E on H_Q implies mu=1. (UFC/ufc-consumer/*)
  E5 Covering: conditional on the complete degree-eleven R4 carrier,
     inertia (2,1^9) forces monodromy S_11 and the other inertia is
     (3,3,1^5); the first gap is source admission, i.e. whether any actual
     Keller pair realizes the carrier. (COVERING_GLOBAL/source-geometry-
     imports/continuation-20260925, PASS WITH SCOPE)
  E6 Row-8c: m=9 factor coefficient tables and m=7 conductor/duality are
     exact and exhausted at their scopes; nothing global follows.

FIRST GAP: no invariant computed from local, formal, valuative,
  ramification, different/Fitting, Picard/monodromy or finite-jet data of a
  hypothetical Keller pair separates the polynomial case from the hostile
  controls H1-H4 below. Every consumer that reaches a contradiction needs a
  source-global input that no packet supplies.

FALSIFIER (for any proposal): a hostile control among H1-H4, or a new one
  of the same kind, on which the proposed invariant or implication holds
  unchanged.

FORBIDDEN INFERENCES: see the list below; they are exact, not subject areas.

CHECK: the separation table (bar B1) computed or argued on each of H1-H4.
```

## The four hostile controls

Each is exact and lives in the repository. A proposal must be evaluated on
all four.

- **H1 Rational W16 model with exact Jacobian.** `z=1+x^2 y`,
  `P=x^2 z^4+4z`, `Q=x^3 z^6+6x z^3+6/x`, `J_(x,y)(P,Q)=24`. Finite quotient
  germ, invariant germs and exact chart Jacobian all hold; `x*Q` has residue 6
  along the retained line `x=0`, so Q has an affine pole. Source:
  `research/jobs/W16/strategy-astra-max-20260925/continuation-c1feaf2/strategy-memo.md`
  and `children/finite-quotient-germ/result.md` (finite invariant germ
  `F=c^4+4u^k c`, `H=c^6+6u^k c^3+6u^(2k)`, `J=-48k u^(e-1)`).
- **H2 Hostile two-prime ledger.** A formal codimension-one assignment with
  two missing primes `(q,e,f)=(1,2,1),(2,3,1)` and `v(D_b)=(1,4)` meeting
  every reviewed exact-J, ramification/Fitting, norm/discriminant and
  trace-dual inequality with the source-open denominator a non-unit. It is
  a ledger, not a ring. Source:
  `research/jobs/W16/normalization-exact-j-defect/cross-prime-denominator/children/hostile-valuation-ledger/result.md`.
- **H3 Rational full-J families with affine poles.** Kummer family
  `x=s^(-1)+s^(n-1) t`, `y=s`, `P=t`, `Q=t^3+s^n/n` with `k_D0=n-1` and polar
  divisor `q=n`; and `P=y/x`, `Q=-x^2/2`. Sources:
  `research/jobs/UFC/relative-picard/picard-countercontrol/result.md`,
  `research/jobs/UFC/global-differentials/volume-poles/continuation-20260925/result.md`.
- **H4 Formal mu=2 sign-compatible ledger.** One `E` in `H_P`, one `E'` in
  `H_Q` with `(q,d,m)=(2,1,2)`, one missing prime with `e_1=m_1=f_1=1`,
  satisfying both sign inequalities and the reviewed polar,
  coordinate-degree and Euler equations; not glued to any surface. Source:
  `research/jobs/UFC/ufc-consumer/consumer-adversary/result.md`.

### Controller addendum after the strategist responses

- **H5 (new, exact; supplied by the Opus response).** The target-plane
  section `{2a - b + 3c = 5}` of the repository's three-variable
  counterexample (`docs/control-normalization.md` Theorem C, Jacobian -2,
  field degree 3): the preimage `V` is a smooth surface with `pi_1(V) = 1`,
  constant units, `H_2(V) = Z^3`, `chi(V) = 4`, carrying a nonproper etale
  degree-three map to the plane. Exact check:
  `opus/h5_plane_section_check.py`. Any topological mechanism must fail on
  H5, hence must consume `chi(A^2) = 1` or the end of the plane; `pi_1`,
  units or filling conditions alone do not separate it.
- **H4 caveat.** For any mechanism that includes Zariski-Nagata purity, H4 is
  not a valid control: `mu = 2` with a single unramified missing prime
  contradicts purity with `pi_1(A^2) = 1`, and Orevkov already excludes
  `mu = 2, 3`. Treat H4 as a control only for mechanisms that do not use
  purity, or regenerate it with `mu >= 5` and some `e >= 2`.
- **Controls supplied by the falsification review** (`review-astra/review.md`),
  all exact over Q and to be tested before H1-H4 by any future proposal:
  - **H6, two-knot degree-eleven end control.** `T(x,y) = (x^10/y, y^2/x^9)`,
    `J(T) = 11`, regular on `(C*)^2`; with `x = a^2 b`, `y = a^9 b^10` it is
    `(a^11, b^11)`, finite normalizer `A^2/mu_11` with the lens-space end of
    `1/11(1,9)`. Its end cover passes QHS, GEN and EMB (`H_1 = Z/11`, Hopf-link
    exterior). Both outputs have affine poles.
  - **H7, rational centre control.** `F = (y^5, (y^10 - x - 1/y)/(5y^4))`,
    `J = 1`, `mu = 5`: on the tight model `P^2` its single boundary prime
    contracts to a point carrying a rigid superattracting germ that preserves
    the volume form, while the missing divisor with `A = e = 5`, `d(F,v) = 0`
    is centred at a different point. Every-prime contraction, the fixed-germ
    volume identity and a positive-discrepancy missing centre coexist.
  - **H8, volume-preserving divisorial germ.** `G(u,w) = (u^2 w, 2w)` preserves
    `(du/u) ^ (dw/w^2)` with transverse index 2 and residue degree 1; in plane
    coordinates `(x^3 y, 1/(2x^2))`, `J = 1`, field degree 2.
- Mandatory additional controls for topological or dynamical mechanisms:
  Vitushkin's non-algebraic three-sheeted realization, the Dubouloz-Palka
  nonproper etale endomorphisms (Adv. Math. 339 (2018), Thms A-C), and
  Orevkov's JC-at-infinity germs.

## Admission bar

A mechanism is admitted to a pilot package only if it passes all five.

- **B1 Separation.** State the invariant or implication so that it is
  computable on H1-H4, or provably inapplicable to a control for a reason
  that itself uses polynomiality. Show that it fails on each control and
  name the failing step. A table with four rows is required.
- **B2 Not reducible.** It is not a finite jet, valuation vector,
  ramification, different or Fitting datum, determinant, trace or norm
  identity, scalar Riemann-Hurwitz count, generic-class Picard or monodromy
  datum, or Groebner certificate on a fixed profile. Each of these now has
  a counter-model in the repository.
- **B3 Global input.** It uses at least one global property of the source
  plane as a hypothesis, stated exactly: polynomiality of both P and Q on all
  of A^2; units, Pic, or pi_1 of A^2 or of the complement of an actual
  boundary curve; properness or degree growth of the map; or the whole-pair
  Keller identity as one equation in S rather than chartwise.
- **B4 Not JC2 in disguise.** The intermediate claim is strictly weaker than
  the target, or it is a new equivalence with a named attack that the
  equivalence makes available. Say which.
- **B5 Executable.** A first falsifier, a two-day checkpoint sized for one
  Luna worker, and an independent oracle or review contract.

## Forbidden inferences and negative space

Exact retired inferences, not subject areas:

- Artin approximation or formal solvability implies a global polynomial
  source; finite normalization plus normal source implies lifted derivations
  preserve the normalization (`docs/obstructions.md` section 1).
- A raw support-width or degree bound from finite marks (marked shears
  inflate widths while preserving finite data).
- Bodin-Tibar deformation as an automatic based-action bridge.
- Pure Euler, Bezout or dual-graph squeezes; positive-characteristic
  deformation then lift; more pointwise Jacobian jets.
- Integrality of a reciprocal for an existing pair (E2).
- First-layer, top-cap, E-row-only, first-forcing or Bezout-cofactor
  obstructions on the delta-one profiles; scalar norm, discriminant,
  different or trace-dual contradictions; finiteness-only germ
  obstructions; beta-free lower-row subtraction (all retired 2026-09-25).
- Rational linear branch sums, left-kernel eliminations, modular fibre
  stacking, affine Jacobian/Fitting lengths, rank-two log lattices, and
  relative Picard or monodromy classes for a UFC sign.
- Coprime residue-one trace import at f_E=2; relabelled Euler ledgers;
  conductor saturation and finite duality for the row-8c bridge; the
  all-layer Laurent scalar projection.

Inventories to search before ranking anything near the top:
`docs/unorthodox-ideas.md` (two banks of 84 proposals with dispositions),
`docs/obstructions.md`, `docs/lifts-cannot-escape-jc2-20260922.md`,
`docs/hard-blockers-20260914.md`, `docs/strategy-review-20260921-bp24.md`,
`research/coord-20260924/strategy-round/synthesis/unified-strategy.md`, and
`metadata.last_replenishment.screened_mechanisms` in `docs/proof-graph.yaml`
(this and the previous list at `git show 7bc628e6:docs/proof-graph.yaml`).

## Required output from each strategist

At most 220 lines, labelled STRATEGY/PROPOSAL throughout.

1. Up to three mechanisms. For each: name; exact statement with
   quantifiers; the global input used (B3); the four-row separation table
   (B1) with the computation or the reason per control; why it is not
   reducible (B2); relation to the target (B4); nearest prior attempt in the
   negative space and what is different; first falsifier; two-day checkpoint
   with output path; literature at theorem, version and hypothesis level
   with the actual-source adapter still missing.
2. Adversarial self-assessment: likeliest hidden assumption; the first
   observation that would make you abandon each mechanism.
3. One-paragraph verdict: is any mechanism worth one pilot package now, and
   if not, what is the exact missing external input.

No proof claims, no promotion, no edits outside the assigned output path.
