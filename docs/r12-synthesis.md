# R12 adversarial synthesis — branch-local checkpoint

Date: 16 September 2026. Controller: `worker/r12-ctl-synthesis-20260916`.
Paper base: `itpplasma/jc2@4e547206fa4cb54efb3dbe521851959da1bd8575`.
Formal read pin: `itpplasma/jc2-formal@9041c0f1a3bb5aaa60e16571205904d546fce368`.

**Terminal verdict: unrestricted JC2 is OPEN in this audited dependency graph.**
The returned material does not supply universal H9, universal H10, the
source-rational globalization producer, or a complete alternative degree-one
producer. It does supply useful scoped algebra and exact controls. This is
not a claim about what can be proved; it records which implications the
inspected evidence actually establishes.

The initial controller status commit is
`7d5d038f3992838a90fabd5e1a9f7cdee9e6c98b`. This checkpoint replaces its working
packet, preserving the same terminal goal and falsification discipline.
Only the controller branch is writable. Main and sibling branches, including
jc2-formal, have not been edited. The explicit user instruction overrides the
historical main-status-push workflow in AGENTS.md.

## 1. Read scope and inventory

AGENTS.md, PLAN.md, docs/proof-graph.yaml and docs/r11-integration-20260916.md
were read at the paper base. The complete Sol note 08 was read to freeze the
globalization/nonexistence interface. The formal endgame map and
`JC2Formal/Atlas/FullJC2FaithfulAssembly.lean` were read at the formal pin.
The formal map's embedded older formal SHA is not substituted for that actual
read pin. No R12 formal refs existed at the earlier formal-repository scan;
this is not a claim about later unobserved refs.

Live refs were rescanned repeatedly during this run. The table is a collection
of **SHA-pinned per-lane reads**, not an atomic snapshot of ongoing workers.
`Base` means the branch exactly equals the paper base; it does not mean its
worker has stopped. Every nonbase head below was compared with the base.
All changed note/packet contents listed below were inspected. The current
checkpoint does not claim to review commits made after these pins.

All names below have prefix `worker/r12-` and suffix `-20260916`.
All R12 paths are under `research/general-pq-carry-20260911/r12/`.

| Lane / branch middle | Inspected head | Delta delivery | Terminal classification |
|---|---|---|---|
| 01-unified-stable-lattice | `c517c440c1f8f9ca3d7d0622184419c2d0e557bc` | 00 working packet; 1 commit | OPEN |
| 02-h9-fullsource-saturation | `f6e2116a1f0a2513feb9c930e651257240e80959` | 000 working packet; 1 commit | OPEN |
| 03-h10-allstrata-separator | `158ff88c371694f8a073ad2d956f618814d54a4e` | STATUS and check predictions; 2 commits | OPEN |
| 04-globalize-terminal-eigenfunction | `a86f49a060a1b7674f9aea37f0c34ea32b56ef02` | 00 working packet; 1 commit | OPEN |
| 05-review-sol-no-global-eigenfunction | `99606d25d3bd95dccaa36a8d97dcce81cebf286e` | 00 review plan; no final review; 1 commit | CONDITIONAL |
| 06-keller-nonproperness-line | `65a15654a6d85b42b1a91f37d4d8fcbe93e9f4a1` | 00 working packet and retained-sheet pivot; 1 commit | OPEN |
| 07-key-newton-descent | `4e547206fa4cb54efb3dbe521851959da1bd8575` | Base | OPEN |
| 08-escape-ramification-mu | `e852a18f15b4670b91d3b038b52cbb4ec106b3aa` | 00 working packet; 1 commit | OPEN |
| 09-euler-pencil | `4e547206fa4cb54efb3dbe521851959da1bd8575` | Base | OPEN |
| 10-sourceclass-saturation | `fa11a81b95530f01250a1d89bd75148a7f40bcc4` | working packet, 001 split/transport, 002 nilpotent/descent; 3 commits | OPEN |
| 11-place-fibre-cancellation | `cb59b23c13217fa6f25a24177bcd2cad4dd5847b` | 00 packet, 01 global correction/different; 2 commits | OPEN |
| 12-integral-marked-koszul | `4b626bf601203116fc7ac72bd8807e7ad1dc6da4` | 00 working packet; 1 commit | OPEN |
| 13-b16-m0-zero | `ac179c3e5d851e0766a728883b8e7739b7ed3880` | 00 working packet; 1 commit | OPEN |
| 14-b16-m0-nonzero | `9ab7a5692581f1c62504a92c08547083b4581509` | 00 working packet; 1 commit | OPEN |
| 15-universal-certificate-discovery | `5afdd815ed353f902cc516b345f649f46acd67e5` | 00 predictions; 1 commit | OPEN |
| 16-review-fable-terminal | `4e547206fa4cb54efb3dbe521851959da1bd8575` | Base; no returned review | CONDITIONAL |

Thus the inspected inventory contains 16 worker refs: 3 base-only,
11 with working/prediction material only, and 2 with substantive proof notes.
No entry in the last column means that all statements in that packet share
one verdict. The claim-level classifications follow.

## 2. Truth, presence, review, and promotion are separate

`REVIEWED-CANDIDATE` means the controller reconstructed a stated scoped
argument and found no failure in that argument; it is not a repository freeze,
Gate-F approval, or kernel check. `CONDITIONAL` means the implication depends
on explicitly retained hypotheses or on a foundation/interface not independently
frozen here. `NEGATIVE CONTROL` identifies a valid counterexample to an
inference outside its stated scope. `DUPLICATE` contributes no new implication.
`INVALID` is reserved for an actually defeated inference, not for a worker who
records its failure honestly. `OPEN` means the required producer is absent.

The YAML stores `truth`, `presence`, `review`, and
`gate_f_promotion_granted` separately. The last flag is false throughout:
this controller grants **no new Gate-F promotion**. It does not revoke an
inherited reviewed theorem's existing status. No AUTHOR-PROOF is inserted as
an unconditional terminal premise merely because it is cited elsewhere.

### Claim-level decisions

| Claim | Controller verdict and exact scope |
|---|---|
| R12-10/001 Theorem 1, split source/defect row complex | REVIEWED-CANDIDATE over a Q-algebra with the stated Bezout identity and unit leading multipliers. Explicit splitting, including j=S, survives base change. It is the unrestricted angular-row complex, not the capped H10 map. |
| R12-10/001 Theorem 2, triangular source coordinates | CONDITIONAL on the exact canonical lower-row recurrence. The split triangular argument is valid once that recurrence is supplied; arbitrary caps need not be preserved. |
| R12-10/001 Theorem 3, literal row-ideal equality and marks | CONDITIONAL at the actual-source interface: the universal-quotient argument preserves nilpotents, but the faithful U,V decoder and complete stopping bounds retain their upstream review obligations. It transports certificates; it does not create one. |
| R12-10/002 Theorems 4–5, scalar-defect family and tail ideals | REVIEWED-CANDIDATE for the displayed scalar family/source identities and exact tail ideal `(lambda^e)`. Identification with a particular upstream canonical machine remains conditional on its uniqueness theorem. Not an all-contact exclusion. |
| R12-10/002 Theorem 6, unit inverse-image remainder | REVIEWED-CANDIDATE for finite Laurent expressions with a unit-leading centre of degree L>R and the STRICT angular-growth bound. All nilpotent base changes are retained on this chart. The equality boundary has an exact cancellation control. |
| R12-11/01 correction rewrite and original-chart descent | REVIEWED-CANDIDATE: `EC_s=ord_s(t^W/F_delta^E)` for fixed E,W and `Theta^H=pi^*(Xi)` on the actual source chart. Neither says C_s=0. |
| R12-11/01 finite-different identity and degree-one consumer | Local differential identity reconstructed. CONDITIONAL terminal consumer under the stated smooth-curve/different foundations and the missing bound Bcorr<1. The bound is OPEN. Use the actual connected-component cover degree h, not H without proof. |
| R12-03 higher-degree homogenized certificate | REVIEWED-CANDIDATE elementary interface: scheme emptiness iff the NEW homogenizer is nilpotent. Absence of an R-valued solution is not equivalent. The actual complete-source nilpotence certificate is OPEN. |
| R12-06 polynomial-parametrization obstruction to avoiding lines | REVIEWED-CANDIDATE elementary lemma. Its Keller application remains CONDITIONAL on the exact nonproperness inputs; retained-sheet existence is OPEN. |
| R12-15 response determinant and diagonalization | CONDITIONAL predictions; degree-two resonance was checked. The all-degree proof and transport to the full raw marked map were not returned at the inspected pin. |
| R12-01 derivative-lattice growth and differential-Fitting producer | OPEN as a terminal producer. Local-model/Taylor predictions are not completed uniform source theorems at the inspected pin. |
| R12-02 contact tangent inverse / no-pole-centre saturation | OPEN returned proof obligation. A proposed tangent inverse is not an incidence-emptiness proof. |
| R12-12 split/Koszul construction | OPEN producer; ordinary source nullhomotopy cannot become a nonzero obstruction by tensoring. |
| Sol and Fable terminal consumers | CONDITIONAL; no final independent R12-05/R12-16 review returned at these pins. |
| B16 m0=0 and m0!=0 | OPEN, disjoint field sectors with matching leading-root pairing. Neither implies unrestricted coverage. |
| Euler/residue derivative as a new H10 equation | DUPLICATE of the existing recurrence. |
| Signed C_s sum => effective different zero; scalar dual => all strata; formal => rational; cap removal | INVALID inferences, with exact controls in the conflict ledger. |

## 3. Cross-lane synthesis that changes the next work

### 3.1 Capped versus uncapped response: the apparent conflict is resolved

R12-10's unrestricted response is split surjective. R12-15's degree-<d
response has resonances. For d=2, B=z^2+1, M=2, S-j=1, a defect e=a+bz
has lift `U=b/2-az/2,V=a/2`, and its source `U'+V` is zero. The unrestricted
section producing source 1 uses `U=z,V=0`, hence defect `2z^2`, outside the
cap. These are compatible assertions on different domains, not a contradiction.

The required bridge is therefore a **cap- and mark-preserving comparison**,
not another uncapped splitting proof. Its ownership is divided between
R12-10 (exact transport), R12-15 (response block identity), and R12-03 (full raw
source certificate). See conflict C05.

### 3.2 Source survival can move from source rows to descent marks

The fixed doubled-point ideal `(lambda^2)` is not a universal obstruction.
R12-10's additional defect rows give an exact source-free rational family.
Its full tail caps impose `(lambda^e)` of arbitrarily high order. The actual
inverse-image marks, however, give an explicit unit on the specified
unit-leading high-centre charts when lower angular growth stays below the
strict threshold. This excludes that complete scalar family, including its
nilpotent truncations, on those charts.

For a remaining descended candidate on such a chart, some row must satisfy

    (L-R)*deg f_j-j >= (L-R)*deg h.

This is a necessary escape condition, NOT a descent invariant and NOT yet a
contradiction. It supplies a concrete common boundary between the H9 centre
lane, the source-class lane and dynamic key descent. Nonunit/nilpotent centre
coefficients and other charts still require their own coverage arguments.

### 3.3 The correction has a positive global consumer, but no upper-bound producer

For fixed E,W on one normalized curve,

    C_s=(W/E)v_s(t)-v_s(F_delta).

The sum over all places is a signed principal-divisor identity. At a finite-Q
place of an actual chart pi, the source and differential instead give

    r_s=C_s+(p-W/E)v_s(t)+ord_s(dt)-(e_s(pi)-1)
       =e_s(pi)*(e_x(Q)-1) >= 0.

R12-11's full finite sum, divided by the actual cover degree h, is
`Bcorr=2g-2+d+r_infinity >= d-1`. Thus Bcorr<1 would force degree one.
The missing theorem is the **upper bound from the complete marked system**,
not more cancellation of signed C_s terms. A literal-family/Fitting bridge
must also preserve nilpotents; normalized geometric fibres alone cannot do so.

### 3.4 Higher-degree source certificates bypass scalar-dual incompleteness

Let `S=R[g,h]/(Tg-bh)` with a new homogenizer h. Then
`R[g]/(Tg-b)=0` iff h is nilpotent in S. R12-03's exact family
`T=(a,0)^T,b=(1,a^q)` has a certificate of degree q+1 although the global
linear adjoint source ideal is only `(a^q)`. This is a useful interface for
complete scheme emptiness, not a theorem that every actual H10 source has
such a certificate. Literal nonmembership over R is weaker, as the
`T=[lambda^2],b=lambda` control shows.

### 3.5 Avoiding lines are not the same as retained inverse sheets

A nonlinear polynomially parametrized curve meets every affine line: a
root-free pullback of a line equation would be a nonzero constant and force
the curve into a parallel line. R12-06 therefore pivots to a proper retained
inverse-line component. This is not a counterexample to JC2 and does not
by itself settle the conditional Fable LINE consumer. It is a different
producer whose boundary/properness obligations must be kept visible.

## 4. Candidate compositions: all terminal edges remain disabled

| Proposed composition | Missing link; distinct owners |
|---|---|
| Source class + corrected place formula => stable lattice | Full literal-family comparison and a marked upper/sublinear growth bound, not a signed principal sum. 10/11 supply scoped inputs; 01 owns the producer. |
| H10 separator + nilpotent control => all strata | Full raw capped map and nonlinear same-G incidence; a genuine scheme-level certificate, possibly higher degree. 03 owns exclusion; 10/12 transport; 15 supplies only checked blocks. |
| Globalization + Sol => contradiction | Same generic translation, original source field, eigenvalue and leading term; reviewed Sol foundations; coverage of all actual records. 04 producer / 05 referee. |
| Nonproperness geometry + Fable LINE => degree one | Existence is not supplied; retained-sheet replacement needs its own properness and consumer proof. 06 existence / 16 referee; 09 boundary accounting. |
| Key descent + ramification bound => termination | A dynamic well-founded strict decrease compatible with the actual source, plus correctly normalized global ramification. 07 descent / 08 bound. Fixed-V growth is not termination. |
| Exact response minor => human full source separator | Exact domain/cap comparison, every raw column/affine mark, denominator control and an all-depth proof. 15 identity / 10 transport / 03 terminal certificate. |

These are alternative research paths, not six additional premises all needed
for the canonical proof. The graph keeps optional compositions separate from
the canonical dependency chain.

## 5. Smallest justified frontier and the terminal assembly contract

Relative to the reviewed/frozen front-end and source-routing foundations at
their exact scopes, the canonical substantive frontier remains **H9 and H10**.
No inspected result makes one redundant or proves their mutual equivalence.
This is a minimal dependency frontier justified by the current graph, not a
metamathematical assertion that the statements are logically independent.
Radial review/freeze and faithful source coverage must still be discharged at
the scopes actually consumed; a paper dashboard label cannot replace them.

**H9 signature.** For every actual finite contact/support/mark/radial-word
record sigma reached by the reviewed routing, let R_sigma be its literal
coefficient ring with precisely the prescribed units, I_sigma the COMPLETE
positive-contact source incidence ideal, and kappa the source scalar. Prove

    exists N>=0, kappa^N in I_sigma,
    equivalently I_sigma:kappa^infinity=(1).

All source, endpoint, deck, inverse-image and nonlinear rows remain present.
N may depend on sigma. First-power membership is stronger than necessary.
A radical-membership argument must supply or justify an actual power
certificate; reducing an arbitrary source quotient does not do that.

**H10 signature.** For every actual post-H9 record, retain its literal raw map
T, affine source `c0+kappa*c1`, all coefficient caps and source/endpoint marks.
Prove the exact source nonmembership required by
`FaithfulUniversalResidualEmptiness`, or a faithfully transported complete
incidence-emptiness certificate strong enough to discharge it. Do not impose
H9 on one set of G variables and test T on another. Do not replace the full
map by the unrestricted source-response block.

**Alternative Sol signature.** Given the actual terminal record and an
admissible generic translation `(P0,Q0)`, produce `Y in C(x,y),Y!=0` with
`V0(Y)=-(H/D)Y` and terminal leading term exactly `t^-H` on the specified
chart. The reviewed nonexistence theorem must negate this same statement.
Algebraicity, descent from an auxiliary deck cover and rationality in the
original source field are three separate obligations. Contradicting one
terminal record still needs the full reduction/coverage theorem for JC2.

**Four inverse identities.** The terminal theorem remains

    g1(P,Q)=x, g2(P,Q)=y,
    P(g1,g2)=r, Q(g1,g2)=s,

for polynomial g1,g2 and every polynomial Keller pair. No degree/properness/
Galois/genericity restriction may survive. R12-11 supplies a birational-Keller
consumer argument, not a proof of birationality. Once polynomial left inverse
identities are obtained, injectivity of target substitution gives the right
identities; this is not an extra terminal assumption.

### Exact current Lean consumer — four inputs still need inhabitants

The following header is copied from the inspected formal file, in namespace
`JC2Formal.Atlas.JC2` with that file's existing opens:

```lean
theorem jc2_of_initialFormNonzeroCoreProvider_and_faithful_hypotheses
    (HasNoncollapsedSolution :
      CornerData → ℕ → ℕ → OppositeEndpointDatum → Prop)
    (h9 : UniversalCollapse HasNoncollapsedSolution)
    (hprovider : U1InitialFormNonzeroCoreProvider)
    (h10 : FaithfulUniversalResidualEmptiness HasNoncollapsedSolution)
    (hCover : CoversAllCounterexamples) :
    JC2Challenge.Unrestricted
```

The exact project signatures to implement are therefore an actual H9 proof,
an actual H10 proof, a concrete `U1InitialFormNonzeroCoreProvider`, and a
concrete `CoversAllCounterexamples`, all for the same faithful predicate.
The latter two are independent construction debts, not new wrapper lemmas.
Choosing an artificial predicate or placing a complete marked solution inside
an assumed carrier does not construct coverage. Existing Gate-F eligibility,
radial formalization, the kernel/axiom audit and all four identities remain
required. No Lean theorem above was newly compiled in this controller run.

## 6. Non-overlapping continuation prompts

These are **refined handoffs to existing owners**, not additional competing
workers. Each prompt is self-contained with this shared contract: use the
pinned sources above and your own branch only; read this synthesis and the
named conflict entry; state exact ring, caps, units and complete marks;
provide proof and smallest falsifier; keep terminal status OPEN until its
producer exists; never promote a cited AUTHOR-PROOF. Commit the statement,
proof, replay evidence and exact unresolved implication.

### R12-01 — source-to-growth producer

Consume R12-11's original finite-different budget and R12-10's exact marked
transport. Your unique deliverable is an actual marked-system upper bound
on Bcorr, or sublinear derivative-lattice growth implying it, over the
correct original field together with a literal-family comparison. Do not
reprove the local t=s^e model or signed divisor balance. Explain precisely
how nilpotents/source caps enter the producer. C01–C04 and C11 are controls.

### R12-02 — genuine centre strata and full H9 certificate

Complete the literal no-pole-centre certificate with every source row and
then address the complementary higher-centre charts. Transport R12-10's
unit-remainder theorem only where its leading coefficient is a prescribed
unit. Do not erase nilpotent/nonunit centre strata. On covered high-centre
charts retain the mandatory angular escape from C11. Prove saturation, not
contact tangent invertibility, and give an exact coverage map for the sectors.

### R12-03 — full homogeneous incidence certificate

Use C03/C10 to distinguish literal source nonmembership, all-algebra scheme
emptiness and scalar adjoints. Construct the actual homogenized full raw
incidence, retaining the same nonlinear H9 G variables and all affine marks.
Prove a nilpotence/unit certificate there, or another exact all-strata
separator. Consume only cap-preserving output from 10/15. A positive-weight
special class or a source-response subblock does not cover mixed-weight H6.

### R12-04 — original-field rational globalization

Match Sol's generic translation, V0, original C(x,y), eigenvalue and leading
term exactly. Isolate what COMPLETE marked compatibility adds beyond
Hensel algebraization. Produce rational descent rather than a finite cover
or a formal solution. Do not redo worker05's nonexistence review. Any
monodromy/unramifiedness assertion used must be proved on the original field.

### R12-05 — independent Sol referee

Finish the explicit review verdict for every input of Sol note08: generic
irreducibility, invariant closedness, angular/residue field scope and the
same-fibre obstruction. A valid divisor proof may replace an unsupported
Kummer step. Return the precise admissible translation and leading-term
signature to worker04. Do not claim globalization or upgrade AUTHOR-PROOF
through another lane's citation. C08 is the composition contract.

### R12-06 — retained proper-sheet existence

Use the polynomial-parametrization obstruction in C12 rather than search
again for a generic avoiding line. Produce one actual inverse-line component
proper over the whole target line, or an equally precise replacement
certificate. Trivial monodromy is insufficient: prove finite source limits
at each puncture. Own existence/properness; leave global pencil correction
calculations to 09 and independent implication review to 16.

### R12-07 — dynamic escape descent

Use C11's explicit angular-growth escape on the charts where its hypotheses
hold. Construct a genuinely dynamic well-founded invariant and prove strict
decrease under an actual allowed source transformation, retaining both
endpoints and all marks. Coordinate with 02 on uncovered centre charts and
08 on ramification normalization. Neither the necessary escape inequality
nor iteration by one fixed Euler field is already a descent.

### R12-08 — coupled original ramification bound

Compare the terminal contact passport with R12-11's effective ORIGINAL
finite different. Distinguish radial index, residue degree, geometric map
degree, H-fold auxiliary cover and connected component degree h. Derive a
coupled realizability/upper bound usable by 07 or 01, not another compatible
scalar budget. Do not identify contact and escape divisors without a map.

### R12-09 — pencil boundary accounting

Compute the actual constructible Euler and ramification corrections of the
Keller pencil, retaining component intersections and atypical infinity
fibres. Seek a bound supplying 06's retained proper component or another
explicit degree-one consumer. Own the global accounting, not retained-sheet
properness. A signed Euler integral is not a positive measure and scalar
patterns need not be realizable Keller geometry.

### R12-10 — capped marked ideal transport

Finish the exact faithful decoder/stopping-bound review for note001's ideal
equality. Transport EVERY cap and nonlinear mark through the split source
coordinates, explicitly including the high-degree section in C05 rather
than assuming it stays inside the cap. Use note002 to separate source,
tail and original descent obstructions; hand the angular escape sector to
02/07. Your unique deliverable is the literal comparison/certificate map,
not a second full raw H10 adjoint search.

### R12-11 — effective-place comparison and evidence delivery

Complete the promised lattice/literal-ring companion and publish the
referenced executable/results at an explicit SHA. Preserve the exact h
versus H distinction and every finite-Q boundary place. Supply 01/08 the
normalized different/budget comparison; do not infer its upper bound from
the signed principal sum. Keep geometric normalization separate from the
nonreduced coefficient scheme. C01/C02 fix the mandatory controls.

### R12-12 — relative obstruction surviving the universal primitive

Build the actual cap-preserving split comparison and complete nonlinear
Koszul elimination consumed by 03/10. If using a higher class, identify the
relative complex and prove that the tautological primitive is absent for a
mathematical reason, not by definition. An ordinary nullhomotopy survives
tensoring. C06/C10 distinguish linear cokernels, nonlinear incidence and
actual source survival. Do not repeat the uncapped row splitting.

### R12-13 — actual B16 m0=0 only

Prove uniform emptiness for every d>=5 and both retained paired leading
roots on the exact fixed fibre b=xi^2,c=-3b,psi=(-3)^(2d-1)xi^2. Retain the
complete differential Pell/square equations, endpoint jets and collisions.
Do not work on the localized m0!=0 sector or replace differential forcing
by the already compatible norm equation. State the exact finite-field or
all-ring scope for later gluing.

### R12-14 — actual B16 m0!=0 only

Prove uniform emptiness in the actual corrected residual algebra localized
at m0, including mixed compactification boundaries, repeated/cancelling
roots and both retained leading pairs. Do not import source-free c=0
identities into c=-3b or differentiate quotient classes without specified
representatives. Return the localization certificate and its exponent;
13 owns the complementary zero sector.

### R12-15 — exact response-block identities

Prove or refute the all-degree determinant/diagonalization/residue formulas
on their precise degree-<d response domain. C05 is a required resonance
control. Give all-depth identities and a literal certificate with all
nonprescribed denominators absent. Hand 10 the cap-aware transport data and
03 the checked block; do not rename a response determinant a full raw H10
separator before those maps are proved.

### R12-16 — Fable implication referee only

Return theorem-by-theorem verdicts for the requested Fable ledger, including
LINE, Darboux/local-finiteness, deep escape, purity and H9/H10 claims. For
the geometry consumer incorporate C12's distinction between avoidance,
retained proper components, monodromy and finite limits. Audit hypotheses
independently of the existence lanes 06/09; a useful repaired conditional
consumer is not its missing producer.

## 7. Replay and limitations

Run from the repository root:

```sh
python3 scripts/check_r12_synthesis.py --graph docs/r12-proof-graph-candidate.yaml
```

The recorded result contains 43 exact algebra/control assertions and 6
candidate-graph integrity checks. The written arguments in the conflict
ledger supply the quantified scopes; finite regressions do not prove H9/H10.
One checker normalization issue (constant gcd 2 versus monic unit 1 over Q)
was corrected by testing degree zero, before the recorded passing run.

The container could not resolve github.com for a direct clone. GitHub API
reads, SHA comparisons and branch-targeted writes were used instead. The
full repository gate, upstream 539/215 checker suites and Lean kernel/axiom
audit were NOT run. In particular the R12-11 pin references a later note02
and checker that were not yet present in its inspected delta. No executable
evidence was invented from those references.

The required three dossier files, the exact checker and its JSON output are
the only intended changes in this checkpoint. No main proof-graph node is
promoted, no sibling result is merged into a load-bearing theorem, and no
future/background controller execution is implied.
