# Actual-complement rigidity and the two-cone source-end criterion

21 September 2026. Independent T123 lane; AUTHOR-PROOF, review pending.
Initial source: jc2@ea95f6789564ec3080c00603566768da4533685e.
Refresh: d2a1f20c3f8511f538c3c4c9e21bf158384bd9dd. The intervening
changes concern the parallel nodal-contact and special-infinity tasks;
no existing T123 proof is replaced. Universal JC2 remains OPEN.

## Contract and actual-source interface

This packet resolves the actual-gluing question for a specified Seifert
piece with two exceptional fibres. It does not classify all possible
source ends. Its input is an ACTUAL decomposition

    Z = M union C_1 union ... union C_c

along the boundary tori of a connected, compact, orientable Seifert
submanifold M. In a source application Z is the canonical collared source
end; the relative embedding and incidence identification must be supplied
by C/03 and C/65 at their independently established scope. A manifold
constructed from an abstract monodromy passport is not this input.

The earlier T123/01 used Fox reembedding to decide whether M embeds
SOMEWHERE in S^3. That does not determine the complements in the actual
embedding. Here noncyclic partial-boundary quotients force the ACTUAL
complements to be solid tori. The resulting filling criterion uses their
actual meridians, not invented missing-component framings.

## 1. A general actual-complement test

Let M be a connected compact smooth three-submanifold of S^3 with
boundary T_1,...,T_b, all tori, b>=1. Define

    Q_j(M) = pi_1(M) / << image pi_1(T_l), l != j >>.       (1)

If Q_j(M) is noncyclic, the actual complementary component incident
with T_j is a solid torus.

Proof. There are exactly b complementary components, each incident with
one boundary torus. Indeed the incidence graph has one M vertex, c
complementary vertices and b edges. Van Kampen, killing every vertex
group, gives a surjection pi_1(S^3) -> F_(b-c). The graph is connected,
so b>=c; triviality gives b=c and every complementary vertex has degree
one. This also excludes one complementary component joining two tori.

Name these components C_1,...,C_b. Put

    W_j = M union_(l != j) C_l.

The van Kampen presentation gives a surjection pi_1(W_j) -> Q_j(M):
kill the C_l groups and all their attaching torus images. No injectivity
of the boundary-group maps is assumed. Thus W_j is not a solid torus if
Q_j(M) is noncyclic. The classical embedded-torus theorem says that an
embedded torus in S^3 bounds a solid torus on at least one side. The two
sides of T_j are W_j and C_j, hence C_j is the solid torus. QED.

The conclusion concerns the original embedding. Fox reembedding and
preservation of incompressibility under unspecified attachments are not
used. Noncyclicity is sufficient, not a characterization of all cases.

## 2. Application to Seifert pieces

Suppose M has orientable base of genus g, b>=1 boundary circles and s
exceptional fibres of orders alpha_i>=2. Fix an oriented regular fibre
h and section loops q_i,d_j, with

    h central, q_i^alpha_i h^beta_i=1,
    product_l [a_l,b_l] product_i q_i product_j d_j=1.      (2)

The section can be chosen in this convention because b>=1. Its integer
obstruction is absorbed into a boundary section; beta_i and later slopes
must be transformed together if the section changes.

For b>=2, killing every boundary-torus group except T_j kills h and all
d_l except d_j. The product relation eliminates d_j. Consequently

    Q_j(M) = F_(2g) * C_(alpha_1) * ... * C_(alpha_s).     (3)

For b=1, Q_1=pi_1(M), and its quotient by h is the group in (3). Thus if
g>=1 or s>=2, all Q_j are noncyclic. Section 1 forces every actual
complementary component to be a solid torus.

For the surviving planar TWO-CONE case this gives precisely the
missing actual-complement conclusion. It makes no such assertion for
planar pieces with zero or one exceptional fibre.

The familiar coarse obstruction still applies: killing ALL boundary
subgroups gives the capped-base orbifold group. If g>=1 this has a
nontrivial surface-group quotient; if s>=3 it has a nontrivial triangle
group quotient. Hence an embedded M must have g=0 and s<=2. With s=2
the cone orders must be coprime. These observations do not determine the
actual filling meridians; the next section retains them.

## 3. Exact T3 criterion with the actual attachment data

Let M have base a planar surface with b>=1 boundary circles and two
exceptional pairs (A,beta_1),(B,beta_2), with A,B>=2 and primitive pairs.
Use the common section convention

    q_1 q_2 d_1 ... d_b=1,
    q_1^A h^beta_1=q_2^B h^beta_2=1.                    (4)

Let Z be any closed connected oriented manifold obtained by the ACTUAL
complementary pieces. Then Z is diffeomorphic to S^3 if and only if:

1. There are b complementary pieces and each is a solid torus attached
   to its one boundary torus.
2. Its actual primitive compressing meridian, expressed in (d_j,h), is
   d_j^a_j h^t_j with |a_j|=1.
3. Normalize every slope by inverting the whole word when a_j=-1.
   Writing the resulting slopes d_j h^u_j, one has

       | A B sum_j u_j + B beta_1 + A beta_2 | = 1.       (5)

Necessity of (1) is Section 2 and the incidence argument. If an actual
piece is not a solid torus, T3 already fails; one may not replace it by
a different reembedded complement.

To prove (2), first suppose one meridian is a fibre slope. Its primitive
word is h or h^-1. After h=1, eliminate that boundary generator using
(4), and send the other boundary generators to 1. The filled group still
surjects onto C_A*C_B, so cannot be the trivial group of S^3.

If no slope is a fibre slope, the Seifert fibration extends across every
solid torus. A slope with |a_j|>1 adds an exceptional fibre of that order.
Together with the two existing exceptional fibres this gives at least
three cones. The closed orbifold quotient has a nontrivial triangle
quotient, excluding S^3. Therefore all |a_j|=1.

For these regular fillings, eliminate d_j=h^-u_j from (4). Abelianization
on q_1,q_2,h has presentation matrix

    [ A  0  beta_1 ]
    [ 0  B  beta_2 ]
    [ 1  1  -sum u_j ].

Its determinant is -(A B sum u_j+B beta_1+A beta_2). This proves the
necessity of (5). Conversely all fillings are regular, so the filled
Seifert manifold is over S^2 with exactly two exceptional fibres. It is
a union of two solid tori, hence a lens space, allowing S^2 x S^1.
For this genus-one gluing, determinant of absolute value one gives S^3.
This proves sufficiency. No general homology-sphere-to-sphere inference
is used.

Nontriviality of the triangle quotient can, if desired, be checked by the
explicit PSL_2(C) construction already in T123/01 and C/65: matrices with
traces 2cos(pi/p), 2cos(pi/q), 2cos(pi/r) give nontrivial elements of the
three prescribed orders. Thus coprime orders do not remove this step.

## 4. Why the extra actual information matters

Let K be a trefoil, M_1 and M_2 its exteriors. Glue their boundary tori
by interchanging meridian and preferred longitude (an orientation-
reversing unimodular boundary map). The resulting closed Z has H_1=0:
each longitude dies in its own exterior's abelianization, and the gluing
then kills both meridians. Each M_i individually embeds in S^3 and has
planar base with two coprime exceptional orders, 2 and 3.

Nevertheless Z is not S^3. The boundary subgroups inject into the two
knot groups. Explicitly write the trefoil group as

    <x,y | x^2=y^3>, h=x^2=y^3,
    m=x y^-1, ell=h m^-6.

Modulo h it is C_2*C_3, and m is a cyclically reduced word of infinite
order. If m^r ell^s=1, this quotient forces r=6s; then h^s=1, and
abelianization forces s=0. Thus <m,ell> is Z^2. Normal form for an
amalgamated free product makes this Z^2 inject into pi_1(Z). In
particular pi_1(Z) is nontrivial. Equivalently Section 2 excludes S^3
because the actual complement of M_1 is the nonsolid knot exterior M_2.

This is an actual gluing countercontrol, not a Keller source, and it
makes no claim about the existence of a simply connected acyclic
four-manifold bounded by Z. It demonstrates why intrinsic embeddability
and H_1(Z)=0 are insufficient for T3.

The two-cone hypothesis is sharp for actual-complement rigidity. A
T^2 x I collar of a knotted torus in S^3 has a planar annular Seifert
base and no exceptional fibres. One actual complementary component is
the nontrivial knot exterior. Formula (3) is then cyclic/trivial and
Section 1 makes no invalid solid-torus conclusion.

## 5. What this resolves and what remains

This is a complete actual T3 criterion in the two-cone decomposition
category, once the actual cap topology and boundary meridians are known.
It eliminates the ambiguity between reembedding and the source's own
attachments. Root/cover passports without these attachments remain
insufficient inputs. A following packet extracts meridians from explicitly
marked linear plumbings; nonlinear pieces need their own topology test.

For the universal JC2 frontier the unresolved steps are still:

* identify such an actual piece and all its complementary source pieces;
* export their meridians in the SAME oriented section/fibre basis;
* exclude degree-mu>1 actual records satisfying (5), or handle the zero/
  one-cone and multiple-piece cases by another source argument.

In particular this packet does not assume that all higher singularities,
all special-infinity links, or all reducible nongraph sources have two-cone
exteriors. It supplies an exact actual-gluing consumer, not their coverage.

## 6. Imports, provenance, and review handoff

Primary mathematical exposition inspected in this session: Allen Hatcher,
Notes on Basic 3-Manifold Topology, https://pi.math.cornell.edu/~hatcher/3M/3M.pdf:
Section 1.2, item (4), printed p.11, the embedded-torus theorem; Section 2.1,
printed p.25, extension of a Seifert fibration across non-fibre fillings;
printed p.31, the two-solid-torus description of lens spaces. The relevant
PDF pages were visually inspected. Original Alexander papers were not read.
Van Kampen, free-product normal forms and the displayed determinant are
used with their explicit hypotheses above, not as software computations.

Novelty: NOVELTY-UNRESOLVED. This can be classical Seifert-submanifold
geometry; no priority claim is made. The intended contribution to this
repository is the actual-complement argument and its precise T123 use.

Review must independently check every boundary quotient, the actual
embedding assumption, the fibre/non-fibre cases, the section convention,
and source applicability. No independent review, Lean certificate,
repository gate, or universal JC2 completion is claimed.
