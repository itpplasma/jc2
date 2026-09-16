# A reduced polynomial family with forced minimal E^2=-k and a_E=m_E=e

2026-09-16. AUTHOR-PROOF / decisive scoped negative control; independent review
pending. This is NOT a Keller counterexample and NOT a realization of a finite
nonproper dicritical component. It tests a proposed numerical lower bound without
using arbitrary extra blowups.

## 1. Actual source and explicit polynomial

Fix integers e>=1 and k>=2, put ell=e*k, and choose a complex number lambda
transcendental over Q. On the original plane take the IDENTITY Keller pair
P=x, Q=y. Put

    h=xy-1,
    G=x^e * ((y^e*h)^ell+lambda)+h.                    (C1)

Thus G=d(P,Q) for the literal polynomial d given by the same expression in target
variables. The frame and wedge determinant are globally polynomial and J(P,Q)=1.
The Hamiltonian is the genuine polynomial X_G on A2.

The polynomial G is reduced. Indeed its coefficients as a polynomial linear in
lambda are x^e and x^e(y^e h)^ell+h, which are coprime because gcd(x,h)=1.
Gauss's lemma makes this primitive linear polynomial irreducible over
Q[lambda,x,y], hence irreducible over Q(lambda)[x,y]. In characteristic zero its
coordinate algebra is geometrically reduced; extending Q(lambda) to C retains
reducedness. Geometric irreducibility is not needed or asserted.

Also R(w)=w^ell+w+lambda has ell distinct nonzero complex roots. A common root
of R and R' would be algebraic over Q by R'=ell*w^(ell-1)+1, and then lambda
would be algebraic, a contradiction.

## 2. The forced base-point cluster, not freely added blowups

Begin with the completion P1_x x P1_y. To compare with the fixed source P2,
blow up its (infinity,infinity) corner: this is the usual common resolution of
the two coordinate pencils on P2. That corner is disjoint from the cluster below
and does not change its calculations.

At x=0,y=infinity the rational pencil G has a genuine base point. Its first
blowup creates E0 with a_E0=0. Near the point xy=1 on E0 use x and h=xy-1 as
coordinates; y=(1+h)/x. Blow up the successive base points

    h=x^j w,    j=1,...,e.

For j<e the generic G-order of the new component is

    m_j=e+ell*(j-e)<0,

whereas for j=e it is m_e=e>0. At each stage before j=e the indicated next point
is a genuine indeterminacy of G; the numerator still vanishes at the pole.
There is no choice to omit this infinitely-near center in a smooth resolution
of the pencil. These are smooth-boundary blowups, so the final component E=E_e
has canonical label a_E=e. It is a leaf at birth and has square -1.

The local ORIGINAL-source chart at its generic point is particularly simple:

    x=t,  y=t^-1+t^(e-1) w,
    h=t^e w,
    dx wedge dy=t^(e-1) dt wedge dw,
    G=t^e * [ w^ell(1+t^e w)^(e*ell)+lambda+w ].       (C2)

This independently verifies a_E=e and m_E=e directly from x,y,G, not just
from combinatorial labels.

The ell distinct roots of R(w) are ell distinct transverse affine strict
zero branches meeting E. They have multiplicity one. Thus c_E=ell. No further
blowup on this finite w-chart is required by SNC, P, Q, or G.

## 3. The entire infinity calculation on E

At the end w=infinity use the other chart of the last blowup:

    t=z*v, w=1/v,
    h=z^e v^(e-1).

Then

    G=z^e v^(e-ell) U(z,v),
    U=(1+z^e v^(e-1))^(e*ell)+lambda v^ell+v^(ell-1),
    U(0,0)=1.                                        (C3)

E is z=0, and its predecessor v=0 has negative G-order e-ell. Since ell=e*k,
exactly k-1 consecutive point blowups of this zero/pole base point are needed.
In the chart containing the strict transform of E, each substitutes z=v*z_new
and adds e to the v-exponent. It is negative until the last such blowup, when
it is zero. The last exceptional component B is g-horizontal, since its
restriction of G is z_new^e times a unit and is nonconstant.

Every one of these centers lies on the strict transform of E, so on the minimal
resolution of this cluster

    E^2=-k,    m_E=a_E=e,    m_B=0,    a_B=ell-1.       (C4)

The adjacent-label formula follows independently from starting with the
predecessor label e-1 and adding e at each node blowup. All other indeterminacy
clusters of G are disjoint from E. Resolving them, and maintaining the fixed
P2 comparison, does not change (C4). Thus these are the numbers on a minimal
simultaneously adapted model, not numbers obtained by subsequently blowing up
an already satisfactory model.

## 4. Every proposed local numerical constraint passes

E has one boundary neighbor B. There are ell affine strict zero intersections.
Hence the fibre, index, and canonical formulas are exactly

    e*(-k)+ell=0,
    sum CS = ell*(-1/e)+0 = -k,
    e*(-k)+(ell-1)=-1=val_D(E)-2.                     (C5)

The infinity index is ZERO, not a missing term. The upper bound is sharp:

    E^2=-c_E/e=-k.

In particular fixing e does not give a uniform lower bound from minimality,
the A2 blowup tree, the polynomial Keller frame, reducedness of d, a_E=m_E=e,
or the full list of the zero-fibre corner indices. k is arbitrary.

The joint P,Q divisor equation passes as well. Along E, P has no pole and Q
has a simple pole. For the target chart (x,1/y), the map determinant has order
e+1, so (D1) reads k_E=-2+(e+1)=e-1, exactly as in (C2).

## 5. The crucial scope boundary

For this family the selected E maps under (P,Q) to the POINT (0,infinity), not
to a finite curve. It is not p-horizontal and supplies no finite-Q puncture of
the generic P-fibre. The original Keller degree is one. The polynomial d is an
honest reduced polynomial, but it is NOT the nonproperness polynomial of the
identity map, whose nonproperness locus is empty.

Thus the family does NOT disprove a sharper theorem requiring a genuinely
finite-image dicritical component of a hypothetical nonautomorphism. It does
prove that such a theorem must USE that mapping/attachment requirement beyond
all the numerical equalities just listed. The converse 'a_E=m_E=e implies a
finite-image dicritical' is explicitly false.

Pivot: the remaining positive attempt must control finite-image attachment (or
original-field descent) itself. Repeating the minimality or Camacho-Sad bound
without that extra input is falsified by (C1)-(C5).

## 6. Exact regression

check_boundary.py runs an independent rational Gaussian determinant oracle,
canonical adjunction and adjacency checks, the forced base-point exponent
recurrences, literal source-chart substitutions, root-resultant and primitive
polynomial tests, individual finite and pole punctures including e=1, and four
separate inverse identities for a nontrivial two-shear automorphism.

The recorded run passed 6897 exact assertions. The 56 cluster calibrations use
e=1..7 and k=2..9; the proofs above are for unbounded e,k. This is not a repository
gate run, independent review, or a proof that no finite-image configuration can
occur.
