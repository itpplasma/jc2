# Marked recovery trees, the disagreement core, and four blocks

21 September 2026. **AUTHOR-PROOF; independent review pending.**
This is a representation-level extension of C/211 section 6, not a claimed
geometric production theorem. Dependency checkpoint:
`686d4f84e36af089cf7a2d71f748d5fbd4e95f26`.

## 1. Rooted recovery-tree theorem

Let T be a finite tree with at least two vertices, properly coloured by
0,1. Fix a root z. Require leaves of BOTH colours. On a finite set Omega
let s_0,s_1 and q_v be permutations, and set

\[
 r_v=s_{\epsilon(v)},\qquad c_v=q_v^{-1}r_v.
\]

Assume the following literal permutation facts.

**Node pairs.** For every v, r_v and c_v are conjugate and have disjoint
moved supports.

**Leaves.** For every leaf l with neighbour v, for some eta_l in {+1,-1},

\[
 c_v=q_l^{-\eta_l}r_v q_l^{\eta_l}.                      \tag{1}
\]

**Recovery.** At every nonroot, nonleaf vertex v, with parent p(v) and
children Ch(v),

\[
 q_{p(v)}\in\langle s_0,s_1,q_v,q_w:w\in\mathrm{Ch}(v)\rangle. \tag{2}
\]

No formula at the root is required. Branch vertices of any degree are
allowed. Membership is a statement in the actual permutation image; an
exact word identity in the marked group suffices. An unbased incidence tree
does not establish (1) or (2).

**Theorem.** Put H=<s_0,s_1,q_v>. Either all the displayed permutations are
identity, or there is a common carrier D and an integer m>=1 with:

\[
\operatorname{Supp}(q_v)=D\quad\hbox{for every v},\qquad
|D|=4m,\qquad |\operatorname{Supp}(s_0)|=|\operatorname{Supp}(s_1)|=2m. \tag{3}
\]

All generators fix Omega minus D. On D there is a canonical four-region
partition, each region of size m, on which H induces the full symmetric
group S_4. If H is transitive on Omega and |Omega|>1, then D=Omega.
In that case |Omega| is divisible by four and

\[
 |\operatorname{Fix}(s_0)|+|\operatorname{Fix}(s_1)|=|\Omega|.       \tag{4}
\]

The last conclusion is the C/211 support bound, now for arbitrary rooted
recovery trees rather than only spiders. The four-region conclusion is an
additional constraint.

### Proof: sizes and recovery

Set u_i=|Supp(s_i)|. Disjoint conjugate node factors give

\[
 q_v=r_v c_v^{-1},\qquad |\operatorname{Supp}(q_v)|=2u_{\epsilon(v)}.
\]

For a leaf l of colour i, (1) makes two disjoint translates of
Supp(s_(1-i)) lie in Supp(q_l). Therefore u_(1-i)<=u_i. Leaves of both
colours give u_0=u_1=:u. Every q_v has support size 2u.

A leaf carrier D_l contains both base supports. Equation (1) expresses its
neighbour q_v in <s_0,s_1,q_l>, so Supp(q_v) is contained in D_l. Equal
cardinality makes these carriers equal.

Now process the rooted tree from its leaves towards z. At a nonleaf v,
each processed child subtree has already synchronized its carrier with
Supp(q_v). Thus every child q and both base permutations are supported in
D_v=Supp(q_v). Recovery (2) puts q_parent in a group supported in D_v.
Its support also has size 2u, so it has the same carrier. Induction gives
one carrier D on the whole tree. This argument works for root degree one
and for the two-vertex base case as well. If u=0 all generators are identity.

The same induction on GROUP MEMBERSHIP, not just supports, proves

\[
 H=\langle s_0,s_1,q_l:l\text{ a leaf}\rangle.             \tag{5}
\]

For example, after all child subtrees have been processed, q_v itself is
already recovered through any one child, and (2) recovers its parent.

### Proof: four regions

Write A=Supp(s_0), B=Supp(s_1). A colour-0 leaf permutation preserves A,
because it is a disjoint product with first factor s_0. The equality case
in the leaf inequality says it exchanges B and D minus B. A colour-1 leaf
similarly preserves B and exchanges A with D minus A.

Consequently the four sets

\[
 I=A\cap B,\quad J=A\setminus B,\quad K=B\setminus A,
 \quad L=D\setminus(A\cup B)                            \tag{6}
\]

have equal cardinality m. On these regions s_0 acts as (I J), s_1 as
(I K); a colour-0 leaf acts as (I J)(K L), and a colour-1 leaf as
(I K)(J L). Equation (5) shows the entire group preserves the partition.
The displayed permutations generate S_4, since they include (I J), (I K)
and, by multiplication, (K L). This proves (3). If H is transitive and
nontrivial, its common nonempty carrier must be all of Omega, giving (4).

Each nontrivial cycle of either base permutation has even length, since it
alternates between its two moved regions. This is not an involution claim.

## 2. General graph: a certified disagreement core

Let Gamma instead be a finite connected simple bipartite graph, again with
leaves of both colours and the same node and leaf hypotheses. Declare a set
E of nonleaf vertices protected: their branching recurrences are not yet
known. At each unprotected nonleaf v require, for every neighbour w that
will be used by the certificate,

\[
 q_w\in\langle s_0,s_1,q_v,q_z:z\in N(v)\setminus\{w\}\rangle. \tag{7}
\]

Begin with every edge uncertified. Repeatedly select an unprotected vertex
with exactly one remaining uncertified edge, and certify/delete that edge.
At an original leaf use (1). At any other selected vertex, its already
certified neighbours have the same carrier as it. At least one such
neighbour exists, so this carrier contains BOTH base supports. Formula (7)
then forces the remaining neighbour into the same carrier.

Thus every deleted edge joins equal carriers. Any true carrier-disagreement
edge must lie in the final protected relative two-core. This is a finite
certificate on the marked graph, independent of mu.

In particular, a tree with at most one protected vertex has empty core:
a nonempty finite forest has at least two degree-one vertices, and at least
one is unprotected. This recovers the rooted theorem. Cycles, or paths
between two protected branch vertices, are the exact limitations of this
pruning argument, not a new unbounded permutation search.

The test script verifies pruning on every labelled tree through six vertices
and every choice of its protected root. These are regression tests; the
forest proof above is the all-size argument.

## 3. Why the conditions cannot be silently weakened

Use five sheets, s_0=(12), s_1=(23), and write

\[
 a_4=(12)(34),\ b_4=(14)(23),\quad
 a_5=(12)(35),\ b_5=(15)(23).
\]

A double-star tree has two adjacent centres labelled a_4 (colour 0) and
b_5 (colour 1). Attach two b_4 leaves to the first and two a_5 leaves to
the second. All node and leaf hypotheses hold, the full action is transitive,
and the leaves have both colours. Protecting BOTH centres leaves their
bridge as the relative core. The fixed-point sum is six, not five.
The missing recovery across that bridge is genuine: generators supported
on {1,2,3,4} cannot recover a permutation moving sheet 5.

For a cyclic control, take the alternating four-cycle labelled
(a_4,b_5,a_4,b_5), attach one b_4 leaf to its first vertex and one a_5 leaf
to its second. Every local recovery membership (7) holds: an opposite-carrier
neighbour has an identical second neighbour already in the generating list;
a same-carrier neighbour is supplied by a leaf commutator. The action is
transitive and has fixed-point sum six. The four-cycle survives pruning.
These are finite-action controls, not Keller maps or C4 certificates.

The mixed-leaf condition also matters. On six sheets take s_1=(123),
c_1=(456), q_1=s_1 c_1^{-1}, s_0=(14), c_0=q_1^{-1}s_0q_1, and
q_0=s_0c_0^{-1}. A star with centre q_0 and only q_1 leaves is transitive
and satisfies its node and leaf identities, but its base support sizes are
2 and 3. The included script checks this directly.

## 4. A broader ORIGINAL-source Euler consumer

For an actual plane Keller source with COMPLETE nonproper divisor
D_1 union ... union D_k, assume the C31/C126 interface and A1 normalization
of every component. Let mu be its cover degree, d_i its actual retained
generic degree, and m_i=mu-d_i. At a finite singular point p, with
b_(i,p) analytic branches of component i and b_p total branches, C31 and
C126 give

\[
 n_p\le\sum_i b_{i,p}d_i-(b_p-1)\mu.                    \tag{8}
\]

This uses the whole local-group fixed condition only as an inequality; a
missing point with retained sheets is not mistaken for an actual source
point. Summing the stratified Euler formula and using the target
normalizations yields

\[
            1=\chi(X)\le\mu-\sum_i m_i.                 \tag{9}
\]

Indeed chi(D_i^o)=1-sum_p b_(i,p) and
chi(A2 minus D)=1-k+sum_p(b_p-1), and all point terms cancel after inserting
(8). No ordinary-singularity or disjointness assumption enters this bound.
For a genuine based component meridian s_i, its moved sheets are missing,
so |Supp(s_i)|<=m_i.

If TWO DISTINCT component meridians s_0,s_1 satisfy the recovery-tree theorem
with a jointly transitive generating image on the ORIGINAL mu sheets, then

\[
 \sum_i m_i\ge |\operatorname{Supp}(s_0)|+
 |\operatorname{Supp}(s_1)|=\mu,
\]

contradicting (9). This consumer permits further components and arbitrary
finite branch types, provided the stated marked tree really generates a
transitive image. It does not count two conjugate meridians of the SAME
irreducible component twice. It does not descend Euler to the four blocks.

This reproduces a consequence of the contemporaneous T123 defect ledger
without importing its new author packet as independently reviewed. The
short inequality is derived explicitly from the fixed-set and branch
separation interfaces here.

Suggested evidence IDs:
`C_20260921_MARKED_RECOVERY_TREE_FOUR_BLOCKS` and
`C_20260921_MARKED_DISAGREEMENT_CORE`.
Both AUTHOR-PROOF, fresh review pending, novelty unresolved.
