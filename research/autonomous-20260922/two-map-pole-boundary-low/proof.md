# Connected pole boundary for an actual polynomial pair

22 September 2026. AUTHOR-PROOF; independent review required.
Owner: two_map_pole_boundary_low. Source base and input digests are in
freeze.json. Reader: the author and independent reviewer of the global
marked-adjoint residue adapter.

## Statement and consumer

Let (u,v) be a polynomial Keller pair on the unchanged source
X=Spec C[x,y]. Choose a sequence of point blowups over the line at infinity
in P2 giving a smooth projective surface Y on which both rational maps
extend to morphisms u,v:Y->P1. Write L for the strict transform of the
original line at infinity, and set

    B_u=(u^*(infinity))_red,
    B_v=(v^*(infinity))_red,
    B*=B_u union B_v,

where the union is reduced. Then B* is a connected nonempty reduced SNC
divisor in Y-X and contains L. These conclusions persist under further
point blowups in the boundary, with B* recomputed from the pulled-back
maps. Moreover

    H1(Y,O_Y(-B*))=0,
    H1(Y,omega_Y(B*))=0.                              (1)

Let K=C(u) and C_K=Y x_(P1_u) Spec K. It is the smooth projective
completion of the generic affine source fibre. If D is the reduced pole
divisor of the actual mate v on C_K, then

    B*|_(C_K)=D                                      (2)

as reduced effective Cartier divisors. Thus D is exactly the mate-pole
marking, which need not contain every omitted source point.

For every sufficiently general finite c, let F_c=u^*({c}) be the
fibre u=c, and D_c=B*|_(F_c). The usual residue sequence gives a
surjection

    H0(Y,omega_Y(F_c+B*)) -> H0(F_c,omega_(F_c)(D_c)). (3)


Original carrier: X itself, embedded as the same open subset of Y.
Information beyond a one-map boundary: polynomiality of both outputs
makes both pole divisors boundary-supported, and their common original
infinity component connects their union. Consumer: the global residue
adapter for the reviewed finite adjoint carrier. First checkpoint: the
two infinity fibres are connected and intersect. This note proves that
checkpoint and (1)--(3); it asserts no coefficient constancy, source ideal
generation, or inverse identities.

## Resolution and connectedness

Both maps are regular on X. Elimination of the indeterminacies of their
pencils therefore uses only point blowups outside X. Starting with the
smooth divisor L_infinity in P2, the reduced total boundary remains SNC:
a blowup at a smooth boundary point attaches its exceptional curve, and
a blowup at a boundary crossing separates the two strict transforms and
inserts the exceptional curve. Each component remains smooth. Thus any
reduced union of boundary components, in particular B*, is SNC. Resolving
the second map after the first preserves regularity of the first map.

The reviewed generic-integrality adapter applies separately to u and v:
their differentials have no zeros because Jac(u,v) is a nonzero constant.
Consequently C(u), respectively C(v), is algebraically closed in C(x,y),
and their generic affine fibres are geometrically integral. The adapter
is Section 3 of the directional ramification proof, with its independent
review; no assertion about every special affine fibre is needed.

Apply Stein factorization to the proper morphism u:Y->P1. Its finite
factor has function field the relative algebraic closure of C(u) in
C(Y). This is C(u). The intermediate curve is the normalization of P1
in this field and therefore is P1 itself. Equivalently its finite map to
the normal curve P1 is birational and an isomorphism. Thus all fibres of
u:Y->P1 are geometrically connected. The same argument applies to v.
In particular, the reduced supports B_u and B_v of the infinity fibres
are connected. Properness here is only the properness of the projective
surface maps; it does not assert properness of X->A2 or X->A1.

For a nonconstant polynomial f of degree d, the divisorial valuation
along the original infinity line is ord_(L_infinity)(f)=-d. Indeed, in
its homogenization f=F_d/Z^d, the numerator is nonzero at the generic
point of Z=0. Point blowups leave this valuation unchanged on the strict
transform L. Therefore L occurs with positive multiplicity in both
u^*(infinity) and v^*(infinity). Their connected reduced supports meet
along L, proving that B* is connected. Because neither polynomial has
an affine pole, B* is wholly contained in Y-X. This argument reapplies
after every further boundary blowup; it requires no inclusion of all
vertical boundary components in B*.

## Restriction to the generic fibre

The generic projective fibre is smooth by generic smoothness in
characteristic zero and is geometrically integral by the reviewed
adapter and its dense affine open. Every u-vertical component of B*
disappears on that fibre; this includes all of B_u. Its remaining
components are precisely the u-horizontal components of B_v.

Each such boundary component E maps finitely and nonconstantly to P1_u.
Its generic extension of function fields is separable in characteristic
zero. Away from the finitely many branch values, boundary crossings, and
singular fibres, E therefore meets F_c transversely at distinct points.
Over K the reduced Cartier divisor B_v restricts to the sum of the
corresponding separable closed points, each with coefficient one. This
also follows by localizing at the generic point of E: a reduced local
equation of E remains a uniformizer on the generic fibre.

The full Cartier divisor v^*(infinity) restricts to the pole divisor of
v|_(C_K), with its original positive pole orders. Taking its reduced
support thus gives precisely B*|_(C_K), establishing (2). In particular
no boundary component on which v is finite creates a marked point. Since
Jac(u,v) is nonzero, v is nonconstant on the generic u-fibre, so D is
nonempty. The same description holds on sufficiently general F_c.

## Cohomology and residue

The surface Y is obtained from P2 by point blowups, so H1(Y,O_Y)=0.
For completeness, a blowup of a smooth surface at a point has pushforward
of its structure sheaf equal to O and higher direct image R1 equal to
zero; Leray therefore preserves H1(O), beginning with H1(P2,O)=0.

Every global regular function on a proper integral curve over C is
constant. A global section of O_(B*) is therefore constant on each
irreducible component; the constants agree at intersections. The
connectedness and reducedness of B* imply H0(B*,O_(B*))=C. Also
H0(Y,O_Y)=C. Since B* is an effective Cartier divisor on the smooth
surface, the exact sequence

    0 -> O_Y(-B*) -> O_Y -> O_(B*) -> 0

has an isomorphism C->C in degree zero followed by H1(Y,O_Y(-B*))
and H1(Y,O_Y)=0. Hence H1(Y,O_Y(-B*))=0. Serre duality on the smooth
projective surface identifies its dual with H1(Y,omega_Y(B*)), proving
(1). No vanishing of H1(B*,O_(B*)) is required.

For a general smooth fibre F_c transverse to B*, tensor the Cartier
restriction sequence by omega_Y(F_c+B*). Adjunction identifies its
quotient with omega_(F_c)(D_c), giving

    0 -> omega_Y(B*) -> omega_Y(F_c+B*)
      -> omega_(F_c)(D_c) -> 0.

The second vanishing in (1) proves (3). It is a finite-dimensional
surjectivity statement on this fixed surface, without a conclusion about
the dependence of a residue coefficient on c.

## Scope, sources, and controls

The imported Stein theorem was checked at its complete statement and
proof: [Stacks, Theorem 37.53.4, tag 03H0]
(https://stacks.math.columbia.edu/tag/03H0), on 22 September 2026. Its
hypotheses apply because Y is projective over C and P1 is Noetherian.
The duality specialization was checked in [Stacks, Section 48.27]
(https://stacks.math.columbia.edu/tag/0FVU), Lemma 48.27.1 and Remark
48.27.6: use dimension two and the invertible sheaf O_Y(-B*).

This lemma needs the unchanged affine plane, the polynomial mate, and
generic integrality of each polynomial. It does not extend as stated to
a rational mate with affine poles: its pole divisor could then meet X.
It makes no identification of B* with the entire boundary. For example,
an extra blowup at a finite-finite boundary point produces a boundary
component absent from both infinity fibres and unnecessary for the proof.

The closest generic marking obstruction is the distinction between all
source punctures E and the proper subdivisor D in the reviewed adjoint
carrier. Equation (2) preserves that distinction exactly. A disconnected
chosen subunion would instead contribute a nonzero cokernel of
H0(O_Y)->H0(O_B), so connectedness cannot be omitted from this argument.
The dimension-two step is Serre duality pairing H1 with H1 on a rational
surface, followed by adjunction to a curve fibre. No higher-dimensional
inverse theorem follows, and this note proves no assertion of JC2.
