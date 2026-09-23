# The order-four nodal pencil is excluded by OB and the source Euler budget

23 September 2026. AUTHOR-PROOF, pending fresh independent review.
Base: `3b450b37f4eb5cf7e227326eb9d2e531506301ee`.
Owner: R7 order-four pencil worker. No authoritative files changed.

**Theorem O4.** No plane Keller map has ramified nonproper support exactly

    C1: y²=x(x+1)²,
    C2: y²=(x+4/3)(x+1/3)²,

or an affine image of this pair. The degree is arbitrary; arbitrary inactive
nonproper components are allowed at the reviewed purity scope.

The original carrier is the actual finite normalizer containing the original
source A². The decisive plane-specific inputs are OB (disjoint local branch
supports, from disjoint unibranch missing curves) and the source Euler budget.
An abstract transitive degree-four action satisfies every marked group relation
and OB, so OB alone does NOT force either component unramified. That control
fails precisely the Euler budget. No Keller counterexample is constructed.

## 1. Inputs and exact geometry

Use the reviewed OB argument in
`research/coord-20260922/bm1-r7-iii-star-e0-special-deck/review-opus/review.md`,
Section 1; and the general target Euler formula, including arbitrary inactive
components, reconstructed in
`research/coord-20260922/bl1-r7-L-deck-budget-lemma/review-opus/review.md`,
Section 2. These are reused unchanged, not reopened.

Let H=y²−x(x+1)². Direct expansion gives C1={H=0}, C2={H=4/27}.
They are disjoint, not mutually tangent or intersecting. The self-nodes are
(-1,0) and (-1/3,0). Projection to x has exactly four bad fibres:
0 and -4/3 are simple tangencies; -1 and -1/3 are self-nodes. Its polynomial
is monic of degree four in y, so there are no vertical components or omitted
finite critical fibres. The two cubic right sides differ by the nonzero
constant 4/27. Each curve has normalization A¹.

The common-pencil observation is used to rule out spurious mutual contacts.
For explicit transport we use the ordinary x-projection, which gives a shorter
fully marked presentation than choosing generators on the elliptic fibre.
The independent closed-root tracker below supplies a second connector frame.

## 2. Certified marked global presentation

`certified.sage`, run under `timeout 120 sage certified.sage 0`, uses Sage's
sirocco-certified braid monodromy and prints local positive forms and their
conjugators. `certified_c0.g` retains every global relator, every local word,
and the component labels. The four base meridians are A,B,C,D, respectively
on C2,C1,C1,C2. There are two tangent equalities and two node commutators.
For a conjugate of a two-strand full twist, the positive-form reduction
transports the actual local node pair up to a common conjugation and a local
basis change. In the abelian local node group this leaves the two meridians
unchanged up to interchange. Thus OB applies to these marked words.

The C1 tangent gives C=B. After this elimination the C2 node pair is

    (D, D⁻¹B⁻¹ A B D).

Set b=D and c=D⁻¹B⁻¹ A B D. Its node relation is [b,c]=1, and hence
A=B c B⁻¹. Put d=D⁻¹ B D, so B=b d b⁻¹. These substitutions are invertible
Tietze moves using the displayed node relation; b,c,d generate the whole group.
The other local words, freely reduced using [b,c]=1, are:

    C1 node: (d, d⁻¹ b c⁻¹ d b⁻¹ c d),
    C2 tangent:
      v1=d⁻¹ b d,
      v2=d⁻¹ c⁻¹ d⁻¹ b⁻¹ c d c d⁻¹ b c⁻¹ d c d.

The C1 tangent has already become an identity. These reductions are recorded
by `word_reduction.py`; its output is `word-reduction.json`.
Let

    p=b c⁻¹,    e=p d p⁻¹.

The C1 node pair is (d,d⁻¹ e d). Simultaneously conjugating it by d gives
(d,e). Thus its relation is [d,e]=1 and its OB condition is precisely disjoint
supports for d,e. Now set q=d e⁻¹. Since d,e commute, direct multiplication gives

    v2=d⁻¹ b⁻¹ q c q⁻¹ b d.

The tangent equality v1=v2 is therefore equivalent to b=q c q⁻¹.
We obtain the full marked presentation

    P=<b,c,d,e | [b,c]=1, [d,e]=1,
                    e=(b c⁻¹)d(b c⁻¹)⁻¹,
                    b=(d e⁻¹)c(d e⁻¹)⁻¹>.

The C2 node pair is (b,c); the C1 node pair is (d,e), up to the common
conjugations just stated. Every generator is a component meridian. This is a
full presentation, not an extra quotient: all changes above are reversible,
and the four original local braid relations exhaust affine ZvK.

## 3. Independent marked transport

`tracker.py` adapts the independently written closed-root/Hurwitz tracker from
the existing OB review. It does not call sirocco or positive-form conjugation.
Its roots are explicitly ±sqrt(x)(x+1) and ±sqrt(x+4/3)(x+1/3). The base is
0.31−1.73i and ordering is rotated by exp(0.37i). Symmetry can cause two disjoint
adjacent crossings at the same time; the tracker now applies both commuting
Hurwitz moves rather than rejecting that case. This oracle is numerical,
not a second certified topology theorem.

Write its base generators a,b0,c0,d. The local data in `numerical.log` give

    tangent: d=b0 a b0⁻¹,
    tangent: c0=d c0 a⁻¹ b0 a c0⁻¹ d⁻¹,
    nodes: (d,d c0 a c0⁻¹ d⁻¹), (b0,c0).

Using [b0,c0]=1, put e=c0 a c0⁻¹ and p=c0 b0⁻¹. Then e=p d p⁻¹;
the first node pair simultaneously conjugates to (d,e). With [d,e]=1,
the second tangent becomes c0=(d e⁻¹)b0(d e⁻¹)⁻¹.
Relabel b=c0,c=b0. This is exactly P, including both node pairs.
This is an independent derivation of the decisive transport pattern.

## 4. All-degree support lemma

Let P act transitively on a finite set Ω, |Ω|=μ>1, and impose OB:

    supp(b)∩supp(c)=∅,    supp(d)∩supp(e)=∅.

Write B0,C0,D0,E0 for those four supports. Since b,c are disjoint,
supp(p)=B0∪C0. The relation e=p d p⁻¹ maps D0 onto E0. Any point of D0 fixed
by p would belong to both D0 and E0, impossible. Applying the same observation
to p⁻¹ shows

    D0∪E0 ⊆ supp(p)=B0∪C0.

Similarly q=d e⁻¹ has support D0∪E0 and b=q c q⁻¹ maps C0 onto B0.
Their disjointness gives the reverse inclusion. Thus

    B0∪C0=D0∪E0=:S.

Every point outside S is fixed by all four generators. Transitivity and μ>1
force S=Ω. Conjugate permutations have equal support sizes, so

    |supp(b)|=|supp(c)|=μ/2,
    |supp(d)|=|supp(e)|=μ/2.

In particular both node local groups have no fixed sheet, and the sum of the
two generic component meridian support sizes is μ. This is a proof for every
finite degree, without a census bound or assumptions on cycle lengths.

## 5. Actual-source contradiction, including inactive components

For each irreducible component K of the full nonproper support W let
m_K=μ−#F⁻¹(w) generically on K. A moved generic meridian sheet is missing
from the original étale source, so m_C1≥|supp(d)| and m_C2≥|supp(b)|.
Fixed sheets can also be missing; we do not identify fixed with retained.

The reviewed Euler formula says

    μ−1 = Σ_K m_K χ(K^ν) + Σ_w E_w,
    E_w=m_w−Σ_{local branches β at w}m_{K(β)} ≥0.

Every K is a finite image of a missing A¹, hence K^ν=A¹ and χ(K^ν)=1.
Inactive components have nonnegative contributions. The reviewed purity
factorization makes the monodromy on C²\(C1∪C2) transitive and keeps the two
OB conditions valid despite such components. Consequently

    μ−1 ≥ m_C1+m_C2 ≥ |supp(d)|+|supp(b)|=μ,

a contradiction. Equivalently each self-node has no retained preimage and
violates the reviewed pointwise consequence μ−1≥m_w. This proves O4.

## 6. Exact hostile control and checks

In S4 take

    b=(12), c=(34), d=(13), e=(24).

Both node pairs are disjoint; p=(12)(34), q=(13)(24) satisfy the exact
connectors, and the generated action is transitive. This is an exact marked
counterexample to the narrower proposed implication “OB forces a whole
component unramified.” Its support sum is 4 while μ−1=3: it fails the actual
source budget, so it does not defeat O4 or realize a Keller map.

`check.py` independently evaluates EVERY original relator and both local pairs
in both connector frames, and checks transitivity. Certified base-generator
images are (24),(23),(23),(12); numerical base-generator images are
(14),(34),(12),(13). It also exhaustively checks the abstract support lemma
on all S4 assignments after its explicit hypotheses, with 25 assignments
accepted, and detects deliberately broken node/transport controls.
This finite check corroborates the proof, not its all-degree scope.

The independently generated presentations have identical transitive-action
counts through degree four: [all,both active,OB,Euler] is
[1,0,0,0], [3,1,0,0], [7,5,0,0], [30,28,1,0]. These are behavioral checks,
not a proof that the groups are isomorphic. The hand reductions in §§2–3
supply that conclusion. Larger attempted censuses are unnecessary and are
not used. Old bm1 proof.md and o4.g display different relators, so neither
of those transcription variants is used as mathematical input here.

The three-dimensional control in docs/control-normalization.md lacks the
plane missing-curve theorem, these marked plane-curve node pairs, and this
surface Euler budget. It remains noninvertible; no dimension-free argument
has been inferred. C×C* and RK likewise do not satisfy the plane-source inputs.

## 7. Scope and review request

Consumer: precisely the isolated III* order-four point (b,e0)=(-4/3,0),
including its affine images, in R7 and the corresponding row8c support carrier.
No other nodal Δ stratum, additional active curve, or unrestricted JC2 closure
is asserted. The only new decisive inputs are the marked presentation and
support lemma; OB, purity, and Euler are already reviewed dependencies.

Fresh review should reconstruct the certified local-pair transport, both
Tietze reductions, the support inclusions, and the actual-source Euler adapter.
The exact base, source hashes, owned patch and digest are in freeze.json.
