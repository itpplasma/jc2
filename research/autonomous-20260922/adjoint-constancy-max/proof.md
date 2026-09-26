# Constant adjoint spaces from connected source boundary

22 September 2026. Author: adjoint_constancy_max, Astra Max, after the
Low parameter-cancellation checkpoint. Base:
6e2009f43879cb7ca42826fbc6b2611b4dae53b5.
Status: AUTHOR-PROOF; fresh independent review required.

The reader is an independent mathematical reviewer. This note proves
constant-field descent inside the reviewed finite adjoint carrier for the
full source boundary and for the actual polynomial mate's pole marking.
The proof uses one fixed resolution, a connected boundary divisor, and
the exact residue coefficient in the original source coordinates. It does
not produce a unit section or prove an inverse identity.

## 1. Statement and original carrier

Let S=C[x,y], B=C[u], K=C(u), and L=C(x,y), where u is a nonsingular
polynomial of total degree d with geometrically integral generic fibre.
Let C_K be the smooth complete generic curve, and let E be the reduced
divisor of ALL points omitted from Spec(S tensor_B K). Set

    alpha=-dx/u_y=dy/u_x,
    V_d=C[x,y]_(total degree <=d-2),
    W_D={a in L : a alpha belongs to H0(C_K,omega(D))},
    M_D=W_D intersect S.

For d=1 take V_d=0. The convention is du wedge alpha=dx wedge dy.

**Theorem.** The equalities

    W_D=K (W_D intersect V_d),
    M_D=B (W_D intersect V_d)                           (1)

hold in each of these cases:

(a) D=E, the entire reduced source boundary;

(b) (u,v) is an actual polynomial Keller pair on this same S and D is
the reduced divisor of all poles of v on C_K.

In (b), D is not replaced by E. More generally the proof applies whenever
D is induced on C_K by an empty or connected reduced divisor in the
boundary of a fixed resolution of the polynomial pencil, as specified below.

The information beyond the finite-carrier theorem is descent of the full
geometric subspace from K to C. The consumer is the actual marked adjoint
module, whose source-unit ideal is already supplied by the reviewed
all-genus construction. The first checkpoint was a restriction map on
one fixed surface; Sections 2--3 prove its surjectivity and exact image.

## 2. One resolution and a connected-boundary restriction map

Resolve the rational map u:P2 --> P1 by finitely many point blowups
outside the original A2. Write

    pi:Y -> P2,     f:Y -> P1,     T=Y minus A2,
    L_infinity = strict transform of the original infinity line,
    F_infinity=f^*(infinity).

The surface Y is smooth and projective. Its reduced boundary T is a
connected SNC tree of projective lines. This follows inductively: a blowup
at a smooth boundary point attaches a vertex, and one at a crossing
subdivides an edge. No source point is blown up. The same construction
can resolve both polynomial maps u and v, without changing the source.

Point blowups preserve H1(O): their structure-sheaf pushforward is O
and their higher direct images vanish, since the exceptional fibre is P1.
Starting with P2 gives

    H1(Y,O_Y)=0.                                       (2)

Let R be an empty or connected reduced subdivisor of T, fixed over C,
and suppose its restriction to the generic f-fibre is exactly the
reduced marking D. A generic fibre is smooth and meets horizontal
boundary components transversely, away from boundary crossings.
Indeed their nonconstant maps to P1 are generically étale in
characteristic zero; vertical components meet no generic fibre.
This also verifies reducedness when the boundary points do not split
over K.

If R is nonempty, a global regular function on its proper irreducible
components is constant, and the constants agree at intersections.
Thus H0(R,O_R)=C. The sequence

    0 -> O_Y(-R) -> O_Y -> O_R -> 0

and (2) give H1(Y,O_Y(-R))=0. Serre duality on the smooth projective
surface then gives

    H1(Y,omega_Y(R))=0.                                (3)

For R empty this follows directly from (2) and duality.

To treat the generic fibre without choosing a special complex value,
introduce an independent transcendental t and work on Y_(C(t)).
The divisor F_t defined by f=t is the smooth complete generic curve.
Adjunction and Cartier restriction give the exact sequence

    0 -> omega_Y(R)
      -> omega_Y(F_t+R)
      -> omega_(F_t)(D) -> 0,                           (4)

now over C(t). Explicitly, tensor
0 -> O_Y(-F_t) -> O_Y -> O_(F_t) -> 0
by omega_Y(F_t+R), and identify omega_Y(F_t)|_(F_t) with omega_(F_t).
The vanishing (3) persists under this field extension, so the map
on global sections in (4) is surjective. It is the residue map, with
its sign fixed in Section 3.

## 3. Fixed numerators and the degree cutoff

Define the following C-vector space of rational functions on the
UNCHANGED source field:

    A_R={a in C(x,y) :
          a dx wedge dy belongs to
          H0(Y,omega_Y(F_infinity+R))}.                 (5)

Every a in A_R is polynomial. Both effective divisors F_infinity and R
are supported outside A2; hence the two-form in (5) is regular on A2.
The standard volume dx wedge dy trivializes its canonical sheaf, so
a belongs to C[x,y].

For a nonzero polynomial a, its order along L_infinity is -deg a.
The standard volume has order -3 there, and F_infinity has coefficient
d because u has pole order d along the original infinity line. The
coefficient of R there is either zero or one. Condition (5) therefore
implies

    -deg a-3+d+coeff_(L_infinity)(R) >= 0,
    deg a <= d-2.                                     (6)

Thus A_R is a fixed C-subspace of V_d. This bound is computed on the
strict transform of the original line; exceptional valuations impose
further fixed linear conditions but cannot weaken it.

On Y_(C(t)) there is an exact equality of divisors

    div(u-t)=F_t-F_infinity.

Multiplication by u-t consequently identifies

    H0(Y_(C(t)),omega_Y(F_t+R))
        with C(t) tensor_C H0(Y,omega_Y(F_infinity+R)).  (7)

This uses only extension of constants for global sections of a coherent
sheaf on the fixed projective Y. The field C(t) is not substituted for
the rational function u on Y until restriction to F_t.

By (5)--(7), every section on the middle term of (4) can be written

    [sum_i r_i(t) a_i(x,y)] dx wedge dy / (u-t),         (8)

where a_i belong to A_R and r_i(t) belong to C(t). Conversely every
such expression is a section there. On the source chart where u_y is
nonzero,

    dx wedge dy = du wedge (-dx/u_y)
                = d(u-t) wedge alpha.

With residue convention Res((d(u-t)/(u-t)) wedge eta)=eta|_(F_t),
the residue of (8) is exactly

    [sum_i r_i(t) a_i|_(F_t)] alpha.                    (9)

The alternative chart dy/u_x gives the same relative differential.
There is no parameter-dependent multiplier in this coefficient map.

Surjectivity of (4), together with (9), proves

    W_D=K A_R                                         (10)

after identifying t with the original base element u in the generic
function field L. In particular A_R is contained in W_D intersect V_d.
Conversely W_D intersect V_d is contained in W_D, so (10) proves the
first equality in (1).

This is the required parameter-cancellation statement on a single
fixed resolution. It does not assert that residues of arbitrary
monomials have constant values on moving horizontal intersections.
Their full admissible space is the image of the fixed global space
(5), and (3) proves that this image exhausts the logarithmic space.

## 4. Full boundary and actual polynomial mate

For case (a), take R=T. Its restriction to the generic fibre is exactly E,
including every omitted branch. The connectedness already proved makes
Sections 2--3 applicable.

For case (b), resolve BOTH polynomial maps on Y and define the reduced
union

    R=Supp(u^*(infinity)) union Supp(v^*(infinity)).     (11)

Both supports lie wholly in T because u and v are polynomials on the
entire original plane. Their generic affine fibres are geometrically
integral: the reviewed constant-field adapter applies separately to u
and v, whose differentials are nowhere zero for a Keller pair.

Stein factorization of the proper morphism u:Y->P1 has intermediate
curve equal to the normalization of P1 in the relative algebraic closure
of C(u) in C(x,y). That closure is C(u), so the intermediate finite
map is birational to the normal P1 and is an isomorphism. All proper
u-fibres are therefore connected. The same holds for v. This statement
concerns the projective morphisms on Y, not properness of the original
affine Keller map.

Their infinity fibres have connected reduced supports. Both contain
L_infinity, with respective positive multiplicities deg u and deg v:
a boundary point blowup preserves the valuation at the strict transform
of the original line. Hence their reduced union R in (11) is connected.

On the generic u-fibre, u^*(infinity) contributes nothing. The remaining
horizontal components of v^*(infinity) are exactly the poles of the
restricted rational function v; vertical components disappear. Taking
reduced support restricts to coefficient one at each corresponding
generic boundary point, by the transversality in Section 2. Thus

    R|_(C_K)=D

with the COMPLETE mate-polar marking and no additional nonpolar point.
Sections 2--3 now give the actual marked descent in (1).

This two-map use of polynomiality is essential to this application.
For a rational mate, pole components may lie in A2; their inclusion
would not yield a boundary R, and (5) need not consist of source
polynomials. No theorem for every rational-mate marking or every
arbitrary boundary subset is asserted.

## 5. Literal lattice and surviving producer

Put U_D=W_D intersect V_d, a finite-dimensional C-space. The reviewed
finite-carrier theorem supplies

    (K V_d) intersect S=B V_d,
    M_D=W_D intersect B V_d.                           (12)

To compute this last intersection, extend a C-basis of U_D to a
C-basis of V_d. The degree bound makes that whole basis independent
over B and K inside S and L: alternatively use the reviewed fact
that V_d injects into S/(u-c) for every c. In this basis W_D=K U_D,
so intersecting its coordinate subspace with B V_d gives B U_D.
This proves the second equality in (1) on the entire original source,
including every special fibre.

Thus the full marked lattice has a basis of fixed polynomials of
degree at most d-2. The geometric adjoint conditions can be expressed
by a matrix over C in this finite carrier. The theorem supplies an
existence and restriction-image argument; it does not compute that
matrix for an arbitrary Keller pair.

For an actual Keller source, the independently reviewed unit-ideal
property now says that U_D generates the source unit ideal. It still
does not produce a unit member of U_D. For example a constant
two-dimensional polynomial space spanned by x and xy-1 generates
the unit ideal without containing a nonzero constant. That abstract
example is not offered as a geometric marked-space control.

FIRST REMAINING GAP: use the actual adjoint equations and polynomial
mate to obtain a nowhere-vanishing member of U_D, or a different
universal contradiction. Constant-field descent alone is not that
producer. Neither an inverse identity nor a Keller counterexample
is claimed here.

The dimension-two step pairs H1 with H1 by duality on a rational
surface, then applies adjunction and residue to a curve fibre. Fibres
in the reviewed three-dimensional control are surfaces. This argument
gives no corresponding coefficient theorem or inverse assertion there.

## 6. Dependencies and verification

This proof extends the reviewed finite carrier and reuses its literal
source saturation. It reconstructs the two-pole connectedness argument,
also independently supplied at author level in
../two-map-pole-boundary-low/proof.md. That input and this combined
coefficient theorem require fresh independent review; author agreement
is not evidence promotion.

Source-pinned context:

- ../adjoint-carrier-low/proof.md and review-astra/review.md;
- ../adjoint-constancy-low/checkpoint.md and freeze.json;
- ../universal-two-map-geometry-max/01-directional-ramification-bound.md,
  Section 3, and its review-astra/review.md;
- ../two-map-pole-boundary-low/proof.md;
- ../briancon-volume-low/review-astra/review.md;
- ../../../docs/control-normalization.md.

Primary statements and proofs read on 22 September 2026:

- [Stacks, Lemma 54.4.3](https://stacks.math.columbia.edu/tag/0C5H)
  resolves a rational map from a regular surface to a proper target by
  point blowups away from its regular domain. Apply it to P1, or to
  P1 times P1, while retaining A2.
- [Stacks, Lemma 50.17.1](https://stacks.math.columbia.edu/tag/0FUC),
  with differential degree zero, gives the structure-sheaf pushforward
  for a smooth point blowup and identifies higher direct images with
  those of its exceptional P1. Their vanishing gives (2) by Leray.
- [Stacks, Section 48.27](https://stacks.math.columbia.edu/tag/0FVU),
  Lemma 48.27.1 and Remark 48.27.6, gives surface Serre duality with
  the invertible sheaf O_Y(-R), precisely the pairing used in (3).
- [Stacks, Lemma 48.15.5](https://stacks.math.columbia.edu/tag/0BQZ)
  gives Cartier adjunction. Here its codimension-one case, or the
  local regular-parameter calculation, identifies the quotient in (4).
- [Stacks, Theorem 37.53.5](https://stacks.math.columbia.edu/tag/03H2)
  gives Stein factorization with connected fibres and the
  normalization description used in Section 4.

The Briançon automorphism calculation in cas-briancon-low/ eliminated
one proposed falsifier but is not a dependency of this theorem. No
finite experiment or formal verification is used as a universal proof.
freeze.json records the exact base, worktree patch digest, proof hash,
and context hashes. Only this assigned directory is written; no
authoritative status, shared index, commit, or push is changed.
