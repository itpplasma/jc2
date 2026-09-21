# Coordinate branch support: degree one without a complete-nonproper-set hypothesis

21 September 2026. AUTHOR-PROOF; fresh independent review pending.
Owner: UNION-CORE/ramification-core-04b870fa-astra.
Source/ownership pin: 04b870fafef02b513a6ff5a4a7407f8ec513b4d5;
continuation checked through 8bc51d4925277d87ede89fa4ce5487e7aa97af28.

## EXACT TARGET

Let F=(P,Q):A2_C->A2_C be an actual polynomial Keller map. Let pi:Y->A2
be the finite integral normalization in the ORIGINAL field C(x,y). Suppose
there is a genuine polynomial target coordinate u, with a supplied
complementary coordinate v and polynomial inverse Theta^(-1), and a finite
set E subset C such that pi is etale over {u notin E}. Then F is a
polynomial automorphism. All four inverse identities are obtained below.

Equivalently, the COMPLETE branch support of pi, including every non-etale
value, lies in finitely many fibres of a polynomial target coordinate.
The COMPLETE nonproper set of F is NOT required to lie in these fibres.
In particular, additional inertia-trivial nonproper components may have
arbitrary geometry. No assumption about their normalizations is needed.

## FIRST UNSUPPORTED BRIDGE AND RELATION TO THE MAIN PAPER

C/242 is independently reviewed with a COMPLETE NONPROPER-SET condition;
it cannot simply be applied to a proper subunion. The missing adapter here
uses the generic coordinate fibre of the SAME FINITE NORMALIZER, with its
full degree. Its irreducibility is forced by the original polynomial
Keller source, not assumed for an arbitrary finite cover.

Under the hypotheses of the main paper, its Theorem 6.1 already includes
coordinate-line branch supports (interchange u and v). We do NOT count the
present proof as a second new family. It supplies an independent source
proof and the four-identity suffix, without C/126, missing-branch separation,
A1-normalizations of nonproper components, or the new index-one lemma.

## 1. Original coordinates and the constants of a Keller-coordinate fibre

Make the legal TARGET change Theta=(u,v), and write

    p=u(P,Q), q=v(P,Q), J(p,q)=kappa' in C*,
    S=C[x,y], L=C(x,y), k=C(p).

A polynomial automorphism has constant nonzero Jacobian: its determinant
and the determinant of its inverse multiply to one in the polynomial ring.
Thus the displayed source remains Keller. Its generic degree is still
mu=[L:C(p,q)]. Nothing here changes the source coordinates or calls p a
source polynomial coordinate.

Lemma 1. The relative algebraic closure k0 of k in L is k itself.

Proof. The extension k0/k is finite, since L/k is a finitely generated
field extension. Let A be the integral closure of C[p] in k0. It is finite
over C[p]; its fraction field is k0. Every element of A satisfies a monic
polynomial over C[p], hence over S. The normality of S puts A inside S.
Consequently the smooth affine normal curve C0=Spec A receives a dominant
morphism from the original A2.

Choose an affine line on which p is nonconstant. Restriction gives a
nonconstant morphism A1->C0. It extends to a nonconstant morphism from P1
to the smooth projective completion Cbar of C0. In characteristic zero
Riemann-Hurwitz forces genus(Cbar)=0: otherwise the formula for a map
from genus zero has a nonnegative right side and left side -2.
Hence Cbar=P1 over C. At least one point is omitted from the affine C0.
If at least two were omitted, a rational function on P1 with its only zero
and pole at two of those points would give a nonconstant unit of A. Its
injective pullback into S would be a nonconstant unit of C[x,y], impossible.
Thus precisely one point is omitted and A=C[t] for some actual t in S.

Since p belongs to A, write p=h(t). The chain rule gives in the ORIGINAL
source ring

    h'(t) J(t,q)=kappa'.                                  (1)

Both factors are units of S. As t is nonconstant and transcendental over C,
h'(t) being a nonzero constant implies h is linear. Therefore
k0=C(t)=C(p)=k. QED.

This rederives the source-only irreducibility step of C/242. It does NOT
assert that every fibre of p is irreducible. The argument needs exactly
the generic function field, and is valid without any nonproper-set shape.

## 2. The finite normalizer's generic fibre retains the whole field degree

Transport pi by Theta. Put eta=Spec C(u), identified with Spec k by pullback.
The generic u-fibre Y_eta is integral: its coordinate ring is a localization
of the normal domain O(Y). Its function field is L. The finite morphism

    Y_eta -> A1_(k,v)                                    (2)

has degree mu. By the hypothesis on the COMPLETE branch support it is
finite etale on the ENTIRE affine v-line, not on a punctured subline.
No point of a removed unramified nonproper component is discarded from Y.
This is why (2) is a valid finite cover even when the original source
p^(-1)(eta) omits such points.

Lemma 1 and characteristic zero identify the separable algebraic closure
of k in L with k. The generic-function-field criterion, Stacks Lemma
33.8.6, then says Y_eta is geometrically irreducible. After extending to
an algebraic closure kbar, (2) is therefore a connected finite etale cover
Z->A1_kbar of the SAME degree mu. Smoothness and geometric reducedness
follow from etaleness. Field extension does not discard sheets or replace
mu by a coordinate degree.

Compactify by normalizing P1_kbar in the function field of Z. This gives
a smooth projective connected curve Zbar and a finite map to P1 of degree
mu. There is no ramification over A1. If n_infty>=1 is the number of points
over infinity, the characteristic-zero ramification divisor has degree
mu-n_infty there. Riemann-Hurwitz gives

    2g(Zbar)-2=-2mu+(mu-n_infty)=-mu-n_infty.              (3)

Since g>=0 and mu,n_infty>=1, necessarily mu=n_infty=1. In particular
L=C(P,Q) in the ORIGINAL coordinates.

All uses of Riemann-Hurwitz have smooth proper curves, separable maps,
and algebraically closed constants (C in section 1, kbar here). The tame
different coefficient is the actual index minus one. This is not an
Euler formula for an invented plane source.

## 3. Polynomial descent and all four identities

The integral normalization of the normal ring R=C[P,Q] in its own field
is R. Thus the actual Y is A2_target. The original Zariski-Main open
immersion X=A2_source->Y, supplied by C/201--202, is birational and etale.
Its omitted set has no isolated points. If a curve were omitted, an
irreducible equation H(U,V) of that curve would pull back to a nowhere-zero
polynomial H(P,Q), hence to a nonzero constant in S. Injectivity of R->S
would force H constant, a contradiction. Therefore there is no omitted
curve and no omitted point. The original F is an isomorphism.

Take A(U,V) and B(U,V) to be the inverse images of x and y under the
resulting polynomial-ring isomorphism R->S. This constructs polynomials,
not formal or localized series. By their definition, separately,

    A(P(x,y),Q(x,y))=x,
    B(P(x,y),Q(x,y))=y.                                  (4)

Substitute F into each of P(A(U,V),B(U,V))-U and
Q(A(U,V),B(U,V))-V. Equation (4) makes each pullback zero. Dominance
makes pullback injective, so separately,

    P(A(U,V),B(U,V))=U,
    Q(A(U,V),B(U,V))=V.                                  (5)

One may extract A,B by exact elimination from the graph ideal
(U-P(x,y), V-Q(x,y)); after the proved ring isomorphism its reduced
lexicographic basis, with x,y before U,V, contains x-A and y-B. No
finite support guess or degree bound is part of the existence proof.
Equivalently an inverse obtained in the Theta frame is composed with
Theta to return to the original target. All four identities (4)--(5)
are in the immutable original contract.

## 4. Falsification controls and scope

* Dropping the Keller source premise is fatal: (x,y)->(x^n,y), n>=2,
  is finite of degree n, branched on the coordinate line U=0. Here
  k=C(x^n) is NOT relatively algebraically closed in C(x,y), and the
  generic normalized fibre is not geometrically connected. Its Jacobian
  n*x^(n-1) is nonconstant. This is not a Keller counterexample.
* A finite etale cover of a PUNCTURED affine line need not have degree
  one: t->t^n on C* is an exact countercontrol. Its compactification is
  ramified at both 0 and infinity, so (3)'s single-boundary calculation
  is unavailable. No ordinary polynomial pencil is silently substituted
  for the specified target coordinate.
* Keeping just one component of a disconnected finite etale cover loses
  its full degree. The geometric irreducibility in section 2 is essential,
  and comes from the original source via Lemma 1, not from the label
  'normalizer'.
* The theorem does not prove that arbitrary actual branch support B is
  coordinate-fibred. If B dominates EVERY target coordinate line, this
  producer supplies no contradiction. Non-coordinate pencils, arbitrary
  incidence cycles and the universal H_C frontier remain OPEN.

## Primary-source checks and novelty

Read at the exact statements on 21 September 2026:
- Stacks Project Lemma 33.8.6, Section 33.8, tag 0364: geometric
  irreducibility iff the separable algebraic closure of the base in the
  generic residue field is the base. Applied to the integral Y_eta with
  function field L and characteristic-zero base k.
  https://stacks.math.columbia.edu/tag/0364
- Stacks Project Lemma 53.12.2, tag 0C1D, and Section 53.12, tag 0C1B:
  Riemann-Hurwitz with the different, and the characteristic-zero e-1
  coefficient. Applied only after smooth projective normalization over
  algebraically closed constants.
  https://stacks.math.columbia.edu/tag/0C1D
  https://stacks.math.columbia.edu/tag/0C1B
- C/242 review blob 8c47e59e8d4e4de0e0bbec3e439207ed9f55d877 was read
  in full. Its source-only constants argument is rederived, but its
  complete-nonproper-set statement is NOT invoked on a proper subunion.
- C/202 review blob e6c763738a67c59bb47d75887cf32fa24b9e2dea supplies the
  same normalization/open immersion and no-isolated-omission suffix.

The classical ingredients are not claimed new. The branch-only source
adapter is author-level; priority/novelty unresolved. No independent
review, full repository gate, or Lean verification is claimed.
