# Parity-spectral reduction: only even A, E6 and E8 components

2026-09-21. AUTHOR-PROOF; independent review pending. Unrestricted JC2 OPEN.
Authoring route: ChatGPT research session, not a Luna review.
Source pin: f1a3c8d2270e2b841ed841813d9f0d58e1882228.

## Contract and non-overlap

This is a complementary algebraic/topological consumer for PLAN item 3 and
C/211--212. It does not take over the active E6 marking producer, Fable's
geometry enumeration, or Codex's source connectedness/infinity work. The
uniform result below is independent of all three. It tells those producers
exactly what would turn their output into a finite TEMPLATE reduction.

CLAIM: an odd intersection determinant and geometric spectral radius at most
two force every connected intersection component to be A_(2k), E6 or E8.
INPUTS: a finite nonnegative integral matrix, not a hypothetical Keller map.
FIRST SOURCE GAP: obtain the spectral bound for the GEOMETRIC intersection
matrix, and odd determinant, on the SAME actual pair of vanishing systems.
OUTPUT: an all-size theorem, including the critical spectral-radius-two cases.
REVIEW: none yet. A finite checker will be a separate regression artifact,
not the proof or an independent review.

## 1. Exact theorem

Let C be an n by n matrix with nonnegative integral entries, n >= 1, and set

    A(C) = [ 0  C ; C^t  0 ].

View A(C) as the adjacency matrix of the bipartite multigraph Gamma with
n vertices of each colour. Multiple edges are counted by C_ij. Suppose

    det(C) is odd,                    rho(A(C)) <= 2.       (1)

Then every connected component of Gamma is precisely one of

    A_(2k), k >= 1;       E6, arms (1,2,2);       E8, arms (1,2,4).   (2)

Arm lengths count edges from the unique trivalent centre. In particular
Gamma is a forest, has no multiple edge, and rho(A(C)) < 2. Every component
has equally many vertices of each colour. Conversely any disjoint union of
these graphs satisfies (1), with det(C) = +1 or -1 after ordering the two
colour classes.

This is a finite list of COMPONENT families, not a bound on n or on the
number of components. In particular it does NOT yet say Gamma is one spider.

### Proof

Odd determinant means C is invertible over F_2. Separate rows and columns
by connected components. Each resulting component block must be square and
invertible over F_2: otherwise the block map between the corresponding two
coordinate subspaces has a kernel or a cokernel. Isolated vertices are also
impossible. We can consequently work with one connected component.

We use the elementary strict spectral monotonicity of connected nonnegative
symmetric adjacency matrices: a proper subgraph of a connected graph has
strictly smaller spectral radius. One proof extends a nonnegative Perron
vector by zero and uses the Rayleigh quotient; equality would require that
vector to be a Perron eigenvector of the connected larger graph, hence
strictly positive, and would also force every added edge to contribute zero.
These conditions are incompatible with a proper extension. Deleting edges
without deleting vertices is handled by the same argument.

If an edge has multiplicity at least two, the double-edge subgraph already
has spectral radius two, with eigenvector (1,1). By strict monotonicity our
component must be exactly that double edge. Its block [2] is zero mod two,
contradiction. Thus Gamma is simple.

If Gamma contains a cycle, bipartiteness makes it even. A cycle has spectral
radius two with constant eigenvector, so the component must be precisely
that cycle. Every row of its biadjacency matrix then has two ones. Over F_2
this matrix kills the all-ones vector, contradiction. Therefore Gamma is a
tree.

A vertex of degree at least four gives a K_(1,4) subgraph, whose spectral
radius is two (take value 2 at its centre and 1 at its leaves). Equality
forces the whole component to be this star; its colour classes are unequal
and its block cannot be invertible. Thus all degrees are at most three.

If there are at least two trivalent vertices, choose two with no trivalent
vertex in the interior of their connecting path. Retain that path and two
additional one-edge arms at EACH endpoint. This double-fork subgraph has
spectral radius two: put value 2 along the path and value 1 at the four new
leaves. Equality forces the whole component to be this double fork. The
two leaves at either fork have identical neighbours, so the corresponding
rows or columns of its block agree over F_2. Again it is singular.

A component with no trivalent vertex is a path. Balanced colour classes
force an even number of vertices, giving A_(2k).

It remains to consider a three-arm spider with lengths 1 <= a <= b <= c.
For a path arm of length a, the tridiagonal matrix with diagonal 2 and
adjacent entries -1 is positive definite, and its inverse at the endpoint
next to the centre equals a/(a+1). This follows, for example, by solving
2x_j-x_(j-1)-x_(j+1)=0 with the two endpoint conditions, or from determinants
D_a=a+1, D_(a-1)=a. Eliminate the three arm blocks from 2I-A(C). Its central
Schur complement is

    2 - a/(a+1) - b/(b+1) - c/(c+1)
      = 1/(a+1) + 1/(b+1) + 1/(c+1) - 1.                 (3)

The hypothesis rho <= 2 says 2I-A(C) is positive semidefinite, so (3) >= 0.
This elementary inequality has the following complete possibilities:

* a >= 3: impossible, since the sum is at most 3/4.
* a = 2: necessarily a=b=c=2; the graph has seven vertices, so is unbalanced.
* a = 1, b = 1: any c; the two length-one leaves give duplicate rows/columns.
* a = 1, b = 2: 2 <= c <= 5. Values c=3 and c=5 give seven and nine vertices.
  Values c=2 and c=4 give exactly E6 and E8.
* a = 1, b = 3: necessarily c=3. This eight-vertex graph has colour classes
  of sizes three and five, so is unbalanced.
* a = 1, b >= 4: impossible, since the sum is at most 1/2+1/5+1/5.

This proves the asserted list, including exclusion of every equality case
rho=2. Conversely paths A_(2k) have rho<2. Formula (3) is strictly positive
for E6 and E8. Each of these three graph types has a unique perfect matching,
as successive removal of a leaf and its matched neighbour verifies. The
biadjacency determinant has therefore exactly one nonzero term, equal to
+1 or -1. The same is true componentwise. QED.

## 2. Surface input, with the sign issue kept explicit

Let Sigma be a compact oriented genus-g surface with ONE boundary component.
Let a_1,...,a_g and b_1,...,b_g be disjoint essential curves within each list,
put in simultaneous minimal position between the two lists. Define

    C_ij = i(a_i,b_j),       M_ij = [a_i] dot [b_j].

Geometric crossings and their signed sum satisfy C_ij = M_ij mod 2. If the
2g homology classes form a basis of H_1(Sigma; F_2), their intersection matrix

    [ 0  M ; -M^t  0 ]

is invertible over F_2, because the surface intersection form is nonsingular.
Hence det(C) is odd. Thus a bound rho(A(C)) <= 2 gives (2). A Z-basis is more
than is required; an F_2-basis suffices.

The required spectral bound concerns C, NOT M. Replacing geometric crossings
by signed intersections may erase bigons or essential pairs of opposite
signs; knowing the action on H_1 does not by itself bound the geometric
intersection spectrum. In particular homological quasi-unipotence is not an
allowed substitute for a zero-entropy mapping-class theorem.

For a pair A union B FILLING Sigma (equivalently the once-punctured surface
after replacing the boundary by a puncture), Thurston's two-multitwist
construction gives derivative matrices

    D(T_A)=[1 lambda;0 1],     D(T_B)=[1 0;-lambda 1],
    lambda=rho(A(C)).

The product has trace 2-lambda^2. If lambda>2 it is hyperbolic and T_A T_B
is pseudo-Anosov. Consequently a genuine assertion that this mapping class
has zero entropy supplies the spectral bound. The nonfilling situation
requires a separately justified restriction to its filled supporting
subsurfaces; this packet does not infer such a restriction from homology.

## 3. Exact boundaries and controls for the current project

C=I_2 passes BOTH hypotheses (1), but its graph is A2 disjoint-union A2.
Therefore neither odd determinant nor the spectral bound forces connectedness.
This matches the role of C/211 section 5: disconnected handle systems can
pass the weaker source-Euler and node-support tests. Their failure of C4
must not be silently omitted when comparing them to a Keller source.

The critical four-cycle has C=[1 1;1 1], det=0. A signed crossing matrix
[1 1;1 -1] has determinant -2, not odd; permitting arbitrary nonsingular
rational pairings would wrongly keep it. The double-edge matrix [2] is
another nonsingular-rational but invalid integral-parity control.

Even once (2) is established, the exact node meridians, based leaf identities,
arm recurrences and generating image in C/211 section 6 remain separate
requirements. An abstract ADE diagram is NOT a marked source producer.
For A2 there is no interior-centre convention as in the written spider
statement; use the two-vertex direct leaf argument or the separately stated
base case, not an unstated extension of C/212.

## 4. Literature and integration handoff

The spectral ADE classification is CLASSICAL-IMPORTED / independently
rederived above. The parity filter and this exact source-facing formulation
have NOVELTY-UNRESOLVED status; no priority claim is made.

Primary source read: C. J. Leininger, On groups generated by two positive
multi-twists: Teichmuller curves and Lehmer's number, Geometry & Topology 8
(2004), 1301--1359, DOI 10.2140/gt.2004.8.1301, arXiv:math/0304163v3.
https://arxiv.org/pdf/math/0304163
Theorem 3.1 (p.1314), Theorems 4.2--4.3 (pp.1317--1318), section 5.1 matrices
(p.1321), Proposition 5.1 (p.1322). These pages were read in the primary
PDF; pp.1314,1318,1321,1322 were also inspected as screenshots. The surface
adapter uses the FILLING hypothesis, not the paper's nonfreeness theorem
alone. No assertion about polynomial infinity is imported from this paper.

Suggested canonical graph node on independent intake:
C_20260921_PARITY_SPECTRAL_TEMPLATE_REDUCTION, status AUTHOR-PROOF,
with separate OPEN actual-source basis, geometric-spectrum, connectedness,
and marked-production ancestors. The graph result itself has no Keller
hypothesis and no dependency on C/211's unreviewed sections 3--5.

The existing owners should test whether their actual polynomial-pencil
geometry produces these inputs. Do not expand enumeration to test the
all-size graph classification; its proof is above. Universal JC2, universal
nodal-pair exclusion, and classification of the other two major geometric
sectors are NOT claimed by this checkpoint.
