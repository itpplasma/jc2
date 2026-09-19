# The surviving target must contain a finite cycle and have finite stabilizer

19 September 2026. Imported statements checked in primary texts; deductions
below are AUTHOR-PROOF, pending independent Luna review. This is not a claim
of historical novelty. PLAN.md owns task priorities. All CAS/replay belongs
to Luna; none was performed here.

## 1. Exact classical inputs, not newly invented exclusions

Nguyen Van Chau, Two remarks on non-zero constant Jacobian polynomial maps
of C2, Ann. Polon. Math.82 (2003),39--44, DOI 10.4064/ap82-1-4;
author preprint arXiv:math/0408048v1 (posted 2004).

Checked in the primary text: Introduction, Theorems 1/2 and Corollary 3;
section 2(ii), section 3's final remark, and section 4's proof of Theorem 2.
The PDF statements on page 2 and proof on page 6 were inspected as well.

(C1) A nonempty exceptional-value curve of a polynomial Keller map of A2
cannot be simply connected (Corollary 3).
(C2) It cannot contain an irreducible component isomorphic to A1 (section 3
remark; the usual no-line-component theorem).
(C3) For a Keller map there are no critical values, so its exceptional-value
set equals its nonproper-value set D (section 2(ii)/section 3).

Theorem 2 is a stronger exclusion for the full curve in a specified common
coordinate parametrization. Do not apply that full-curve statement to just
one selected component. The conventional proof uses polynomial-fibration
geometry and the source plane, not the ordinary local two-cycle of a cusp.

Arzhantsev--Zaidenberg, Acyclic curves and group actions on affine toric
surfaces, arXiv:1110.3028, section 1.1 was also checked:
(C4) a disconnected reduced plane curve whose components are simply connected
is equivalent to a union of parallel lines (Corollary 1.2);
(C5) a singular irreducible acyclic plane curve is equivalent to a monomial
cusp (Lin--Zaidenberg, Theorem 1.3(a)).

These are imported theorem interfaces. They do not carry an assertion that
our entire repository is independently checked or that JC2 is proved.
https://arxiv.org/html/math/0408048
https://doi.org/10.4064/ap82-1-4
https://arxiv.org/html/1110.3028

## 2. Normalization and the finite identification graph

Let D be the nonempty actual nonproper curve of a hypothetical polynomial
Keller nonautomorphism. Each irreducible component is polynomially
parametrized by the existing Jelonek/Chau input. Its normalization is A1.
For completeness: a nonconstant polynomial parametrization makes C[t] finite
over the image curve ring (use any nonconstant coordinate); its normalization
is a smooth rational affine curve dominated by A1. A missing finite point of
that rational curve would give a nonconstant unit whose pullback is a unit
in C[t], impossible. Thus its smooth completion is P1 with precisely one
missing point. This is not just an assertion of rational function field.

Write r for the number of components and c for the number of connected
components of D. For each finite singular point p let b_p be its number of
analytic branches. Form a finite bipartite MULTIGRAPH G_D:

- one vertex for each irreducible component D_i;
- one vertex for each p with b_p>=2;
- one edge for each normalization preimage of that p, incident to its D_i.

Two branches of one irreducible component give two distinct edges, not one.
Unibranch cusp points do not give identification edges. Keep their analytic
data separately; omitting them from this topological graph does not declare
them smooth or analytically irrelevant.

The finite normalization is proper and a topological quotient. On each copy
of C in the normalization choose a finite embedded tree through its marked
preimages and retract onto that tree. The trees can be glued after identifying
exactly the marked fibers. Contracting their internal trees gives G_D up to
homotopy. Unibranch finite normalization is a homeomorphism on that germ, so
it makes no extra identification cycle. Consequently

    pi_1(D_component) is free,
    b_1(D)=sum_p(b_p-1)-r+c = beta_1(G_D).           (1)

This is a topology-of-normalization statement; no sheet monodromy, genus of
a generic P-fiber or target-at-infinity contribution is being identified with
this b_1.

## 3. A genuine finite cycle is necessary

If beta_1(G_D)=0, every connected component of D is simply connected by (1).
When D is connected, (C1)/(C3) exclude it. When D is disconnected, (C4) makes
it equivalent to a union of parallel lines, which (C2) excludes. Therefore

    beta_1(G_D)>=1,
    sum_p(b_p-1)>=r-c+1.                            (2)

In particular the actual nonproper set has a FINITE multibranch point; more
strongly, its finite identifications are not merely a forest joining distinct
components. Infinity cannot be the sole source of topology while every finite
identification is acyclic. This conclusion is an application of a classical
exclusion, not a new proof of it.

For an irreducible D, (2) requires a normalization collision. A cusp-only
irreducible polynomial curve with injective normalization is excluded. Cusps
CAN coexist with a required collision, so they must not be deleted from the
surviving problem. For reducible D, a cycle can come from intersections among
components even if no individual component has a self-collision.

An ordinary nodal irreducible polynomial curve has beta_1=1 and passes (2).
That is deliberate: this filter does not exclude the R25 nodal target controls
or assert that its cycle already forces bad sheet transport.

## 4. An independent algebraic restriction: the target stabilizer is finite

Additional primary input checked: Blanc--Stampfli, Automorphisms of the plane
preserving a curve, arXiv:1304.2549v2, Theorems 1 and 2.
Theorem 1 says the plane stabilizer of a reduced curve is algebraic unless
the curve is equivalent to a fence (parallel lines). Over C, Theorem 2 says
an irreducible curve with positive-dimensional plane stabilizer is, up to
polynomial equivalence, a line, a monomial cusp, or a curve isomorphic to G_m.
For a monomial cusp the entire plane stabilizer is the positive-weight G_m.
https://arxiv.org/html/1304.2549

**Theorem.** For the actual nonempty D above,

    Aut(A2,D) is finite.                            (3)

Proof. D has no line component, so is not a fence. Its stabilizer G is
algebraic by Theorem 1. Suppose G^0 has positive dimension. The connected
identity component preserves each D_i, since their set is finite. Thus every
D_i has a positive-dimensional plane stabilizer. Its normalization is A1,
not G_m, and it is not a line. Theorem 2 forces every D_i to be a monomial
cusp in suitable coordinates.

Choose one D_1 and a polynomial coordinate change putting it in monomial
form. Its plane stabilizer is a one-dimensional positive-weight torus. Since
G^0 is a connected positive-dimensional subgroup of this torus, it is the
whole torus. Hence the ENTIRE D is invariant under the same positive-weight
action, not merely each component in unrelated coordinates.

This action extends to t=0 and contracts D onto the origin. Every component
contains that origin because it is closed and invariant. Using real
0<=t<=1 gives an explicit contraction of D as a topological space. This
contradicts (C1). Thus G^0 is zero-dimensional; an algebraic group of finite
type with dimension zero has finitely many points. This proves (3).

This argument uses classical curve-stabilizer theorems rather than assuming
that some local Euler vector field extends to a global action. A direct lift
of a weighted action through the finite cover is unnecessary for (3) once
these inputs are available; do not staff redundant weighted-cone exclusions.

## 5. What finite stabilizer rules out and what it leaves untouched

Any proposed reconstruction whose ENTIRE nonproper divisor is invariant
under a nontrivial algebraic Ga or G_m action fails (3). A continuous
symmetry of a local branch, of only a leading term, or of only one component
is not a global stabilizer and is not excluded. A finite cyclic symmetry can
survive; (3) must not be used to discard it.

Equivalently, a nonzero locally nilpotent target derivation preserving the
radical ideal of D would integrate to Ga and contradict (3). A nonzero
locally finite semisimple algebraic G_m derivation would do the same. An
arbitrary logarithmic polynomial vector field need be neither, so merely
finding one supplies no contradiction. Producing an actual algebraic action
from Keller-specific data remains a new, unproved potential mechanism.

The group is a stabilizer of the target curve, not the deck group of L/K,
and not the group of local sheet permutations. These must remain separate.

## 6. New source-faithful discovery target

Pick a shortest cycle in the ACTUAL G_D, retaining all original normalization
parameters at its vertices. At each point on it attach:

    analytic branch germs and their intersection numbers;
    local monodromy orbits in the actual finite normalization;
    retained/missing prime labels and trace ideals;
    paths between marked points on each normalization;
    the actual braid-at-infinity relations.

The target is to prove an incompatibility for this combined object. Equation
(2) now supplies existence of a cycle, but does not prove that any meridian
transport around it changes a retained sheet, or that a local branch-cycle
product is a loop in the source. Both directions must be justified.

For an ordinary node, companion packet 02 provides a cyclic compatible local
normal form (pending review). It therefore narrows the local input rather
than supplies a contradiction. A successful proof must constrain how these
compatible factors are identified globally around the cycle.

## 7. Luna tasks; distinguish imports from candidates

CG-1 IMPORT: verify the exact source adapters for (C1)--(C4); merge these
statements into the literature ledger only if absent, recording the journal
2003/preprint2004 distinction. Do not claim them as original results.
CG-2 REVIEW: reconstruct (1)--(2), including disconnected D, multiple edges,
unibranch normalization homeomorphisms and all finite singular points.
CG-3 REVIEW: check (3) against the full Blanc--Stampfli classification. It is
a new application in this packet, not a claim of priority.
CG-4 CAS: from supplied exact parametrizations, compute ALL normalization
collisions and branch labels, not just real ones, then certify one graph
cycle. A truncated/partial graph cannot prove acyclicity.
CG-5 DISCOVER: try a degree-uniform transport or section-algebra obstruction
on that cycle. Keep finite symmetry and the separate-cyclic controls.
CG-6 SCREEN: before symmetric reconstruction, check whether the proposed
symmetry preserves the full target D. If yes and positive-dimensional, stop;
if only a local/leading symmetry, record that it has no such consequence.

No finite-cycle incompatibility, common globally retained sheet, polynomial
realization or unrestricted JC2 has been proved by this packet. The new
uniform filters and their import adapters require fresh review.
