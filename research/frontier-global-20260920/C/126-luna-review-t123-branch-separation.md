# Independent Luna audit: T123 local branch separation

VERDICT: PASS, scoped to §§1--3 of the frozen packet and to the boundary
interface explicitly assumed there.

## Frozen input and scope

I reviewed the file with git show at commit
10fc6f8f97d249b4b4d963f301324b083f9bb7ec (parent
0a13697c27291b4c385f39328620e775f66d5ed9).

Source:
research/frontier-parallel-20260921/T123/higher-singularities/01-local-branch-budget.md

The source blob is
530f68f71cbaf8902cebf24e28e4a7d382caebce; its SHA-256 is
2a871f323347a6389a026b7ae11ee23964342f169a0ed5a40394cc0d89a15a87.

I audited only §§1--3 (lines 11--104): the full-SNC boundary reduction,
infinity support and attachment, finite missing-branch separation, and the
local orbit/retained-label assertion (L). I did not use the downstream mixed
boundary packet or audit §§4--7. I do not rely on the Borisov citation as an
external premise; the checks below are self-contained standard arguments.

## First bad bridge

There is no invalid bridge in the stated scope. Two compressed steps need to
be made explicit in any formal use:

1. The boundary-to-tree statement is a consequence of plumbing
   van Kampen, followed by the homology of an SNC curve.
2. Local monodromy orbits are indexed by the points of the normal local
   cover, after shrinking the ball. The justification is given below.

Neither step requires an ordinary-singularity, coprime-degree, product, or
marked-product hypothesis.

## Boundary homology forces a rational tree

Let N(E) be a sufficiently small plumbing neighborhood of the full SNC
divisor E. It retracts onto E. The boundary inclusion Z -> N(E) is
pi_1-surjective: a plumbing is obtained from disk bundles over the
components by plumbing along crossing tori, and the base loops and
dual-graph loops have boundary representatives. Equivalently, van Kampen
on the plumbing gives the quotient described in §2 after killing crossing
torus factors.

Thus H_1(Z; Q) surjects onto H_1(E; Q). Connectedness of Z also forces E to
be connected (disjoint divisor components have disjoint sufficiently small
plumbing boundaries). For a connected SNC curve,

  H_1(E; Q) = (direct sum over components C of H_1(C; Q))
              plus H_1(dual graph of E; Q).

This follows directly from the normalization/intersection exact sequence;
parallel intersection points are separate graph edges. Hence the assumed
vanishing gives genus zero for every component and a tree dual graph,
including the assertion that there are no parallel edges.

## Infinity support and the one-attachment claim

Let phi:S -> P^2 be the resolved composition and A = phi^*(L_infinity).
Since phi is generically finite, A is nef and big: A^2 > 0. Its support is
contained in E because the affine normalization over C^2 is Y, so the
complement of Y in its P^2-normalization lies over L_infinity.

The connected-support argument in §2 is valid. If A = A_1 + A_2 has two
nonempty disjoint effective support pieces, then A_1.A_2 = 0 and nefness
gives A_i^2 = A.A_i >= 0. If one square is zero, that nonzero effective
class is in the negative-definite orthogonal complement of the big nef class
A, which is impossible (an effective nonzero divisor is not numerically
zero). If both squares are positive, the two orthogonal classes contradict
the Hodge index theorem, which permits only one positive direction.
Partitioning any disconnected support into two pieces gives a contradiction.
Therefore supp(A) is connected, and inside the tree E it is the connected
subtree E_infinity.

For a missing prime M_j, let C_j be its smooth projective strict transform.
The finite map sends M_j nontrivially to a component of D, so projection
formula gives

  A.C_j = degree(C_j -> closure(D_i))
          times (L_infinity . closure(D_i)) > 0.

Consequently C_j meets E_infinity. It is not itself an infinity component,
and a vertex outside a connected subtree of a tree has at most one edge into
that subtree. The full SNC condition counts distinct intersection points as
distinct edges. Thus C_j has exactly one infinity attachment. Since all
components of E are rational, C_j is P^1; removing its one point over
infinity gives the affine normalization of M_j as A^1. Intersections with
other curves over finite points are not deleted from this affine
normalization.

## Separation of finite missing branches

Suppose two missing analytic branches meet over a finite y in Y. Resolve the
pair over y. Proper birational fibers over the normal surface Y are
connected, and every curve in the fiber is in E because y lies on M.

If the branches belong to the same M_j, their two distinct points on the
normalization C_j are joined through the connected exceptional fiber. This
is a cycle in the dual graph. If they belong to distinct M_i and M_j, the
fiber gives a finite path between C_i and C_j; their unique paths to the
connected infinity subtree give a second path. Either case contradicts that
the full dual graph is a tree. The same argument covers a direct transverse
intersection; resolving or blowing up a boundary point only subdivides an
edge or adds a boundary leaf and does not change the complement X.

Therefore distinct missing primes do not meet at finite points, and every
missing prime is analytically unibranch at each finite point. This conclusion
does not assert that M_j is smooth, nor does it select a disc cap or a
filling slope.

## Local orbit and retained-label check

Fix p in D and take a sufficiently small ball B with analytic branches
beta_1,...,beta_b of D at p, together with the actual connector paths used
to identify the fiber with Omega. The local group L_p acts on Omega.

The assertion that its orbits are indexed by points y over p is justified as
follows. Finiteness lets B be shrunk so that the preimage of B is a disjoint
union of neighborhoods of the finitely many points y in the fiber over p.
For a normal irreducible local surface germ at y, deleting the proper
preimage divisor of D leaves a nonempty open subset of an irreducible space,
hence a connected space. Thus each such germ gives exactly one connected
component of the etale cover over B minus D, and hence one L_p-orbit.

Let R_j be the actual retained-sheet set for beta_j in this transported
local frame. Its cardinality is the stated generic retained degree d_i(j);
this is the branch-test definition, not a ramification-passport substitution.

If y is in X, pi|X is etale, so its orbit is a singleton and every branch
test retains that sheet. If y is missing, the preceding separation result
leaves exactly one missing analytic source branch through y. Its image is
one target branch, say beta_j(y). Any source prime in this same local germ
over beta_l with l != j(y) is retained, hence has codimension-one
ramification index one. The corresponding local meridian is therefore
trivial on the whole orbit (equivalently, the cover extends across that
branch in the normal local germ). Consequently

  R_l intersect O_y = O_y       for every l != j(y).                 (L)

Retained and missing primes over the same target branch may still meet at y,
so r_y = |R_j(y) intersect O_y| may be positive. This is exactly the
possibility retained by the packet and should not be set to zero.

From (L), the complements of the R_j are pairwise disjoint. Therefore the
inclusion-exclusion identity in §3 follows with no hidden genericity:

  |intersection_j R_j|
    = sum_j |R_j| - (b-1) mu
    = sum_j d_i(j) - (b-1) mu.

Likewise, normal closures of meridians of all nonexceptional beta_l act
trivially on O_y: O_y is L_p-invariant, so conjugating a pointwise-trivial
meridian remains pointwise trivial. Thus at most one N_j can move any
orbit, and the moving supports are pairwise disjoint. This is a statement
about distinct analytic target branches; transverse-slice loops belonging to
one singular branch must not be relabelled as new branches.

## Scope condition

PASS is conditional on retaining the exact hypotheses in §1: normal finite
Y, smooth X with pi|X etale, no isolated omitted points, the full SNC
inverse image boundary, connected Z, and H_1(Z;Q)=0. If a later consumer
drops any of these, especially full-SNC resolution or the no-isolated-points
condition, the tree and (L) conclusions must be reopened. No repo files were
edited by this audit.
