# Exact Nielsen words: even valence and the disconnected-template bridge

21 September 2026. **AUTHOR-PROOF; independent review required.**
This uses stronger WORD hypotheses than the membership hypothesis reviewed
in C/212. The latter review must not be cited as a review of this result.

## 1. Strong word contract

Use the node and leaf data of the rooted recovery-tree theorem in packet 02.
At every nonroot, nonleaf v require an exact based relation

\[
 s_{1-\epsilon(v)}q_v s_{1-\epsilon(v)}^{-1}=W_v,          \tag{1}
\]

where W_v is a word in q_v and its neighbours only, the parent letter occurs
exactly once with exponent +1 or -1, and the exponent sum of EACH neighbour
and of q_v in W_v is odd. There are no base-meridian letters hidden in W_v.
The usual ordered-neighbour Nielsen relation, with each neighbour inserted
once on one side or the other of q_v, is a sufficient example.

For the C/211 degree-two arm the displayed relation is exactly

\[
 r q_v r^{-1}=q_{\rm child}\,q_v\,q_{\rm parent}^{-1}.    \tag{2}
\]

These hypotheses imply the recovery membership in packet 02 by solving
for the single parent occurrence. They are NOT consequences of membership
alone. No relation at the root is required.

## 2. Even-valence obstruction

**Theorem.** Under this contract, if any nonroot, nonleaf vertex has even
valence, both base permutations are identity (and hence all q_v are identity).
No joint transitivity hypothesis is needed for this assertion.

### Proof

Suppose the base supports are nonempty. Packet 02 gives a common carrier D
and a four-region action on I,J,K,L. On this quotient the base permutations
are the transpositions

\[
 s_0=(I J),\qquad s_1=(I K),
\]

and the two types of leaf permutations are

\[
 Q_0=(I J)(K L),\qquad Q_1=(I K)(J L).                   \tag{3}
\]

Every q_v preserves the four-region partition. We next prove that its
induced four-region permutation is even. Leaves are even by (3). The leaf
identity expresses the neighbour q as a commutator-type word in the leaf q
and a base permutation, so its sign is +1. At a nonleaf v, taking signs in
(1) cancels the odd occurrence count of q_v against the left side and gives

\[
 \operatorname{sgn}(q_{\rm parent})
       =\prod_{w\in\mathrm{Ch}(v)}\operatorname{sgn}(q_w). \tag{4}
\]

Induction towards the root proves that every q_v is even on the four blocks.
This concerns the BLOCK sign, not the sign of a permutation on all sheets.

The node-pair factorization makes q_v preserve its own base support and
agree with s_epsilon(v) there. The only even four-block permutation with
this property is Q_epsilon(v). Consequently

\[
                  q_v\mapsto Q_{\epsilon(v)}            \tag{5}
\]

for every vertex. These two double transpositions commute and have order two.
Under (5), the right side of (1) is

\[
             Q_{\epsilon(v)} Q_{1-\epsilon(v)}^{\deg(v)}.
\]

Conjugation by the opposite-colour base transposition sends
Q_epsilon(v) to Q_epsilon(v) Q_(1-epsilon(v)). Equality is therefore possible
only when deg(v) is odd. An even-valence vertex contradicts the assumed
nonempty supports. If the base supports are empty, the node-pair cardinality
identity makes every q_v identity. QED.

Signs of neighbour insertions do not matter in this last four-block check.
Fibre-word conjugators also disappear AFTER (5), because their image lies
in the abelian Klein four group. This observation does not waive the earlier
parent-recovery contract: a producer with extra conjugators must first prove
that recovery and the block-sign induction remain valid. Meridional
conjugators need not disappear; they cannot be omitted from the contract.

## 3. Consequences for the current templates

Every A_(2k) path with k>=2, E6 spider, and E8 spider has at least two
valence-two vertices. At least one is not the chosen root. Thus any of
these shapes carrying the exact common-frame word contract forces s_0=s_1=1
in the entire sheet representation. This is stronger than merely obtaining
a support bound on one transitive action. It does not require that this one
component generate all the sheets.

A more general formulation uses perfect matching. A tree with a perfect
matching has even order. If all nonroot degrees were odd, the handshaking
lemma would make the root degree odd too. A tree of order greater than two
with no degree-two vertex has two leaves adjacent to the same vertex:
look at the next-to-end vertex of a longest path. Such a tree cannot have a
perfect matching. Therefore every perfect-matching tree of order greater
than two has an even-valence vertex other than any chosen root. The theorem
excludes its nontrivial marked word action as well.

This is NOT a claim about an unbased intersection graph. Actual markings and
full relations are the hypotheses, and they may fail for a proposed model.
In particular the four-sheet constant-colour model satisfies the WEAK
membership conditions on A4 but fails its full degree-two Nielsen relation.
It is a sharp warning against replacing (1) by membership in this argument.

## 4. Composition with the new parity-spectral packet

The concurrent packet

`../parity-spectral/01-parity-spectral-template-theorem.md`

(blob `3ca3900eba22f606d4dc28c375ebd0de35aec4f3` at
`686d4f84e36af089cf7a2d71f748d5fbd4e95f26`) gives, from its exact odd-determinant
and geometric-spectrum hypotheses, a disjoint union of A_(2k), E6 and E8
components. On the refreshed main at
`5f25c103426b152dc73585b400e6a7fc43d34eab`, C/222 independently PASSES
its graph theorem and mod-two surface input. That review has blob
`3b1951857af47e4b6fc9132303c6ba068700a57d`. It does not review the present
packet, or supply the geometric spectrum or marked-source hypotheses.

There is now a conditional alternative to proving that this graph is
connected:

1. If any component is larger than A2 and has the present literal node/word
   marking, section 3 forces both component meridians to act trivially.
   When these are the only two target components, they normally generate
   the complement group, so a nontrivial connected cover is impossible.
2. If every component is A2, establish the exact split-handle presentation
   G_N and its marked positive node pairs. Packet 01 then contradicts C4
   in ALL finite degrees, for EVERY number N of components.

Thus connectedness need not be an additional premise of THIS composed
route, provided its stated presentation/marking inputs are actually proved.
This does not establish the geometric spectral bound, actual common frames,
absence of other atypical values, or general JC2. The later incoming
`../parity-spectral/05-discriminant-regularity-and-full-monodromy.md`
(blob `f462024fd73044ec44884857bc79d8153c9d086c` on refreshed main
`a1c2a40158a0b4adf3f5825d946ed4ca0516e280`) supplies an AUTHOR candidate
for the full polynomial-pencil monodromy bridge. Its exact classical imports
and new infinity-regularity argument still need independent review; it is
not silently accepted as an input here. If accepted at its stated scope, it
removes one producer obligation but not the geometric spectral bound or the
based word and positive-node marking obligations.

## 5. Topological split adapter: what is easy and what still needs marking

Suppose a genuine fibre is a genus-N oriented surface with one boundary
component, and its two multicurves have intersection graph consisting of N
separate A2 edges: a_i meets b_i once and there are no other intersections.
A small neighbourhood of a_i union b_i is a one-holed torus T_i. The T_i are
disjoint. Removing one such interior one-boundary subsurface leaves the
complement connected; iterating leaves a connected planar surface with N+1
boundary circles. Choose disjoint access arcs through this planar region.

Van Kampen gives a free fibre group on the 2N handle loops. Dehn twists
supported inside the T_i fix the access arcs, so the two multitwist actions
preserve the free factors. With consistent oriented handle generators they
have the usual standard forms appearing in G_N. If the ACTUAL complement
is a fibre bundle over the twice-punctured affine line with these monodromies,
its fundamental-group sequence is a split extension by F_2, since that base
has free fundamental group and pi_2=0. This gives the split presentation,
with no extra cross-handle relators.

This argument does NOT by itself identify the actual positive local node
meridians with (s,a_i s) and (t,b_i^{-1}t), nor does it prove the assumed
fibre-bundle scope for a polynomial pencil. Those two geometric assertions
must still be certified, including orientation and common section choices.
The exact G_N contract of packet 01 remains the authoritative input.

Suggested evidence IDs:
`C_20260921_MARKED_NIELSEN_EVEN_VALENCE` and
`C_20260921_DISCONNECTED_TEMPLATE_C4_COMPOSITION`.
Both AUTHOR-PROOF; geometry ancestors OPEN; novelty unresolved.
