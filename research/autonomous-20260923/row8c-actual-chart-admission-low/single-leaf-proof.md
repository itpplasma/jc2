# Removing one extra boundary leaf at E2

23 September 2026. AUTHOR-PROOF, awaiting independent review.
Owner: row8c_actual_chart_admission_low. Carrier: the full SNC boundary of
the original source plane, not a selected plumbing subgraph.

## Exact implication

Let S be a smooth projective completion of X=A2 obtained by blowups of
P2_source on its boundary. Let D=S minus X be the full reduced SNC
boundary. Suppose D contains distinct rational curves M,E1,E2,H with:

* M²=E1²=-1; M is a boundary leaf adjacent to E1;
* E1 has exactly the boundary neighbours M and E2;
* H is a boundary leaf adjacent only to E2.

All remaining boundary components are retained without restriction.
Then H²=-1. Contracting H gives a smooth completion S0 of the SAME X,
with full SNC boundary D0, preserving M and every other boundary
divisorial valuation. Only E2² changes, by +1. The source boundary is
still S3.

For the Keller application, let phi:S->P2_target extend the actual Keller
pair F=(P,Q), and assume ord_M(dP wedge dQ)=2. Then phi contracts H to
a point and descends through S->S0. Hence the simplification preserves
the actual resolved target map as well as the original finite
normalization X->Y->A2_target.

In particular, if E2²=-3, E3²=-4, the full corridor is
M-E1-E2-E3-N with E3 of boundary valence two, and H is the only extra
neighbour of E2, this gives exactly the reviewed bb2 twig
M(-1)-E1(-1)-E2(-2)-E3(-4)-N. N and every component on its far side
survive. At the remaining NQ marked-pole hypotheses, its reviewed
reconstruction supplies the global original-plane chart C[f,u] and the
E1 degree-transfer consumer applies.

This does not produce the corridor, its weights, or its markings from
abstract (N)/(1,9) cable data. It removes one additional irreducible leaf
once the specified algebraic corridor exists. A reducible extra branch
is outside the theorem.

## Full boundary determinant

The classes of all components of D form an integral basis of NS(S).
Initially the infinity line is the basis of NS(P2); each blowup adds
its exceptional class, and replacing old classes by their strict
transforms is an integral change of basis of determinant one. Thus
the full intersection matrix B is unimodular and has signature
(1,number(D)-1). Its dual graph remains a tree.

Set h=H² and let A be the principal submatrix omitting H. Since H has
only the E2 neighbour, determinant expansion gives

    det B = h det A - det A[omit E2].

Deleting E2 disconnects the two-vertex M,E1 component from every other
component. Its matrix is [[-1,1],[1,-1]], of determinant zero. Therefore
the second determinant vanishes, and det B=h det A. Both determinants
are integers and det B is ±1, so h is ±1. No other branch was removed
or assigned a filling during this argument.

To determine the sign, put Z=M+E1 in NS(S)_R. It is nonzero, Z²=0,
and Z.H=0. In a real quadratic space of signature (1,n), the orthogonal
space of a nonzero isotropic vector is negative semidefinite, with
radical precisely that vector's span. H is not proportional to Z,
since the boundary classes form a basis. Hence H²<0 and h=-1.

## Algebraic contraction and target descent

H is a smooth rational (-1)-curve, so its Castelnuovo contraction
pi:S->S0 is a morphism to a smooth projective surface with exceptional
locus exactly H. It is an isomorphism away from H. Since H is a leaf,
its image is a smooth point of the image of E2, away from all other
boundary components. Thus D0 is SNC and pi^-1(D0)=D set-theoretically.
Consequently S0 minus D0 is exactly X, with its original affine ring.
All other boundary divisorial valuations survive unchanged. The inverse
operation is an ordinary free boundary blowup; its local plumbing move
preserves S3 as in the reviewed actual-source interface C/201.

For target descent, write kappa_C=ord_C(dP wedge dQ). This rational
two-form is a nonzero constant times the original affine source volume
form, so its divisor is supported on D. Adjunction at M gives
-2+kappa_E1=-1, hence kappa_E1=1. Adjunction at E1 gives
-1+2+kappa_E2=-1, hence kappa_E2=-2. At H it gives
-kappa_H-2=-1, hence kappa_H=-1.

If phi mapped H dominantly to a curve in the affine target, the generic
ramification index e>=1 and characteristic-zero residue separability
would give kappa_H=e-1>=0. If it mapped H dominantly to target infinity,
whose volume-form order is -3, the same local calculation would give
kappa_H=-3e+(e-1)=-2e-1<=-3. Both contradict kappa_H=-1. Therefore phi(H)
is a point. Here the local calculation is at generic points of divisors,
where the tangential derivative is a unit; no global finiteness of phi
is assumed.

For completeness phi factors as phi0 composed with pi. Choose an affine
target neighbourhood V of phi(H). Properness of pi makes the image of
the closed set S minus phi^-1(V) closed and disjoint from pi(H). Thus on
a neighbourhood U of pi(H), phi maps pi^-1(U) into V. Since
pi_*O_S=O_S0 for a smooth point blowdown, its coordinate functions descend
to U. They glue to phi on S0 minus {pi(H)}. This proves the asserted
factorization without assuming it from a topological plumbing move.

## Coordinate and pole transport

The contraction alone does not define new affine coordinates. It fixes
the original open X and preserves every v_C for C other than H, including
M,N,E1,E2,E3 and all P,Q orders on them. Under the exact corollary
hypotheses above, the unchanged reviewed NQ reconstruction on S0 then
provides actual coordinates f,u of O(X), not only rational parameters.
Its beta in y'=c f^5 u+beta(f) remains arbitrary. Normalizing beta modulo
f^5 is a polynomial change of u on the same X. Thus the corrected
beta-dependent E1 valuation, and the pole-to-degree estimate in those
normalized coordinates, have precisely the reviewed chart scope.

Closest controls: the earlier free-blowup test is recovered with H²=-1.
The explicit bb2 source tree has Jacobian zero and cannot replace the
Keller hypothesis in target descent. The argument uses the full
unimodular surface boundary lattice with signature (1,n), adjunction and
contraction of a rational curve; it has no analogous implication for
the three-dimensional normalization control. Abstract cable-cover data
still lack a producer for the algebraic corridor assumed here.

Dependencies: actual-source interface C/201 and its C/202 review;
bb3-r8c-keller-leading-forms/review-opus/review.md sections 2 and 5;
row8c-pole-degree-transfer/proof.md section 1 and its Luna review.
No computation is used as evidence. No authoritative status is changed.
