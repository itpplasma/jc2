# Neumann--Norbury: primary scope of Nori/Orevkov complement tests

20 September 2026. **PRIMARY-TEXT REVIEW; reusable premise, no universal
application claimed.** The source inspected is W. D. Neumann and P. Norbury,
*The Orevkov invariant of an affine plane curve*, arXiv:math/0110286v1
(26 October 2001):

- [HTML, v1](https://arxiv.org/html/math/0110286v1)
- [PDF, v1](https://arxiv.org/pdf/math/0110286v1)

The working-tree state was rechecked at `82970ad1f37d995c44eed70a32ecdfbb51b475ec`.
This note does not modify the literature registries, `PLAN.md`, or the graph.

## MODE / RESULT

**REVIEW / reusable verified external premise.** Neumann--Norbury gives a
uniform splice-*tree test at infinity for the following implication:

    reduced polynomially parametrised, one-place components
    + only ordinary affine nodes
    + exact splice-tree inequality on every component
    => abelian full affine complement group.

The test does not require coprime coordinate degrees or `m'=1`. It does
require the actual multi-branch tree, not only the degree pair or a common
infinity point. Their stronger moduli/positive-braid results give an abelian
Orevkov quotient for arbitrary singularities; nodality is exactly what upgrades
that quotient to the full complement group.

## 1. What the paper calls the Orevkov invariant

In §1, Definition 1, with

    G = pi_1(C^2 - Sigma),

they define

    O(Sigma) = G/N,

where `N` is the normal closure in `G` of the images of the local
commutator groups `[G_p,G_p]` at all singular points. Thus `O` is a quotient
of `G`, not a second presentation of `G`. If `O` is abelian, the paper notes
that `O = H_1(C^2-Sigma) = Z^k`, with `k` the number of irreducible
components (§1, Definition 1 and the following remark).

Theorem 1 (§1) says `O` is invariant under local-component-preserving (LCP)
deformations. Corollary 1.1 says that, for a polynomially parametrised curve,
`O` depends only on the link at infinity when the corresponding moduli space
is connected. These are statements about `O`; they do not say that the full
fundamental group is invariant under the deformation.

## 2. Full complement theorem: Nori 2.1 as quoted by NN

Neumann--Norbury §2, Theorem 2.1 (their Nori theorem) states: let `Sigma` and
`D` be curves on a smooth projective surface `X`, meeting transversely, and
let `Sigma` be nodal. If every irreducible component `C` of `Sigma` satisfies

    C . C > 2*r(C),

where `r(C)` is the number of singular points on that component, then the
kernel of

    pi_1(X - (Sigma union D)) -> pi_1(X - D)

is finitely generated abelian (and has finite-index centraliser). In the
affine application stated immediately after the theorem, `X` is obtained by
blowing up `P^2` until the curve is resolved at infinity, `D=X-C^2`, and
`X-D=C^2` is simply connected. Hence the kernel is the *whole* group and

    Cbar_i . Cbar_i > 2*r(Sigma_i) for every i
    => pi_1(C^2 - Sigma) is abelian.                 (N)

This is already a full-complement result for reducible nodal curves. Here
`r(C)` is the number of singular points of the component `C` itself (the
`r(Sigma_i)` in Lemma 5.4 counts the component's double points); transverse
intersections with other components are allowed by the nodal-divisor
hypothesis and are not silently added to that self-node count. Shared points
at infinity must first be resolved into the boundary `D`; all affine
singularities of the final union must still be ordinary nodes.

## 3. The reusable splice-tree criterion

The same paper records the tree quantity used to evaluate (N). For a path in
the splice diagram at infinity with characteristic pairs `(p_k,q_k)`, put

    Delta_k = p_k - p_(k-1)*q_(k-1)*q_k,
    d_1 = p_1 + q_1,
    d_k = q_k*d_(k-1) + Delta_k.

Here `d` is `-K_X . Cbar - 1` at the corresponding horizontal curve (§5.2,
equations (7) and the paragraph before it). Their Lemma 5.4 (§5.2) gives, for
a nodal immersion,

    Cbar_i . Cbar_i - 2*r_i
      = -K_X . Cbar_i + 2*g_i - 2.

Every polynomially parametrised component is rational with one place at
infinity (§1), so `g_i=0` and the left side is `d_i-1`. Consequently the
following is a direct, reusable form of their Nori argument:

    d_i > 1 for every leaf/component of the full splice tree
    => pi_1(C^2 - Sigma) is abelian,                 (T)

provided the reduced curve has only ordinary affine nodes and the infinity
resolution has been made transverse/SNC. This is stronger in scope than the
current coprime `(r,s), m'=1` calculation: it accepts arbitrary characteristic
pairs, nonprimitive coordinate-degree data, several components, and shared
initial cabling, subject to the displayed checks. It is a criterion to be
computed from the exact tree, not a theorem that the inequality always holds.

## 4. What NN add for `m'>1` and shared infinity

Their Theorem 5.2 (§5.2) says that if, on every link component/path,

    d_n >= p_1*q_2*...*q_n - 1,                       (M)

then the moduli space of polynomially parametrised curves with that link at
infinity is connected. Theorem 2 (§1, with its precise condition deferred to
Theorem 5.2) then gives `O(Sigma)` abelian for *any* polynomially parametrised
curve with that link, including curves with non-nodal singularities.

The proof of Theorem 5.2 explicitly discusses reducible links. If components
share an initial iterated cabling (the shared-infinity case), the common top
coefficients/approximate-root polynomials are identified; the proof says that
further accidental agreement is codimension at least one (or the moduli space
is empty). Thus (M) is not restricted to components meeting only at the root
vertex. It is a link-at-infinity/moduli statement, however, not a source
labelled marked-braid or retained/missing-sheet statement.

Section 5.3, Proposition 5.5, gives the positive-braid test (for the stated
projection convention `deg x(t)>deg y(t)`):

    positive braid iff d_n > p_1*q_2*...*q_n

along every splice path. Corollary 5.7 gives connectedness of the positive-
braid moduli space, Proposition 5.8 its nonemptiness, and Theorems 5.9--5.10
give quotient/construction operations. The positive-braid condition is
strictly stronger than (M), as the paper notes. For a nodal curve, either (M)
or positive braid implies full abelianity because `O=G`; for a non-nodal curve
these statements still conclude only `O` abelian unless an independent
full-group argument is supplied.

The paper's worked example `(x(t),y(t))=(t^12+t,t^8+t^2)` (§5.1) illustrates
that the algorithm handles a nonprimitive degree pair (gcd `12,8=4`) and
several characteristic stages. It is not asserted there to be nodal, and no
full-complement conclusion for that example should be imported merely from
its degree data. In current notation, `m'>1` is therefore an input to the
tree computation, not a replacement for it.

## 5. Why abelian `O` is enough for nodes but not for cusps/worse

Section 2 opens with the explicit statement that for a nodal curve

    O(Sigma) = pi_1(C^2-Sigma).

Locally an ordinary node has an abelian complement group, so the local
commutators killed in Definition 1 are already trivial. This remains true for
a reducible nodal union, including ordinary transverse intersections between
components. Therefore NN's abelian-`O` conclusions genuinely give abelian
*full* complements for the nodal classes above.

For a non-nodal singularity, `N` can be nontrivial. Their introduction gives
the control `x^2=y^3`, whose complement group is

    <a,b | aba=bab> = B_3,

and its cusp local group is the same braid group. From Definition 1,
the corresponding Orevkov quotient is the abelianisation `B_3/[B_3,B_3]
isomorphic to Z` (this last equality is an immediate inference from their
definition and displayed group, not a separately named theorem in the paper).
Thus an abelian Orevkov invariant does not imply an abelian full complement
for a cusp. The paper contrasts this with `x^2=y^3+1`, whose displayed full
group is `Z`; the useful lesson is the group contrast, not the adjective used
for that second equation (it has no affine singular point).

NN also prove in Lemma 5.4 that a suitable *actual immersion representative*
can have abelian full complement after blowing up triple/higher intersection
points. In Theorem 2 they use such a representative only to compute `O` of a
general curve by LCP invariance. That deformation step does not upgrade the
original non-nodal curve's full `G`.

## 6. Applicability boundary for the current C lane

For a proposed target nonproper set `Sigma`, the import is legitimate only
after the following source-to-tree adapter is proved:

1. `Sigma` is the actual reduced union of polynomially parametrised
   one-place components, not merely a resolution graph or a degree passport.
2. Its complete multi-component splice tree is known, including common
   initial cabling/shared infinity and every infinity contact.
3. All affine singularities of the union are ordinary nodes, and every
   component's `d_i` (equivalently `Cbar_i^2-2*r_i`) is checked. Then (T)
   gives an abelian *target complement* and can feed the reviewed abelian-
   complement consumer at every cover degree.
4. If nodality is absent, (M) or positive braid gives only an abelian
   Orevkov quotient. One must separately prove `N=1` or apply Nori directly
   to the actual curve with its singularities; no marked cover monodromy
   follows from `O` alone.

The paper does not provide the missing adapter from `m'`, common slope, or a
coarse resolution/splice tree to the current source-labelled peripheral braid
data, residue degrees, and retained/missing sheets. It therefore supplies a
uniform *complement-group premise* for verified nodal trees, not the universal
C gluing theorem and not a conclusion for all `m'>1` or all shared-infinity
survivors.

## Frontier cycle record

**CLAIM AND SCOPE:** (T), plus the stronger (M) for `O`, exactly as above.

**EVIDENCE:** NN Definition 1, Theorems 1 and 2 (§1); Theorem 2.1 and affine
application (§2); Lemma 5.4 and the `d` recursion/Theorem 5.2 (§5.2);
Proposition 5.5 and Corollary 5.7 (§5.3); the cusp and shared-infinity
examples/paragraphs in §§1 and 5.1.

**FIRST GAP:** the current source-to-exact-splice-tree and marked peripheral
adapter; `m'>1` and shared infinity alone do not verify (T).

**SURVIVING CONDITIONAL SUFFIX:** once that adapter and nodal/d-inequality
checks are established, the full abelian-complement consumer remains usable;
without nodality, retain only the Orevkov-quotient conclusion.

**NON-CLAIMS:** no assertion that all nonprimitive or shared-infinity curves
meet `d_i>1`; no identification of NN's unmarked splice tree with current
cover monodromy; no JC2 closure or novelty claim.

**NEXT DISTINCT ACTION:** apply (T) only to a named current multi-component
tree after its exact infinity contacts and affine node census are frozen.
