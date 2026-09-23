# Repository atlas

Historical programme index of `research/`, `docs/` and the literature apparatus,
compiled 22 September 2026 at base `b2b8e751`. Entries and `[MISSING]`
labels describe that snapshot; they are not current proof status. For the
current queue use `PLAN.md`; for exact status use the proof graph and the
scoped proof/review. Search this atlas before starting a new mechanism.
Nine cataloguer slices are in
`research/coord-20260922/atlas/*.md` (details, grep counts, node lists); this
file is the single tree. One line per programme: name, path, status,
stopped-at, relevance. Status key as in `docs/frontier-index.md` (IPWS, AP,
ECS, QC; REF = refuted, RET = retired/closed no-go). Relevance: H/M/L to the
live frontier (Kaliman genus drop, pi_1 covering T1-T3, W16 dictionary, A1, F).
`[MISSING]` = relevant but not reachable from `docs/frontier-index.md`.
`research/` is abbreviated `r/`, `research/coord-20260922/` is `R/`.
An atlas line is an index, not evidence; read the note and its review.

## Relevant to the live frontier but not indexed (ranked)

1. `r/final-assembly-20260921/` 01 coverage tree for the nonproper divisor D (mu>1), 05 Keller-to-divisor interface (AP, unreviewed), Luna review-gap: universal W16 source application FAIL-WITH-SCOPE. H: covering item 2.
2. `r/frontier-parallel-20260921/TEMPLATE-REPAIR/` 2 delta_bad <= s-2 => pi_1(A^2\Gamma)=Z for coprime (r,s) curves (conductor floor IPWS, finite-jet cyclicity AP). H: already an "algebraic input for coverings".
3. `r/frontier-global-20260920/C/` 131 graph nodes (100+ IPWS): nodal/cusp exclusions, E6/E8 roots, B4 monodromy, special infinity, reducible unions; 6 OPEN tips. H: the worked residual of note 47.
4. `r/unblock-round-20260920/boundary-torsion/` C3P retained-peripheral-orbit (IPWS), LF, NC cubic, torus-link, peripheral saturation. H: C3P is a cited input of torsion 19-21.
5. `r/unblock-round-20260920/torsion/` notes 00-18, 20-46, 48 (only 19, 47 indexed): note 10 Kaliman fibre connectivity kills the degree-342 Burau cover; 11 Ramanujam equivalence; 17 T3 Seifert criterion; 44 Mueller import. H.
6. `r/frontier-parallel-20260921/UNIFORM/` spectral-radius-2 graph classification, integral vanishing-cycle basis (IPWS), marked recovery trees (AP). H: graph-dual residual.
7. `r/frontier-parallel-20260921/T123/` + `T123-crosslane-fable-20260921/`, `r/frontier-prompts-20260921/{T123-GLUING,INDEPENDENT-REVIEW}/`: Seifert embedding, deck bounds, collision M<=floor(mu/2); `C_20260921_T123_GLUING_RESIDUAL` OPEN. H.
8. `r/r30-general-polar-rules/` core (314 R30 nodes); `R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY` used by torsion 17 Cor 7.1; `path-e-high-genus-20260920/` theorem E re-reviewed for CI-04. H.
9. `R/literature-genus-drop/audit.md`: Neumann-Norbury 2000 (Duke) H^1(F)=sum of vanishing cocycles over irregular values, newly read; "trivial compact monodromy" has two opposite senses; Razar, Heitmann genus, Le-Weber unread. H.
10. `r/r18-literature-constraints/02-heitmann-corner-and-kaliman.md` + `r/r20-kaliman-transfer/`: Kaliman 1993 read 17 Sep; a target automorphism changes degrees; compatibility with the RNS normal form REFUTED. H: hazard for mixing the Kaliman direction with fixed-degree normal forms.
11. `R/orevkov-chau-calibration/audit.md` Orevkov N=3 proof QC, mu=2,3 calibration of (B); `R/budget-refinement/` per-missing-curve refinement of (B) (AP); `R/genus-drop-controls/` (ECS). H/M.
12. Early budget corpus in `docs/`: normalization-boundary-budget, uniform-small-support-monodromy, generic-fiber-mordell-weil, simple-ramification-and-replicated-budget, same-normalization-infinity-balance (all AP 8-9 Sep, unreviewed). M/H: overlaps budget (A)-(D); check before re-deriving.
13. `r/frontier-prompts-20260921/COVERAGE-ASSEMBLY/` (source entry, legal degree descent; universal producer OPEN), `INFINITY-DEFORM/` (AP, review pending). M/H.
14. `r/literature/`: 01 nonproper value set (QC + AP), 02 Chau 1999 fibre/Euler constraints, 03 prior-art collisions. M: covering and novelty.
15. Literature gaps: rational cuspidal curves (none in repo); Ramanujam 1971 and Fujita 1982 unread (T3 terminal step; Ramanujam PDF is local); Mueller primitive monodromy (torsion 44) absent from `docs/literature.md`; Vitushkin, Kulikov primary unread; Orevkov 1988 retracted reduction. H.
16. `r/unblock-round-20260920/` 00-04 Luna promotions (13 IPWS packets: escape defect, cusp filling, monodromy generation, abelian complement, ...). M.
17. `r/idea-synthesis-20260922/README.md` ranked triage; `docs/bp23-controls.md` control register. M.
18. Retired lineages not named in the index Retired list: p,q-carry r1-r16 -> R23-R26 (R25 descent fails, R26 demoted), 24 R30 frontier-* no-gos, 20 Sep A0-E tracks, 34 strategy-screen falsifiers of 9 Sep. M: prevents restarts.

## Full tree by theme

```text
A. Covering / pi_1 of complements / nonproper sets  (main line)
├─ R/pi1-covering/ Thms 0,3,4,5 IPWS; lattice test running (R/pi1-lattice/ not yet on disk)   H  indexed
├─ r/unblock-round-20260920/torsion/  BASE PROGRAMME                                          H
│  ├─ 01-09 resolution/plumbing, cover homology, nodal => abelian (04, Luna 05), cuspidal
│  │   multicomponent (06, Luna 07), graph-dual braid covers (07), Lin B3 (08), Burau survivor (09)   AP/ECS  [MISSING]
│  ├─ 10 Kaliman fibre connectivity kills degree-342 cover; 11 Ramanujam equivalence;
│  │   12-18 T3 homology sphere, slice->braid surjection, Conj. G, reducible sector,
│  │   multicomponent Euler bound, T3 Seifert criterion (17), planar dessin     AP  [MISSING]
│  ├─ 19 universal theorem state, tests T1-T3                                   AP  indexed
│  ├─ 20-46 half-twist centralizer, T1 normal generation, universal spaces, cusp cells,
│  │   E6 graph duals, unions, special-infinity levels, rigidity R/P/T, Mueller (44)  AP  [MISSING]
│  ├─ 47 consolidated coverage, 5-item residual                                 AP  indexed
│  ├─ 48 deepest-level separation directions; stops open (residual item 4)      AP  [MISSING]
│  ├─ workers-20260921/ (29 sub-tasks ACQ/ADM/CHART/CI-03/04/CUBIC/CW/R1): feeders of 38-48, incl. refutations  L
│  │    R1-*: CLEAN-CHAIN = coord Gen_P. Thm T (19 no-fold types closed), STRAIGHT-ARM refuted,
│  │    Thm C chambers, (3,8) A2+A8 closed, one-A_2h sector mu=2h+2 -> coord-20260922/relation-r1-programme/
│  └─ sage/, braid/, TEMPLATE-REPAIR-HANDOFF-20260921.md (GAP presentations, handoff)   L
├─ r/unblock-round-20260920/boundary-torsion/ C1 H1 rank, LF all-degree, NC cubic, QP, CB,
│   C3P (IPWS), torus-link all-k, peripheral saturation; own handover target NOT proved  H [MISSING]
├─ r/unblock-round-20260920/ 00-framework (ESC/FIB/E1-E2/K1), 13 Luna-promoted packets,
│   b0-equilibrium retired; stopped by user before remaining packets verified         M [MISSING]
│  └─ ideas/, packets/ (23 packets, 15 unverified), verifier-reports/; INV-D-8 REF (Nousiainen 1981)  L
├─ r/frontier-global-20260920/C/ notes 01-307+ and *-20260921.md; 131 nodes; open tips
│   QUARTIC_PERIPHERAL_TRANSPORT, UNIVERSAL_SOURCE_LABELLED_INCOMPATIBILITY, HEAVY_R1_TUBE_FRAME,
│   HIGHER_NONORDINARY_COMPONENT, REDUCIBLE_NONGRAPH_CONTACT_TREE, SPECIAL_INFINITY_NONPRIMITIVE;
│   306/307 + 3 loose 21 Sep notes uncommitted                             IPWS/AP  H [MISSING]
│  └─ rootunity-zvk-20260921/ rootunity marked generation (notes 278-279, 297)          M
├─ r/frontier-parallel-20260921/
│  ├─ T123/, T123-crosslane-fable-20260921/ Seifert embedding, deck/joint-boundary bounds,
│  │   actual-gluing rigidity; gluing matrices missing; T123_GLUING_RESIDUAL OPEN      AP  H [MISSING]
│  ├─ TEMPLATE-REPAIR/ 2delta_bad<=s-2 => pi_1=Z (coprime irreducible); noncoprime,
│  │   special-infinity, reducible nongraph excluded from scope              IPWS/AP  H [MISSING]
│  └─ UNIFORM/{parity-spectral,support-recovery,conductor-infinity,local-ramification}
│      graph classification, vanishing-cycle basis (IPWS), C4 cocycle, recovery trees (AP)   H [MISSING]
├─ r/frontier-prompts-20260921/
│  ├─ T123-GLUING/ cap-polar coercivity, growing-loss control (reviewed)                 M [MISSING]
│  ├─ INDEPENDENT-REVIEW/ T123 collision: mu=n_z+Delta_z+b_z M, M<=floor(mu/2);
│  │   degree 10+12k family and M=mu/2 NOT refuted                                       H [MISSING]
│  ├─ COVERAGE-ASSEMBLY/ unrestricted source entry, legal degree descent, conditional
│  │   terminal assembly; Sec. 5 universal producer OPEN                          AP  M/H [MISSING]
│  ├─ INFINITY-DEFORM/ radial/high-order cyclicity, composite source obstruction; review pending  M [MISSING]
│  └─ CYCLE-LEAKAGE/, INFINITY-CORE/, R1-TUBE/, UNION-CORE/ precursors absorbed in 38-48     M
├─ r/final-assembly-20260921/ 01 coverage tree (gaps G0-G2), 02 aligned-core budget, 03 conditional
│   assembly, 05 Keller-to-divisor interface (AP), 06 refresh (Luna K1-K3 pass), XMR checks
│   with cross-model reviews; review-gap-luna: W16 source application FAIL-WITH-SCOPE   H [MISSING]
├─ r/r30-general-polar-rules/ missing-sheet Euler identity (R30_Y2), missing-sheet budget,
│   survivor gluing (cited by CI-04 and two-polar-source-sections)                 IPWS  H [MISSING]
│  └─ path-e-high-genus-20260920/ theorem E logarithmic-lift obstruction, conditional chain,
│      fresh PASS 21 Sep via CI-04                                                   M [MISSING]
└─ r/literature/01-nonproper-value-set.md (Jelonek QC, degree-ratio corollary AP)  M [MISSING]
```

```text
B. Genus, fibres, Kaliman direction, genus drop  (live top of tree)
├─ r/autonomous-20260922/connection-kaliman-restart/ Kaliman direction, all fibres irreducible  IPWS H indexed
├─ R/no-slack-genus-drop/, R/genus-drop-attack/, R/drop-sites-target/, R/coordinate-squeeze/,
│   R/global-inequality/, R/degree-realizability/ (budget, drop sites, no squeeze, (G))    IPWS H indexed
├─ R/budget-refinement/ mu-1 = sum m_i nu_i + sum eps_p per missing curve; no review    AP  H [MISSING]
├─ R/genus-drop-controls/ Broughton, submersion, elliptic, all-irreducible calibration cases  ECS M [MISSING]
├─ R/orevkov-chau-calibration/ Orevkov Thm 1.1 N=3 proof QC; mu=2 free, mu=3 needs one quoted fact  QC/AP H [MISSING]
├─ R/literature-genus-drop/ genus/monodromy literature audit (see N)                     QC  H [MISSING]
├─ R/briancon-drop-site/ drops at 0, -16/9 (control)                                     ECS H indexed
├─ docs/irreducible-fiber-genus.md genus 0/1 exclusion                                   H indexed
├─ Early fibre/boundary budget corpus (docs/, 8-9 Sep, AP, unreviewed, 0-1 graph nodes)  M/H [MISSING]
│  ├─ normalization-boundary-budget, uniform-small-support-monodromy (half-sheet), full-normalization-ruling
│  ├─ generic-fiber-mordell-weil (units, Picard, boundary count over C(r)), plane-boundary-and-fibers
│  ├─ simple-ramification-and-replicated-budget, same-normalization-{infinity-balance,contact-compatibility}
│  ├─ keller-gauss-manin-poles (no local monodromy exclusion), keller-lift-and-operator-boundary
│  └─ finite-boundary-carrier, unramified-boundary-refinement, cubic-ramification-and-residue-cover-bound,
│      ramification-controls-normalization-singularities, zero-correction-cyclic-germs, target-coordinate-minimum
├─ r/literature/02-fibre-and-euler-constraints.md Chau 1999 two branches at infinity (QC+AP)  M [MISSING]
├─ r/unblock-round-20260920/ a1-fibre-rigidity, fibre-escape-identity, mu-degree-inequality
│   (superseded by (G)), puncture-unit-dictionary Luna passes                     IPWS  M [MISSING]
└─ r/oneshot-continuation-20260916/03 torsion classification of the Poisson cokernel; review never recorded  L

C. Same-source dictionary W16 / coverage assembly  (index item 2)
├─ R/w16-boundary-coupling/ (+ review-opus/ uncommitted) MU, CUSP, gcd>=16 case        AP  H indexed
├─ r/frontier-prompts-20260922/{W16-DEGREE-COVERAGE,W16-SOURCE-ADMISSION}/ 7-8 graph nodes each  H [MISSING]
├─ r/numerics-20260922/w16-monomial-degree/ (9 nodes)                                     H [MISSING]
├─ r/a1-20260922/w16-kaliman/, surface-scope-crosswalk/ (local edits), common-face-invariant/   H [MISSING]
├─ r/final-assembly-20260921/review-gap-luna-20260922/ W16 selection coverage and RL entrance:
│   affine/A1 part PASS-WITH-SCOPE, universal source application FAIL-WITH-SCOPE      H [MISSING]
└─ docs/jc2-assembly.md, jc2-universal-bridge(-joint-routing).md + .yaml: GGV all-corner
    assembly (r8, 16 Sep), H9/H10 OPEN; belongs to retired lineage F below              L

D. Connection / monodromy / adjoints  (RETIRED as producers: no-slack theorem)
├─ r/autonomous-20260922/ adjoint-carrier-low, adjoint-constancy-{low,max}, adjoint-connection-orbit-low,
│   adjoint-hamiltonian-stability-low, constant-adjoint-residues-low, finite-connection-consumer-low,
│   fibre-torsion-dictionary-low, connection-lattice-producer-max (+local-compact-orbit-low),
│   cyclic-full-lattice-low, full-canonical-joint-{low,max}, cas-rational-slice-full-space-low,
│   log-module-{exact-image-low,special-fibre-max}, unrestricted-producer-next, single-pole-ideal-low
│   (reviewed PASS each; PLAN-linked)                                     IPWS  M retired generically in index
├─ r/autonomous-20260922/ de-rham-feec-max, hamiltonian-global-producer, universal-iteration-max,
│   variational-hamilton-jacobi-max, backward-collision-inverse-max, sheared-coboundary-secants
│   (PASS, not PLAN-linked)                                                           L
├─ r/autonomous-20260922/closed-image-literature-low/ Stein analytic statement: no adic adapter  M
├─ docs/keller-gauss-manin-poles.md, docs/uniform-small-support-monodromy.md (see B)          M
└─ r/unblock-round-20260920/ monodromy-generation, monodromy-basic-conditions, 03 aggregate,
    04 period-obstruction-xdy Luna reviews                                             M [MISSING]

E. A1 / charts / literal integrality
├─ r/route-A-20260922/{A1-face-time-source-dd6f65e5,A1-source-area-moments-c4ddf3fa}/ terminal   IPWS H indexed
├─ R/a1-fixed-degree/ no all-order lower bound                                    IPWS  indexed (parked)
├─ r/a1-20260922/ cassou-ring-scope, frontier-max, retained-pole-first-integrals, trace-power-control  M (PLAN-linked)
├─ r/autonomous-20260922/singular-chart/ literal retained chart from singular normalizers  PASS  M
├─ r/a1-20260923/cyclic-chart-local-surplus/ quotient Milnor surplus; zero loss smooth Y   IPWS  M
├─ r/a1-20260923/chart-tail-dictionary-low/ actual chart stabilizer = rooted source-tail determinant   IPWS  M
├─ r/route-A-20260921/ AG/AP/CA/CI/RE/SF/TA/WM-astra, trace-regularity, shear-first-trace; consumed  L/M
├─ r/numerics-20260921/{routea-coframe,routea-pluecker,hc-*,r1-polar-tail}/ reviewed checks        L/M
├─ r/frontier-parallel-20260920/A0/ (+ root A0_obstruction.md, untracked) Track A trace pole  L RET
└─ r/r29-trace-identity-differential/, r/r27-trace-residue/ trace-residue lineage                 L
```

```text
F. Polar / Newton / degree / fixed-degree lineage  (RETIRED except named controls)
├─ R/degree-realizability/ (G) upper bounds only                                 IPWS  indexed (parked)
├─ r/general-pq-carry-20260911/ r1-r16 GGV canonical systems + approximate-root carry; 80 nodes;
│   ORIGINAL_DEGREE_ONE OPEN; r16 terminal referee: 2 scoped IP lemmas          RET  M [MISSING retirement]
│  ├─ alpha1-r-collapse-feature/ uniform alpha=1 r-collapse, AP as unapplied patch, no disposition  L (orphan)
│  ├─ cas/, formal/identities (T5 -> jc2-formal), controller-uniform/, current-five-certificates/, checks/, search/, packets/  L
│  └─ LITERATURE(-FULL-AUDIT-20260915).md, PROVENANCE*.md approximate-root bibliography        M (see N)
├─ r/r16-{hc3-coprime-pluecker,u4-weighted-jung,x3-minimal-poisson}-20260916/, r/r17/, r/r17-rns-*   L RET
├─ r/r20*/ (compositeness: filters nothing; dicritical: H-gen fails on toy; prior-art-residue,
│   residue-ab, residue-rank), r/r21*/ (zero-root-face IP, faber-tension, ggv-lowerside, ...),
│   r/r22-*/, r/r23-frontier/ (15 nodes), r/r24-common-prefix/ (139 nodes, global approximate root AP),
│   r/r25-terminal-algebraization/ (descent branch FAILS), r/r26-degree125-frontier/ (DEMOTED 18 Sep;
│   packet 23 endpoint ODE (2,2) resonance kept as control), r/r27-trace-residue/,
│   r/r28-integrable-systems/ (all-order variational gauge AP), r/r29-*/ (159 nodes, 1 REF)   L/M RET
├─ r/r20-kaliman-transfer/ Kaliman automorphism vs RNS normalization REFUTED           H [MISSING]
├─ r/r30-general-polar-rules/ frontier-* (24 dirs: RNS center-flow, semigroup-gap, trace-lattice,
│   hermite-absorption, toric-moment-blind, ...) each closed no-go; lemma notes 19 Sep      L/M RET [MISSING retirement]
├─ r/marked-ramification-20260916/ (2,3) Darboux marked ramification budget (AP), r/oneshot-plucker-newton-20260916/  L
├─ Early literal-coefficient chase 10-11 Sep: r/{cx,coefficient-jc2,counterexample-target (-> (72,108)),
│   external-inputs,next-69-remainder,nonzero-carry,pole-local-resonance,polynomial-part-{carry,crossing},
│   residual-escape-globalization,resonance-regularity-reformulation,row-template-restoration,
│   scalar-tail-descent,second-polynomial-quotient,signed-weight-resonance,tail-{block-overlap,compatibility},
│   two-line-compatibility,full-recurrence,magnus-adapter,gm-symmetry-lift}-2026091x/   L RET
├─ docs/b16-*, docs/b16-proof/, docs/audits/b16-two-route-audit-20260914.md GGV/B16 contract      L RET
├─ docs/r9-r10-..., r11-, r12-*, r15-, r16-consolidation, registration-queue-* integration records   L history
└─ docs/source-degree-ratio.md, hc4-dc2-frontier-transfer.md, coupled-shear-rank.md, exact-chord-potential.md  L

G. Surfaces and the F hedge
├─ r/autonomous-20260922/f-bracket-counterexample-max/ bracket-one pair, field degree 3 delta   PASS H [MISSING by path]
├─ r/autonomous-20260922/ danielewski-{bracket,general,all-degree-time-obstruction}, rational-deformation,
│   nonlinear-c3-paraboloid, surface-submersion-boundary-low, submersion-{automorphism-seed-low,
│   all-words-max}, odd-surface-polar-low, cas-mixed-surface-pairs-low (PLAN F section)  PASS  M
├─ r/autonomous-20260923/f-three-weight-polar/ mixed (-2n,1,2) family: full polar critical point   IPWS  M
├─ r/autonomous-20260923/f-additive-potential/ all additive phi(w)+f(x)+h(2v-1) excluded   IPWS  M
├─ r/autonomous-20260923/f-mixed-rectangle/ bimonic A(x,w)+h(z): all h if m<=2n+2   IPWS  M
├─ r/autonomous-20260923/f-polar-resonance/ middle-degree h: finite leading-coefficient exceptions for fixed bimonic A   IPWS  M
├─ r/autonomous-20260923/f-fractional-resonance-family/ all h critical for x^(3k)+x^(3k-1)w+w²+x, k>=3   IPWS  M
├─ r/autonomous-20260923/f-hostile-deformation-low/ xp(z)+h(z)+w²q(z): degree-bounded coupled deformation critical   IPWS  M
├─ r/autonomous-20260923/f-unbounded-quadratic-deformation-low/ same form, arbitrary p/q degrees under root and high-h guards   IPWS  M
├─ r/autonomous-20260923/f-universal-submersion-low/ exact asymmetric submersion, retained degrees (2,1)   IPWS control  M
├─ R/f-mixed-search/ 72 bounded candidates, not a nonexistence proof                   ECS  M [MISSING]
├─ r/a1-20260922/{trace-power-control,retained-pole-first-integrals}/ F exclusion classes   M
├─ r/frontier-parallel-20260920/E-SPECIAL/ geometric symmetry certificate frozen, unintegrated  L
└─ r/literature/bgv-2026-endomorphisms-dossier.md BGV 2026: no contradiction in live residuals  L

H. Two-map / triad / polar ends  (PARKED: trigger = coverage into a Kaliman direction)
├─ r/autonomous-20260922/ two-polar-source-sections (5 PLAN links), elliptic-one-polar,
│   two-map-pole-boundary-low, three-contracted-fibres, rational-three-polar-model,
│   higher-genus-two-direction-max, secant-{residue-defect-low,canonical-residue-max},
│   briancon-{double-cover,volume}-low, darboux-triad                           PASS  M
├─ r/autonomous-20260922/ triad-global-missing-divisor-low (no review), universal-two-map-geometry-max
│   (ramification bound in every coordinate, PASS, not PLAN-linked)                    M
└─ r/frontier-parallel-20260920/{B0,C0,D0,E-GENERIC}/ Track B/C/D consumers, red parents open   L RET

I. C: residual source geometry and C reflection  (PARKED)
├─ r/autonomous-20260922/ mu6-{hyperelliptic-sections,joint-quadratic,reflection-source,nodal-descent,
│   ambient-adapter}, c-joint-embedding-max                                    PASS/AP  M
└─ docs/c-topology-provenance.md                                                          L

J. Early screens and obstruction certificates (8-12 Sep)
├─ r/strategy-screen-20260909/ 10-strategy screen, 3 producers retained              L/M [MISSING retirement]
├─ r/*-obstruction-20260909.md (34 files), quadratic-deformation-obstruction-20260910.md,
│   boundary-semigroup-contact-obstruction-20260912.md: closed falsifiers                L RET
├─ r/{bigger-picture-screen,nonlinear-inversion,stafford-generalization}-20260909/,
│   r/{boundary-valuation,cluster-certificate-search}-20260910/ isolated probes            L
├─ r/{exact-constant-unit-curve,family-liouville-infinity,finite-subring-zero-moments,
│   source-cross-direction,stopped-global-ruling,...}-20260909.md (+ audits/reviews)       L
└─ docs/{all-affine-target-sections,exact-plane-curve-obstruction,nonlinear-triangular-target-fibers,
    conductor-companion-intersection,projective-and-holomorph-exclusion}.md (AP)         L/M

K. Strategy, planning, history
├─ PLAN.md, docs/strategy-review-20260922-{coordinator,lane-a}.md, R/big-picture/round-5.md   live
├─ r/idea-synthesis-20260922/README.md ranked triage (route-ledger only)            M [MISSING]
├─ r/autonomous-20260922/big-picture-strategy/ rounds 1-4 + torsion addendum; docs/strategy-review-2026092{0,1}-*,
│   r/big-picture-20260921/BP21-BP23, r/strategy-20260921-bp24/, docs/history/, r/checkpoints/   L history
├─ R/unblock-lessons/ lessons from global-stafford and early JC2 episodes (playbook)          M
└─ docs/idea-triage.md, unorthodox-ideas.md (local edits), r/external-intake/grok-*/ triage     L

L. Controls and audits
├─ docs/control-normalization.md (C3), R/briancon-drop-site/, controls table in the index     H indexed
├─ docs/bp23-controls.md control register (21 Sep), docs/route-ledger.md                     M [MISSING]
├─ r/review-ed7c4-20260920/ (wreath subgroups), r/critical-review-response-20260920/ (E1 fix)  L
└─ r/check_*.py, *-verification.json at research root; scripts/frozen-checks.yaml (local edits)  L

M. Formalization
├─ ../jc2-formal: CurrentC (ArtinBraidActionHom), LaneA, R9-R30, Phase2; integrations in PLAN   M
└─ untracked here: JC2Formal/Phase2/..., B4StrandPermutation.lean, ctrl2.g (GAP cusp/node control)  L (owner?)

N. Literature by theme (docs/literature.md, literature-statements.yaml, local PDFs in literature/)
├─ Genus of fibres: Friedland 1999 Cor 5.2 (QC), Neumann-Norbury 1998 (QC), Nemethi-Sigray,
│   Kaliman 1993 (read, r18/02), Chau 2012; Razar, Heitmann genus, Le-Weber genus UNREAD     H
├─ Monodromy/vanishing cycles: Neumann-Norbury 2000 Duke (read, R/literature-genus-drop, not imported),
│   Ha-Le, ACD 1994/98, Suzuki 1974 UNREAD                                               H [MISSING]
├─ Degree of cover: Orevkov 1986 N=3 (QC in R/orevkov-chau-calibration), Domrina-Orevkov 1998 mu=4,
│   Chau 1999/2004 (QC), Lin-Zaidenberg 1983, Abhyankar-Moh                                H
├─ pi_1 of complements: Nori 1983 Prop 3.27 (QC), Oka-Sakamoto 1978, Zariski/Nagata purity,
│   Dolgachev-Libgober 1981, Cassou-Nogues 2011, Artin 1947, Lin 2004 (Thms A,E,F,G read)   H
├─ Terminal step T3: Ramanujam 1971, Fujita 1982, Gurjar-Miyanishi 1988 UNREAD; Orevkov 1988
│   reduction retracted 2003; Orevkov 1990 Lemma 4.2 = (B)                                 H [MISSING]
├─ Polynomial monodromy: Mueller primitive monodromy groups (torsion 44), not in literature.md  H [MISSING]
├─ Vitushkin 1971/75 and Kulikov: bibliographic only                                        H
├─ NOT IN REPO: rational cuspidal curves (Coolidge-Nagata, Flenner-Zaidenberg, Koras-Palka,
│   Tono, Fenske, Orevkov-Zaidenberg rigidity)                                            H [MISSING]
├─ Nonproper sets: Jelonek 1993 (QC, r/literature/01), Stein (closed-image-literature-low)     M
├─ Degree bounds: Heitmann 1990 gcd>=16 (QC; Thm 2.25 is an unproved computer claim), GGHV 2022
│   (72,108), Moh approximate roots, r/r18-literature-constraints/, r/general-pq-carry LITERATURE   M
├─ Surfaces/F: Dubouloz-Palka 2018, BGV 2026 (dossier), Danielewski literature in rational-deformation  M
├─ Dicritical: r/literature/dicritical-divisors-keller-dossier.md (literature closes only mu=4)   M
└─ Audits: r/autonomous-20260922/literature-{current-2026,rational-fibres,surfaces-topology,
    algebra-operators}/, r/literature/03-prior-art-collisions.md, docs/state-of-art-and-novelty.md  M
```
