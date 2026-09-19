# Review 134: finite-cycle and stabilizer rigidity

## Review-input freeze

- Packet: `research/r30-general-polar-rules/frontier-survivor-gluing-20260919/04-finite-cycle-and-stabilizer-rigidity.md`
- Base commit at review: `85c411cb85fa7f4676013ecf031e4e95e27714ae`
- Packet SHA-256: `36161a93c7a2c2a691005b951cebb20596b842973dd05fd706823981c4ea591b`
- Packet worktree-diff SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty diff)

The review is limited to the source adapters, the normalization graph and
formula (1), the finite-cycle deduction (2), and the target-stabilizer
argument (3). No PLAN, proof graph, or route-ledger file was changed.

## VERDICT: PASS

This is a scoped PASS. The stated conclusions are valid under the packet's
explicit hypothesis that D is the nonempty reduced exceptional/nonproper
curve of a polynomial Keller nonautomorphism, together with the cited source
inputs. The packet does not promote these filters to a contradiction.

## REVIEWED SCOPE:

### Imported source interfaces

The Chau adapters have the required scopes: Corollary 3 excludes a simply
connected nonempty exceptional-value curve; the final remark in section 3
excludes a line component; and the no-critical-values property for a Keller
map identifies the exceptional-value curve with the nonproper-value curve.
Thus C1/C2 can be applied to D only after C3, as the packet does. The stronger
common-coordinate statement called Chau's Theorem 2 is explicitly not used
componentwise.

The Arzhantsev--Zaidenberg adapter C4 is the needed disconnected acyclic-plane
curve classification: a reduced curve with simply connected connected
components is equivalent to a union of parallel lines. C5 (the irreducible
singular acyclic monomial-cusp classification) is correctly stated but is not
needed by the subsequent proof.

The Blanc--Stampfli adapters have the needed field and curve hypotheses over
C. For a reduced curve not equivalent to a fence, Theorem 1 makes the plane
stabilizer algebraic. Theorem 2's positive-dimensional geometrically
irreducible cases over C reduce to a line, a monomial cusp, or a G_m curve;
the remaining nonsplit cases do not occur over C. The cited primary texts are
[Chau](https://arxiv.org/html/math/0408048),
[Arzhantsev--Zaidenberg](https://arxiv.org/html/1110.3028), and
[Blanc--Stampfli](https://arxiv.org/html/1304.2549).

### Normalization and graph formula

The normalization claim is supported, not merely asserted. A nonconstant
coordinate of a polynomial parametrization makes t integral over its image
ring, hence C[t] finite over the component ring. The map factors through the
finite normalization. A smooth rational affine normalization with at least
two points removed from P1 has a nonconstant unit; its pullback to C[t] would
be a nonconstant unit, impossible. Affineness rules out P1, so the
normalization is P1 minus one point, namely A1.

Let E be the number of graph edges and V its vertices. With one component
vertex per D_i, one singular vertex per finite p with b_p >= 2, and one edge
per normalization preimage, E is the sum of b_p and V is r plus the number of
such p. The finite normalization is a proper quotient. Each A1 is
contractible, and only the marked fibers over multibranch points create
identifications; a unibranch cusp is locally a bijective normalization and
creates no identification cycle. The standard tree model for these finitely
many marked points therefore gives the homotopy type of the finite
multigraph. Its connected components are the connected components of D, so

    beta_1(D) = E - V + c
              = sum_p (b_p - 1) - r + c
              = beta_1(G_D).

Parallel edges from two branches of one irreducible component are retained.
No generic P-fiber genus, sheet monodromy, or point at infinity is silently
included in this affine normalization graph.

### Finite-cycle deduction

If beta_1(G_D)=0, the graph is a forest and every connected component of D is
simply connected by the graph model. For connected D, C1 together with C3
rules this out. For disconnected D, C4 makes D equivalent to parallel lines,
which is ruled out by C2. Hence beta_1(G_D) >= 1 and

    sum_p (b_p - 1) >= r - c + 1.

Consequently a finite multibranch point exists, and the finite identifications
cannot form only a forest. The conclusion is compatible with an ordinary
irreducible node (beta_1 = 1); it does not claim that such a node already
contradicts Keller data. It also correctly leaves cusp singularities in the
problem when a separate normalization collision supplies the cycle.

### Stabilizer argument

Because C2 excludes line components, D cannot be equivalent to a fence, so
Blanc--Stampfli Theorem 1 applies and G = Aut(A2,D) is an algebraic group. If
G^0 had positive dimension, its connected action on the finite set of
irreducible components would fix each D_i setwise. Thus G^0 is a
positive-dimensional subgroup of the plane stabilizer of every D_i.

Each D_i has normalization A1, so the G_m case in Blanc--Stampfli is
excluded; the line case is excluded by C2. The classification therefore makes
each D_i a monomial cusp. After a polynomial coordinate change for one D_1,
the identity component of its plane stabilizer is the one-dimensional
positive-weight torus. The subgroup G^0 is connected and positive-dimensional,
so it equals that torus. Since G^0 already stabilizes all of D, this is one
common torus action on the whole divisor, not unrelated componentwise actions.

Positive weights extend the action to t=0 and contract each closed invariant
component to the fixed origin; closedness puts the origin in every component.
The resulting continuous contraction makes D simply connected, contradicting
C1 (using C3). Therefore G^0 is zero-dimensional. An algebraic group of
finite type and dimension zero has finitely many points, proving that
Aut(A2,D) is finite. No lift through the finite normalization or identification
with a deck group is used.

## FIRST BAD BRIDGE: none within the reviewed scope

The first still-unsupported implication is downstream and is expressly left
open by the packet: that a finite cycle in G_D, together with the Keller
normalization data, forces a retained-sheet/trace-ideal or local-monodromy
incompatibility (or produces a positive-dimensional global target action).
Equation (2) supplies only a finite cycle; it does not supply a source loop,
a common retained sheet, or a nontrivial branch-cycle relation.

## EVIDENCE:

The exact packet hash and base commit are frozen above. The primary-source
interfaces were checked against the cited Chau, Arzhantsev--Zaidenberg, and
Blanc--Stampfli texts. The graph Euler calculation and the stabilizer proof
use only the hypotheses stated in the packet; no exact replay is needed for a
new identity.

## REPLACEMENT ARGUMENT: none

## CONDITIONAL SUFFIX THAT SURVIVES:

For an actual nonempty Keller exceptional curve with the packet hypotheses,
the finite-identification graph has a cycle and the full target-curve
stabilizer is finite. These are valid filters for later same-map transport,
trace, and monodromy work.

## UNNECESSARY DEPENDENCIES:

C5 and Chau's stronger Theorem 2 are not needed for the proofs reviewed here.
No CAS, generic-fiber genus calculation, infinity contribution, local sheet
monodromy, or deck-group assertion is used.

## NON-CLAIMS:

This review does not certify a global retained sheet, a cycle contradiction,
an incompatibility of the R25 node controls, polynomial realization, or JC2.
Finite target stabilizer does not rule out finite cyclic symmetry, a local or
leading-term symmetry, or a symmetry of only one component.

## REOPENING CONDITION:

Reopen when a later packet supplies an explicit same-map transport/trace or
branch-cycle implication around the actual finite cycle, or an independently
proved algebraic action preserving the entire D. Such a step needs its own
scope review; it cannot be inferred from (1)--(3).
