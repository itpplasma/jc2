# The actual (6,9), I=1, j=2, e=3 cell fails the simultaneous filling

23 September 2026. AUTHOR-PROOF, awaiting fresh independent review.

## Claim and frozen source

The complete irreducible actual plane Keller source of the reviewed
`C_20260923_R6_69_I1_SHARED_EDGE_PARTIAL_EXCLUSION` cannot have `(j,e)=(2,3)`.
The obstruction is to its **same-source S3 filling**, not to existence of
its companion covers or its cable cover. No other cell, unrestricted JC2,
or non-Keller algebraic realization is decided here.

The carrier remains `R=C[P,Q]` inside `S=C[x,y]`, the finite normalizer Y,
and its original open source X. The source and collar inputs are the exact
reviewed shared-edge proof and review, and Bridge B sections 0–4 with its
scoped review. The shared-edge input was integrated at `af5689d9`; the
freeze manifest below records current dependency bytes and exact HEAD.
In particular all retained tubes are restored before taking the actual
source sphere; the cap is not a freely chosen surgery. The decisive
plane-specific premise is that the filled source boundary is S3. There
is no dimension-free claim against the three-dimensional control.

Mode: FALSIFY the proposed simultaneous filling. Original carrier: actual
source boundary, cut along both inverse companion tori. Information beyond
the closest control: each solid-torus companion's *meridian*, rather than
only its boundary-cover lattice and adjacent fibre orders. Consumer: the
first surviving R6(b) cell. First checkpoint: its primitive meridian has
image `2 m0+ell0`. Owner: this packet's worker.

## 1. The source supplies precisely the two marked companions

Use the reviewed notation. Here `a=16`, `c_inf=36`, `B=12`, `G=3`, `N=1`,
`A=4`, and `mu=2e=6`. On the single target splice torus in its positive
meridian/preferred-longitude basis:

    hC=16 m0+3 ell0,       h0=6 m0+ell0.

For completeness, the reviewed necessary equations force the configuration
whose two companions were already constructed; no new companion search is
needed. They give `q_i|2`. If `q=1`, the companion equation gives `r=0`,
and reviewed ordinary-companion condition (5) gives `n|16` and `gcd(n,6)=1`,
hence `n=1`. If `q=2`, it gives `r=1`, with the sole inherited cone of order
two. Let `a0` count the ordinary companions, and let `s` be the sum of n over
the q=2 companions. The total and edge degrees give

    a0+3s=6,       a0+2s=3+k,
    s=3-k,         a0=3k-3.

Thus k>=1. If k=2, a0=3,s=1 forces t=4, contradicting
`3(t-1)+2v=6-k=4`. If k=3, a0=6,s=0 forces t=6, again impossible.
Therefore k=1, a0=0,s=2; the cable equation gives t=2,v=1. Each of the two
companions has n=1 and the reviewed tuple `(D,L,q,r)=(3,2,2,1)`.
The distinguished cable cover has degree four. After its retained filling
its base is a sphere with three boundary components and one order-three
cone; the actual signed cap introduces order four, since

    h*=4 m_M-lambda,          pi(lambda)=-ell1-36 m1.

Hence the capped distinguished piece has annulus base and cone orders 3,4.
Neither order has been inferred from an absolute-value replacement of a
signed map.

## 2. Exact companion meridian, with the longitude sign fixed

Use the positive trefoil presentation and peripheral words

    pi1(E0)=<x,y | x²=y³>,     m0=x y^-1,
    h0=x²,                    ell0=h0 m0^-6.

These conventions have `[x]=3[m0]`, `[y]=2[m0]`, so the meridian is positive.
Each of the two covers is conjugate to the action on {0,1,2}

    x=(0 1),     y=(0 1 2).

Products act in written order (right actions). Then `m0` fixes 0 and
interchanges 1,2. Restore the singleton boundary by its *positive meridian*
m0. The remaining boundary-cover basis is exactly

    U=lift(2m0),       V=lift(ell0),
    pi(U)=2m0,         pi(V)=ell0.                 (2.1)

Here is a nonabelian Reidemeister–Schreier calculation, including the
markings, not merely an H1 guess. In the three-vertex covering graph take
the x edge 0->1 and y edge 1->2 as a spanning tree. Name the remaining
oriented edges `a=x_1`, `b=x_2`, `c=y_0`, `d=y_2`. The three lifts of
`x² y^-3` and the singleton filling give

    a d^-1 c^-1=1,   a c^-1 d^-1=1,
    b² c^-1 d^-1=1,  c^-1=1.

Thus `c=1`, `a=d=b²`, and the filled group is infinite cyclic `<b>`.
On the double boundary based at vertex 1, the actual words lift to

    U: a d^-1 b = b,
    h0: a = b²,
    V: h0 U^-3 = b^-1.                         (2.2)

The restored companion Q is a solid torus: its reviewed Seifert base is
a disk with one order-two cone. Consequently the primitive meridian is
precisely `U+V`, up to simultaneous reversal, since that is the primitive
kernel of its boundary map to `<b>`. In the fixed target frame its image is

    pi(mu_Q)=2m0+ell0.                          (2.3)

Both boundary maps are (2.1); each target lattice has index two. Conjugating
the sheet labels, changing a boundary basepoint, or twisting a lift by a
deck transformation does not alter this kernel in that same target frame.
The central fibre maps `h0=3U+V` to `b²`, as its inherited order-two cone
requires. This is also a sign calibration for (2.3).

## 3. The two actual gluing maps force mod-five homology

The common edge lattice is `<2m0,ell0>`, with index two and basis (U,V).
The primitive lifted cable fibre has degree N=1, and is

    h*=8U+3V.

It is primitive since gcd(8,3)=1. By (2.2) it maps to `b^5` in Q. Equivalently,

    |det((8,3),(1,1))|=5,
    |det((16,3),(2,1))| / [Z²:<2m0,ell0>]=10/2=5.    (3.1)

This calculation is made on **each actual common torus**, using the same
positive target frame from both sides. It is not permissible to twist a
companion meridian relative to the cable map after selecting the cover.
The two gluing maps therefore extend the cable Seifert fibration over the
two solid tori with exceptional orders five and five. The entire filled
source is a closed orientable Seifert manifold with base S² and cone orders

    3, 4, 5, 5.                                (3.2)

The retained regular filling, missing cap, and both companion restorations
have now all occurred in this **one source**. The exact Euler twisting is
unneeded for the contradiction. For any oriented Seifert presentation of
(3.2), write h for the regular fibre and q_i for the four cone sections.
The abelian relations are

    alpha_i q_i + beta_i h=0,       sum_i q_i + b0 h=0,
    alpha=(3,4,5,5),                gcd(alpha_i,beta_i)=1.

Over F5 an order-five relation forces h=0, because its beta is a unit.
Then q_1=q_2=0, and the only relation on q_3,q_4 is q_3+q_4=0.
Thus `H1(source;F5)` has dimension one. This contradicts `H1(S3;F5)=0`.
It excludes the exact actual-source cell. Neither component-cover existence
nor the previous necessary edge equations were contradicted.

## 4. Independent full-cover calibration (not needed for the obstruction)

An independently assembled cellular cover computes the complete integral
H1, using generators and filling words rather than (3.1) or the cone orders.
For the target cable space choose `d0=5m0+ell0` on its outer torus and h=hC.
Its annulus/one-cone presentation can be normalized as

    <c,d,h | c³h=1, [c,h]=[d,h]=1>,
    d=d0,  m1=(cd)^-1,
    m0=h d^-3,  ell0=d^16 h^-5,  ell1=h m1^-48.

To fix the section twist, the reviewed H1(C) identities are `m0=3m1` and
`ell1=3ell0`; they give `3(d+m1)=h`. A boundary-section product relation
and its cone relation therefore normalize to `c d m1=1`, `c³h=1`.
The outer formulas are direct inversion of `d=5m0+ell0`, `h=16m0+3ell0`.
All commuting torus words and both fibre slopes consequently agree.
Amalgamating the positive trefoil gives the six target relators

    c³h, [c,h], [d,h], x²h^-1 d², y³h^-1 d², x y^-1 d³h^-1.

Take x=(0 1)(3 4), y=(0 1 2)(3 4 5), h=1, and d=x y^-1.
The four nonfixed points of d are the distinguished cable sheets; its
remaining two fixed points are the retained degree-one cable leaves.
The element c is any of the eight three-cycles on those four points and
fixes the leaves. These are all normalized literal attachments: the
companion actions are unique up to relabelling, their degree-two edges
specify those four sheets, the inherited cone count forces precisely one
three-cycle of c, and c is trivial on the two one-sheet leaves. All eight
satisfy the relators and give m1 cycle lengths 3,1,1,1. The global action is
connected through the two trefoil actions.

On the missing boundary the exact signed cap word is

    lambda=m1^12 h^-1,

because `-ell1-36m1=(48-36)m1-h`. It and `m_M=m1³` span a lattice of index
three on T1 (the determinant is -3). The three retained boundary words are
m1. The cellular oracle lifts the six target relators and those four actual
filling words, contracts a spanning tree, and computes Smith normal form.
For all eight attachments it obtains `H1=Z/35`. This stronger integral
calibration is finite and is not the premise of the all-attachment mod-five
proof. The executable also independently replays the companion boundary
words and changes the cap and attachment as marked controls.

## Scope and first gap

First gap in the claimed exclusion: none found by the author; fresh review
is still required. Surviving suffix: both marked companions and all eight
normalized cable attachments exist as covers, but their actual simultaneous
filling is not S3. A freely changed cap is a different problem. No source
admission beyond the reviewed complete irreducible I=1 contract is claimed.
The former OPEN j=2,e=3 cell is excluded only if this new proof passes review;
authority and graph files have not been edited.
