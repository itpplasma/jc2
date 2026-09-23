# Etale saturation is a terminating reduction, but not a new plane source

23 September 2026. ChatGPT connector contribution. **AUTHOR-PROOF; no
independent review.** Initial read main `1a5f2e1b`; dependency pin
`e2358d0f0acb9fccb6c72d45f653a8ae7053e010`. Additive packet only.

## Contract and purpose

Let F:X=A^2_C -> T=A^2_C be an actual polynomial Keller map. Put
R=C[P,Q] inside S=C[x,y], L=Frac(S), A=the integral closure of R in L,
and use the ACTUAL factorization X -> Y=Spec(A) --pi--> T. Write
mu=[L:Frac(R)]. All intermediate objects below keep this same X, Y and pi.

Use the repository's original-source boundary property (Theorem A in
`research/coord-20260922/genus-drop-attack/proof.md`, with its separately
recorded review): Y\X is a finite disjoint union of analytically unibranch
prime curves M_j, each with normalization A^1 and hence Euler characteristic
one. No isolated omission is present. This boundary property is an explicit
input; it is NOT asserted for an arbitrary etale open surface.

Let e_j be the divisorial ramification index of pi along M_j. Do not
confuse it with the residue degree f_j, the number of omitted primes, or mu.
Put J_0={j:e_j=1}, J_+={j:e_j>1}, u=|J_0|, and

    U = Y \ union_(j in J_+) M_j.

The useful reduction retains the marked inclusion X subset U, rather than
asserting U is another affine plane. Its consumer is `02-active-core.md`.
This packet does not establish any complexity-decreasing polynomial
self-map transformation or close the whole R5/R6/R7 frontier.

## 1. Every unramified omitted prime can be filled, at all its points

**Lemma 1.** U is exactly the etale locus of pi. In particular U is smooth,
pi|U is etale and quasi-finite, and U\X is exactly the union of the u primes
in J_0. No assumption that Y is smooth is needed.

**Proof.** At a point z of M_j with e_j=1, disjointness of the missing
primes means that the only omitted prime passing through z is M_j. Every
other height-one point specializing to z lies generically in X, where pi
is etale. At the generic point of M_j, e_j=1 and the characteristic-zero
residue field extension is separable, so the finite DVR extension is
unramified there. Thus pi is unramified at every height-one specialization
of z. Normality of Y, regularity of T, finiteness, and equality of the local
dimensions satisfy purity of branch locus, Stacks Project tag 0BMB.
It follows that pi is etale at z. The same holds on X by hypothesis.

Conversely, if e_j>1 the generic point of M_j is non-etale. The non-etale
locus is closed, hence contains all of M_j. This proves the assertion. An
etale surface over T is smooth. QED.

This recovers the fillability part of older unramified-boundary results;
no novelty is claimed for purity or for generic e=1 itself. In particular
it is not a rule allowing one to fill a ramified divisor.

## 2. Exact cost of a filling: Euler characteristic and Picard group

For any subset J of J_0 let U_J=X union union_(j in J) M_j. This is the
open subset of Y obtained by removing all the other missing primes.
By Lemma 1 it is smooth and pi|U_J is etale. With chi denoting Euler
characteristic with compact support,

    chi(U_J)=1+|J|,       Pic(U_J)=Z^{|J|},
    O(U_J)^*=C^*,         pi_1(U_J)=1.                  (1)

**Proof.** The Euler formula follows from the disjoint stratification and
chi(M_j)=1. For the Picard formula, smoothness identifies Cartier and Weil
divisor classes. Every class restricts trivially to X, since Pic(A^2)=0.
Choose a rational section trivializing the restriction: its divisor is
supported on the M_j, j in J. Their classes therefore generate Pic(U_J).
If sum n_j M_j=div(g), then div_X(g)=0. The factorial ring C[x,y] implies
g and 1/g are regular on X, so g belongs to C^*. Its divisor on U_J is
zero, and every n_j=0. This proves independence, not just a rank estimate.
Restriction also shows O(U_J)^*=C^*. Finally any loop in the smooth U_J
can be perturbed off its complex codimension-one complement U_J\X, so
pi_1(X) -> pi_1(U_J) is onto. Since X is simply connected, so is U_J. QED.

Consequently, for J nonempty, U_J is NOT A^2. Indeed it is not even
isomorphic to an open subscheme of A^2, whose Picard group is trivial
(Stacks tag 0BDA). Thus the rule

    fill one unramified prime -> another Keller map A^2 -> A^2

is false as an inference: its proposed domain has the wrong Picard group.
Affineness of U_J is not asserted or needed.

## 3. A genuine finite, order-independent saturation

The state is (X subset U_J subset Y, pi), not just an unlabelled divisor.
An allowed move adjoins any one M_j with j in J_0\J. The integer

    c(J)=u-|J|

strictly decreases. Any two moves commute, so every maximal sequence
terminates after exactly u moves at the same U=U_(J_0). Equivalently the
operator Sat(U_J)=U is extensive and idempotent. The invariants carried by
the endpoint include mu, the entire finite normalizer, all remaining
ramification indices and residue maps, and the ORIGINAL marked plane X.
The Euler number increases in a controlled way; it is never reset to one.

This is a proved fixed-point construction, not a contraction mapping and
not a proof that its fixed point has no ramified boundary. The next paper
proves a consumer that remains valid after this change of source.

If J_+ is empty, pi is finite etale on all of Y by Lemma 1. Since Y is
integral and T=C^2 is simply connected, mu=1 and pi is an isomorphism.
The original F is then an injective etale self-map of the plane; the usual
characteristic-zero polynomial injectivity theorem gives the inverse.
Alternatively here Y=A^2, and a nonempty divisorial complement of X in Y
would give a nonconstant unit on X, which is impossible. Thus X=Y.
Therefore a hypothetical counterexample has a nonempty ramified core.

## 4. The reduced target support is the actual branch support

Put B=pi(union_(j in J_+) M_j), with reduced structure, and D=S_F=pi(Y\X).
Then B is the branch locus of pi; it may be strictly smaller than D.
The cover over T\B is the same finite connected cover as supplied by Y,
and its restriction to T\D is the original complement cover. A component
of D\B has identity generic inertia, including when it carries omitted
unramified sheets. Conversely identity inertia on a component means that
all prime indices over it are one. Thus these are exactly the inactive
components of the monodromy representation.

The nonproper set of pi|U is B. Away from B the map equals the finite pi.
At every point of B, a deleted point of Y is approached by points of U;
their images converge, while their lifts leave every compact subset of U.
So properness fails there. None of this calls pi|U a polynomial map on a
new plane. Its generic field degree is still mu, not a smaller number.

## 5. Other suggested descents that do not decrease the intrinsic object

These elementary constraints prevent a false minimal-counterexample proof.

**Coordinate invariance.** Precomposing F by a polynomial automorphism of
X transports R inside S and its integral closure by the same ring
isomorphism. Postcomposing by a polynomial automorphism of T leaves R as a
subring unchanged. Hence the pair (Y,X), mu, the number of missing primes,
their ramification/residue degrees, singularities of (Y,Y\X), and the
number of irreducible components of D are unchanged up to isomorphism.
A coordinate-dependent degree or infinity presentation can change, but
these intrinsic entries cannot supply strict descent under such moves.

**Resolution is not a new finite normalizer.** A nontrivial resolution
Y' -> Y has exceptional curves and its composite to T is not finite.
Taking the finite normalization of R in the unchanged field L recovers Y,
by uniqueness. Resolving R5 cannot by itself turn it into a smooth-normalizer
Keller counterexample; a new source/map construction is required.

**No global finite unramified uniformization of this type.** If an integral
Y' admits a finite surjection g:Y'->Y that is etale over X, then
Y' x_Y X -> X is a connected finite etale cover: it is a nonempty open
subset of the integral Y'. Simple connectedness of A^2 forces its degree
to be one. Thus g is finite birational and is an isomorphism because Y is
normal. A local singularity cover cannot be globalized as a nontrivial
finite cover unramified over the whole original plane.

These are obstructions to the specified operations, not proofs that all
possible induction or fixed-point strategies fail.

## 6. Evidence, references and exact boundary

Primary external inputs checked at theorem level on 23 September 2026:
- Stacks Project, tag 0BMB, purity of branch locus:
  https://stacks.math.columbia.edu/tag/0BMB
  Its normal-source, regular-target and all-height-one hypotheses are
  checked in Lemma 1, not assumed from a smooth-source version.
- Stacks Project, tag 0BE9 (Pic=Cl for locally factorial normal schemes),
  and tag 0BDA (Pic of an open in affine space is zero):
  https://stacks.math.columbia.edu/tag/0BE9
  https://stacks.math.columbia.edu/tag/0BDA
  The particular free-basis assertion (1) is proved directly above.

Repository precedents: C/201--202 actual source; genus-drop Theorem A
(disjoint unibranch boundary); C/284--285 source Euler/common tube;
`w7r1-r7-e0-meridional-rank` already factors rho through its active support.
Our change is to construct the corresponding maximal etale open IN THE
SAME normalizer, retain its exact positive Euler cost, and use that cost
in the next consumer. The factorization of rho alone is not claimed new.

This manuscript is an author proof. No independent reviewer, formal kernel,
or global source-class closure has been supplied for it in this session.
