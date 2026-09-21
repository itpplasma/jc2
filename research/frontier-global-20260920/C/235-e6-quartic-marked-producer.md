# Actual E6 quartic: common-face node marking and source support

Author candidate, 21 September 2026. Scratch only; independent review required.
Mode: DISCOVER / exact geometric producer with a triangular support repair.

TERMINAL CLAIM: the two exceptional fibres of the polynomial below cannot be
the COMPLETE nonproper-value divisor of a Keller map of degree mu>1.
ESTABLISHED INPUTS: actual-source C31 retention/Euler and C126 node separation.
NEW OBLIGATION: based geometry, not merely the unbased E6 incidence graph.
CHECK: explicit real double, ribbon tails, positive local meridians, exact
free-word certificates, then a source-support proof retaining original labels.
NON-CLAIMS: no universal nodal-pencil classification, infinity transport,
source realization from an abstract action, or unrestricted JC2 conclusion.

Frozen dependencies (SHA256):

- Previous author packet `astra-general-disjoint-nodal-source.md`:
  `c0f74a1e2f2e61389480a36eb5de62df21794fa91d5777acfca7ffa99b199b34`.
  That packet is unchanged. Its strict spider arm hypothesis is NOT silently
  applied here; section 6 below proves the required triangular variant.
- C/31-local-retention-and-source-euler.md:
  `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`.
- C/126-luna-review-t123-branch-separation.md:
  `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`.

## 1. Exact polynomial and absence of an infinity contribution

Put G(x)=x^3-(9/4)x, c=3sqrt(3)/4, and use the polynomial

    K(x,v)=G(x)+v^4-6(x-3/2)v^2
          =(v^2-3(x-3/2))^2+G(x-3).

This is the earlier H after the legal complex linear change y=i v.
Its critical points and values are:

    v=0, x=+sqrt(3)/2:       -c;
    v=0, x=-sqrt(3)/2:       +c;
    v^2=3(x-3/2), x=3+sqrt(3)/2:  -c (two points);
    v^2=3(x-3/2), x=3-sqrt(3)/2:  +c (two points).

All six points are real. At v=0 the Hessian is diagonal and nondegenerate.
At v!=0 its vv entry is 8v^2 and its Schur complement is 6(x-3).
Consequently the three -c points are real minima and the three +c points
are real saddles. There are no other critical points.

The projective fibre has equation

    V^4-6XV^2Z+9V^2Z^2+X^3Z-(9/4)XZ^3-tau Z^4=0.

Its unique infinity point is [1:0:0], with derivative in Z equal to 1.
The total projective family is a proper smooth family of curves away from
the six finite nodes, with this smooth marked section at infinity for EVERY
finite tau. A collar of the section is trivial over a disk containing both
critical values. Thus the affine family over B=C\{-c,+c} is genuinely a
bundle of genus-three, one-puncture surfaces: use a horizontal field on the
proper family preserving the infinity section and then remove the section.
This proves the needed absence of finite-value monodromy from infinity here;
no general inference from a zero Suzuki index is used.

Every fibre is irreducible and reduced. Indeed every projective curve
component meets the line at infinity, whereas the fibre is smooth with only
one branch there. Each exceptional quartic has exactly three nodes, so its
normalization is P^1 and its affine normalization is A^1. The two fibres are
disjoint. Write D_-=K^-1(-c), D_+=K^-1(+c), U=C^2\(D_- union D_+).

## 2. Actual six vanishing curves, not an inferred ADE graph

At tau=0, the real fibre has four circles after projective completion.
One is unbounded in the affine chart, over x<=-3/2. The other three are:

- a central oval over 0<=x<=3/2;
- an upper and a lower oval over 3<=x<=9/2.

For direct verification solve

    v^2=3(x-3/2) +/- sqrt(-G(x-3)).

On [0,3/2] only the plus sign is nonnegative; its two real v branches join
at the endpoints. On [3,9/2] both signs are positive, giving the upper and
lower ovals. The remaining real branches form the unbounded component.
There are no further real points: the signs of G(x-3) and G(x) decide all
remaining intervals. The three minimum vanishing circles transported from
-c to 0 along the real interval are exactly these compact ovals. Call them
z (central), a (upper), and d (lower).

Complex conjugation on the compact genus-three fibre has these four fixed
circles. Its quotient Q has four boundary components and Euler characteristic
-2. Classification of compact surfaces forces Q to be the orientable
four-holed sphere: the nonorientable formula would give crosscap number 0.
The complex fibre is the double of Q. Removing a small disk at infinity
leaves the genus-three surface with one boundary used below.

The three +c saddle vanishing circles can be transported simultaneously
and conjugation-equivariantly down to 0. They are mutually disjoint; each
has exactly two real fixed points, by the real Morse local model and real
transport. The real merging loci determining their endpoint components are

    v=0, -3/2<=x<=0;
    v=+sqrt(3(x-3/2)), 3/2<=x<=3;
    v=-sqrt(3(x-3/2)), 3/2<=x<=3.

On these arcs K equals G(x), G(x-3), G(x-3), respectively, with the unique
interior maximum +c. The first merges the outer circle and z; the other two
merge z with a and d. At the shared displayed endpoint (3/2,0), separate
the two endpoints slightly on z; the actual transported arcs are disjoint.
In Q the three saddle circles are doubles of disjoint proper arcs joining
precisely these boundary components. Call the doubled curves p,b,c_0,
respectively. Hence their actual intersections are

    p--z--b--a,  and z--c_0--d,

with every indicated crossing transverse once and no others. Possible
winding of an arc in Q does not create an assumption: the simultaneous
actual arcs themselves define this ribbon spine and its marking.

The union has five vertices, ten edges, and free fundamental-group rank six.
With rows (z,a,d), columns (p,b,c_0), its oriented intersection matrix can be
chosen as [[1,1,1],[0,1,0],[0,0,1]], whose determinant is 1. Thus its regular
neighbourhood has genus three and ONE boundary component. Its complement
in the one-boundary fibre is an annulus. In particular there is one common
face from which all the based access tails below can be drawn.

## 3. Fixing stable letters, tails, and positive node signs

Choose x=-R with R sufficiently large. On a disk containing -c,0,+c the
formula

    v(tau)=sqrt(3(-R-3/2)+sqrt(tau-G(-R-3)))

has single-valued branches positive at tau=0; increasing R guarantees both
radicands stay away from zero. This is an actual affine section of K.
Choose its point at 0 as basepoint and connect through the outer face to the
boundary of the ribbon spine. Let s,t be the lifts by this section of positive
base meridians about -c,+c. They are positive smooth meridians of D_-,D_+.

We multiply paths in traversal order, left to right. If h is geometric
transport around a base loop, its square homotopy gives q s=s h(q), so
CONJUGATION s q s^-1 is h^-1(q). The same convention is used in every word
below. Positive geometric transport is a positive twist at each corresponding
node. Outside disjoint node collars it is the identity: the proper family
with those Milnor collars removed extends smoothly over the critical disk.

For every vanishing curve choose a tail through the common face to a midpoint
away from crossings, and orient its based loop q so the tail lies on its
LEFT side. The positive meridians of the two local branches, transported by
this tail and the critical-value path, are exactly

    (s,q^-1 s) for q on an oval;  (t,q^-1 t) for q on a doubled arc.       (3.1)

Here is the sign and common-frame verification. In the node chart uv=epsilon,
take q to be the positively oriented u-circle. Its left side is the inner
u end, corresponding to the branch u=0. The first meridian is m_u; the
other is m_v; and the fibre loop is q=m_u m_v^-1. Hence m_v=q^-1 m_u.
The tail outside the node collar is fixed in the complementary trivialization,
so its m_u is the SAME stable letter s (or t), not an unspecified conjugate.
Reversing an initial core orientation merely exchanges the two branch ends;
the left-tail rule fixes which end is first. The section and the one common
face make these choices simultaneously for all six nodes. Each pair in (3.1)
consists of conjugate positive meridians, since its fibre D_- or D_+ is
irreducible. This uses actual component paths, not a guessed Artin relation.

## 4. Reconstructible ribbon marking and the based words

Number the intersections (z,p),(z,b),(z,c_0),(a,b),(d,c_0) by 0,...,4.
The directed edges and their endpoints are

    1:0->1, 2:1->2, 3:2->0, 4:0->0,
    5:1->3, 6:3->1, 7:2->4, 8:4->2, 9:3->3, 10:4->4.

The oriented raw curves are z=(1,2,3), a=(9), d=(10), p=(4), b=(5,6),
c_0=(7,8). Choose their orientations so all A/B crossings are positive;
the tree permits this. Interchanging the equal-length arms if necessary
gives counterclockwise rotations

    (1,4,-3,-4), (2,5,-1,-6), (3,7,-2,-8),
    (9,6,-9,-5), (10,8,-10,-7).

The face boundary, with the face on its right, is the single signed cycle

    beta=(1,-6,-9,6,2,-8,-10,8,3,-4,-3,7,10,-7,-2,5,9,-5,-1,4).

Collapse the tree edges 1,2,5,7. The remaining edge labels 3,9,10,4,6,8
are raw free generators (z,a,d,p,b,c_0). The basepoint is the start of beta.
For the new generators (Z,A,D,P,B,C), follow beta in its face to the midpoint
at positions (8,2,6,9,1,5), zero-indexed, then traverse the corresponding
curve OPPOSITE to that signed boundary edge, returning along the tail.
These are precisely the left-tail loops of section 3. Midpoint subdivision
is literal: collapse the first half-edge in the beta direction along with
the old tree. This removes any endpoint-insertion ambiguity.

For short raw words put U_0=b^-1 a^-1 b and V_0=U_0 c_0^-1 d^-1 c_0.
The resulting six loops are

    Z=V_0 z^-1 V_0^-1,       A=b^-1 a b,
    D=U_0 c_0^-1 d c_0 U_0^-1,
    P=V_0 z p z^-1 V_0^-1,   B=b,   C=U_0 c_0 U_0^-1.

They form a FREE basis, not just a homology basis: the inverse substitutions
are

    z=A D Z^-1 D^-1 A^-1,   a=B A B^-1,
    d=A C D C^-1 A^-1,     p=A D Z P Z^-1 D^-1 A^-1,
    b=B,                   c_0=A C A^-1.                         (4.1)

Let S(q)=s q s^-1 and T(q)=t q t^-1. With the path convention in section 3,
the resulting table is

    S(Z)=Z, S(A)=A, S(D)=D,
    S(P)=Z P,
    S(B)=A D Z D^-1 A^-1 B A^-1,
    S(C)=D Z D^-1 C D^-1;

    T(P)=P, T(B)=B, T(C)=C,
    T(Z)=D^-1 C^-1 A^-1 B^-1 A D Z P^-1,
    T(A)=B A, T(D)=C D.                                      (4.2)

Here is a word-level derivation independent of a claimed ADE presentation.
The raw crossings have positive A/B intersection. Inverse geometric
transport inserts A^-1 into a positively traversed B at an A crossing,
and B into a positively traversed A at a B crossing; reverse both signs
when the traversed orientation reverses. Start at the selected midpoint,
not at the vertex: when travelling opposite beta the first insertion occurs
at the FIRST vertex reached and there is none after the final half-edge.
The face tails are fixed by the opposite-colour twists. Applying this rule
to the six selected loops gives the opposite-colour images in raw words:

    T(Z)=V_0 c_0^-1 b^-1 p^-1 z^-1 V_0^-1,
    T(A)=a b,
    T(D)=U_0 d c_0 U_0^-1,
    S(P)=V_0 p z^-1 V_0^-1,
    S(B)=z^-1 a^-1 b,
    S(C)=U_0 z^-1 d^-1 c_0 U_0^-1.

Substituting (4.1) gives (4.2). The first raw image can equivalently be read
as b^-1 a^-1 b c_0^-1 d^-1 b^-1 p^-1 z^-1 V_0^-1; the extra c_0^-1
above cancels the last c_0 of V_0. This makes its ribbon crossing order
explicit rather than inferring it from the desired support identities.

The affine bundle exact sequence and the actual section imply that
s,t,Z,A,D,P,B,C generate pi_1(U). No quotient presentation or Artin
isomorphism is needed. In particular the eventual source action of these
eight elements is transitive because the actual covering is connected.

## 5. Checks and the exact departure from the strict spider condition

The six positive node pairs in this marking are

    (s,Z^-1 s), (s,A^-1 s), (s,D^-1 s),
    (t,P^-1 t), (t,B^-1 t), (t,C^-1 t).                      (5.1)

The three leaf relations, directly from (4.2), are

    Z^-1 s=P s P^-1, B^-1 t=A t A^-1, C^-1 t=D t D^-1.     (5.2)

The D--C arm gives Z in <s,t,D,C>; explicitly

    Z=D^-1 (s C s^-1) D C^-1 D.

The A--B arm instead gives the conjugate

    D Z D^-1=A^-1 (s B s^-1) A B^-1 A.                    (5.3)

We do NOT infer Z in <s,t,A,B>. The frozen strict spider theorem's arm
hypothesis is therefore not claimed. Section 6 is the needed small repair.

The independently replayable free-word script
`astra-e6-marking-certificate.py` checks mutual basis inverses, exact inverse
automorphisms, all six raw insertion words, the three leaf identities, and
preservation of the based boundary word. It also rejects a sign reversal,
a deleted-whisker table, and a wrong inverse. In this basis the boundary is

    P^-1 D^-1 C D C^-1 A^-1 B A B^-1 A D Z P Z^-1 D^-1 A^-1.

The oracle is free reduction in a free group, not a finite permutation
search. These checks certify algebra, NOT the real/pencil marking proof;
that is an independent geometric review scope.

## 6. Triangular E6 support theorem, with proof

Let the eight marked elements act transitively on a finite set Omega of
size mu>1. Assume the six pairs (5.1) have disjoint moved supports and the
two entries of each pair are conjugate. Assume (4.2); in fact only its
three leaf and two internal-arm relations are used. Then

    |Fix(s)|=|Fix(t)|=mu/2.                                 (6.1)

Proof. Put u=|Supp(s)|, w=|Supp(t)|. For q in {Z,A,D}, write
c_q=q^-1 s. Since s,c_q have disjoint supports and each has support size u,

    Supp(q)=Supp(s) disjoint-union Supp(c_q), |Supp(q)|=2u.

The same argument gives |Supp(q)|=2w for q in {P,B,C}, with Supp(t)
contained in each. This uses the positive node labels exactly as supplied.

An elementary containment will be used repeatedly: if a set E and its
image g(E) are disjoint, then E union g(E) is contained in Supp(g).
Indeed a point of E fixed by g would belong to both; Supp(g) is g-invariant.

By the first leaf relation in (5.2), Supp(s) and P(Supp(s)) are disjoint.
The containment gives 2u<=|Supp(P)|=2w. The second gives
2w<=|Supp(A)|=2u. Therefore u=w. The third relation supplies the same
containment for D. Consequently each of the leaf carriers

    E_P=Supp(P), E_A=Supp(A), E_D=Supp(D)

has size 2u and contains BOTH Supp(s) and Supp(t). All of s,t and a given
leaf are supported in its carrier, so every word they generate is too.

Start with E_D. Since C=t D t^-1 D^-1, C is supported in E_D. The first
formula in section 5 then supports Z in E_D. All three D,C,Z have support
size 2u, so

    E_D=Supp(C)=Supp(Z).                                    (6.2)

On E_P the relation Z=s P s^-1 P^-1 similarly gives Supp(Z) contained in
E_P. Equal cardinality implies E_P=E_D.

On E_A, B=t A t^-1 A^-1 is supported in E_A, so (5.3) supports D Z D^-1
there. But D preserves E_D=Supp(Z), whence

    Supp(D Z D^-1)=D(Supp(Z))=E_D.

Thus E_D is contained in E_A; equal cardinality gives E_A=E_D. Every one
of the eight generators is now supported in this common set E_D.
If u=0, all eight are the identity, contradicting transitivity for mu>1.
If u>0, E_D is nonempty and invariant; transitivity forces E_D=Omega.
Hence mu=2u and (6.1) follows. This proves the triangular variant without
assuming any new subgroup equality or using a finite-action enumeration.

## 7. Composition on the ORIGINAL Keller source

Suppose a polynomial Keller map F:C^2->C^2 has generic degree mu>1 and
complete nonproper-value divisor D_- disjoint-union D_+ above. Its finite
unramified covering over U gives a transitive action on the ORIGINAL mu
sheets. C126 supplies disjoint moved supports at each of the six actual
nodes; positive branch meridians on the same irreducible component are
conjugate. Sections 1--5 therefore provide every input of section 6 for
this actual action, not for a quotient or an auxiliary generic source.

Let d_-,d_+ be the literal retained degrees over the two smooth component
strata. C31 gives d_-<=|Fix(s)| and d_+<=|Fix(t)|. The original-source Euler
ledger, with three nodes on each component, is

    chi(U)=5, chi(D_-^sm)=chi(D_+^sm)=-5;
    every node on D_i has 2d_i-mu retained points;
    1=chi(C^2)=5mu-5(d_-+d_+)+3(2d_--mu)+3(2d_+-mu)
                =d_-+d_+-mu.

Thus d_-+d_+=mu+1. Section 6 instead gives d_-+d_+<=mu, a contradiction.
The degree-one case is deliberately outside this packet's quantified
claim; the standard reviewed degree-one Keller adapter can be appended by
the coordinator without changing the producer or this source argument.

## 8. Review boundary and evidence

The new theorem concerns this one nonhyperelliptic quartic pencil. It tests
and repairs the marked-tree mechanism beyond the Chebyshev/hyperelliptic
case. It neither classifies arbitrary disjoint nodal polynomial pairs nor
assumes the independent universal filling/infinity adapter.

Needed fresh review scopes:

1. Exact polynomial / real double / actual simultaneous vanishing curves.
2. Common-face section and node signs, including inverse geometric transport;
   reconstruct the midpoint ribbon insertions independently.
3. Triangular support proof and original-source retention/Euler composition.

Executed algebra check: `python astra-e6-marking-certificate.py`, exit 0;
mutual basis inverses, both inverse automorphisms, exact fixed boundary,
six raw insertion words, leaf identities, and three mutation controls PASS.
This execution is not independent geometric review. No repository file,
authoritative task state, Git index, or frozen prior packet was edited.
