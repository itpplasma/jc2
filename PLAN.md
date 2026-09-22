# JC2 live plan — autonomous proof and falsification

22 September 2026. Unrestricted JC2 remains **OPEN**. This is the sole live
queue; exact proofs and scoped reviews govern mathematical status. The
allocation rationale is [the current strategy](docs/strategy-review-20260922-lane-a.md).
The user's updated goal opens every lane and new mechanisms to autonomous
selection. Earlier Lane-A-only allocation is superseded; evidence is unchanged.

## Backward goal and active parallel work

The terminal algebraic target is `C[P,Q]=C[x,y]`: recover both original
coordinates as polynomials in the outputs, then verify all four inverse
identities. Local/formal inversion is already supplied by the Jacobian;
global injectivity and polynomial recovery are the missing information.
Universal progress and actual counterexample construction take precedence
over closing a special degree-six sector for its own sake.

| Attack | Owner | First useful checkpoint |
|---|---|---|
| A1, exact chart algebra | Checkpoint complete; new mechanism unowned | Critical-value norm also holds without a mate; literal integrality and lawful descent remain open |
| F/D0, polynomial counterexample | Slice proof under independent review; bracket endpoint unowned | All hyperplane slices of the 3D example tested; arbitrary bracket-one pairs still need new joint information |
| Source collisions, backward inverse | `backward_collision_inverse_max`; fresh control audit | Abstract collision geometry has an author countercontrol; now test the actual polynomial primitive/coboundary condition |
| Iteration | Checkpoint complete; universal closure unowned | Author derivation bounds descendant quotient orders; smooth residue-one transverse ramification still survives |
| Full two-map geometry | `universal_two_map_geometry_max` | Use the joint principal divisors of x,y,P,Q on the actual resolved source and target |
| C, joint polynomial embeddings | `c_joint_embedding_max` | Liftable marked-axis descent or an exact joint embedded-line countercontrol |

Use only Astra: Low for implementation, Max for ideas, frontier proofs and
decisive independent audits. The latest model instruction supersedes the
older Luna-only review allocation; authors still cannot review themselves.
Expand on distinct useful mechanisms, then contract after real checkpoints.

Every universal proof must identify its two-dimensional step and survive
comparison with the genuine [C3 Keller counterexample](docs/control-normalization.md).
Its constant Jacobian, collisions and smooth finite free normalization are
exact controls, not a plane counterexample. Polynomiality and a globally
regular Keller coframe alone do not imply inversion in all dimensions.

## A1. Universal integrality on the actual source chart

The latest author checkpoint is complete; controller integrates.
The mixed-root/eliminant checkpoint still leaves the nonconstant retained-line
leading coefficient. The coefficient-flow checkpoint recovered existing
scalar-tail results. Neither produced a new integrality invariant; do not
restart either calculation without a distinct mechanism. The critical-value
norm is already a Laurent monomial for a nonsingular monic first coordinate,
including the hostile non-Keller control. It does not use the polynomial mate
and supplies no new literal-ring integrality implication.

```text
hypothetical noninvertible polynomial Keller pair
  -> any missing prime: affine normal V=X union M, M=A1
  -> cyclic-cover chart: x=u^-q, y=u^n c-u^n beta(u^-1), n=q+e
  -> exact J_(c,u)(A,B)=q*kappa*u^(e-1)
  -> u integral over the literal C[A,B]                    [OPEN A1]
  -> retained-reciprocal contradiction                    [reviewed consumer]
```

The [singular-chart adapter](research/autonomous-20260922/singular-chart/01-singular-source-retained-chart.md)
passes at its [repaired scope](research/autonomous-20260922/singular-chart/review-luna/review.md):
ambient smoothness and residue degree one are unnecessary. The cover chart
is not a new Keller source. The separate A2 entrance obligation is bypassed;
universal A1 remains open.

The next theorem must produce a monic eliminant in the literal target
ring, a lawful target degree descent covering every composite gcd, or a
different universal contradiction using the same original source. Start
with the reviewed mixed common face
`Abar=H^a+A_+, Bbar=H^b+B_+` and the **exact** coupled Jacobian equations.
The first useful checkpoint is a universal algebraic invariant or descent
step that survives the closest controls, not another degree table.

The [reviewed common-face norm](research/a1-20260922/common-face-invariant/review-luna-20260922/review.md)
is monic on every finite thickening of the full face, including multiplicities.
The same-source `(8,12)` control already satisfies those relations while `u`
remains nonintegral. A continuation must use the remaining exact coupled
equations to obtain a global zero identity; additional face norms alone do
not supply that step.

The reviewed AR46 quartic/sextic invariant-resultant mechanism is a model
for such an output. Its nonsquare-leading/even-support hypotheses are not
automatic: the normalized W16 leading factor is square, and even support
has no source producer. Coefficient extraction alone is not target-ring
integrality.

The distinct global-polynomiality alternative is Lane F below. Its proof
and deformation attacks have different owners from A1.

Read the selected dependency tree, then its exact proof/review/control:

```sh
python3 scripts/proof_context.py --frontier --tree
python3 scripts/proof_context.py --node A_20260922_W16_SAME_SOURCE_COMMON_FACE --deps 1 --list-files
```

The tree is an index of scoped records, not a proof-closure certificate.
The [joint period/jet control](research/a1-20260922/frontier-max/proof.md)
has passed at its repaired scope in the [independent review](research/a1-20260922/frontier-max/review-luna-20260922/review.md). It tests all target moments together
with any fixed finite Jacobian jet; it does not test exact Keller equality
or refute a proved degree-dependent cutoff. Do not replace the exact
identity by these weaker conditions.

## F. Global polynomiality and retained poles

The universal joint-source attempt has reached its checkpoint without a new
producer: preserving `C[x,y]` under the Keller derivations does not prove
preservation of the partial normalizer's ring. Reuse of linear trace or
principal-part conditions supplies no new implication. A further universal
attack needs a nonlinear invariant retaining joint polynomial source generation.
The [reviewed power-trace control](research/a1-20260922/trace-power-control/review-luna-20260922/review.md)
hides the fixed retained pole from any prescribed finite number of scalar
power traces, together with all target moments and any fixed Jacobian jet.
Its target derivation has retained critical-curve poles, so it does not
test the Keller trace-kernel complex or replace the missing module map.
The [rational-deformation theorem](research/autonomous-20260922/rational-deformation/proof.md)
now has an [independent scoped pass](research/autonomous-20260922/rational-deformation/review-luna/review.md).
It classifies every rational target modification whose pullback is polynomial
as a pair in the explicit smooth surface ring below. Any bracket-one pair
there gives a plane Keller map of degree `3*delta`, now with `delta>=4`
by the independently reviewed two-chart refinement.
They must change the missing global implication, not repeat fixed-coordinate
pole cancellation. The [reviewed principal-part classification](research/r30-general-polar-rules/frontier-cross-domain-20260919/04-cyclic-bridge-and-component-principal-parts.md)
already characterizes cancellation modulo a rational function of `P`.
An actual Keller pair already has its polynomial mate, and an allowed
irreducible-fiber normalization removes componentwise mismatch obstructions.
The new theorem therefore needs joint source data beyond those criteria.
The [reviewed scope gate](research/a1-20260922/retained-pole-first-integrals/review-luna-20260922/review.md)
also rules out the claim that canceling a pole always creates ramification:
it can move the pole to another retained component. Its marked consumer
requires a genuinely polar exact mate regular near the **entire** same
missing boundary; no source producer is known. The
[idea handoff](research/idea-synthesis-20260922/README.md) indexes the
historical consumers; this PLAN supersedes its allocation.

The reviewed exact rational model gives a concrete retained-pole test.
The deformation worker must vary more than its fixed first coordinate,
retain the whole original plane, and check the field degree as well as the
Jacobian. General birational and degree-changing modifications are distinct.
The surface also appears in a BGV existence question. The
[all-positive-exponent construction](research/autonomous-20260922/danielewski-general/proof.md)
has now [passed independent review](research/autonomous-20260922/danielewski-general/review-luna/review.md):
for every `ell>=1` over `C`, an étale plane map to
`{P^(ell+1)W=V(V-a)}` omits exactly one point and has non-Galois degree
`2*ell+1`. This answers BGV v1 Remark 25.5 at those exponents and field.
It is not an adapter from every Keller source or a map back to the plane.
The full bracket-one attempt has produced a reviewed
[affine-extension control](research/autonomous-20260922/danielewski-bracket/proof.md),
with an [independent pass](research/autonomous-20260922/danielewski-bracket/review-luna/review.md).
Even two retained plane charts, disjoint added boundary, an affine-line
fibration and an exact effective canonical form coexist. Finiteness over
the plane and the actual coordinate pair remain essential unproduced inputs.
The completion deduction retains its conditional BD hypothesis.
The arbitrary bracket-one attempt reached its checkpoint without a new
joint constraint. Its 3D hyperplane-slice obstruction
is under fresh independent Astra review; it does not exclude arbitrary pairs
on this surface. A further endpoint attack needs information beyond the
existing fixed-coordinate, monic and volume-form controls.
Target moments are not automatically the periods of every generic fibre.
No numerical success forecast is proof evidence.

## A2. Entrance bypassed by the reviewed cover adapter

No smooth-prime selection job remains necessary for this route. The reviewed
adapter uses the smooth cyclic-cover chart directly, without proving `V`
smooth. Its prerequisite repairs reuse reviewed lemmas; the quotient bound
`g<=e-1` retains ADM's `g>=2` hypothesis and does not exclude `g=e=1`.
Singularity classification and other routes may retain
their own questions; they are not prerequisites to A1's literal consumer.

## C. Degree-six source geometry

Lane C, global geometry, exact counterexample mechanisms, and new routes are
available without an A1 prerequisite. The
[low-node ambient descent](research/autonomous-20260922/mu6-nodal-descent/proof.md)
and its [two-node extension](research/autonomous-20260922/mu6-nodal-descent/02-two-node-extension.md)
now have an [independent scoped pass](research/autonomous-20260922/mu6-nodal-descent/review-luna/review.md).
Actual target automorphisms and the source line-count exclude every one- or
two-node C1 embedding, including the former `(6,12)+(2,4)` one-node candidate.
A degree-two curve-ring element alone would not suffice. Any survivor in
this immersed degree-six profile has at least three nodes on C1; the full
profile stays open.
The [uniform hyperelliptic-section bound](research/autonomous-20260922/mu6-hyperelliptic-sections/proof.md)
has an [independent scoped pass](research/autonomous-20260922/mu6-hyperelliptic-sections/review-luna/review.md),
superseding the elliptic special-case attempt. It proves `deg p<=6` for
every squarefree `h` with `h(0)!=0`, arbitrary constants and repeated roots
of `X*h(X)^2-b`. Its source consumer excludes C2 in actual target coordinates
`Y^2=X*h(X)^2`. Use divisor generation only for the polynomial points needed.
The [reviewed ambient countercontrol](research/autonomous-20260922/mu6-ambient-adapter/control.md)
shows that the abstract ring and two intersections alone do not give a target
coordinate; it is not a full source control. The [joint quadratic theorem](research/autonomous-20260922/mu6-joint-quadratic/proof.md)
now has a [fresh independent Astra pass](research/autonomous-20260922/mu6-joint-quadratic/review-astra/review.md).
It gives a common ambient reflection and lawful descent to C1 degrees
`(2m,km)`, with odd `m>=5`, odd `k>=3`, hence at least seven nodes.
The earlier review's contact objection is explicitly overturned at the
primary theorem; the frozen author proof requires no repair.
The joint almost-square Pell attempt reached its checkpoint:
the proposed pair factors through a cubic and fails the line-embedding
condition. No universal marked-axis descent or source-compatible control
was obtained; another coefficient search needs a different mechanism.
`c_joint_embedding_max` now owns the universal marked-axis algebraic question.
The [normalizer non-lift theorem](research/autonomous-20260922/mu6-reflection-source/proof.md)
has a [fresh independent scoped pass](research/autonomous-20260922/mu6-reflection-source/review-astra/review.md).
It excludes a lift even without assuming preservation of the original plane:
the fixed-axis preimage is irreducible and the marked unramified prime forces
an impossible fixed point. Full paired monodromy is the equal-sign subgroup
of `S6 x S6`, and the reflected fibre product is irreducible of degree 36.
Full monodromy-kernel invariance still has no producer; the whole profile
is not excluded. Quotient shears do not automatically
lift or preserve the marked components.

For this task start with the selected C slice, not the whole A frontier:

```sh
python3 scripts/proof_context.py --node C_20260922_MU6_JOINT_QUADRATIC_REFLECTION --tree 1
```

The two-stage special-infinity
source-to-margin attempt has finished its author-level checkpoint: an
intersection comparison, not the needed sign theorem. No author currently
owns its continuation. Under the [reviewed source contract](research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/b-nonzero-continuation/nori-source-continuation/proof.md),
a new global source argument would need to exclude the residual
`E_fin >= B_infty`, or a direct source contradiction there. Positive margins
are already excluded; the exact cusp-plus-two-nodes control defeats any
argument using only target resolution, local germs, and scalar counts.
The controller may pivot without routine approval. Historical gaps stay open.

## Integration and formalization

In `../jc2-formal`, the AR46 auxiliary-square integrality bridge now has an
independent scoped pass on the existing literal chart carrier. Its explicit
integral auxiliary and nonconstant-polynomial hypotheses remain unproduced.
The section theorem's generic polynomial coefficient-rigidity step now has
an independent Astra formal pass and a passing full gate (1,183 allowed-axiom
reports). It supplies no geometric or Jacobian premises.
Preserve that
repo's trust-zero policy, independent review, and explicit open producers;
a clean conditional Lean build is not an unrestricted proof or submission.

Use only as many agents as distinct useful tasks require. Fan out for
genuinely different mechanisms or parallel implementation, then contract;
do not create jobs, duplicate reviews, or status artifacts to fill slots.
Protect a promising proof through a coherent theorem-sized checkpoint.

Only the controller promotes a frozen theorem after fresh independent
reconstruction and relevant exact checks. Update the affected graph slice
and this queue once, preserve valid conditional suffixes, and publish a
coherent integration chunk. Completion still means all four unrestricted
inverse identities or an exact characteristic-zero counterexample with a
rigorous noninvertibility certificate.
