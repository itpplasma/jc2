# JC2 live plan — autonomous proof and falsification

22 September 2026. Unrestricted JC2 remains **OPEN**. This is the sole live
queue; exact proofs and scoped reviews govern mathematical status. The
allocation rationale is [the current strategy](docs/strategy-review-20260922-lane-a.md).
The user's updated goal opens every lane and new mechanisms to autonomous
selection. Earlier Lane-A-only allocation is superseded; evidence is unchanged.

## A1. Universal integrality on the actual source chart

Owner: controller for selection and integration; no current algebraic author.
The mixed-root/eliminant checkpoint still leaves the nonconstant retained-line
leading coefficient. The coefficient-flow checkpoint recovered existing
scalar-tail results. Neither produced a new integrality invariant; do not
restart either calculation without a distinct mechanism.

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

The [reviewed Cassou-Nogues adapter](research/a1-20260922/cassou-ring-scope/01-primary-adapter-audit.md)
gives finite source-intersection generators for every `q=1` chart after a
lawful source shear, preserving the same `A,B,u,c`. It is a tool within A1:
the generated source intersection is not identified with literal `C[A,B]`.
The smooth `(8,12)` control already has such generators; exact Jacobian
information is still needed, and general `q>1,g<q` coverage is absent.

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
The completion deduction retains its conditional BD hypothesis. No author
currently owns the arbitrary bracket-one endpoint.

The [reviewed B2 crosswalk](research/a1-20260922/surface-scope-crosswalk/README.md)
transfers the old fixed-coordinate, halfspace and guarded mixed-family
exclusions to this exact surface. Every nonzero constant pencil member of
a possible pair must have both weight signs and at least three nonzero
weight levels. The ring already has a free differential module and an
exact symplectic form; neither condition supplies a pair of exact rows.
Target moments are not automatically the periods of every generic fibre.
No numerical success forecast is proof evidence.

## A2. Entrance bypassed by the reviewed cover adapter

No smooth-prime selection job remains necessary for this route. The reviewed
adapter uses the smooth cyclic-cover chart directly, without proving `V`
smooth. Its prerequisite repairs reuse reviewed lemmas; the quotient bound
`g<=e-1` retains ADM's `g>=2` hypothesis and does not exclude `g=e=1`.
Singularity classification and other routes may retain
their own questions; they are not prerequisites to A1's literal consumer.

## Other routes and integration

Lane C, global geometry, exact counterexample mechanisms, and new routes are
available without an A1 prerequisite. The local one-node target descent
is frozen for `mu6_nodal_descent_review` and awaits publication after review.
The author argument covers every one-node C1 embedding, including the
`(6,12)+(2,4)` candidate, by actual
target automorphisms and the reviewed source line-count. A degree-two ring
element alone would not suffice. A frozen strict-bound extension tests
the two-node class in the same review. Both remain author-level until
independent reconstruction; the full degree-six profile stays open.
The distinct local elliptic-section bound is also frozen, for
`mu6_elliptic_review`, and awaits publication after review. It derives
`deg p<=6` from the two-intersection equation, including exceptional constants, while allowing
the four-node `(6,9)+(2,3)` target control. Its source application would
exclude every one-node C2 case, conditionally on the first descent theorem
and independent acceptance. `mu6_nodal_descent` now tests the higher-genus
extension only for C2 already in actual target coordinates
`Y^2=X*h(X)^2`, with squarefree `h` and `h(0)!=0`. It must use the Jacobian
of the generic curve, not a fictitious group law on that curve. No ambient
adapter from an arbitrary multi-node embedding is assumed.
The two-stage special-infinity
source-to-margin attempt has finished its author-level checkpoint: an
intersection comparison, not the needed sign theorem. No author currently
owns its continuation. Under the [reviewed source contract](research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/b-nonzero-continuation/nori-source-continuation/proof.md),
a new global source argument would need to exclude the residual
`E_fin >= B_infty`, or a direct source contradiction there. Positive margins
are already excluded; the exact cusp-plus-two-nodes control defeats any
argument using only target resolution, local germs, and scalar counts.
The controller may pivot without routine approval. Historical gaps stay open.

In `../jc2-formal`, the AR46 auxiliary-square integrality bridge now has an
independent scoped pass on the existing literal chart carrier. Its explicit
integral auxiliary and nonconstant-polynomial hypotheses remain unproduced.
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
