# Lane A and the retained-pole proposal

22 September 2026. Source base: `f6a32fc40fafbd32a2098e8617a653afc511c728`.
Reader: the next research author choosing an exact implication.
This is idea triage, not mathematical promotion or a second work queue.
[PLAN](../../PLAN.md) alone assigns work; unrestricted JC2 remains open.

The user's proposed Lane F identifies a useful common question: which
global polynomiality condition is lost when local or rational models are
substituted for the original source? The existing PLAN already includes
this geometric alternative to A1 integrality. Keep **F as a mechanism tag
inside that alternative**, with one missing source adapter, rather than
counting A0, C0, D0 and E as independent evidence that it will work.

## Priority decisions

Priorities follow [idea admission](../../docs/idea-triage.md). They rate
information and readiness, not numerical success probabilities. The user's
percentages are allocation opinions; no calibrated estimates support them.

| Rank / idea | Intake | Information required | Next useful checkpoint |
|---|---|---|---|
| 1. **A1-EXACT**: invariant or descent from the full coupled Jacobian equations | P1 / DEPTH | Exact equality, all corrections, literal target ring; arbitrary composite gcd | A conserved quantity yielding a monic eliminant, or a legal strictly decreasing move with all exceptional cases |
| 2. **F-MARKED**: a rational mate regular near the entire missing boundary but polar on the retained source | P1 / ADAPTER-NEEDED | Same source and all boundary points, beyond generic-point regularity | Construct the mate independently of the already supplied polynomial mate, and prove an unavoidable retained pole; the conditional uniqueness consumer is available below |
| 3. **F-TRACE**: relate the reviewed trace-kernel class to a marked source obstruction | P2 / PROBE | An explicit map between different modules, with all retained and missing primes | Compute that map and its kernel on the actual joint control; identify which exact Keller premise removes the control's coframe poles |
| 4. **D0-CHANGE**: change the first coordinate or use a genuinely new pseudo-plane construction | P2 / PROBE | Exact constant Jacobian and regularity on the complete source | Name a repair class outside the fixed-P exclusion and the reviewed old ansätze before searching |
| 5. **A2-ENTRANCE**: smooth selection or a singular W16 analogue | P1 / ADAPTER-NEEDED, secondary | Actual singular normalizer and retained plane source | Supply the precise entrance needed by an A1 result; source affineness alone is insufficient |
| 6. **C-BASED**: actual labelled generation or transport | P3 / PARKED under current allocation | Common connectors, all words and retained markings, original source budget | Reopen only after a frozen A result supplies a named new C hypothesis |
| 7. **E-BOUND**: bounded polarized Hamiltonian lift | P3 / ADAPTER-NEEDED | Bounds at infinity in addition to the reviewed finite-boundary lift | Produce the missing bounded solution of the existing polarized equation |
| 8. **T123-GLUE / E-SYMMETRY** | P3 / PARKED, separate mechanisms | Actual filling maps / an actual affine-fibre symmetry | Preserve their conditional consumers; no new A1 adapter is presently supplied |

B0 contact/ramification is a named potential consumer of F-TRACE or
F-MARKED, pending an identification of the **same** divisors and defect.
The fibre-period route remains a separate reserve. More unbounded degree
tables, moments, or fixed jets have low value without a new source theorem.

## The new scope gate

The [fixed-model packet](../a1-20260922/retained-pole-first-integrals/proof.md)
removes the old composition restriction while keeping

```text
k=1+s^2 t, P=s k(3k-2), Q0=t/(3k-2)^2, J(P,Q0)=1.
```

Every rational exact mate is `Q0+h(P)`, `h in C(P)`. Its order-two
principal-part vector on the three components of `P=0` is
`(0,0,-4/27)` modulo the diagonal. No such correction makes it polynomial.
The [independent review](../a1-20260922/retained-pole-first-integrals/review-luna-20260922/review.md)
passes this result and the marked lemma; its prescribed scalar normalization
repair for the separate Kaliman adapter has been applied.

This closes **fixed-P rational repair of this model**, not counterexample
construction with a changed `P`. The correction `Q0+4/(27P^2)` removes
the original pole while introducing poles on the other components and
preserving `J=1`. Even complete polynomialization need not ramify:
`(x,y+1/x)` becomes `(x,y)` by subtracting `1/P`.

Thus “pole cancellation forces a critical divisor” is too broad. The
tested invariant is simultaneous principal parts across the whole fibre.
Its general theory was already reviewed in
[R28](../r28-integrable-systems/02-native-polar-torsion.md) and its
[independent audit](../r28-integrable-systems/review-20260920-luna-native-polar-torsion.md).
The new contribution is the exact current-model application and a marked
boundary consumer, not rediscovery of that theory.

The marked consumer says: if `P|M` is finite nonconstant and two rational
exact mates are regular near **every point** of `M`, their difference is
in `C[P]`. Each finite pole of a rational correction would be seen at a
point of `M`. A genuinely polar mate with that boundary regularity would
therefore exclude a polynomial mate extending to the same `V`.
Producing it for arbitrary W16 data is still open. Merely integrating the
already available polynomial mate does not produce a nonzero obstruction.

The [Kaliman adapter](../a1-20260922/w16-kaliman/adapter.md) adds a second
constraint. Target automorphisms preserve literal `R`, its normalization,
and the selected `V,M`; W16 can be rerun at the transformed degrees.
One may thus choose a presentation with every first-coordinate fibre
irreducible. In that presentation the **unmarked** R28 vertical obstruction
vanishes. A source-universal F argument must use the marking or new joint
data, rather than assume a reducible-fibre obstruction always exists.
Returning to smaller degrees may lose the irreducible-fibre property.

## Admission cards for the next author

**A1-EXACT.** Owner: the author assigned by PLAN. Carrier: the same smooth
admitted `V=X union M`, with literal chart ring `C[A,B]`. Start from the
reviewed common face and the exact congruence
`J(A_+,B_+)=q*kappa*u^(-q-1) mod H^(min(a,b)-1)`.
The [joint control](../a1-20260922/frontier-max/proof.md) lacks this
equation. The first checkpoint must add integrality or a lawful descent;
extracting a multiple of `x=u^-q` just restates the finiteness problem.
AR46 offers a mechanism example, but its square/even-support gap remains.
Suggested output: one new exact theorem packet under `research/a1-20260922/`.

**F-MARKED.** Owner: next geometric A1 author, unassigned here. Carrier:
the original `S subset Frac(S)` and the same selected `M`, not a rationally
equivalent replacement surface. Claim sought: a boundary-normalized exact
mate whose retained pole is forced by the actual nonproper source.
Discriminator: regularity near all `M`, exact Jacobian, and complete retained
support together. Cheapest falsifiers: the coordinate correction and the
pole-transfer identity above. Failure condition: the construction returns
the given polynomial mate plus a polynomial in `P`, or uses only generic
regularity along `M`. The marked lemma is a consumer, not its producer.

**F-TRACE.** Owner: next adapter author only if PLAN assigns it. Original
object: `K0/(D_U K0+D_V K0)` in the actual finite-normalizer trace complex.
Proposed destination: a specified marked principal-parts module on the
same source. The first checkpoint is a literal morphism with a computed
kernel; trace poles on the target and rational-mate poles on the source
are not identified by terminology. Test the map on the non-Keller whole
plane control and the exact-J rational control separately. If it only sums
components or maps to the zero unmarked module after Kaliman, redesign it.
Consumers: A1; B0 only after an additional exact defect identification.

**D0-CHANGE.** Owner: construction author when assigned. The fixed model
has no polynomial mate at any degree, so another `h(P)` search is closed.
A changed-P family must retain exact `J=1` and be regular on the entire
plane before a collision is relevant. The alternative pseudo-plane ring
is `R_n=C[u,q,r]/(q^n-u-u^2r)`. Its reviewed decoder is one construction
route, not a universal representation of plane counterexamples. First
checkpoint: a new full-parameter obstruction or exact candidate outside
the prior families. No automatic broad numerical fanout is warranted.

## Historical consumers and remaining adapters

These are readings of exact statements and scoped reviews, not new audits
of every historical proof. The different obstruction objects remain
distinct until a map between them is constructed.

| Family | Banked result and precise residual |
|---|---|
| A0/C0 | [Trace-image/kernel review](../frontier-parallel-20260920/C0/11-luna-review-trace-image-current-base.md): source classes survive in `K0/(D_U K0+D_V K0)`. A trace-zero primitive or a closed lift is missing. Exactness on the plane is not exactness inside `K0`; the trace image is not known to be a ring. |
| B periods | [Period review](../frontier-parallel-20260920/B0/51-luna-review-period-multiplace-classification.md) and [positive-genus control](../frontier-parallel-20260920/C0/exact-multiplace-curves-20260920/01-all-genus-exact-plane-curves-luna-review.md): exact `x dy` on a smooth fibre does not exclude positive genus or many ends. The displayed ambient polynomial has critical points. These fibrewise classes are different from the new boundary-moment functional. |
| B0 RNS/contact | [Sign-frontier review](../frontier-parallel-20260920/B0/48-luna-review-adjunction-sign-frontier.md): a source-global sign, locally `ord eta_i <= ord H_i` or an aggregate substitute, is needed to oppose positive finite ramification. The [arbitrary-jet control](../frontier-parallel-20260920/B0/50-independent-review-arbitrary-jet-sign-control.md) already tests local jets with actual RNS support. |
| D0 | [Terminal decoder review](../frontier-parallel-20260920/D0/21-terminal-pseudoplane-equivalence-and-handoff-luna-review.md): a regular constant-bracket pseudo-plane map gives the source candidate and collision certificate. Existence/nonexistence at that endpoint is open. The older general quasi-finite pole-reflection packet `D0/06` was inspected at AUTHOR-PROOF scope; the earlier review does not cover it. |
| E-generic | [Polarized equation review](../frontier-parallel-20260920/E-GENERIC/logarithmic-transport-20260920/01-integral-polarized-equation-luna-review.md): solve `r-q*a-c(t,q) in J_ram` with `r in L(E), a in L(T)`. The [all-strata lifting review](../frontier-parallel-20260920/E-GENERIC/logarithmic-transport-20260920/05-luna-review-all-strata-source-lifting.md) supplies finite-boundary control, not the missing infinity bounds. |
| E-special | [Centroid review](../frontier-parallel-20260920/E-SPECIAL/07-luna-review-centroid.md): a nonidentity finite-order `C(P)`-automorphism of the complete actual affine generic fibre activates the inverse consumer. Producing it is still open; a projective symmetry or field extension does not suffice. |
| C topology | [Generating-core review](../frontier-global-20260920/C/150-luna-review-generating-core-euler.md): actual common-frame generation and marked set identities yield an Euler contradiction. The source producer remains separate from F; no independent C assignment is opened here. |
| T123 | [Cap-polar review](../frontier-prompts-20260921/T123-GLUING/review-cap-polar-91d308ba/review.md): local cap arithmetic passes at scope; the full source/collar/cap interface is not thereby reviewed. Fixed branch data permit unbounded inverse-line polar loss. Actual gluing and a source-derived bound are missing. |

The new joint control falsifies its stated conjunction of all target
moments, any fixed normalized-J jet and the displayed source/face data.
It does not falsify exact Keller equality, the exact nonlinear congruence,
a degree-dependent cutoff, or every theorem using periods. A historical
route is not retired merely because its vocabulary includes one of those
weaker conditions.

## Proposal-bank routing

The original BP23 and external banks each contain 84 proposals. Their
identifiers remain separate. This map groups shared tasks; it does not
upgrade historical `KILL` labels to mathematical refutations.

| Existing proposal IDs | Current home or admission condition |
|---|---|
| AT-01/02/06/08/09/11; CR-02/05; external Mate 9/12 | F-TRACE: one specified module/map problem. Commuting fields, duality, sheaves and exact gradients are candidate tools, not six independent routes. Mate 9 duplicates the characteristic-cycle proposal; Mate 12 restates the primitive gap. |
| AT-04/05/12; external Mate 1 | Reserve. Holonomic finite length needs a strict-chain theorem; characteristic-p work needs a return certificate. Torsion-freeness alone does not contradict the existing Keller mate. |
| AT-03/07/10; CR-04/11 | Retain distinct extra hypotheses: two actual coordinate pencils, a fibrewise class, or target-ring action preservation. Merge with F only after an explicit map, not from a shared word such as “pole.” |
| CV-02; CI-05 | A1-EXACT if a legal degree/complexity descent is actually constructed. Kaliman changes the presentation and gives no decreasing invariant by itself. |
| CV-10; CR-12 | D0-CHANGE. The newly excluded fixed-P repair is removed from the search space. |
| CV-11; CI-02/07 | B0 or other ramification consumers, requiring an actual new source relation and unchanged divisor conventions. |
| CR-06; CV-01/05/07; EN-09 | A2 source entrance or classification, secondary under PLAN. Index covers and resolutions need their own descent to the original source. |
| CT-01/02/04/06; external Transport 1/5 | One common-boundary/covering-cocycle task, presently parked. A tree-shaped diagram alone fails to construct the common boundary. |
| CC-03/08; external Coupled 1/12 + Universal 1 | Existing word/pole-cycle coupling. Keep one actual frame and its source budget; no new F sublane is created. |
| External Universal 4 | Existing joint P/Q pole-section task. Its desired determinant identity is an open producer, not an established transfer. |
| CC-01; CV-03/06; CR-07; CI-09 | Capacity/finite-classification tools only after a new source row or proved quantitative bounds. More optimization of the same rows adds no source information. |
| EN-01/02/12; CC-09/10 | T123 attaching maps and global loss bound. Twisted homology requires every actual attachment; a boundary determinant is insufficient. |
| CV-08/09/12 | Admission and proof-management checks, not mathematical mechanisms or independent evidence of success. |

All other entries retain their original provenance and need the same
admission card before allocation. The original seven proposal files were
read for this synthesis, as was the external intake's 84-row triage.
Only selected exact proof/review dependencies were reconstructed or checked
here. The broader repository inventory is an index, not an assertion that
every historical file or cited paper has been independently audited.

## Literature checks affecting the ranking

- **Kaliman 1993**, [publisher record](https://www.ams.org/journals/proc/1993-117-01/S0002-9939-1993-1106179-7/):
  the cached primary PDF was read at pp.45,49–50. Its target automorphism
  preserves the generated ring; its degree change is why the old fixed-RNS
  warning and the new W16 adapter have different scopes. File hash and
  precise read depth are in the adapter.
- **Nguyen Van Chau, arXiv:0804.3172v3**, [primary text](https://arxiv.org/html/0804.3172v3):
  Theorems 1–2 and the surrounding hypotheses were read. The paper's main
  theorem assumes both components are rational polynomials; the recalled
  Razar theorem assumes one rational component with all fibres irreducible.
  A rational *mate function* is neither of these hypotheses.
- **Nguyen Van Chau, arXiv:0711.3894v1**, [primary text](https://arxiv.org/html/0711.3894v1):
  definition and Theorem 2 were read. A simple polynomial component is a
  sufficient condition; W16's one selected prime does not establish degree
  zero or one on every component of a complete compactification boundary.

These readings narrow application claims. They do not supply the missing
global F producer, re-review the literature proofs, or close A1/A2.

## Integration checks

The scoped gate ran the 37-check source replay and the separate Luna
oracle successfully; their source hashes are in `scripts/frozen-checks.yaml`.
Prose and relative-link validation passed. The global gate remains failing
on existing drift: 33 distinct findings occur both against the unchanged
HEAD contents and with this patch, with no new finding after staging the
owned files. The separate graph-integrity check likewise has seven existing
dependency errors and no new error or warning. These adjacent issues were
preserved rather than changing other agents' files or unrelated claims.
Neither validator is a mathematical closure certificate.
