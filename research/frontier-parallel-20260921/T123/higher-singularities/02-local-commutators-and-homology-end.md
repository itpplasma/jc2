# Local commutators, homology ends, and arbitrary smooth-branch contacts

21 September 2026. DISCOVER / AUTHOR-PROOF; fresh independent review pending.
Companion to 01-local-branch-budget.md, committed as 10fc6f8f.
Refreshed research main: 9e7fc66553e555867dc5ebd50d3a776f07c620e0.
Changes since that checkpoint concern parallel E6 proofs and their registries;
the T123 boundary, finite-normalization and local-retention inputs are unchanged.
No existing geometry/E6 file is edited or re-proved.

## 1. T1 plus exact Euler already gives the required homology end

Use the actual finite-normalization/open-source setup of packet 01. Choose
its smooth projective completion S without changing X. The full deleted SNC
divisor E is connected even before assuming T3: target infinity is connected
by the nef-big argument in packet 01, every missing-prime strict transform
meets it, and each exceptional fibre over a deleted point is connected and
meets the strict transform of the deleted locus. No isolated deleted points
are being allowed. Thus the boundary Z of a regular neighborhood of E is
connected. The SNC collar construction gives a compact connected smooth
oriented four-manifold W with boundary Z and X homotopy equivalent to W.
This is an actual completion and collar, not an arbitrarily chosen plumbing.

Assume T1: pi_1(X)=1, and T2: chi(X)=1. Then W is contractible and Z is an
INTEGRAL homology sphere. Here is a proof which does not assume that X is
Stein or affine before establishing its topology.

Since H_1(W;Z)=0, H^1(W;Z)=0. Connectedness of W and Z makes H^0(W)->H^0(Z)
an isomorphism. The pair exact sequence therefore gives H^1(W,Z;Z)=0.
Poincare-Lefschetz duality implies H_3(W;Z)=0. Also H_4(W;Z)=0 because
the boundary is nonempty. Consequently chi(W)=1+rank H_2(W;Z), and T2
makes the rank zero.

There is no hidden torsion: the pair sequence and duality give

    0=H_3(W,Z) -> H_2(Z) -> H_2(W) -> H_2(W,Z)=H^2(W).

H_2(Z) is free (duality in the closed oriented three-manifold). Universal
coefficients and H_1(W)=0 give H^2(W)=Hom(H_2(W),Z), also free. Thus
H_2(W) is an extension of a free group by a subgroup of a free group and
is free. Its rank is zero, so H_2(W)=0. Another use of the pair sequence
now gives H_1(Z)=H_2(Z)=0. The simply connected finite CW complex W is
acyclic, hence contractible by Hurewicz and Whitehead.

In particular T1+T2, with this source/collar interface, supplies the
H_1(Z;Q)=0 premise of packet 01. This does NOT prove Z diffeomorphic to S3
or triviality of pi_1(Z). T3 is still a strictly stronger requirement.
The compact-core argument is a classical duality consequence, consistent
with the existing T123/04; it is not advertised as a new classification.

## 2. The representation kills local commutators at every immersed germ

Let p be a finite singular point of D, and suppose all its ANALYTIC branches
are smooth. Their tangency orders and number are arbitrary. Packet 01
shows that on each local sheet orbit O_y, all but at most one branch-normal
subgroup acts trivially. If an orbit is retained it is a fixed singleton.
Otherwise filling the trivially acting branches makes the action factor
through the local complement of one smooth disc, whose fundamental group
is Z. Thus the image on O_y is cyclic.

The image on all sheets is a subgroup of the product of these cyclic
permutation groups, hence is abelian:

    rho([L_p,L_p])=1.                                             (L)

This does not say that L_p itself is abelian. For example, high tangency
link groups and ordinary multiple-point groups are usually nonabelian.
It is the actual source's boundary restriction that annihilates their
commutators in its finite monodromy action.

For an intrinsically singular branch, the filling quotient is its knot
group, not Z; (L) is NOT supplied by this argument. One cannot count two
slice meridians of a cusp as two analytic branches.

## 3. Orevkov quotient consumer: an actual all-degree exclusion

Let G=pi_1(C^2\\D). Define

    O(D)=G / normal_closure_G(images of [L_p,L_p], p singular).

Suppose O(D) is abelian, and every affine analytic branch of D is smooth.
Assume the finite-normalization/source setup of packet 01, transitive
monodromy of degree mu, and a nonempty actual retained set over EACH
irreducible component. If T1 and T2 both hold, then mu=1.

Proof. Section 1 supplies boundary homology zero; section 2 makes rho
factor through O(D). Thus A=rho(G) is an abelian transitive permutation
group. A permutation in A fixing one sheet fixes every sheet: for
x=g.x0, a.x=g.a.x0=g.x0. Each component meridian has a retained fixed
sheet, so its entire permutation is identity. Component meridians
normally generate G, as follows by filling D in simply connected C^2.
Therefore A is trivial. Transitivity then forces mu=1.

The same theorem needs only H_1(Z;Q)=0 instead of T1+T2 if that actual
boundary condition is separately supplied. It also works for intrinsically
singular branches when (L) is established by another actual-source argument.
Neither product groups nor full peripheral-centralizer equalities occur.

For a polynomial Keller source the nonempty-retained condition follows
without surjectivity being assumed: if an irreducible target curve defined
by h had empty preimage, h(P,Q) would be a nonzero constant polynomial.
Algebraic independence of P,Q makes substitution injective, which is
impossible for nonconstant h. Etaleness makes the nonempty preimage
one-dimensional and dominating that target component. Thus its generic
retained degree is positive.

## 4. Verified literature input and geometric coverage

The precise external premise is ABELIANITY OF O(D), not abelianity of G.
Neumann--Norbury, The Orevkov invariant of an affine plane curve,
arXiv:math/0110286v1 (26 October 2001), Definition 1, defines the quotient
exactly as above. Theorem 2 and Theorem 5.2 give an abelianity criterion for
polynomially parametrized curves from their complete splice data at infinity.
For their path weights (p_j,q_j), put

    D_j=p_j-p_(j-1)q_(j-1)q_j,
    d_1=p_1+q_1, d_j=q_j*d_(j-1)+D_j.

Their sufficient condition on EVERY component/path of the full link is

    d_l >= p_1*q_2*...*q_l - 1.                                  (NN)

Their Proposition 5.5 identifies positive braid at infinity (with their
specified projection convention) by the stronger strict inequality
 d_l > p_1*q_2*...*q_l. Theorem 2, its proof after Lemma 5.4, and section
5.3 justify using the positive-braid subclass. The connected moduli theorem
alone is not being substituted for the abelianity conclusion.

Primary source read here at Definition 1, Theorem 2, section 2 examples,
Theorem 5.2 and its reduction to Theorem 2, and Proposition 5.5:
https://arxiv.org/html/math/0110286v1
https://arxiv.org/pdf/math/0110286v1
The HTML theorem text, not an unseen figure, supplies the imported formulas.
The existing exact source audit is C/08-nori-orevkov-primary-scope.md.
No theorem of Orevkov's retracted JC reduction is imported.

Combining section 3 with (NN) excludes every complete divisor in that
verified infinity class whose finite analytic branches are smooth. The
finite singularities can include arbitrary tangencies, tacnodes, high
ordinary multiple points, mixtures, and smooth-branch self-intersections.
Nonprimitive coordinate degrees and multiple components are not excluded
from the theorem; their COMPLETE link must satisfy (NN).

For an irreducible polynomial parametrization of coprime degrees 1<r<s,
the one-pair torus link at infinity gives l=1, d_1=r+s>r-1, so (NN) holds.
Thus the theorem extends the nodal m'=1 source exclusion to all immersed
polynomial normalizations in this one-pair class, not only transverse
ordinary nodes. For unions it is not legitimate to check each component
in isolation while forgetting shared infinity cabling and contacts.

No assertion that (NN) holds for every admissible Keller divisor is made.
In particular this result does not yet cover the intrinsically singular
branch cases where the finite local image is nonabelian.

## 5. Countercontrols and exact boundary of the theorem

Do not assert that the complement of any smooth affine curve is abelian.
Neumann--Norbury section 2 gives Oka's smooth irreducible example

    (x^2-y)^2*y - 4*x*(x^2-y) + 4 = 0,

whose complement and Orevkov quotient are B3. It demonstrates why the
O(D)-abelianity premise cannot simply be erased. It is not a polynomial
Keller source or a counterexample to the theorem in section 3.

Similarly a singular irreducible cusp has only one analytic branch but
its local group can have a nonabelian finite image. The family
 (x,y) -> (x,y^n+xy), n>=3, used in the companion controls, exhibits such
singular-branch defects with a smooth missing divisor. Replacing its
local knot group by Z would be an invalid extension of section 2.

The remaining universal task is now split exactly:
 (a) derive enough local commutator annihilation at intrinsically singular
     branches, or prove a different global obstruction using their Delta;
 (b) verify an adequate Orevkov/infinity premise for any still-uncovered
     admissible infinity types, or bypass it with a source theorem.
The existence of a local nonabelian image does not itself contradict T1.
No argument here forces the universal Lambda>=mu inequality from packet 01.

## Proposed integration entries (not status promotions)

T123_T1_T2_HOMOLOGY_END: AUTHOR-PROOF; actual completion/collar, duality,
connected full missing divisor; output integral homology sphere, NOT S3.
T123_SMOOTH_BRANCH_OREVKOV_EXCLUSION: AUTHOR-PROOF; depends on the local
branch separation, actual local covers and the exact (NN) or separately
proved O(D)-abelianity hypothesis; all covering degrees. Independent
review must check the finite-germ filling quotient and component-meridian
normal generation as well as the source completion. Universal JC2 stays OPEN.
No computation, fresh mathematical review, or Lean verification is claimed
by this document. The planned finite controls verify only their own scope.
