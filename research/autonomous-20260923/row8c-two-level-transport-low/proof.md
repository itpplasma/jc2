# The j=2 Q-side transport realizes the pinned (23,15) slope

23 September 2026. AUTHOR-PROOF plus exact witness; independent review requested.
Owner: row8c_joint_mate_low. This is a scoped route kill, not Keller data.

## Exact result and first checkpoint

For the bb4 two-level pattern (1,2,3), the proposed Q-side transport
mismatch does not exclude the pinned d=3 slope +(23,15).
There is a connected degree-54 cover Qtilde of the stated P2 cable
space, with fibre degree 9, outer base degrees (1,2,3), inner fills
{R9,R9,M36}, and the following exact boundary lattices (x,y coordinates):

    LambdaT = <(9,0),(3,1)>,
    Lambda2 = <(18,0),(14,1)>,
    Lambda3 = <(9,0),(1,3)>.

Fill the first boundary by the actual reviewed Vtilde1 solid torus
whose meridian has image (3,-2). Fill boundary 2 by a solid torus
with meridian image (-2,-4). The resulting region Z is a solid torus,
and its meridian on boundary 3 has image EXACTLY (23,15).
A further filling gives S3 with an unknotted core K (case U0).
Alternatively, gluing a trefoil exterior gives S3 with knotted K and
an h1-compatible Seifert outer piece (the topology required in Kp).

The single-piece choice Lambda2=<(18,0),(0,1)> suggested in bb4
section 5 is impossible already as Q-cover data with the pinned
Lambda3. That narrower exclusion cannot be extended to multi-piece
boundary-2 regions: the corrected Lambda2 above admits the exact
witness and correct transport.

Original carrier of the control: a genuine finite cover of the marked
cable space P2, with the displayed slopes on the SAME outer tori,
and specified topological fillings in one S3. Information beyond the
old Seifert-only control: both target fibre slopes h1=(3,2), h2=(2,3),
the full torus lattices, all Q-side inner Keller filling slopes, and
the exact transported V meridian are retained. Consumer: the proposed
Q-transport mismatch at the first (1,2,3) pinned Kp checkpoint.

Not supplied: finite P1/P2 covering decompositions of the two new
complementary solid-torus/knot regions, nor an algebraic plane Keller
realization. Thus a FULL actual two-level source is not constructed,
and the pattern itself remains OPEN. Case Kc is not excluded or
realized as a covering case by this control.

## 1. Marked group, fibre cycles and an exact phase obstruction

Use the P2 version of the reviewed cable-space presentation:

    G2=<x,y,t | [x,y]=1, t^3=x^2 y^3>,
    h=h2=x^2 y^3, a=xy, m=t^-1 xy,
    retained slope m, missing slope sigma=m^4 h^-1.

The symbol a is only the peripheral vector (1,1), not an extra
commuting generator of the whole cable-space group. All words in
the checker act from left to right. These conventions agree with
the swapped P1 presentation in the reviewed orbit-bound packet.

Every h-orbit has length 9. There are six such orbits on the 54
sheets. Its centralizer is a wreath product: a commuting permutation
permutes the six cycles and rotates each by a phase in Z/9.
The sum Phi of those six phases is a homomorphism to Z/9 and is
independent of origins chosen on the cycles (changes telescope).

A cube root t of h must group the six h-cycles into two triples.
It cannot preserve an individual cycle, since 3s=1 mod 9 has no
solution. Each triple contributes phase sum 1, so Phi(t)=2.
For the inner menu {R9,R9,M36}, m is the identity on two h-cycles
and cycles the other four with m^4=h. Hence Phi(m)=1.
Since m=t^-1 a, a NECESSARY condition is

    Phi(a)=3 mod 9.                              (1)

Because det(a,h)=1, every index-9d peripheral lattice on which h
has order 9 has a unique expression

    Lambda(d,s)=<9h, d a-s h>,  s in Z/9.        (2)

On the corresponding d h-cycles, the phase sum of a is s.
For the initial torus LambdaT, d=1 and s=8. For the pinned
Lambda3=<(9,0),(1,3)>, d=3 and s=2. Consequently (1) forces s2=2.
This is precisely Lambda2=<(18,0),(14,1)>.
The single-piece lattice <(18,0),(0,1)> instead has s2=1,
and gives Phi(a)=8+1+2=2, contradicting (1).
This argument is exact for every permutation realization; it is
not a bounded-search nonexistence inference.

## 2. An actual finite covering witness

witness.json records permutations X,Y,t on 54 sheets, with marked
sheet blocks 0..8, 9..26 and 27..53 for the three torus lifts.
Within each block the labels are lattice cosets, and X,Y are actual
translations by (1,0),(0,1). The direct verifier checks:

- X,Y commute; t^3=X^2 Y^3=h;
- the generated action is transitive (the Schreier graph has a
  spanning tree of 53 edges);
- the three marked <X,Y>-orbits have sizes 9,18,27 and the stated
  lattice generators act trivially; their determinants equal the
  orbit sizes, proving equality of the entire lattices;
- h has the expected six 9-cycles (also implied by those lattices);
- m has eighteen fixed points and one 36-cycle, with m^4=h on the
  latter. Hence the inner torus menu is exactly R9,R9,M36, and the
  appropriate retained/missing fill words are trivial on their orbits.

A transitive action of the presented fundamental group is an actual
connected finite cover of this cable space. The base orbifold has
Euler characteristic -2/3. The lifted base has degree 6 and no cone
points: t has two cycles of length 27. Its six boundary components
therefore have Euler characteristic -4 and genus zero. All three
inner fills have cone order 1: the two retained meridians and the
missing sigma lift each intersect the primitive fibre once.
Thus after the three inner fills, the remaining manifold B is a
circle bundle over a pair of pants, without exceptional fibres.

This is an existence certificate, not a claim that the exploratory
enumeration classified all such covers. The saved witness suffices.

## 3. Euler relation and exact meridian transport

Let H denote the primitive source fibre, with F(H)=9h=(18,27).
Choose the outer section slopes U_i with

    F(U_T)=a-8h=(-15,-23),
    F(U_2)=2a-2h=(-2,-4),
    F(U_3)=3a-2h=(-1,-3).

Orient all three peripheral base loops in the same target outer
orientation. In the pair-of-pants piece B the relation is

    U_T+U_2+U_3=-H.                              (3)

Here is an intrinsic verification of its integer Euler coefficient.
Before filling the inner tori, take inner section slopes m,m and
4m-h, which are exactly the filling slopes. The oriented outer
sum minus the inner sum is eH. Mapping to H1(P2;Q), where
h=3t and a=m+t, gives

    (6a-12h)-(6m-h)=-9h=-F(H).

Since F(H) is nonzero, e=-1, proving (3). No free Dehn twist of a
marking is silently removed. This calculation also explains condition
(1): the general coefficient is (3-sT-s2-s3)/9.

In (U_T,H) coordinates, the reviewed Vtilde1 meridian (3,-2) is

    muV=13U_T+11H.

The chosen boundary-2 filling is U_2. Eliminating U_T,U_2 from (3)
and muV=0 gives the boundary-3 kernel

    mu=13U_3+2H.

It is primitive. Therefore

    F(mu)=13(-1,-3)+2(18,27)=(23,15),             (4)

exactly the pinned slope. Topologically the V filling has cone
order 13 and the boundary-2 fill is regular, so Z is Seifert over a
disk with one cone 13: a solid torus. Thus the homological kernel
in (4) is its actual meridian, not merely a rational null vector.

For comparison, all primitive boundary-2 slopes intersecting H once
are, up to overall sign, U_2+nH. Equation (3) then gives

    mu(n)=13U_3+(2-13n)H,
    F(mu(n))=(23,15)-13n(18,27).

The pinned value is realized at n=0. No requirement currently read
from a deeper P1 covering selects a different n.

An independent CW calculation in verify.py reconstructs the Schreier
covering 2-complex of G2, attaches every lifted inner fill, and then
the V and boundary-2 meridians. Its rational H1 has rank one, and
the exact kernel on boundary 3 is 13U_3+2H. It does not use (1),
(3), the Seifert Euler argument, or the target transport formula.
A changed kernel coefficient fails this oracle.

## 4. Unknotted and knotted topological completions

Set lambda=6U_3+H. Since det_(U3,H)(mu,lambda)=13-12=1,
gluing a solid torus W3 with meridian lambda produces S3.
The core K of Z is unknotted. Moreover

    |lambda.H|=6,   |U_2.H|=1,

so this realizes the J2 requirement: exactly one complementary
region has q=6 mod 13 and the other q=1. This is a U0 completion,
with the SAME Q cover and all the same slopes retained.

The order of h1=(3,2) in Z2/Lambda3 is 27. Its primitive lift has

    F(H1)=27h1=(81,54),
    H1=45U_3+7H=3mu+lambda.

Thus both transverse fibre slopes are present, including the
required distance |H1.H|=45. The U0 control even allows an h1
Seifert fibration of W3, whose core order is |lambda.H1|=3.
It does not manufacture a P1 covering realizing that fibration.

For a knotted completion instead choose

    lambda_K=H1-6mu=-33U_3-5H.

Then det(mu,lambda_K)=1 and H1=6mu+lambda_K.
Glue the exterior of the positive trefoil with its meridian and
preferred longitude identified with mu and lambda_K. This is
ordinary meridional reconstruction of S3. Its Seifert boundary fibre
is 6mu+lambda_K, exactly H1, and

    |lambda_K.H|=33=7 mod 13.

It realizes the pinned Kp TOPOLOGICAL meridian/fibre requirements.
It does not provide the deeper covering pieces inside that exterior.
This uses only the standard trefoil boundary fibre (the reviewed
packets already use the pq-meridian-plus-longitude convention).

The collapsed-piece alternative Kc cannot be discarded: the present
witness specifies no lifted P1 region Rtilde, so it cannot determine
whether such a region remains a Seifert outer piece or collapses.
Any exclusion that invokes bb4 Lemma K must separately prove its
noncollapsed-Seifert hypothesis on the actual Rtilde. Neither the
successful Q transport nor our completions supply that producer.

## 5. Scope of the route kill and surviving task

Retired implication: Q-cover data, exact inner Keller slope menu,
marked V meridian, transverse target fibre lattice and q=1 solid
torus filling on the d=2 side force the d=3 meridian to differ from
+-(23,15). The witness realizes all those hypotheses and equality.

Established narrow exclusion: the proposed SINGLE-PIECE d=2 lattice
cannot accompany the pinned d=3 lattice in such a Q cover. This
means a surviving pinned case requires a different, multi-piece
boundary-2 region, consistent with the existing need for mu>54.

Still needed: realize or exclude Lambda2=<(18,0),(14,1)> with
meridian (-2,-4) by an ACTUAL marked complementary P1/P2 cover,
and do the same for the d=3 region. Those two constructions must
belong to one source S3 and the same complete Keller covering.
Arbitrary solid tori or knot exteriors cannot replace that requirement.
The q=1 boundary-3 assignment, Kc, larger j and general row 8c remain
open. No new JC2 or polynomial counterexample is claimed.

Dimension-two scope: source S3 and its torus-cover decomposition are
essential. The three-dimensional normalization control has source
link S5, not this marked pair-of-pants/solid-torus interface.

## Provenance

Inputs: FA/12 (post-base R5 correction); bb4-r8c-two-level-u/proof.md,
sections 0,3,5 (AUTHOR, not silently promoted); bb3-r8c-B-orbit-bound
proof and Opus review (group and fill menu); bb3-r8c-B-review/review.md
(J2 and the closest S3 Seifert control). The new phase argument and
witness do not require validity of bb4 Lemma K: they test its stated
pinned target slope directly. Base, hashes and exact verifier run
are recorded beside this file.
