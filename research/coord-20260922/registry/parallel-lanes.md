# Parallel-lane results registry (Sol/Astra, 22 Sept 2026)

Purpose: claim-level index of the Sol/Astra lanes (`research/autonomous-20260922/`,
`a1-20260922/`, `route-A-20260922/`, `idea-synthesis-20260922/`,
`numerics-20260922/`, plus `docs/unorthodox-ideas.md` idea dispositions), so the
covering-route coordinator (`docs/results-registry.md`, FA/06 R1-R7) and the
Sol/Astra coordinator do not duplicate work. Status column: IPWS =
INDEPENDENT-PASS-WITH-SCOPE (clean pass, no repair outstanding); IPWS-scope =
passed only at a stated narrower scope or after an applied repair; AUTHOR =
AUTHOR-PROOF, not yet independently reviewed, or reviewed with an outstanding
REPAIR verdict; CONDITIONAL; ECS = EXACT-COMPUTATION-SCOPED; QC =
QUOTED-CHECKED (literature audit); REFUTED; OPEN; RETIRED. Every line was read
from the packet's own card/summary file and, where present, its `review-*/`
verdict; nothing here is inferred beyond those files.

## research/autonomous-20260922/ (61 packets, adjoint/connection/Danielewski/Hamiltonian lanes)

adjoint-carrier-low | For u degree d nonsingular, geom-integral generic fibre: W_D subset K*A_d, (K*A_d) cap S=A_d, M_D=W_D cap S finite free B-module | adjoint carrier S=C[x,y] | A1, connection | IPWS | research/autonomous-20260922/adjoint-carrier-low/proof.md
adjoint-connection-orbit-low | Canonical connection producer on H=S/delta(S); Keller positive-orbit residue-zero/rank bounds reviewed; base-denominator gap remains, no B-orbit finiteness | connection quotient H | connection | IPWS-scope | research/autonomous-20260922/adjoint-connection-orbit-low/proof.md
adjoint-constancy-low | Checkpoint: no constancy theorem or source counterexample for the finite adjoint kernel | adjoint kernel | connection | OPEN | research/autonomous-20260922/adjoint-constancy-low/checkpoint.md
adjoint-constancy-max | Constant adjoint spaces from connected source boundary: W_D=K(W_D cap V_d) | adjoint spaces | A1 | IPWS | research/autonomous-20260922/adjoint-constancy-max/proof.md
adjoint-hamiltonian-stability-low | Marked adjoint space has zero overlap with its Hamiltonian derivative, smooth projective geom-integral curve over char-0 field | adjoint/Hamiltonian | Hamilton-Jacobi, connection | IPWS | research/autonomous-20260922/adjoint-hamiltonian-stability-low/proof.md
backward-collision-inverse-max | Exact planar collision relation covering every affine line (polynomial coboundary repair reviewed separately) | plane collisions | two-map, iteration | IPWS-scope | research/autonomous-20260922/backward-collision-inverse-max/proof.md
briancon-double-cover-low | Explicit nonsingular u, genus-2 geom-integral generic fibre, 5 punctures: full logarithmic space has 6-elt constant basis, saturated lattice, source unit ideal, no base-field element | Briancon double cover | A1 | IPWS | research/autonomous-20260922/briancon-double-cover-low/proof.md
briancon-volume-low | Briancon source volume: complete generic-curve elliptic model, normalized volume, no rational Hamiltonian slice | Briancon volume | Hamilton-Jacobi | ECS | research/autonomous-20260922/briancon-volume-low/checkpoint.md
cas-mixed-surface-pairs-low | On S=Spec C[x,v,w]/(x^2 w-v(v-a)) (normalized a=1): exact search finds no bracket-one pair at the checked scope | mixed Danielewski-type ring | Danielewski/surface-ring, F-counterexample | ECS | research/autonomous-20260922/cas-mixed-surface-pairs-low/report.md
cas-rational-slice-full-space-low | Full logarithmic space for a rational-slice submersion, for every integer g>=1 | rational-slice submersion | A1 | IPWS | research/autonomous-20260922/cas-rational-slice-full-space-low/proof.md
c-joint-embedding-max | A common odd centre forces a marked ambient presentation; excludes the embedded coprime almost-square class | joint quadratic embedding | two-map | IPWS-scope | research/autonomous-20260922/c-joint-embedding-max/proof.md
closed-image-literature-low | Y. Stein 1990 closed-image theorem is an analytic-topology entire-function result; Friedland's finiteness assumes the sought producer: neither supplies the delta(S) intersection identity | literature (Y. Stein 1990) | connection | QC | research/autonomous-20260922/closed-image-literature-low/audit.md
connection-kaliman-restart | Torsion-free restart of the connection attack: existential target-coordinate reselection; = docs/proof-graph.yaml node C_20260922_KALIMAN_CONNECTION_RESTART | connection, Kaliman direction | Kaliman, connection | IPWS | research/autonomous-20260922/connection-kaliman-restart/proof.md
connection-kaliman-restart/compact-intermediate-extension | D-module identification N_+ = H cap V = IC_D(L_V) | connection D-module | connection | IPWS-scope | research/autonomous-20260922/connection-kaliman-restart/compact-intermediate-extension/review-sonnet/review.md
connection-lattice-producer-max/local-compact-orbit-low | Compact orbit invisible to completion, on R=C[x,y,y^-1] (NOT an A^2 Keller source, NOT a counterexample) | punctured-plane control | connection | IPWS-scope | research/autonomous-20260922/connection-lattice-producer-max/local-compact-orbit-low/proof.md
constant-adjoint-residues-low | Constant residues of fixed polynomial adjoints, for an actual plane polynomial Keller pair (u,v) | adjoint residues | A1 | IPWS | research/autonomous-20260922/constant-adjoint-residues-low/proof.md
cyclic-full-lattice-low | Entire boundary logarithmic lattice for the cyclic family z=x^n y-a, u=x z^d+b x^j, a,b in C*, n>=1, d,j>=2 | cyclic plane family | A1 | IPWS | research/autonomous-20260922/cyclic-full-lattice-low/proof.md
danielewski-all-degree-time-obstruction | All-degree rational-time obstruction on the Danielewski surface, every complex a!=0, every regular F; four independent scoped reviews all PASS | Danielewski surface | Danielewski/surface-ring | IPWS | research/autonomous-20260922/danielewski-all-degree-time-obstruction/proof.md
danielewski-bracket | Two-chart completion/affine-extension control for an etale-map obstruction on the Danielewski surface | Danielewski surface | Danielewski/surface-ring | IPWS-scope | research/autonomous-20260922/danielewski-bracket/proof.md
danielewski-general | Punctured-plane covers of every BGV Danielewski surface for every positive exponent (answers BGV Remark 25.5 existence); no map back to A^2 | BGV Danielewski surfaces | Danielewski/surface-ring | IPWS | research/autonomous-20260922/danielewski-general/proof.md
darboux-triad | Intrinsic nonconstant-unit obstruction (Section 2) for the triad contraction-countercontrol | triad contraction | contracted-fibres | IPWS | research/autonomous-20260922/darboux-triad/contraction-countercontrol-max.md
de-rham-feec-max | Polynomial de Rham coefficient-descent threshold; for an actual plane Keller pair, four inverse identities conditional on equivalent hypotheses; cubic trace obstruction, FEEC distinction | de Rham / four inverse identities | Hamilton-Jacobi | IPWS-scope | research/autonomous-20260922/de-rham-feec-max/proof.md
elliptic-one-polar | One polar end on an elliptic generic fibre: original plane Keller pair cannot have integral singular genus-one fibre with the stated pole datum | elliptic generic fibre | A1 | IPWS | research/autonomous-20260922/elliptic-one-polar/proof.md
f-bracket-counterexample-max | The known 3D cubic-map counterexample has no nontrivial affine hyperplane section dominated (no plane counterexample by restriction) | 3D cubic counterexample restriction | F-counterexample | IPWS-scope | research/autonomous-20260922/f-bracket-counterexample-max/proof.md
fibre-torsion-dictionary-low | Canonical dictionary between (u-c)-annihilated torsion and affine-fibre component count r_c, for u nonsingular, geom-integral generic fibre, ker(delta)=C[u] | fibre torsion dictionary | Hamilton-Jacobi, connection | IPWS | research/autonomous-20260922/fibre-torsion-dictionary-low/proof.md
finite-connection-consumer-low | No finite fin.-gen. B-submodule N of H=S/delta(S) with nabla(N) subset N is nonzero, for Jac(u,v)=1 (conditional consumer); = C_20260922_FINITE_CONNECTION_SUBMODULE_CONSUMER | connection cokernel | connection | CONDITIONAL | research/autonomous-20260922/finite-connection-consumer-low/proof.md
full-canonical-joint-low | OPEN checkpoint: full canonical lattice and rational slice question unresolved | canonical lattice | A1 | OPEN | research/autonomous-20260922/full-canonical-joint-low/checkpoint.md
full-canonical-joint-max | Full logarithmic lattice for u=a(x)y^2+b(x)y+c(x), a nonzero: no rational Hamiltonian slice | quadratic-in-y submersion | Hamilton-Jacobi | IPWS | research/autonomous-20260922/full-canonical-joint-max/proof.md
hamiltonian-global-producer | Two exact polynomial-Hamiltonian-transport completeness obstructions, continuing a failed Low producer | Hamiltonian transport | Hamilton-Jacobi | IPWS-scope | research/autonomous-20260922/hamiltonian-global-producer/proof.md
higher-genus-two-direction-max | Two complete higher-genus polar families of coupled etale maps; boundary class gap remains | higher-genus polar families | A1 | IPWS | research/autonomous-20260922/higher-genus-two-direction-max/proof.md
literature-algebra-operators | Citation audit: Sakkalis/Friedland/differential-operator statements, canonical rows for de-rham-feec-max Theorem 2 comparison | literature (algebra/operators) | connection | QC | research/autonomous-20260922/literature-algebra-operators/audit.md
literature-current-2026 | BGV arXiv:2609.05746 Thm 11.2/16.8, Prop 16.15 (image stabilization for quasi-finite/dim<=2 endos) applies over C but does not prove invertibility; positive-char counterexamples do not refute JC2/C | literature (BGV 2026) | connection | QC | research/autonomous-20260922/literature-current-2026/audit.md
literature-rational-fibres | Correction: Friedland uses "Jacobian pair" to mean a noninvertible Keller map (p.220, p.242); historical-novelty check UNRESOLVED | literature (Friedland) | A1 | QC | research/autonomous-20260922/literature-rational-fibres/audit.md
literature-surfaces-topology | Canonical bibliography rows for surface/topology citations, for coordinator integration; no novelty claim | literature (surfaces/topology) | connection | QC | research/autonomous-20260922/literature-surfaces-topology/audit.md
log-module-exact-image-low | Generic rational exact-image avoidance, and a nonsingular plane countercontrol | log-module exact image | connection | IPWS | research/autonomous-20260922/log-module-exact-image-low/proof.md
log-module-special-fibre-max | Uniform fibrewise cohomology does not force a unit section, all-integer m>=2 plane submersion | log-module special fibre | connection | IPWS | research/autonomous-20260922/log-module-special-fibre-max/proof.md
mu6-ambient-adapter | Countercontrol: the abstract nodal ring does not supply an ambient degree-two coordinate (no independent review on file) | nodal ring ambient adapter | genus-drop | AUTHOR | research/autonomous-20260922/mu6-ambient-adapter/control.md
mu6-hyperelliptic-sections | Uniform polynomial-section bound for nodal hyperelliptic presentations, squarefree h degree g>=1, b(0)!=0 | hyperelliptic sections | genus-drop | IPWS | research/autonomous-20260922/mu6-hyperelliptic-sections/proof.md
mu6-joint-quadratic | Two one-place curves, finite intersection 2: G=(f,g) finite flat degree 2, involution extends to (x,y)->(x,-y), C[f,g]=C[x,y^2] | mu=6 unibranch coprime curves | genus-drop, two-map | IPWS-scope (Astra); REPAIR outstanding (Luna) | research/autonomous-20260922/mu6-joint-quadratic/proof.md
mu6-nodal-descent | One-node irreducible affine plane curve admits target-coordinate degree descent | nodal curve descent | genus-drop | IPWS | research/autonomous-20260922/mu6-nodal-descent/proof.md
mu6-reflection-source | Common target reflection cannot lift to the degree-six normalizer (conditional on mu6-joint-quadratic); residual source not excluded | degree-six normalizer | genus-drop | IPWS-scope, CONDITIONAL | research/autonomous-20260922/mu6-reflection-source/proof.md
nonlinear-c3-paraboloid | Smooth irreducible normalized paraboloid cover: no dominant complex algebraic morphism A^2->S or A^2->T | nonlinear paraboloid | F-counterexample | IPWS-scope | research/autonomous-20260922/nonlinear-c3-paraboloid/cover.md
odd-surface-polar-low | Decisive scope correction, exact application of reviewed Theorem VL to the odd-surface polar checkpoint | odd-surface polar | A1 | IPWS | research/autonomous-20260922/odd-surface-polar-low/report.md
rational-deformation | Exact classification: every rational target modification of the model making it polynomial on the plane, via Danielewski endpoint | rational deformation / Danielewski endpoint | Danielewski/surface-ring | IPWS-scope | research/autonomous-20260922/rational-deformation/proof.md
rational-three-polar-model | First failed bridge documented for the three-polar global-model checkpoint | three-polar model | pole-boundary | IPWS (of the negative claim) | research/autonomous-20260922/rational-three-polar-model/obstruction.md
secant-canonical-residue-max | Limits of canonical secant residues; plane-automorphism calibration, source-area identity reused from secant-residue-defect-low | secant residues | connection | IPWS | research/autonomous-20260922/secant-canonical-residue-max/proof.md
secant-residue-defect-low | Generic secant residue defect of the sheared surface control, via explicit reviewed source map | secant residue defect | connection | IPWS | research/autonomous-20260922/secant-residue-defect-low/checkpoint.md
sheared-coboundary-secants | A whole-plane polynomial primitive with collisions on every affine line | sheared coboundary secants | two-map | IPWS | research/autonomous-20260922/sheared-coboundary-secants/proof.md
single-pole-ideal-low | One boundary valuation does not force a proper source ideal | single pole ideal | pole-boundary | IPWS-scope | research/autonomous-20260922/single-pole-ideal-low/proof.md
singular-chart | Singular partial normalizers still supply the literal retained chart (REPAIR then PASS WITH SCOPE, exact repairs applied) | singular partial normalizer | connection | IPWS-scope | research/autonomous-20260922/singular-chart/01-singular-source-retained-chart.md
submersion-all-words-max | The fixed seed is an obstruction under every plane automorphism word | submersion automorphism seed | A1 | IPWS | research/autonomous-20260922/submersion-all-words-max/proof.md
submersion-automorphism-seed-low | Two triangular shears cannot supply the submersion seed | submersion seed | A1 | IPWS | research/autonomous-20260922/submersion-automorphism-seed-low/checkpoint.md
surface-submersion-boundary-low | Quadratic-in-x checkpoint for the submersion proposal, no unrestricted S or bracket-pair exclusion claimed | submersion boundary | A1 | IPWS | research/autonomous-20260922/surface-submersion-boundary-low/proof.md
three-contracted-fibres | Local valuation control: exactness essential for three contracted fibres; full three-fibre producer and nonsingular-triad contradiction remain OPEN | contracted fibres | contracted-fibres | IPWS (control) / OPEN (producer) | research/autonomous-20260922/three-contracted-fibres/low-handoff.md, max-proof.md
triad-global-missing-divisor-low | Two elementary missing-divisor reductions for the triad AUTHOR-PROOF; global forced-extra-contraction assertion OPEN | triad missing divisor | contracted-fibres | AUTHOR/OPEN | research/autonomous-20260922/triad-global-missing-divisor-low/handoff.md
two-map-pole-boundary-low | Connected pole boundary for an actual polynomial pair, feeding the global marked-adjoint residue adapter | pole boundary | two-map, pole-boundary | IPWS | research/autonomous-20260922/two-map-pole-boundary-low/proof.md
two-polar-source-sections | Actual polar sections in the directional equality case; four scoped reviews (astra, conic, source, triad) all PASS | polar source sections | two-map, pole-boundary | IPWS-scope | research/autonomous-20260922/two-polar-source-sections/proof.md
universal-iteration-max | Exact symplectic maps and autonomous Hamiltonian flows (recovered/completed derivation) | symplectic iteration | iteration, Hamilton-Jacobi | IPWS | research/autonomous-20260922/universal-iteration-max/proof.md
universal-two-map-geometry-max | A ramification bound in every target coordinate, universal plane-source scope | ramification bound | two-map | IPWS-scope | research/autonomous-20260922/universal-two-map-geometry-max/01-directional-ramification-bound.md
unrestricted-producer-next | Logarithmic canonical sections on the original plane, proposed producer from the reviewed polar-section family | canonical sections producer | A1 | IPWS-scope | research/autonomous-20260922/unrestricted-producer-next/proof.md
variational-hamilton-jacobi-max | Variational compactness and mixed generating-function caustics | Hamilton-Jacobi caustics | Hamilton-Jacobi | IPWS-scope | research/autonomous-20260922/variational-hamilton-jacobi-max/proof.md
big-picture-strategy | Strategy rounds 1-4 + torsion addendum; not a theorem, tracks priorities across the adjoint/connection/torsion lanes | strategy | — | OPEN (non-claim) | research/autonomous-20260922/big-picture-strategy/round-4.md, round-4-torsion-addendum.md

## research/a1-20260922/ (A1/W16 chart lane)

frontier-max | Joint period and arbitrary-jet controls on an actual smooth W16 source; REPAIR (scoped) verdict on the control theorem | W16 source | W16, A1 | AUTHOR (REPAIR) | research/a1-20260922/frontier-max/proof.md
retained-pole-first-integrals | No polynomial mate with first coordinate fixed exists for the frontier-max rational model (Section 7); scalar-normalization repair applied per idea-synthesis README | fixed-P rational mates | A1 | IPWS-scope | research/a1-20260922/retained-pole-first-integrals/proof.md
w16-kaliman | Irreducible fibres on the same W16 source (source adapter/idea-selection constraint) | W16 source, Kaliman | W16, Kaliman | IPWS-scope | research/a1-20260922/w16-kaliman/adapter.md
trace-power-control | Retained poles invisible to any fixed number of power traces (A1/F-TRACE control) | power-trace control | A1 | IPWS-scope | research/a1-20260922/trace-power-control/proof.md
common-face-invariant | Monic norms on every common-face thickening do not imply global target-ring integrality | common-face invariant | A1 | IPWS-scope | research/a1-20260922/common-face-invariant/proof.md
surface-scope-crosswalk | B2 surface scope crosswalk: identifies the F-SURFACE endpoint with the old B2 problem; transfers reviewed exclusions to nonzero constant pencil members | B2 surface crosswalk | Danielewski/surface-ring | IPWS-scope | research/a1-20260922/surface-scope-crosswalk/README.md
cassou-ring-scope | Cassou-Nogues chart rings: every q=1 source chart admits finite intersection generators after a lawful shear (imported tool, not a reduction) | Cassou-Nogues charts | A1 | QC | research/a1-20260922/cassou-ring-scope/01-primary-adapter-audit.md

## research/route-A-20260922/ (Route-A GT/AR46/A1 continuations)

GT-712cac15-astra | Everywhere-etale one-prime trace-pole control on the non-plane Kulikov model X (paired trace/residue, degree-3 normalization); does not produce a Keller pair on A^2 | Kulikov model trace-pole | pole-boundary | IPWS-scope | research/route-A-20260922/GT-712cac15-astra/01-global-etale-trace-control.md
AR46-712cac15-astra | For chart polys F,G of c-degree 4,6, Jac(F,G)=rho(u): u integral, normalized leading coefficients h^2,h^3 | route-A AR46 chart | W16, A1 | IPWS-scope | research/route-A-20260922/AR46-712cac15-astra/handoff.md
A1-face-time-source-dd6f65e5 | All-degree common-face exclusion from the exact source time form (NOVELTY-UNRESOLVED); three scoped reviews PASS/PASS-WITH-SCOPE-COND-ST/ECS | A1 common-face exclusion | A1 | IPWS-scope | research/route-A-20260922/A1-face-time-source-dd6f65e5/proof-1.md
A1-source-area-moments-c4ddf3fa | Exact finite residue descent for a rational mate (A1 continuation, NOVELTY-UNRESOLVED); two IPWS reviews | A1 residue descent | A1 | IPWS-scope | research/route-A-20260922/A1-source-area-moments-c4ddf3fa/descent.md

## research/idea-synthesis-20260922/ and research/numerics-20260922/

idea-synthesis-20260922 | Lane A/F priority synthesis table (idea triage, not mathematical promotion): ranks A1-EXACT, F-SURFACE/D0-CHANGE, F-MARKED, F-TRACE, A2-ENTRANCE, C-BASED/C-SIGN, T123-GLUE, E-BOUND/E-SYMMETRY | idea triage | — | OPEN (non-claim) | research/idea-synthesis-20260922/README.md
numerics-20260922/w16-monomial-degree | Bounded DISCOVER/FALSIFY scan of literal chart condition Jac(A,B)=lambda*u^r (composite-gcd handoff), two Luna reviews PASS | W16 monomial degree | W16 | IPWS-scope | research/numerics-20260922/w16-monomial-degree/01-theorem-control-handoff.md

## docs/unorthodox-ideas.md (idea table, dispositions only)

A1-EXACT | P1 / DEPTH | docs/unorthodox-ideas.md
F-SURFACE / D0-CHANGE | P1 / DEPTH; currently unassigned | docs/unorthodox-ideas.md
F-MARKED | P2 / ADAPTER-NEEDED | docs/unorthodox-ideas.md
F-TRACE | P2 / PROBE | docs/unorthodox-ideas.md
A2-ENTRANCE | Banked at repaired scope | docs/unorthodox-ideas.md
C-BASED / C-SIGN | P2 / ADAPTER-NEEDED; unassigned | docs/unorthodox-ideas.md
T123-GLUE | P3 / reserve | docs/unorthodox-ideas.md
E-BOUND, E-SYMMETRY | P3 / reserve | docs/unorthodox-ideas.md

## Cross-links to the covering route

- `connection-kaliman-restart/proof.md` IS `docs/proof-graph.yaml` node `C_20260922_KALIMAN_CONNECTION_RESTART`, already cited in `docs/results-registry.md` line 203 ("connection finiteness <=> V=0"). Already integrated — not a duplicate, but the covering coordinator should know the Sol/Astra shard `research/autonomous-20260922/connection-kaliman-restart/` is the primary source, and its `compact-intermediate-extension/` sub-result (D-module identification) is not yet cited in the main registry.
- `finite-connection-consumer-low/proof.md` IS node `C_20260922_FINITE_CONNECTION_SUBMODULE_CONSUMER`, also line 203/17429 of `docs/proof-graph.yaml`; already integrated, same note applies.
- `research/route-A-20260922/A1-*` (the two 22-Sept continuations `A1-face-time-source-dd6f65e5`, `A1-source-area-moments-c4ddf3fa`) are the concrete instances behind the generic citation "research/route-A-20260922/A1-*" in `docs/results-registry.md` line 226 (`R/a1-fixed-degree`); the main registry only names the directory, not these two files — worth a follow-up specific citation.
- `mu6-joint-quadratic`/`mu6-reflection-source`/`mu6-nodal-descent` (Sol/Astra, unibranch coprime-curve mu=6 candidates) use the same numerology "mu=6" as the covering route's `W/RED-mu6-profile` (`docs/results-registry.md` lines 153, 343: mu=6 **immersed union** profile ((2,1),(1,1))) but are a different curve class (unibranch one-place vs two-node immersed union) — same mu, no object overlap; flagged so neither side mistakes the name match for a duplicate.
- `de-rham-feec-max/proof.md` states "four inverse identities conditional on their equivalent hypotheses" — the same four polynomial inverse identities named in `docs/target.md`; not cited anywhere in `docs/results-registry.md` yet.

## Lessons for the covering coordinator

- R1 (Stein-trace exclusion): `closed-image-literature-low/audit.md` found Y. Stein's 1990 closed-image theorem is an analytic (entire-function) result, not the base-adic producer needed here — do not re-attempt importing it for the covering route's distinct "Stein trace/marked cap" mechanism (name collision only, different Stein result).
- R5 (singular normalization admission): `singular-chart/01-singular-source-retained-chart.md`'s REPAIR-then-PASS-WITH-SCOPE mechanism for singular partial normalizers retaining a literal chart is a candidate control/technique to adapt for R5's "cyclic quotient" first case.
- `mu6-nodal-descent/proof.md` (one-node curve target-coordinate degree descent) is a reusable descent technique that could shorten R7's `mu=6` two-node profile analysis, though the curve classes differ (see cross-links).
- `literature-current-2026/audit.md`'s read of BGV arXiv:2609.05746 (image stabilization for dim<=2 endomorphisms) is general JC2 literature the covering coordinator may not have logged yet.
- Several Sol/Astra packets (`mu6-ambient-adapter`, `frontier-max`, `retained-pole-first-integrals`) carry outstanding REPAIR verdicts even where later notes say a repair was applied — the covering coordinator should treat any "REPAIR" verdict as not-yet-clean until it sees the specific post-repair review, not the packet's own narrative.
