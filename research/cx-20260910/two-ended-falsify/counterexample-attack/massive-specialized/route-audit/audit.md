# Route audit: proof and counterexample tracks

2026-09-10. Audit input: repository head `d813b92afc0f9b56055f10fe8e68be5798f02370`, including the completed intersection packet. Controller owns integration. This audit changes no dashboard, prior search data, or external ledger.

The present work does not prove or refute JC2. The most defensible proof attack is now valuation accounting in the ORIGINAL critical algebra, with its actual finite-source part removed. The most defensible construction attack is algebraic solution of the exceptional HIGH-coefficient locus, followed by simultaneous full-tail equations with ONE set of Magnus constants and exact original Q descent. Neither has a known final bridge. Search volume alone does not supply one.

## Scope and status discipline

The audit follows the repository's mathematical dependency graph: `PLAN.md`, `docs/target.md`, the scalar-tail theorem packet, the coefficient-ring/globalization packet, two-ended finite-order/module/audit/jet packets, completed search arguments and certificates, the CX/family/Hilbert closure reports, the original-normalization frontier and producer obstructions, and the counterexample literature intake and external-results ledger. Historical dashboards and raw repeated cluster logs are provenance, not additional independent theorems. This is a route audit, not a line-by-line independent reproof of every historical proof or a replay of every modular case.

Labels below mean:

- **PROVED HERE:** the explicitly written author proofs in `new-lemmas.md`; independent mathematical review remains pending.
- **CHECKED COMPUTATION:** exact behavioral checks in `check.py`/`evidence.json`, or the specifically scoped existing search checks.
- **QUOTED AND CHECKED:** a primary statement whose scope is checked in the literature packet; this does not mean its entire proof was reproduced.
- **CONDITIONAL:** a specified implication with an unproved premise.
- **REFUTED:** the stated inference fails on an identified exact control.
- **OPEN:** neither construction nor exclusion is available.

The immutable positive endpoint is all four polynomial inverse identities of `docs/target.md`. The negative endpoint is an exact original-plane polynomial Keller map with independently certified noninvertibility. Constant Jacobian alone is not a counterexample; an inverse-sheet degree of an auxiliary punctured surface is not its plane degree.

## What the completed search actually says

`../intersection-result.json`, `../intersection-argument.md`, `../intersection-evidence.json`, and `../intersection-gcd-replay.json` close 8,503,056 families, each allowing ALL six lower coefficients over C and ALL permitted complex Magnus constants. They fix the six high coefficients to integers in [-4,4], signs of the core, four sectors `(alpha,beta)=(5,9),(5,11),(7,9),(7,11)`, and `(p,q)=(6,9)`.

There were 8,502,686 modular fixed-degree Sylvester exclusions, 354 exact rational-polynomial gcd exclusions, 16 high-zero theorem exclusions, and zero unresolved families. The independent 30-control oracle passed on both architectures; all 354 exceptional rational gcds were independently replayed. The aggregate record does not claim a second independent replay of all 8.5 million modular certificates. Jobs were scluster 2600893 and acluster 21749963.

This is substantially stronger than the earlier 4,518,872,583,696-tuple bounded integer census in the SAME family. Do not count the latter as new territory or search those six lower coefficients again. It does not close arbitrary complex HIGH coefficients, other support monomials, p/q sectors, or all post-125 polynomials. The all-complex qualification applies to the six LOW coefficients. The lack of survivors is evidence against this sparse family, not evidence for a universal JC2 theorem.

## A. Ranked positive proof mechanisms

### A1. Separate actual finite-source critical branches before boundary accounting

**Rank 1; OPEN finish, with a new scoped accounting lemma.** Inputs: `research/cx-20260910/two-ended-falsify/module-attack/multiplication-module.md` and its companion `hensel-split.md`, `research/residual-escape-globalization-20260910/bridge.md`, and `OUTCOME.md` in the falsify root.

The strongest established algebra is multiplication by B_w in E=C[x,w]/(A_w/n), its Smith data, and V B_w=c x^H in E. With s distinct roots of A(0,w), the off-root block has s-1 Smith exponents H; root exponents lie between 1 and H-1. Off-root branches have target poles and cannot represent finite-target escape.

**First failed inference:** a root of A(0,w) is therefore a removed boundary component of the actual inverse-sheet normalization. It need not be. One must still impose BOTH target valuation inequalities and original-source escape, retaining residue degrees and all components. The critical algebra is not the inverse-sheet normalization.

**New ingredient delivered:** `new-lemmas.md` A proves that, when P_y(0,y) is nonzero and r=deg_y P(0,y)-1, the critical roots with finite ORIGINAL y contribute exactly `(b-1)r` to the derivative-resultant valuation. Consequently

    N = H(s-1) + (b-1)r + N_remaining,
    n-s-r <= N_remaining <= (H-1)(n-s-r).

This is determinant accounting, not a claim about individual invariant factors. Correction from the subsequent critical continuation: the symmetric Q finite-source norm is valid, but its Smith lower bound does not transfer automatically. Both critical cokernels are the same module, with m-n additional unit Smith factors on the Q side. The exact plane automorphism in that note has P-side Smith exponents (6,6,9), not (7,7,7), refuting the stronger uniform-exponent claim. It also has the full plane Jacobian identity and a proper-power special fiber. The finite-source norm identity survives that control.

**Precise reopening/next experiment:** calculate, over a fixed full-tail component, the joint valuations of x, w-kappa, Ahat, Bhat on the REMAINING critical factors, and compare the symmetric P/Q decompositions. Separate target-infinite from target-finite roots before assigning boundary weights. A useful new theorem must constrain this residual joint valuation data using both full tail systems/descent; another interval for its total determinant alone is insufficient. The lemma does not assert that the two new intervals are disjoint in the residual sector.

**Controls/literature:** no smooth/free-to-degree-one inference survives `docs/control-normalization.md`. The new argument uses the original two-variable Jacobian on the critical algebra, so makes no dimension-independent exclusion. The local norm calculation uses standard ideas; no priority claim is made.

### A2. Exclude a fixed-nonzero-Magnus Kummer component by controlled specialization

**Rank 2; CONDITIONAL.** Inputs: `research/scalar-tail-descent-20260910/theorems.md` Sections 1–4 and 7; `research/residual-escape-globalization-20260910/`; `jet-controls/homogeneous-cover-bound.md`; the coefficient-ring theorem in `research/residual-escape-globalization-20260910/bridge.md`.

The full tail complete intersection, exact degree L coefficient field, coefficient ring C[z,z^-1], and two proper-power degenerations are genuinely restrictive together. The homogeneous zero-Magnus fiber already has a covering-degree obstruction. This is stronger than the former resonance-regularity hope.

**First failed inference:** scale the constants to zero and conclude the same degree-L component survives there. Scaling moves between different fixed-Magnus fibers; components may leave the affine chart, split, acquire nonreduced structure, or change the relevant degree. The recorded homogeneous obstruction does not exclude a nonzero-constant fiber.

**Precise reopening condition:** a compactified, flat family of the selected components with a proved specialization statement preserving enough of the marked degree, descent jets, and both ends to apply the homogeneous obstruction. All components at infinity must be accounted for. Merely invoking semicontinuity, finiteness over C(s), or smoothness of the generic fiber supplies none of those conclusions.

**Falsification experiment:** construct and resolve the graph of a one-parameter Magnus scaling in a genuinely nonzero-constant exact tail control, recording components and degrees at zero and infinity. The W=t²-v^-2 control is available to test implementation, but its scalar exponent is incompatible with the admissible L and hence cannot certify the residual hypothesis. A deformation whose missing mass simply escapes has diagnosed the obstruction, not disproved the full conditional route.

**Literature/controls:** finiteness or zero-dimensional polynomial encodings themselves are prior art, including the primary paper [A system of polynomial equations related to the Jacobian conjecture](https://arxiv.org/abs/1406.0886). The possible extra content is the exact fixed-constant/descent/two-end specialization theorem, which is OPEN.

### A3. Compare the true tail multiplication module with the selected order's contact defect

**Rank 3; CONDITIONAL, lower priority than A1.** Inputs: `finite-order.md`, `audit/finite-order-review.md`, `audit/global-contact-review.md`, `jet-controls/marked-row-bound.md`, and `module-attack/multiplication-module.md`, all under the falsify root.

The audited identity is N=(L-1)+2d+e. The marked row bounds d, and the multiplication module bounds Smith exponents. These are real separate restrictions.

**First failed inference:** the annihilator of the multiplication cokernel automatically controls the trace-dual/contact quotient of the selected component. No such module identification is proved; x need not belong to the selected order. The marked-row estimate gives a LOWER bound on e, not the desired upper bound.

**Exact controls:** equation thickening F(F-X^r) preserves the selected order while increasing presentation contact. The two-component global control allows redistribution of contact between ends while its sum follows the fixed transition degree. Thus e is not intrinsic to normalization/order alone; conversely the control does not show its sum arbitrary after fixing the transition. Neither control is an actual full-tail Keller branch.

**Precise reopening condition:** an explicit map/exact sequence between the actual full-tail presentation module and the conductor/contact quotient, proved on the chosen component and compatible with both integral charts. Alternatively compute the full presentation intersection multiplicities from tail equations and descent, rather than from normalization alone. A rank or length comparison without the map is not enough.

**New useful input:** A1 distinguishes determinant contributions in the correct multiplication algebra and may prevent falsely assigning finite-source mass to presentation contact. It does not itself provide the missing map. Do not advertise a general different/conductor finish until this comparison exists.

### A4. Full-normalization global geometry informed by tail data

**Rank 4; OPEN, not a computational short finish.** Inputs: `docs/paper-frontier-checkpoint.md`, `same-normalization-infinity-balance.md`, `target-coordinate-minimum.md`, `paper-producer-obstructions.md`, `irreducible-fiber-genus.md`, and the CX necessity audit.

**First failed inferences already located:** local meridian edge counts omit conjugating paths/infinity relations; conductor zeros can be balanced by the actual pole at infinity; the common leading binomial need not be a polynomial target coordinate; integration-quotient connection bijectivity does not make that quotient finitely generated or zero. Primitive presentations introduce artificial collisions whose winding characters need not descend.

The target-coordinate-minimum theorem is stronger than merely rejecting one shear: in the nondividing-degree presentation it computes the minimum over ALL polynomial target coordinates. The log-infinity balance computes the missing pole exactly. Neither leaves a degree-only shortcut.

**Precise reopening condition:** use the tail/descent data to bound the previously uncontrolled infinity/transport terms on the SAME actual normalization, or produce a terminating nonlinear polynomial coordinate/inverse construction. Retain the genus-at-least-two frontier after the quoted low-genus exclusions. A new abstract boundary property must first survive the exact cubic three-variable control and the actual smooth affine-surface controls in `paper-producer-obstructions.md`; those already retain much more than a numerical graph.

## B. Ranked genuine counterexample construction mechanisms

These rankings are independent of A: failure of a positive argument is not positive evidence that a counterexample exists.

### B1. Solve the exceptional high-coefficient locus, then impose common-constant tails

**Rank 1; OPEN construction.** Start from `../intersection-argument.md`, `../exact_intersection.py`, and `../verify_tuple.py`. The completed gcd computation says that the tested integer high vectors do not admit even the necessary two-pencil compatibility. It suggests solving the high-vector equations algebraically, not enlarging a low-coefficient grid already closed over C.

**Precise experiment:** regard all six high coefficients as indeterminates; form the two necessary tail pencils and eliminate their shared lower parameter without fixing the high vector. Decompose the exceptional locus into rank charts, INCLUDING charts where the supposed pivot minors vanish and where degrees drop. Lift exact algebraic points or rational families on non-high-zero components. Do not saturate away all vanishing pivots and then call the complement exhaustive. A modular decomposition is discovery unless lifting/exclusion over characteristic zero is separately established.

**First failed inference:** a common pencil root at one z is a full Laurent branch. It only satisfies selected necessary equations. A second failed inference is choosing separate Magnus constants at different z samples.

**New completion tool:** `new-lemmas.md` B proves that, in the actual signed strip, m+n distinct nonzero x samples with ONE shared parameter vector certify the full scaled tail identities. Stack equations incrementally; exact inconsistency often occurs much earlier. This retains all Magnus constants, including negative-power terms that superficially look irrelevant. Q descent is then solved as coefficient divisibility, and the original P,Q Jacobian is differentiated directly. The explicit D^6+x control has solvable pointwise high tails with varying constants but no shared constants at three samples, falsifying the gluing shortcut.

**Required new ingredient:** an exceptional component or exact point surviving this shared full-tail/descent system with eta nonzero. The two proper-power ends and P descent built into the present ansatz are useful constraints but do not supply that point. Noninvertibility of an eventual exact plane Keller candidate requires a separate field-degree/fiber certificate under `docs/target.md`.

**Priority gate:** before making this family larger, determine whether its full complex high locus is confined to the already excluded high-zero/linear-remainder stratum. If it is, retire the entire family and change support, not coefficient bounds. This is the most informative next algebraic calculation.

### B2. Construct a fixed-Magnus two-ended tail curve with descent built into the parameters

**Rank 2; OPEN.** Inputs: scalar-tail theorems, `context-and-calibration.md`, `jet-controls/two-ended-arbitrary-jets.md`, the coefficient-ring theorem, and `../linear-remainder-theorem.md`.

Parameterize original P support first, convert exactly to U_j(x), and solve coupled tail equations with a single set of constants and eta!=0. Use both endpoint composition loci as boundary equations, not as a final pass/fail aesthetic. Continue algebraically through rank-deficient charts, keeping a finite Laurent support declaration or an independently proved pole bound.

**First failed inference:** arbitrarily accurate original-plane Keller jets plus both proper-power ends converge to an exact polynomial branch. The arbitrary-K control satisfies J=1 mod x^K and original descent at both ends, but a displayed higher coefficient is nonzero; its degrees grow. No fixed jet order is a complete test. The new degree-dependent completion lemma avoids this mistake, but does not construct the coefficients.

**Other closed subcase:** A=D^(2d)+R with deg_t R<=1 is excluded in the stated beta>=3 range by `linear-remainder-theorem.md`. High-zero restarts there are not promising. The small W control satisfies full tails with a lower Magnus constant, yet has the wrong scalar/descent sector; after its indicated descent chart its original Jacobian is nonconstant. It is a calibration, not an almost-counterexample.

**Precise reopening condition:** a non-linear high perturbation outside that theorem, with a proved global Laurent support bound and simultaneous solution of full tails plus Q descent. A formal solution only reopens formal deformation, not the original-plane counterexample problem.

### B3. Use original polynomial mate equations on a new full-tail-compatible support

**Rank 3; OPEN but expensive.** Inputs: `research/counterexample-target-20260910/LITERATURE-VERDICT.md`, its `literature/report.md`, `research/cx-20260910/hilbert/report.md`, and the coverage ledger.

For a fixed original P and a justified finite support of Q, [P,Q]=1 is affine linear in Q coefficients and can be tested exactly. This is a useful verifier/discovery step, not a universal finite degree bound on mates. Choose P using genuinely coupled-tail information, preferably exceptional components from B1/B2, rather than the old gradient-unit filter alone.

**First failed inference:** a critical-point-free P with favorable Newton support is near a Keller pair. The literature intake already identifies Oka/Briancon/Artal-Cassou-Nogues-Luengo antecedents and controls. Such a P may have no mate; the former examples also lay in classically excluded p sectors. Full fixed-Jacobian Groebner ideals there were (1) by known theory, so Hilbert experiments were vacuous or computationally hopeless.

**Precise reopening condition:** a P outside accepted no-retry scopes with an actual nontrivial full-tail-compatible deformation and a finite Q support dictated by its sector. Failure for one bounded Q support excludes that bounded mate problem only. A constant-Jacobian solution still must pass original-plane noninvertibility verification.

### B4. Repair a punctured-cylinder example only by changing its missing plane geometry

**Rank 4; low priority.** Inputs: calibration/globalization packets and CX/family necessity audits.

The exact Laurent controls show that coefficient-cover degree and inverse-sheet degree differ, and that two coefficient ends can have the same unmarked power limit. Deck characters constrain each endpoint separately; they do not identify it with a target-fixed automorphism or a distinct removed boundary component.

**First failed inference:** an auxiliary Laurent Keller map becomes an original plane counterexample after renaming the source chart or selecting one component. Localization does not change generic field degree; a C* factor is not A1; a plane component cannot replace the full cover.

**Precise reopening condition:** explicit original x,y polynomials P,Q and a verified nonzero constant Jacobian obtained by an actual descent transformation, retaining the full source field and all sheets. The unchanged punctured-source example cannot be promoted by coefficient-ring equality C[z,z^-1] or cyclicity. Any proposed repair must state which previously nonintegral coefficients become integral and why the Jacobian becomes constant. Without that calculation this route ranks below B1–B3.

## C. Tempered stochastic search: a discovery aid inside B1, not a replacement

**Status: DESIGN, not a launched campaign or coverage certificate.** A useful MCMC state is a canonical rational/algebraic coefficient representation on a declared, not-yet-closed support/rank chart. The archive key includes sector, support, chart, coefficients, normalization, modulus if any, and the exact oracle version. Keep the best new state per algebraic signature as well as an exact visited-state hash; near-duplicate parameterizations do not count as new families.

Use several temperatures and independent deterministic seeds/restarts. Propose small coefficient moves, support-compatible sparse moves, and algebraic moves along a solved rank-defect chart. Allow swaps between neighboring temperatures. Repeated freezing on a flat rank plateau is a reason to change the proposal/parameterization, not just multiply chain length. A normalized rank defect is an ordinal exact score; numerical closeness of a modular residue to zero is meaningless.

Stage the score and retain its entire vector:

1. Endpoint compatibility and P descent: exact zero/nonzero remainders, preferably identically enforced by the parameterization.
2. Common-pencil gcd degree and early-tail augmented-rank excess at several distinct nonzero sample values, with the SAME Magnus columns stacked. Reward genuine shared defects, not one favorable fiber.
3. Additional full-tail residual coefficients and Q-descent divisibility defects. Missing/unevaluated stages are marked unknown, never scored as zero.
4. For sufficiently advanced survivors only, exact Smith/order valuations and compatibility of both-end accounting. These are observables/necessary conditions; the contact defect is not inferred from an unrelated cokernel.

Lexicographic stage advancement plus within-stage integer penalties is safer than an arbitrary weighted sum that trades a failed descent condition against many easy zero coefficients. Boltzmann temperatures may use floating point to choose proposals; every algebraic score and every exclusion/acceptance certificate remains exact. At least two good primes help discover artifacts, but agreement modulo primes never certifies a characteristic-zero solution. Degree-preserving resultant certificates can exclude as in the completed packet; a modular survivor requires rational reconstruction or exact algebraic lifting and verification. Rational lifting alone cannot represent arbitrary complex points; use exact number fields/regular chains when necessary.

A stage-complete candidate triggers immediate exact full-tail, original Q-descent, and direct-plane-Jacobian verification. Only after those pass is it a plane Keller candidate; noninvertibility remains a distinct task. Do not stop and announce a hit for a modular rank defect, pencil gcd, or punctured-source map. Coverage records list visited states and exact theorem/certificate exclusions only; MCMC supplies no exhaustion claim, regardless of run length.

**When worthwhile:** B1 yields a positive-dimensional exceptional locus or a flexible support too large for complete elimination, and mutations preserve part of its equations. **When inferior:** a small-dimensional polynomial ideal can be decomposed exactly, or the score is generically constant rank with isolated zero-dimensional solutions. In that situation solve the exceptional equations first; unguided MCMC will almost never land exactly on them. In particular running it over the completed integer-high/all-complex-low box would knowingly repeat excluded work.

No new stochastic pilot was launched during this audit: its first nonduplicate useful domain is the unresolved complex-high exceptional locus, whose chart equations are the next exact calculation. A generic chain on the closed family would test software rather than pursue a new JC2 candidate and would delay the route verdict.

## D. Retire/reopen matrix and literature boundary

| Mechanism | Existing stronger test and first failed inference | What could legitimately reopen it |
|---|---|---|
| Resultant integer squeeze | `research/residual-escape-globalization-20260910/resultant-handle-audit.md`: derivative weight (n-1)(m-1), strengthened interval still always admits integers | New coupled valuation equalities, not another reading of the same interval |
| Fixed-depth descent jets | arbitrary-jets controls and audits: every fixed K survives with degrees growing | A degree-dependent complete check, or a new uniform theorem using extra full equations |
| Different plus normalization alone | finite-order/contact controls: presentation contact not fixed by selected normalization | Explicit full-presentation comparison/map as A3 |
| Coefficient cyclicity implies inverse-sheet cyclicity | globalization exact controls separate the three covers | An actual target-fixed action on the original field, proved independently |
| Two coefficient ends imply two distinct removed components | original-polynomial two-end control and actual valuation test | Identification in the same inverse-sheet normalization with separate centers |
| Smooth/free/CM normalization implies no boundary | `docs/control-normalization.md`, actual affine-surface controls | A new plane Keller-specific hypothesis that the controls fail |
| CX universal anatomy / family coincidence geometry | `controller/report.md`, `necessity-audit/report.md`, `family/report.md` | A proved necessity theorem for every plane counterexample, not another control pattern |
| Hilbert/Groebner on excluded toy sectors | `hilbert/report.md`: fixed-Jacobian ideal already (1), remaining computations vacuous/hopeless | A nonexcluded exact sector plus an elimination question that exploits its structure |
| Gradient-unit/support-only producer | counterexample literature verdict; known submersions are not mates | Full-tail/mate information beyond gradient units |
| Polynomial-target leading cancellation | `docs/target-coordinate-minimum.md` covers all coordinates in the nondividing case | A new boundary inequality or a legitimate polynomial inverse producer |
| Degree-only canonical infinity contradiction | `docs/same-normalization-infinity-balance.md` computes balancing poles | Extra global control of those exact infinity coefficients |
| Same sparse low-coefficient boxes | completed all-complex-low intersection packet | Complex HIGH exceptional components, changed support, or a different residual sector |

External no-retry claims remain claim-scoped. `coverage/external-results.json` distinguishes primary published reductions, pinned externally audited claims, and local checks. In particular the GGHV below-125 result leaves a specified (72,108) configuration, not all degree pairs with those numbers; concurrent polygon exclusions are operationally accepted no-retry claims, not silently promoted here to independent proof. Their charts must be translated exactly before using their predicates in our coordinates. The withdrawn gcd>=36 assertion is not admissible. Unverified Heitmann details are not an extra exclusion theorem.

Primary comparisons reopened during this audit include [the finite polynomial system paper](https://arxiv.org/abs/1406.0886), [the lower-degree-bound paper](https://arxiv.org/abs/2204.14178), and [the algorithmic approach paper](https://arxiv.org/abs/1708.07936). The broader historical comparisons are those carefully scoped in the repository literature packet. No assertion that this search architecture or the new local norm/interpolation observations are historically novel is justified by this audit.

## E. Exact next actions and stopping rules

1. Independently review `new-lemmas.md` A, especially the finite-root factor, lattice-independent determinant, and remaining-factor bounds. Replay `check.py`; do not infer individual Smith exponents from a norm.
2. On the construction track, compute the complex high-coefficient exceptional ideal for the two pencils, stratifying every rank/degree-drop chart. First answer whether any non-high-zero component remains. If not, close the full support family and change support.
3. For a remaining exact component, stack common-Magnus samples, retain eta!=0, and impose Q descent. Use the proved degree bound for a terminal full-tail check, then direct original Jacobian. Launch a tempered search only on a genuinely unresolved chart when exact elimination ceases to be effective.
4. On the proof track, compute the original finite-source critical contribution on the same component and its symmetric Q version. Work next on the remaining joint valuations and actual source/target centers. An unexplained root block or an unexplained contact defect is the first remaining bridge, not a boundary contradiction.

The practical edge is the conjunction of full tails, fixed constants, exact coefficient component, original descent, both ends, and the true multiplication module, with strong controls and no-retry knowledge. None of these singly is an unexplored substitute for the literature. The completed search shows that early-tail algebra can eliminate a huge low-coefficient parameter space efficiently; the next gain must come from solving the exceptional equations or proving a new coupled identity, rather than claiming that a larger count brings a counterexample closer.
