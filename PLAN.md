---
active: []
reserve: []
execution:
  board: docs/discovery-queue.json
---
# JC2 plan: current state, shared gap, next steps

## 1. Target and rules

The goal is [`docs/target.md`](docs/target.md): for every P,Q in C[x,y] with
J(P,Q)=kappa in C*, prove the four polynomial inverse identities, or exhibit an
exact noninvertible pair. Notation (R, S, L, K, mu, the full normalization A)
follows the target and [the mathematical contract](docs/agent/mathematical-contract.md).
Working rules, the win/publication/full-conjunction gates and early rejection are
in `CLAUDE.md`, [`docs/agent/rules.md`](docs/agent/rules.md) and
[`docs/early-rejection-20261005.md`](docs/early-rejection-20261005.md); they are
not restated here. Current work items live in
[`docs/discovery-queue.json`](docs/discovery-queue.json); recorded claims, scopes
and reviews live in [`docs/proof-graph.yaml`](docs/proof-graph.yaml). This plan
is a dashboard; it accepts no mathematics. JC2 is OPEN.

Status labels below: **reviewed** = independent PASS recorded in the proof
graph, at the stated scope; **author-only** = exact checks by the author, no
independent review; **literature-conditional** = imported at QUOTED-CHECKED
scope, with the stated external dependency.

## 2. Established restrictions on a hypothetical counterexample

Throughout: one hypothetical noninvertible Keller pair, S=C[x,y], both outputs,
the same kappa, the full normalization A; d=max(deg P,deg Q) in one common
source frame; E an affine missing prime of A, W a prime over target infinity.
No missing prime is assumed ramified (e=1 is retained).

| Restriction | Scope / frame | Status | Source |
|---|---|---|---|
| mu>1 forces at least one affine missing prime (r>=1); conversely no missing prime gives a finite etale cover of A2, so mu=1. JC2 for this map is "A has no missing prime". | every source frame | reviewed | [nonproper §1](research/experiments/source-first/nonproper-degree-field-budget-20261007/result.md) |
| mu>=5 (geometric degree 2, 3 impossible by Orevkov; 4 impossible by Domrina 2000 without the one-dicritical restriction; mu=1 is invertibility). Zoladek 2008 Thm 6.12 is reported (abstract; BGV160 p.15) to give mu>=6; theorem body not obtained ([audit](research/experiments/source-first/zoladek-612-audit-20261021/result.md): UNREADABLE); Valqui-Guccione-Guccione 2017 criticize its Lemma 4.10/Thm 4.12, dependency of 6.12 unknown | geometric degree, not polynomial degree | literature-conditional (BCW82-T21, AUDIT-OREV87-T11, AUDIT-DOM00-T1); mu>=6 SECONDARY ([mu-ladder packet](research/experiments/source-first/mu4-exclusion-20261021/result.md)) | [literature-statements](docs/literature-statements.yaml) |
| max(deg P,deg Q)>=125 | degree pair, any mu | literature-conditional on GGHV22 Prop. 4.3 and faithful transcription; Helali certificates replayed here (author-only replay) | GGHV22-125, HELALI26-72-108 in [literature-statements](docs/literature-statements.yaml); [Helali intake](research/experiments/cross-library/helali-72-108-intake-20261021/result.md); [degree packet](research/experiments/source-first/degree-72-108-attack-20261021/result.md) |
| d=mu+eta+S (norm budget); mu<=d-1-r*tau*ceil(3/tau), tau=d/gcd(deg P,deg Q); in particular mu<=d-4 | one common frame | reviewed | [nonproper budget](research/experiments/source-first/nonproper-degree-field-budget-20261007/result.md), [review](research/experiments/source-first/nonproper-degree-field-budget-20261007/review.md) |
| m_W>=2e_W+2 at every W; eta>=mu+2; mu<=floor((d-2-r*tau*ceil(3/tau))/2), in particular d>=2mu+5 | every polynomial source frame; sum taken in the original frame | reviewed | [target-infinity gap](research/experiments/source-first/target-infinity-source-gap-20261007/result.md), [review](research/experiments/source-first/target-infinity-source-gap-20261007/review.md) |
| At a positive-sum mixed W: forced row T=XY R(Z), deg R=(B-A)/D>0, u!=v, simple nonzero roots | **W-dependent** mixed frame | reviewed | [mixed cofactor cost](research/experiments/source-first/mixed-cofactor-polynomial-cost-20261007/result.md), [review](research/experiments/source-first/mixed-cofactor-polynomial-cost-20261007/review.md) |
| Balanced affine missing primes excluded: v_E(X)=-M forbids v_E(Y)=M | every E, every polynomial source frame | reviewed | [balanced exclusion](research/experiments/source-first/balanced-missing-prime-exclusion-20261007/result.md), [review](research/experiments/source-first/balanced-missing-prime-exclusion-20261007/review.md) |
| e_E<=M_E(deg G-3) for a varying output G; with two poles M>n: n divides M, 2M/gcd(M,n)<=deg G; finite lawful source descent ends in a mixed-sign frame (v_E X<0<v_E Y) | **E-dependent** source frame; no simultaneous frame for all E | reviewed (§§3-6; §6a pending) | [weighted pole descent](research/experiments/source-first/weighted-pole-descent-20261007/result.md), [review](research/experiments/source-first/weighted-pole-descent-20261007/independent-review-20261007.md) |
| At an affine missing prime of ANY polynomial map with J(E)=kappa!=0, in a frame with v(x)=-M<0<v(y)=a: e>a-M (volume count plus monomial-valuation equality exclusion). For Keller pairs this removes mixed profiles with a>M, 1<=e<=a-M | per polynomial frame in which E is mixed | independent PASS-WITH-SCOPE ([review](research/experiments/source-first/unconditional-realization-20261021/review-sol-20261021/review.md)); NOT new for Keller pairs: the archived reviewed node R30_NATIVE_TR_KELLER_UNIT_COORDINATE_RESTRICTION (20 Sep, c63b7036) already forces this via the same support-minimum argument. Theorem B is its extension to any polynomial map with J(E)=kappa. Frame-invariant form: e >= sup over mixed frames of (a-M+1); mixed-to-mixed source automorphisms preserve (-M,a) up to swap | [Theorem B](research/experiments/source-first/unconditional-realization-20261021/result.md) |
| Sharp noncoprime mixed layer: if gcd(M,a)>1, a>M, e=a-M+1 at an affine missing prime of any polynomial map with J(E)=kappa, then t=x^b y^m-c is a polynomial uniformizer and the image curve is singular at the marked point gamma(0)=(res P,res Q)(z=0); line or smooth-at-gamma(0) images are excluded | per mixed frame; marked point fixed by the source | two independent derivations ([PR #38](research/experiments/source-first/noncoprime-sharp-index-singularity-20261021/result.md), [residue-curve packet](research/experiments/source-first/residue-curve-function-field-20261021/result.md) section 2) and controller reconstruction; no equivalent found in live or archived graph; literature priority unchecked | non-Keller cusp families realize every sharp numerical profile, so only the smooth-marked-point class is removed |
| (d-1)(d-2-mu)>=(d-2)(eta-1)+C, hence mu<=d-3 | generic common frame | author-only, review pending; its numerical conclusion is already implied by the reviewed mu<=d-4, so only its correction terms C could add information | [global slack](research/experiments/source-first/global-degree-field-slack-20261007/result.md) |

Census (author-only): with the reviewed inputs and the GGHV filter, only
(72,108) with 4<=mu<=50 survived below degree 125
([census](research/experiments/source-first/surviving-profile-census-20261021/result.md));
the Helali row above empties that class at its conditional scope. Above 125 there
is no published degree list. What survives is every unequal mixed-sign profile,
positive-sum polynomial rows, and resonant negative-sum poles
([negative-sum control](research/experiments/source-first/balanced-missing-prime-exclusion-20261007/frontier.md), reviewed).

## 3. Refuted or parked bridges

None of these excludes a Keller profile; each records why an argument cannot be
completed from the stated input alone. Reopen only with a changed premise.

| Bridge | Outcome | Status | Source |
|---|---|---|---|
| Stafford certificates as a surjectivity producer | exist inside the image algebra B of every Keller pair; refuted | author-only (direct identity) | [Stafford intake §1](docs/generalized-stafford-intake-20261021.md) |
| Cyclicity of the vacuum defect M_t | holonomic, so cyclic for every mu; cannot separate mu=1 | author-only | [Stafford intake §1](docs/generalized-stafford-intake-20261021.md) |
| Generalized-Stafford fixed-anchor gluing via cancellation-parameter compatibility | the proposed falsifier has no common-frame target: no source automorphism makes both coordinates regular at a missing prime; v(X-F(Y))=v(X)<0 in a mixed frame | author-only; parked | [Stafford intake §3](docs/generalized-stafford-intake-20261021.md), [pole-ratio test](research/experiments/source-first/pole-ratio-compatibility-20261021/result.md) |
| Polar identity G_X H_Y=kappa mod G_Y plus nonsingularity | realized by a non-Keller degree-eight pair with a mixed-sign index-one missing prime | reviewed | [polar unit realizability](research/experiments/cross-library/polar-unit-realizability-20261007/result.md) |
| Second grading on the polar quotient | natural Hamiltonians do not act, even for two-shear automorphisms | reviewed | [second-grading screen](research/experiments/source-first/polar-second-grading-screen-20261007/result.md) |
| Unsigned off-fibre critical budget | refuted on non-Keller hosts | reviewed (packet review.md; no graph node) | [off-fibre budget](research/experiments/cross-library/off-fibre-critical-budget-20261005/result.md) |
| Positive Hamiltonian degree alone removes affine poles | negative-sum resonant pole survives | reviewed | [frontier](research/experiments/source-first/balanced-missing-prime-exclusion-20261007/frontier.md) |
| Degree-frontier casework beyond 125 | no literature list, finite-only method; not a route to JC2 | parked (work decision) | [degree packet](research/experiments/source-first/degree-72-108-attack-20261021/result.md), [Helali transfer](research/experiments/cross-library/helali-72-108-intake-20261021/transfer.md) |
| Gaussian energy, moments, compactness, density; frame/Rees commutators | detectors without a source producer | parked | [early rejection](docs/early-rejection-20261005.md) |
| Idea reservoirs: 36 live-bank formulations and 202 archived (168 BP23/external proposals, 19 ledger, 15 U21; 47 groups) | zero admissions | author-only screens | [live rescreen](research/experiments/source-first/idea-reservoir-rescreen-20261021/result.md), [archived rescreen](research/experiments/source-first/archived-idea-banks-rescreen-20261021/result.md) |

Lesson (21 Oct): the archived September library holds reviewed restrictions
missing from this dashboard (Theorem B rediscovered R30_NATIVE_TR_KELLER_UNIT_COORDINATE_RESTRICTION).
Before any new exclusion is claimed, search the archived graph at c63b7036
(`git show c63b7036:docs/proof-graph.yaml`) as well as the live one.

Unconditional realization ([Theorem A](research/experiments/source-first/unconditional-realization-20261021/result.md),
author-only): actual non-Keller maps realize every mixed pair (-M,a), including
gcd(M,a)>1, every e>=max(1,a-M+2), line image, f=1, any finite Keller order.
So finite-data arguments at those profiles are refuted unconditionally; the
gap e=a-M+1 with gcd>1, f>1, non-line images, several primes and W remain open.

Reciprocity ledger ([packet](research/experiments/source-first/reciprocity-ledger-20261021/result.md),
author-only): in one plane pencil, `chi(C)=2-(d-1)(d-2)+2Delta_inf-r=mu-R_aff-B`
holds exactly; plane adjunction fails for the three-variable map, so this is
plane-specific, but it gives no new restriction. The slack is the infinity
compensation `Theta=2Delta_inf-r`: singularity deltas and branches of the
level curves at infinity. This is the same object that the earlier
Camacho-Sad relation ([obstructions](docs/obstructions.md), "missing datum")
needed: the resolved boundary of the source plane at infinity.

Final round (21 Oct, author-only):
- [Parshin/foliation ledger](research/experiments/source-first/parshin-infinity-ledger-20261021/result.md):
  parked. Marked logarithmic residues reduce to principal-divisor identities;
  at a mixed E they give `M E^2 = sum of v_D(x) over adjacent D`, and that
  adjacent pole sum is uncontrolled. Coupled Camacho-Sad differences take both
  signs even on a genuine automorphism. Theta on controls: G0 9, polar 6,
  automorphisms 5 and 11; no new bound.
- [Residue-curve function field](research/experiments/source-first/residue-curve-function-field-20261021/result.md):
  non-Keller cusp families realize every sharp profile e=a-M+1 with a>M,
  including gcd(M,a)>1, to any finite order. Claimed restriction for any
  polynomial map with J(E)=kappa: at the sharp layer with gcd(M,a)>1 and a>M the
  boundary image is singular at a source-determined point (so line images are
  excluded); now independently reconstructed and merged as PR #38 (row in
  section 2). Hypothesis: with the archived Orevkov 5.2 adapter (ell=e gives a
  smooth image branch) the local fibre length over gamma(0) must differ from e.

Log BMY ([packet](research/experiments/source-first/adjacent-pole-sum-bmy-20261021/result.md),
author-only; primary PDFs moved to `literature/`): unweighted logarithmic BMY is
proportional on the actual cover (K+B pulls back exactly; square and Euler
number both scale by mu), so it bounds neither the adjacent pole sum nor Theta.
Parked. Open: fractional-boundary (orbifold) versions, where retained sheets
over S_F, which the meridian fixes, break proportionality.

Orbifold BMY ([packet](research/experiments/source-first/orbifold-bmy-retained-sheets-20261021/result.md),
author-only): crepant fractional pullback is still proportional; raising
missing coefficients to one gives a nonproportional inequality with
retained-sheet and marked-intersection corrections, but every affine-lc
standard weight leaves positive slack for all sheet counts allowed by the
plane Euler relation. No profile excluded. It also found that archived
`w4r2/proof.md:57` wrongly asserts cubic T_(2/3) effectivity (a nef divisor
has intersection -1 there); that packet's local fold identity stands.

Marked branch ([packet](research/experiments/source-first/marked-singularity-fibre-length-20261021/result.md),
author-only, review pending): strengthens PR #38 from the curve to the selected
branch: the branch through gamma(0) is singular, the normalizer germ there is
A_(d-1) (zs=t^d), and the local fibre length satisfies ell>=e*k+1>e. Removes
for example (M,a,e)=(2,6,5) with a marked node. The case (a-M)/d=1 was already
archived (R30_Y2_MAXIMAL_CYCLIC_INDEX_BOUND) and is credited.

No-go kill audit ([classification](research/experiments/source-first/nogo-kill-classification-20261021/result.md),
author-only, 350 exact checks): of 107 items (PLAN rows, 36 live formulations,
47 archived groups covering 202 IDs, early-rejection and Stafford entries), the
local-realization no-go kills NO additional idea: 67 were already dead for
recorded reasons and 40 use exact or global input (exact germs or mates,
literal-ring descent, degree bounds, infinity data, coupled places) that the
section-5 families do not reach. All reviewed theorems pass the consistency gate.
The repository's open ideas are therefore not finite-local; the gap is the
global input itself.

## 4. The shared gap

Every surviving route stops at the same implication. At a mixed-sign missing
prime E of A (one source coordinate has a pole, the other positive valuation),
the SAME global polynomial outputs with the SAME constant Jacobian must force a
relation that the local data do not already contain. Precisely:

- The local picture at E is realized by non-Keller controls. The degree-eight
  polar-unit pair has the full polar identity and an actual mixed-sign
  unramified missing prime ([polar unit](research/experiments/cross-library/polar-unit-realizability-20261007/result.md));
  the family G0=s^a+s^(2a)y, H0=y has a missing line of index a and, after the
  shear X=s+y^m at a=1, J(G,Y)=1 on the whole retained line Y=0
  ([weighted §7](research/experiments/source-first/weighted-pole-descent-20261007/result.md)).
  In both, the Jacobian defect lies away from E (for a=1 on the curve
  1+2sY=0). Verified in those packets.
- In a mixed frame with weights (p,-q), every XY Z^j, Z=X^qY^p, has the same
  weight, so the cofactor space at fixed weight is infinite (weighted §7);
  positive-weight finiteness does not transfer.
- The reviewed descent frames depend on E, so local conclusions at different
  places cannot be added in one frame ([pole-ratio test](research/experiments/source-first/pole-ratio-compatibility-20261021/result.md)).
- JC2 is equivalent to "no missing prime" (section 2, first row). So the gap is
  the whole problem localized, not a side case.

Results on exactly this gap (21 Oct):

- [Local realization no-go](research/experiments/source-first/local-realization-nogo-20261021/result.md)
  (author-only; constructions checked by the controller). (i) Conditional:
  from a hypothetical Keller pair with missing prime E over the boundary curve
  f=0, `(P+P f(P,Q)^N, Q)` is non-Keller, keeps the completed DVR, residue map
  and index at E, and agrees to order N there. This alone refutes nothing, since
  both maps exist only together. (ii) Unconditional, section 5: explicit
  polynomial non-Keller maps realize every coprime mixed value pair (-M,a),
  residue degree one, line boundary image, e=a+(n-1)M, to any finite Keller
  order (e.g. `g=s+s^2y`, `H_N=-y(1+U+...+U^N)`, `J=1-(N+2)U^(N+1)`, U=1+sy).
  Hence an argument whose only Keller input is finite-order data at affine
  missing primes, with no degree bound, exact identity, infinity data or
  coupling of places, cannot exclude those profiles. Other profiles need a
  non-realizability lemma for all polynomial maps. Exact local data (J=kappa on
  any nonempty open set) is already the global hypothesis.
- [Boundary-defect transport](research/experiments/source-first/boundary-defect-transport-20261021/result.md)
  (author-only): for a generic line preimage C, `chi(C)=mu-R_aff-B` exactly,
  with R_aff the affine critical contribution (zero for Keller maps). Non-Keller
  controls pay for missing boundary with critical points (G0: R_aff=3a-1; polar
  pair: R_aff=11). The SAME identity holds for the three-variable Keller map
  (chi=-5=3-8, missing boundary, no critical points), so generic-line Hurwitz
  alone is dimension-uniform and cannot exclude anything. The reviewed slack is
  exactly `L_local-chi(C)`. The plane-specific input must bound the genus and
  punctures of C using that C is ONE plane curve aP+bQ=c of degree d.

## 5. Diagnosis and vision (strategy, hypothesis; not evidence)

Hypothesis: the gap is a local-global problem. Data at one place cannot see a
global constraint; such constraints are usually expressed by reciprocity laws
that sum over ALL places, including infinity: the residue theorem, Weil
reciprocity, Riemann-Hurwitz, the Fuchs relation. Caution (Hasse principle):
a balanced global law can still admit objects that do not exist, so any law
proposed here must be checked to FAIL on the three-variable Keller control
([control normalization](docs/control-normalization.md),
[BP23 controls](docs/bp23-controls.md)), which a dimension-uniform argument
cannot exclude.

Dimension two enters through curves: Riemann-Hurwitz, Mason-Stothers
(function-field abc), Abhyankar-Moh, Ramanujam's characterization of the
plane, logarithmic Kodaira dimension. Helali's top layer 2AD'-3A'D=t^2 is
already such a curve statement: A^3/D^2 has three branch values, a Belyi-type
(dessins) extremal problem of Davenport-Stothers type
([Helali anatomy](research/experiments/cross-library/helali-72-108-intake-20261021/anatomy.md),
[transfer](research/experiments/cross-library/helali-72-108-intake-20261021/transfer.md)).
Prior art places the conjecture at infinity in the same way: Abhyankar's
"lives at infinity" (BCW82-PTSINF, secondary), Orevkov's boundary budgets and
Neumann-Norbury links at infinity ([literature notes](docs/literature.md)).
Novelty is not claimed.

Structural consequence. The reviewed descent uses E-dependent frames that
cannot be summed. The next object is therefore ONE compactification of Spec A
over P^2, carrying the full boundary (all affine missing primes and all curves
over target infinity), with a ledger of contributions in one common frame:

1. log Riemann-Hurwitz for dP^dQ=kappa dx^dy (ramification only along missing
   primes, e=1 allowed);
2. residues along every boundary component;
3. Euler characteristic additivity 1=mu(1-chi(S_F))+chi(F^-1(S_F)), S_F the
   nonproper set;
4. Riemann-Hurwitz on the boundary curves and on the nonproper components.

Expected shape (hypothesis): in the non-Keller controls the missing-prime
contributions are balanced by Jacobian zeros; a Keller map has none, so a
missing prime must be balanced elsewhere or cannot exist. Which term would carry
that balance is not known.

Kill test, sharpened: a candidate law must not merely separate Keller maps from
the non-Keller controls (J=kappa already does that); it must FAIL for the
three-variable Keller map, which has constant Jacobian, missing boundary and
satisfies every dimension-uniform identity, including generic-line Hurwitz.

Global mechanisms from other fields (strategy; status of prior use in brackets; full inventory with literature to verify in [global mechanism ideas](docs/global-mechanism-ideas-20261021.md)):

| Mechanism | JC2 reading | Plane-specific? |
|---|---|---|
| Monodromy / Riemann existence | `C^2\F^-1(S_F) -> C^2\S_F` is a connected degree-mu etale cover; a meridian of S_F fixes retained sheets and has cycles of length e_E on missing ones, and meridians generate pi1, so some e_E>=2 (census input) | braid relations of S_F only through a plane section; Zariski-Lefschetz makes them dimension-reducible |
| Open-surface theory: log Bogomolov-Miyaoka-Yau, Kawamata, Lin-Zaidenberg, Abhyankar-Moh | S_F has rational components (JEL93-T15; one place at infinity each is recalled, to verify); the etale cover above preserves log Kodaira dimension | yes: surface-only Chern inequality [target-side orbifold BMY stalled before the plane entered: `research/coord-20260922/w4r1-bmy-target-slack-oracle/`] |
| Plane-curve genus and places at infinity of level curves aP+bQ=c | the slack `L_local-chi(C)` of the transport packet | yes (plane curves of degree d) [running: reciprocity ledger] |
| Fibres of P (Suzuki formula, rational generic fibre implies invertible) | all topology change of P is at infinity | yes [Kaliman-direction work, archived] |
| Arithmetic local-global (mod p bijectivity, Chebotarev) | invertibility as a statement over almost all primes | no: dimension-uniform, fails the three-variable test |
| Residue theorem on level curves C | for dQ restricted to C it is exactly Riemann-Hurwitz, i.e. the transport identity | no: dimension-uniform |
| Two-variable Grothendieck residues (Euler-Jacobi on P^2) | `sum over the mu preimages of h/J` equals minus the residues at infinity; exact, but infinity terms are uncontrolled because Keller tops are dependent | partly; killed as a proof, usable as a ledger column [unconventional ideas #11] |
| Parshin reciprocity (two-dimensional residues on a surface) | polynomial forms g dx^dy are exact, so all flag residues vanish (refuted, [PR #37](research/experiments/cross-library/parshin-polynomial-residue-no-go-20261021/result.md)); only non-exact logarithmic forms or tame symbols with the x,y marks remain | surface-level law; log-form version untested |
| Maximum principle, plurisubharmonic exhaustions, volume | volume and energy arguments reduce to the unit-determinant volume identity | no new input so far [Gaussian packets, early rejection] |
| Anomaly inflow (physics) | a boundary defect must be cancelled by a bulk term; Keller maps have no bulk (no Jacobian zeros) | analogy only; it is the ledger picture |

## 6. Systematic plan

Each step has an entry condition, an exit and a stop. Steps run in order;
step 4 is not admitted before step 3 exits.

1. **Collect the running results.** Entry: the two jobs in section 4 finish.
   Exit: each result labelled, reviewed if it will carry weight, and its
   BEFORE/AFTER recorded. Stop: an OOM, timeout or missing file is reported as
   such, never as emptiness.
2. **Reciprocity ledger in one compactification.** Entry: step 1 closed. Write
   every term of section 5 for one fixed compactification and frame. Exit: the
   ledger is an exact identity on (i) the a=1 and degree-eight non-Keller
   controls, (ii) genuine automorphisms of unrestricted degree, (iii) the
   three-variable control's analogue, which it must NOT exclude. Stop: if the
   ledger is only a restatement of known identities (Euler, volume, norm
   budget) with no term sensitive to Jacobian zeros, record that and park.
3. **Locate the violated curve law.** Entry: step 2 exits with a ledger exact
   on controls. Identify a two-dimensional curve statement (Riemann-Hurwitz,
   Mason-Stothers, Abhyankar-Moh type) that a mixed-sign missing prime with no
   Jacobian zero violates, or locate the exact term that balances it.
   Exit: a reviewed restriction removing a nonempty profile class, or a precise
   statement of the balancing term. Stop: the term is realized by an exact
   construction compatible with all reviewed restrictions.
   Candidate formalisms in order: plane-curve genus (running), Parshin
   two-dimensional residues on a compactification of Spec A (queued), log BMY
   at the step where the source plane enters (after the Jelonek one-place
   statement is verified).
   Parallel finite route, the mu ladder: for fixed mu the boundary case tree
   is finite (transitive monodromy in S_mu generated by meridians that fix
   retained sheets and act by e-cycles on missing ones, Orevkov's local-degree
   identity sum<=mu-1, some e>=2). mu=4 is already excluded (Domrina 2000,
   AUDIT-DOM00-T1); mu=5 is reported excluded by Zoladek 2008 Thm 6.12
   (unaudited); the first open rung is mu=6 after auditing 6.12. mu has no
   degree-free bound (4<=mu<=(d-5)/2), so the ladder alone cannot finish JC2;
   the aim is an exclusion mechanism that is uniform in mu.
4. **Only then producers.** A producer is a source-forced proof of the missing
   relation from step 3. At most one unsupported producer per attempt.

Win gate: progress means completing JC2, an exact counterexample, a new
unconditional restriction removing a nonempty class, or a decisive bridge
refutation. Publication gate: a detector, criterion or representation is not a
packet unless the same work shrinks the surviving class or refutes a serious
bridge. Resources: the acluster/scluster A/B/C campaigns stay stopped; collect
existing results only.

## 7. Repository state

- History archive: branch `archive/main-before-text-only-20260926` (remote) is
  slimmed to tip 90a90ecc; bulk payloads are gone, the c63b7036 history is
  intact (an ancestor of the tip). The proof graph's `metadata.archive` and
  `recent_archives` point there.
- Python: `.venv` created with uv; use `.venv/bin/python` for repo scripts.
- Literature PDFs are gitignored under `literature/`
  (fetched by `scripts/fetch_literature.py`); records live in
  [`docs/literature-statements.yaml`](docs/literature-statements.yaml) and
  [`docs/literature.md`](docs/literature.md).

## 8. Where things are

- `.venv/bin/python scripts/proof_context.py status`: work items and blocks.
- `.venv/bin/python scripts/proof_context.py job ID`: one question with its context.
- `.venv/bin/python scripts/proof_context.py ideas 'terms'`: idea reservoir search
  (ideas are not accepted facts).
- `.venv/bin/python scripts/proof_context.py legacy-job ID`, `graph`, `validate`:
  historical jobs, graph views and consistency.
- Dispatch only proposes work; it launches nothing and needs a fresh runtime
  observation. Sol is the default worker/reviewer profile; capacity is a
  ceiling, not a target.
- Evidence: packets under `research/experiments/{source-first,cross-library}/`,
  each with result.md and, when reviewed, review.md; acceptance only in
  `docs/proof-graph.yaml`. Method rationale:
  [`docs/research-programme.md`](docs/research-programme.md).
