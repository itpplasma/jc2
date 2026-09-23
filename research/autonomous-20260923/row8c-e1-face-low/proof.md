# E1 parameter correction and the horizontal-zero defect

23 September 2026. AUTHOR-PROOF; fresh independent review requested.
Base 64dcf6c00111c88e6da99a58a4a36c61be76c4b7.
Owner: row8c_e1_face_low. No Keller realization or JC2 conclusion.

## Exact claim and scope

Within the bb2 Morrow source construction, the proposed E1 ray
v(f,u)=(-1,3) and parameter lambda=f^3u are false for general beta.
The explicit lawful modification y'=f^5u+f^4 gives v_E1(u)=1.
The geometric parameter is lambda=y'/f²=f³u+f² in this example.
In that corrected parameter the square/cube leading-face conclusion
survives for a hypothetical Keller pair, but the proposed formulas
z1=2deg G and z1prime=3deg G need additional nonnegative corner defects.
This retires only the unqualified E1 ray/parameter and the inference of
all horizontal intersections from the generic E1 face. NQ is unaffected.

Carrier: the entire original plane C[f,u], its same marked compactification,
and the actual divisorial valuations. New information: beta at infinity
and zeros at the E1/E2 corner, invisible to a generic face. Consumer:
non-extremal row8c AM-type reduction. First checkpoint: beta=f^4 at E1;
it falsifies the proposed raw grading exactly, before any bounded search.

## 1. Lawful source construction and coordinate changes

Start with P²_(x',y') and Gamma={x'=0}, as in bb2 sections 1–2.
Set f=x'. Replace the branch y'=0 used in step (b) by the smooth branch

    y'=f^4.

It is transverse to Gamma at (0,0). Five successive point blow-ups
along this branch have the chart y'=f^4+f^5u. The last exceptional curve,
minus its predecessor intersection, together with f!=0 is exactly A²_(f,u):
the displayed chart contains that exceptional open line, and on f!=0
its inverse u=(y'-f^4)/f^5 is regular. Earlier exceptional components
are boundary. The first blow-up is shared with the Gamma branch, and
the later centres along this transverse branch are away from Gamma's
successive infinitely near centres. Thus the four Gamma-side blow-ups
and the node N are unchanged. At infinity all centres and the subsequent
elementary transformation and free M blow-up are exactly those of bb2.
The marked twig, self-intersections and canonical coefficients are unchanged.
This is a lawful different source compactification in the stated bb2
contract, not a polynomial coordinate change asserted on its beta=0 model.

For general y'=c f^5u+beta(f), c!=0, division of beta by f^5 permits
removing its degree>=5 part by a polynomial shear of u. Scaling u
absorbs c. These operations rewrite the same original plane and preserve
its marked divisorial valuations. Among polynomial coordinate changes
fixing f, every complementary coordinate is au+h(f), a!=0: extend to
C(f)[u], where a polynomial automorphism is affine in u, and its inverse
forces the coefficient to be a constant unit of C[f]. Consequently the
coefficients of beta below degree five cannot be removed by such shears.
In particular beta=f^4 requires u->u+1/f, which is not polynomial.
The auxiliary shear y'->y'-f^4 changes the marked compactification at
infinity; one cannot use it and simultaneously keep the old E1 chart.
No claim forbids all other plane coordinate changes; each would need a
new proof of its valuations and markings.

## 2. Exact E1 countercontrol and surviving E2 ray

A generic E1 chart is

    f=z^-1, y'=lambda z^-2.

Thus for arbitrary beta

    u=c^-1[z³ lambda-z^5 beta(z^-1)],
    df wedge du=-c^-1 z dz wedge d(lambda).

For beta=f^4 and c=1 this is u=-z+lambda z³. Hence v_E1(f)=-1,
v_E1(u)=1, and f³u=lambda-z^-2 has valuation -2, not zero.
The corrected lambda=f³u+f² has valuation zero and nonconstant residue.
An independent blow-up chart from bb2 is a=s, t=s²v, f=a/t,
y'=1/t. It gives u=s³v^4-sv, again order one, and lambda=v.
These are exact rational identities, not numeric samples.

At E2, in contrast, the bb2 chart a=s,t=sv gives f=1/v and
y'=1/(sv). Therefore

    u=c^-1[v^4/s-v^5 beta(1/v)].

Here v is transcendental on E2. For every nonzero polynomial R(f,u),
the term of highest u-degree cannot cancel, since its coefficient at
f=1/v is nonzero. Thus -v_E2(R)=deg_u R for arbitrary beta. The E2
ray (0,-1) does survive; it must not be discarded with the E1 ray.
NQ's reviewed N and E3 valuations and its theorem never used the E1/E2
rays. The Opus review expressly excluded them from its verified inputs.
Nothing here reopens NQ or the cusp/nodal monodromy reviews.

## 3. Correct leading-face statement for a hypothetical Keller pair

Assume the source chart above, poles p1=2,q1=3, regularity at the
missing prime obtained by blowing up z=0,lambda=l, and Jac(P,Q)=c0!=0
on the original plane. Expanding polynomial P,Q in this chart gives

    P=z^-2 p(lambda)+higher z powers,
    Q=z^-3 q(lambda)+higher z powers,

where p,q are nonzero polynomials: substitution expresses every
coefficient as a polynomial in lambda, even when beta is nonzero.
The z^-6 coefficient of dP wedge dQ is

    -2p q' +3p' q.

The actual volume form has order +1, so this coefficient vanishes.
Over C(lambda), (p³/q²)'=0. Unique factorization in C[lambda] yields
p=A h², q=B h³ for nonzero constants A,B and a polynomial h.
The free M blow-up substitutes lambda=l+zw. Regularity of P at generic
M forces p to vanish at l to order >=2: if the order were m<2, its
z^(m-2) w^m coefficient could not cancel against any higher z-layer,
which contributes strictly smaller w-degree at that exponent. Likewise
q has order >=3, hence h(l)=0. Therefore h=(lambda-l)G(lambda).
These are residue coefficients; the full initial sections also include
z^-2 and z^-3 respectively. The original raw parameter f³u cannot be
substituted for lambda when it is not a degree-zero residue.

## 4. The missing corner contribution

Write dP=deg_u P, dQ=deg_u Q. The E2 calculation and the first twig
intersection equation, already reviewed in NQ, give exactly

    z1=dP-2,  z1prime=dQ-3.

Every lambda coefficient in the E1 expansion has degree at most the
original u-degree. Thus deg p<=dP and deg q<=dQ. Applying section 3,

    z1=2deg G + epsilonP, epsilonP=dP-deg p>=0,
    z1prime=3deg G + epsilonQ, epsilonQ=dQ-deg q>=0.

The proposed equalities require epsilonP=epsilonQ=0; that is an extra
condition, not a consequence of the generic E1 face. Geometrically the
face misses possible horizontal zeros at the E1/E2 corner.

Exact geometric falsifier, already at beta=0: put t=f(f³u-l), l!=0,

    P=t²+u³, Q=t³.

Both are polynomial and regular at generic M; both have the required
E1 poles. Their E1 residues are (lambda-l)² and (lambda-l)³, so G=1.
But dP=3 and dQ=3, hence z1=1 and z1prime=0. This pair has nonconstant
Jacobian, so it is not a Keller counterexample. It refutes the proposed
*geometric inference from the face*, not the possibility that some new
Keller-specific argument could force both epsilon terms to vanish.
That missing producer must be explicit in any subsequent AM reduction.

The recorded smallest pattern P=t²+u, beta=0, has pole orders
p1=2,p2=2,p3=5,pN=19, giving z=(0,3,1). It has no claimed polynomial
mate. The face correction does not contradict this pattern. The next
actual-source step would have to combine the corrected faces and defects
with P1 Q0'-P0' Q1=1 on f=0, without setting the defects to zero or
replacing the original plane by its localization. No descent is proved.

## Provenance and limits

Dossier: bb2-r8c-A-morrow-ramanujam proof sections 1–3; bb3-r8c-keller-
leading-forms proof section 5 and review-opus sections 2,5; FA/11 and
audit-20260923; unchanged cusp/nodal same-cycle proofs and Luna reviews.
check.py uses exact rational-function identities and independent blow-up
charts, plus direct monomial valuations for the beta=0 intersection control.
Its constant-Jacobian positive control is the original coordinate pair;
neither displayed geometric control is claimed Keller. The argument is
about a marked plane boundary chain, not a dimension-free invertibility
principle and not an application to the three-dimensional control.
