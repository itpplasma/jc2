# Strategy round 2026-09-25: controller synthesis

Base `b0a75568590c51ad77e8bad553e75a6602b5c758`. Inputs: `admission-card.md`,
`prompt.md`, three independent strategist responses (`astra-result.md`,
`fable-result.md`, `opus-result.md`), the reviewed 9 September iteration
packet at the archive commit
(`git show c63b7036:research/keller-iteration-discrepancy-20260909.md`),
and the controller's own read of Favre-Jonsson, *Dynamical compactifications
of C^2*, Ann. of Math. 173 (2011), at the local text
`research/coord-20260924/queue-refresh-astra/literature/favre-jonsson-2011.txt`.
Everything below is STRATEGY/PROPOSAL until the review section says
otherwise. Nothing here promotes a theorem.

## 1. The bar applied to the Astra Max response

- **A1, whole-source derivations and a finite Gauss-Manin lattice.** Not
  admitted, as the author recommends. The separation table is
  inapplicability by polynomiality only, and the conclusion (lattice
  preservation reaching Friedland's coordinate criterion) is the old terminal
  producer restated. Nearest negative space: `docs/keller-gauss-manin-poles.md`,
  `docs/obstructions.md` section 1, BP23 AT-02/AT-07.
- **A2, maximum topological degree regime `mu = lambda_1^2`.** Subsumed
  by a reviewed result. The 9 September packet proves, with independent
  review, `mu^n <= 2 deg(F^n)`, hence `mu <= lambda` for every Keller map,
  and states explicitly that `mu > 1` gives `mu < lambda^2`. So the regime
  `lambda_2 = lambda_1^2` contains no Keller map with `mu > 1`, and the
  proposed adapter to Theorem C would only re-derive an empty case. Astra
  named exactly this retirement condition ("an already completed adapter at
  the frozen base would instead retire this as duplicate work"). Retired as
  duplicate; the `astra/exact-checks.py` calibrations are kept as controls.
- **A3, retained-meridian filling of the actual R4 cover.** Deferred, as the
  author recommends. The diagnostic `Pi_fill = 1` (fill the stabilizer
  subgroup by the based meridians of the retained source curves; the result
  must be trivial because the source is `A^2`) is a correct necessary
  condition and the cleanest statement so far of what seed B has to compute.
  It fails B5 today: the degree-eleven carrier is a contract, not an actual
  curve `D u D'` with a presentation, so there is nothing to run. It reopens
  the moment the covering admission audit produces an actual member of the
  carrier class.

## 2. What the primary source leaves unconsumed

The repository consumed Favre-Jonsson twice before: the node-wise thinness
identity (`research/coord-20260922/cr1-valuative-tree-jacobian`, scoped
no-go: it holds in every dimension and on `C x C*` pairs) and the scalar
degree-growth comparisons (`research/coord-20260922/iterates`, no
contradiction; every comparison reduces to `mu <= lambda`). The reviewed
9 September packet established, for a Keller map with `mu > 1`:

```text
(R1) mu <= lambda, lambda > 1, hence lambda_2 < lambda_1^2 always.
(R2) The eigenvaluation nu* exists and is unique (FJ Thm 2.4); A(nu*) = 0
     from A(F_* nu) = A(nu) + nu(J_F) with J_F constant.
(R3) lambda is an integer; nu* is divisorial or infinitely singular
     (irrational excluded by A(nu*) = 0 rational; FJ Prop 2.5).
(R4) nu* divisorial  =>  lambda = mu.   mu < lambda  =>  nu* infinitely singular.
```

None of (R1)-(R4) is registered as a graph node; the file survives only at
the archive commit. What the paper proves beyond these scalar facts, and
what no repository packet has used, is the **normal form of the whole map
at infinity in each surviving regime**:

- Divisorial regime (`lambda = mu`): Theorems 4.1 and 4.3. There is a tight
  compactification `X` of the source plane, a prime `E*` with `F~(E*) = E*`,
  a point `p` on `E*` at which some iterate `F~^n` is a holomorphic germ,
  and every other prime `E` of `X` satisfies `F~^n(E) = E*` or is contracted
  by `F~^n` to `p` (Thm 4.1, `nu*` an end of `V_1`) or to a point of `E*`
  where all iterates are holomorphic (Thm 4.3, not an end). The only
  alternative is polynomial conjugacy to a skew product `(P(x), Q(x,y))`,
  which the chain rule excludes for a constant nonzero Jacobian unless the
  map is affine in `y`, hence an automorphism.
- Infinitely singular regime (`mu < lambda`): the lift has a rigid
  superattracting fixed germ at a point `p` of a tight compactification, and
  every prime with positive skewness is eventually contracted to `p`; a
  prime with zero skewness is a rational pencil valuation, and if it is
  fixed the map is again a skew product (FJ section 3, Thm 2.4(b),(c),
  Prop 2.7, [30] Thm 7.7). Example 2.12 shows automorphisms with
  `lambda_1 > 1` sit here with `alpha(nu*) = 0`; Prop 2.8 says an
  eigenvaluation with `alpha(nu*) > 0 = A(nu*)` is exactly a counterexample.

Two global facts enter that no local chart, valuation vector or finite jet
carries: the whole-plane iterate `F^n` acting on one compactification, and
the source volume form `dx ^ dy` transported by the same iterate with
`F~^* omega = kappa^n omega`. Because `A(nu*) = 0`, the form has a simple
pole along `E*` (divisorial case), so the holomorphic germ at `p` preserves
a logarithmic volume form up to the constant `kappa^n`. Meanwhile every
missing boundary valuation `v` has `A(v) = e > 0` and `d(F, v) = 0` (its image
is an affine curve, FJ Prop 2.1), so it lies outside `V_1` and is never a
prime of the tight model that maps to `E*`. The first unsupported implication
of the round is whether these two facts, together with Theorem 4.1(i), are
compatible on one actual Keller map with `mu > 1`. Nobody has written the
germ at `p` with the volume-form constraint and the missing-valuation
centres in the same model.

## 3. Separation and reducibility of the normal-form mechanism

- H1 and H3 are rational maps of the plane with an affine pole; the pullback
  `F^*: S -> S` and the operator `F_*` on `V_1` with `d(F, .) > 0` (FJ Prop
  2.2) require a polynomial endomorphism of one plane. This is the permitted
  polynomiality-based inapplicability, and it is thin: the review must test
  whether the germ-level argument at `p` secretly uses only local data, in
  which case a rational constant-Jacobian map extending to a compactification
  with the same normal form satisfies it (a B2 failure).
- H2 and H4 are ledgers without a map; the eigenvaluation is undefined on
  them. Inapplicable, not separated.
- Not reducible (B2) as stated: the normal form is a statement about all
  primes of one compactification under one iterate, not a valuation vector
  or jet. B3 holds: the global inputs are polynomiality of the iterates and
  the whole-pair Keller identity transported to the compactification. B4:
  the divisorial regime `lambda = mu` is strictly narrower than the target;
  the infinitely singular regime is the residual and is stated as such.

## 4. Candidate pilot (admission pending the review in section 6)

Package `eigenvaluation-normal-form`, consumer VALUATIVE_DYNAMICS, seven
jobs, each a bounded Luna task:

1. `register-reviewed-facts`: restate (R1)-(R4) from the archived reviewed
   packet as one scoped statement with exact hypotheses and the FJ
   propositions used; falsifier: a hypothesis of the horizontal-boundary
   estimate not met by an arbitrary Keller map.
2. `divisorial-normal-form`: apply Theorems 4.1/4.3 to a Keller map with
   `lambda = mu > 1`, exclude the skew-product branch by the chain rule, and
   write the exact structure `(X, E*, p, n)`; falsifier: the skew-product
   branch survives with constant Jacobian.
3. `fixed-germ-volume-constraint`: at `p`, derive every constraint the
   identity `F~^{n*} omega = kappa^n omega` with `ord_{E*} omega = -1` imposes
   on the holomorphic germ (restriction to `E*`, normal derivative, degree of
   `F~|E*`), and test it against `F~(E*) = E*` of degree `lambda`; falsifier:
   a germ satisfying all constraints exists with `mu > 1` data.
4. `missing-valuation-centres`: locate the centres on `X` of all missing
   boundary valuations (`A(v) = e > 0`, `d(F, v) = 0`) and test whether
   Theorem 4.1(i) or 4.3(i) is compatible with a prime whose image is an
   affine curve; falsifier: a consistent placement of every missing centre.
5. `infinitely-singular-normal-form`: write the rigid superattracting germ of
   the `mu < lambda` regime with the same volume-form constraint and record
   the exact residual; falsifier: a germ meeting all constraints.
6. `rational-normal-form-control`: construct a rational constant-Jacobian
   map (H1 type) that extends to a compactification with the divisorial
   normal form, or prove the normal form needs polynomiality at a named step;
   this is the B2 test and the first job to run.
7. `consumer-and-coverage`: state exactly what a contradiction in jobs 3-4
   proves (JC2 for the divisorial regime `lambda = mu`, i.e. for every Keller
   map whose eigenvaluation is divisorial) and what the infinitely singular
   residual is; falsifier: a Keller automorphism violating a proposed
   necessary condition.

If admitted, the leverage prior of VALUATIVE_DYNAMICS moves from 1 to 3 so
that one lead anchors in this package; nothing else in that lane changes.

## 5. The Fable and Opus responses against the bar

- **Fable, seed A.** Admits nothing, and gives the reason as a structural
  claim worth keeping (Claim S, `fable-result.md` section 0): every
  Keller-lift module invariant proposed so far (Gauss-Manin system, residues,
  Fourier transform, characteristic cycle, Hodge and weight filtrations,
  division indices) is a function of three data: the rank `mu-1` permutation
  local system of the etale cover, the codimension-one germs at the missing
  primes, and `H^*_dR(A^2) = C`. That is exactly why the ledgers H2 and H4
  satisfy all of them. Two bounded filters are offered (IGM, weight-graded
  Gauss-Manin conditions, inside the covering admission audit; MFC, a P-only
  multiplicity test that detects H1's affine pole from P alone, inside W16
  chart admission); both are filters, not discoverers, and are recorded here
  as available bounded jobs rather than admitted now. Missing external
  input named: a structure theorem for normal affine surfaces containing
  `A^2` with reducible boundary (the many-prime extension of
  Borisov-Gabber-Vasiu arXiv:2609.05746v1 Thm 11.2).
- **Opus, seed B.** One pilot passes its own tables: **M1**, the full-end
  battery on the degree-eleven R4 carrier. The branched cover `Sigma` of the
  three-sphere at infinity over the link of the nonproper curve must be a
  rational homology sphere (pi1-covering Thm 4(c)), have `H_1` generated by
  the two missing-prime knots (pi1-lattice 6.1), and embed in `S^3` minus
  those knots (Budney 2006 Prop 3.2, one new lemma). It reads the monodromy
  only at infinity, so one run covers every second component `D'` at once,
  and it replaces the Stein-trace import that fails on this carrier because
  `f_E = 2`. Strictly weaker than the target; two-dimensional input is the
  `S^3` end and `b^+ = 1` of any good compactification. Its uniform version
  M2 fails B4 (with the end condition it is Ramanujam, i.e. the target;
  without it, stronger than the target). Opus also supplies **H5**, an exact
  control with a simply connected source: the target-plane section
  `{2a - b + 3c = 5}` of the repository's three-variable counterexample
  (`docs/control-normalization.md` Thm C) is a smooth surface with
  `pi_1 = 1`, constant units, `H_2 = Z^3`, `chi = 4`, carrying a nonproper
  etale degree-three map to `A^2`. Every `pi_1`-only, units-only or
  filling-only mechanism is falsified by it; a topological mechanism must
  consume `chi(A^2) = 1` or the end. Opus further shows **H4 is not a valid
  control** for any mechanism that includes purity: `mu = 2` with a single
  unramified missing prime contradicts Zariski-Nagata purity with
  `pi_1(A^2) = 1`, and Orevkov already excludes `mu = 2, 3`; the ledger
  should be regenerated with `mu >= 5` and some `e >= 2`. Missing external
  input named: a realizability criterion for Keller-type representations on
  complements of curves with `A^1`-parametrized components, since Zariski
  pairs show the complement group is not determined by the combinatorial
  profile that every current ledger computes.
- **Where the three agree.** No uniform mechanism in seeds A or B passes B4;
  the four hostile controls are separated by every proposal only through the
  polynomiality hypothesis, so the card's H1-H4 cannot test a topological or
  dynamical mechanism on their own; H5 and the Dubouloz-Palka endomorphisms
  are the controls that can. Fable and Opus both keep VALUATIVE_DYNAMICS at
  prior 1 on the ground that the eigenvaluation theory separates the controls
  by hypothesis only; neither examined the Favre-Jonsson normal-form
  theorems of section 2, which is the point the review must settle.

## 6. Candidates submitted to the fresh Astra Max falsification pass

- **C1, Opus M1** (`opus-result.md` section 2): full-end battery on the R4
  carrier. Proposed package `r4-full-end-battery`, consumer
  COVERING_R4_RESIDUAL, disjoint from `r4-carrier-inertia` (which owns the
  Hurwitz tuple existence and affine incidence tests).
- **C2, the Favre-Jonsson normal-form pilot** (section 4 above): package
  `eigenvaluation-normal-form`, consumer VALUATIVE_DYNAMICS. Its B2 status is
  the open question: does the fixed-germ volume constraint use polynomiality
  beyond the hypothesis, or does a rational constant-Jacobian map with the
  same normal form satisfy it.
- **C3, Astra A3** (retained-meridian filling): deferred until an actual
  member of the carrier class exists; not submitted as a pilot.
- **Not submitted:** A1, A2 (empty regime), M2, and all seed-A shapes.

Decision rule: a candidate is admitted only with verdict SURVIVES B1-B4 from
the review; REDUCES or EQUIVALENT TO TARGET retires it at scope with the
reviewer's named datum recorded; FAILS B1 with a control retires it and adds
the control to the card.

## 7. Review outcome and controller decision

The fresh Astra Max falsification pass (`review-astra/review.md`) returns
**zero mechanisms surviving B1-B4 as submitted**, each with an exact control:

- **C1 (Opus M1) FAILS B1.** The two-knot degree-eleven rational control
  `T(x,y) = (x^10/y, y^2/x^9)`, `J(T) = 11`, on its regular domain `(C*)^2`,
  has finite normalizer `A^2/mu_11` with the lens-space end of `1/11(1,9)`;
  its cover passes QHS, GEN and EMB with `H_1 = Z/11` and a Hopf-link
  exterior. The battery alone does not separate; the plane-acyclicity input
  enters only through the full core-rank theorem, which needs finite
  singularity data and so defeats the infinity-only claim. First unsupported
  inference: the Budney step needs the actual embedding of the knot exterior
  in `S^3` through a possibly singular `Y`.
- **C2 (Favre-Jonsson normal form) REDUCES.** Two corrections to section 2
  and 4 of this synthesis: the eigenvalue `lambda` is the transverse index
  `e` of the invariant prime, not the degree of `F~|E*`; with `e = lambda = mu`
  the residue degree is `f = 1`, so job 3 inserted a false premise. And
  `A(nu*) = 0` puts a divisorial eigenvaluation at an end of `V_1`, so
  Theorem 4.3 has no Keller case. Exact controls: the germ
  `G(u,w) = (u^2 w, 2w)` preserves `(du/u) ^ (dw/w^2)` with `e = 2, f = 1`
  (rational plane pair `(x^3 y, 1/(2x^2))`, `J = 1`, field degree 2); and the
  single rational pair `F = (y^5, (y^10 - x - 1/y)/(5y^4))`, `J = 1`, `mu = 5`,
  whose tight model is `P^2` with a rigid superattracting volume-preserving
  germ at one boundary point while its missing divisor (`A = e = 5`,
  `d(F,v) = 0`) is centred at a different point. So every-prime contraction,
  the fixed-germ volume identity and a positive-discrepancy missing centre
  coexist exactly. The infinitely singular computation is already in the
  archived 9 September packet, equations (9)-(11). The still-missing input is
  a restriction from the entire polynomial endomorphism on the point-centred
  escaping branches, beyond these identities.
- **C3 (retained-meridian filling) FAILS B1** by H5: `Pi_fill = pi_1(V) = 1`
  on the simply connected non-plane source, so trivial filling is not a
  plane discriminator.

**Decision.** No pilot package is admitted; VALUATIVE_DYNAMICS stays at
prior 1 and COVERING_R4_RESIDUAL at 4. The review's single next executable
falsifier is admitted as one job on the existing `r4-carrier-inertia`
package: for `D' = (t^4, t^6 + t)` (affine intersection number 7 with the
cusp), derive the infinity-link presentation, enumerate `S_11` peripheral
representations satisfying M1(a)-(d), and seek one cover passing QHS, GEN and
a certified EMB, with the `T` control required to pass and H5 required to
fail at the rank step. The three new exact controls are added to the
admission card. The two proposed packages remain in the round's scratch
record only.

**What the round establishes for the next one.** The three strategists and
the reviewer converge on the same statement of the wall, now with exact
witnesses at every level: every invariant computed from the covering local
system, codimension-one germs, valuation dynamics at infinity, or the end
of the plane is realized by a rational constant-Jacobian map with an affine
pole or by a simply connected non-plane source. The missing external inputs
named are (Fable) a structure theorem for normal affine surfaces containing
`A^2` with reducible boundary, (Opus) a realizability criterion for
Keller-type representations on complements of curves with `A^1`-parametrized
components, and (Astra review) a restriction from the entire polynomial
endomorphism on point-centred escaping branches. A future proposal should
be tested first on `T`, the `mu = 5` centre control and H5, before H1-H4.
