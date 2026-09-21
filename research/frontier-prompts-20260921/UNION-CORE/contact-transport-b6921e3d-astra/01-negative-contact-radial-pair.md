# Two complete component cores across a negative-exponent infinity contact

21 September 2026. AUTHOR-PROOF; independent reconstruction pending.
Owner: UNION-CORE/contact-transport-b6921e3d-astra, GPT-6 Astra Pro.
Initial source main: b6921e3d2039811dd4793337da20a3846db383b6.
Dependency refresh: a893dc0556ee8337566e1dd91b25017bf7ce851f.

## EXACT TARGET

For every pair of coprime integers r>k>=2 put c=k/r and define two curves
in ONE target coordinate frame (x,y) by their actual normalizations

    C0: (x,y)=(t^r,t^(r+k)),
    C1: (x,y)=(1+u^r,u^(r+k)+(1+c)u^k).                    (1)

Theorem: the full local complement groups at (0,0) and (1,0), with the
explicit common-section connectors constructed below, jointly generate
pi1(A2 minus (C0 union C1)). Consequently this COMPLETE union cannot be
the nonproper divisor of an actual polynomial Keller source of field
degree mu>1. This is uniform in r,k and mu, not a finite enumeration.

The projection has 2r punctures. That number is NOT the Keller field degree.
The theorem includes the intrinsic ordinary r-fold point of C1, all finite
mutual contacts, and the actual negative-exponent contact at infinity.
It uses C/287 sections 2--4 and their C/288 review, not an abstract action
with freely assigned source defects. It proves ordinary based generation,
not just normal generation. The source ring and source map never deform.

Affine images of (1) are included. More explicitly one may replace (1) by

    C0=(A+t^r, B+g t^(r+k)),
    C1=(A+a+u^r, B+g[u^(r+k)+(1+c)a u^k]),   a*g != 0.     (2)

Choose lambda with lambda^r=a and use the invertible target map
(x,y)->((x-A)/a,(y-B)/(g lambda^(r+k))) and parameter changes t=lambda*T,
u=lambda*U. Its inverse is displayed by undoing those affine operations.
Thus all complex a,g,A,B in (2) are covered, with no real-form premise on
an actual source beyond belonging to this explicit algebraic family.

## FIRST UNSUPPORTED BRIDGE AND FALSIFICATION TARGET

Before this packet, a common colour partition or total-collapse count did
not provide a common generating frame (C/305's exact Artin control). Here
the missing bridge is replaced by an actual complex inverse-image arc of
one specified rational function. Its roots form two concentric regular
polygons along that arc; the only exchange consists of genuine ordinary
nodes. Their based commutator relations remove precisely the conjugations
created by those exchanges. No arbitrary rewhiskering is permitted.

The proof below is author mathematics. The topology of the arc, the radial
meridian system, and its composition with the original-source budget are
separate mandatory review obligations. The companion checker tests exact
identities and mutations, not these topological assertions.

## 1. Exact curves and all their finite singularities

The reduced monic equations are

    H0=y^r-x^(r+k),
    H1=y^r-(x-1)^k(x+c)^r.                                (3)

The parametrizations are finite: t and u satisfy monic equations over the
respective curve coordinate rings. They are birational because gcd(r,k)=1:
from t^r=x and t^k=y/x one recovers t in the function field by Bezout
exponents; similarly u^r=x-1 and u^k=y/(x+c) recover u. The divisions are
used only in this FUNCTION-FIELD proof, not to replace the polynomial source.
The normalization is A1 in each case, since C[t] and C[u] are normal.

C0 has just its unibranch cusp at (0,0). C1 has a unibranch cusp at (1,0)
with characteristic exponents (k,r), and an ordinary r-fold point at
(-c,0). Indeed near x=1 the factor x+c is a unit, whereas near x=-c the
r branches are

    y=zeta (x+c)(x-1)^(k/r),       zeta^r=1.

Their slopes are distinct and nonzero. Outside these x-values the r roots
are distinct local graphs, so there are no other intrinsic singularities.
In particular the r-fold point must NOT be silently called a unibranch
point or omitted from the complete source ledger.

Mutual intersections are given by

    J(x)=x^(r+k)-(x-1)^k(x+c)^r=0.                          (4)

J has degree r+k-2 and leading coefficient k(r+k)/(2r). Its values at
0,1,-c are nonzero. All its roots are simple, as the derivative calculation
in section 2 proves. At each root there are r distinct nonzero y-values;
each is a transverse intersection of one smooth branch of each component.
Thus there are exactly r(r+k-2) affine mutual nodes. Neither chosen cusp
lies on the other component, and neither meets the intrinsic r-fold point.
All other finite singularities remain in the global ledger even though the
selected connector does not pass through them.

## 2. A rational function producing the complex corridor

Define a rational function on P1_x:

    f(x)=x^(r+k)/[(x-1)^k(x+c)^r].                          (5)

It has degree d=r+k; its unique zero is x=0 of order d, and its poles
are x=1 of order k and x=-c of order r. Direct differentiation gives

    f'/f = -k(k+r)/[x(k+r*x)(x-1)].                         (6)

There is no finite critical point away from 0,1,-c. At x=infinity,

    f(x)=1+[k(k+r)/(2r)] x^(-2)+O(x^(-3)),                  (7)

so infinity has local degree two and critical value 1. The only critical
values of f are therefore 0,1,infinity. In particular every FINITE point
of f^(-1)(1) is unramified, proving the simplicity assertion for J.

**Arc lemma.** There is an embedded arc gamma in the finite x-plane from
0 to 1, with interior disjoint from 0,1,-c, on which f increases through
positive real values from 0 to infinity. It passes through exactly one
finite unramified point x0 with f(x0)=1.

For k>=3, start with the k inverse branches of f over sufficiently large
positive real values which tend to the pole x=1. Continue them down the
interval (1,infinity). There are no critical values on this interval, so
they remain distinct. At most TWO can approach x=infinity as the value
tends to 1, because its local degree over 1 is exactly two. At least one
of the k branches therefore reaches a finite point over 1. Continue that
branch through this unramified point and down (0,1). Properness of the
rational map makes its limit a zero of f, necessarily x=0. Its other end
is x=1 by the original choice. The interior is embedded because f is
one-to-one along a lift of the real parameter interval. None of the
forbidden poles or infinity lies in the interior. This constructs gamma.

For k=2 use the interval 0<x<1. The denominator in (5) is positive there,
and (6) is positive. Thus f increases from 0 to infinity and takes the
value 1 exactly once in the finite interval, with nonzero derivative.
Coprimality entails r odd in this case but no additional argument needs it.
These two cases exhaust r>k>=2.

This is a proof of existence in all degrees, not a numerical claim about
where the roots of J lie. A connector can be specified by selecting any
one of the permitted inverse branches just constructed. The lemma does
not assert that an arbitrary inverse branch avoids infinity.

## 3. The actual moving punctures and a fixed section

Along the open arc choose continuous determinations

    A(x)^r=x^(r+k),       B(x)^r=(x-1)^k(x+c)^r.

They are nonzero. Since (A/B)^r=f(x)>0, multiply A by a fixed r-th root
of unity so that A/B=f(x)^(1/r)>0. The complete vertical fibre of (3) is
then, after the ACTUAL coordinate change z=y/B(x) in each fibre,

    {zeta*f(x)^(1/r): zeta^r=1} union {zeta: zeta^r=1}.     (8)

This fibre change is only a continuously varying trivialization along a
path, not a rational substitution in the Keller source. It fixes y=0.
The target path (x,0), x on gamma, avoids BOTH curves in its interior.
It is the connector used for all local groups and their source fixed sets.

Before f=1 the C0 polygon is inside the C1 polygon; after f=1 their radial
order is reversed. At f=1 there are r simultaneous collisions in pairwise
disjoint small fibre disks centred at the r roots of unity. Each is the
ordinary mutual node already verified in section 1. No other singular
projection value lies on gamma: (3) shows they can only be 0,1,-c or roots
of J, and gamma meets the last set exactly once.

## 4. Radial meridians: the based-generation proof

Fix a small closed subarc whose ends are close to 0 and 1 and whose
interior contains x0. Normalize fibres as in (8). Base every fibre at
z=0. For each root of unity use a thin radial sector containing its two
punctures and no puncture on another ray. The sectors are disjoint outside
a small central disk. Radial stems from the common basepoint, with small
consistent detours around the inner puncture, give meridians a_j for C0
and b_j for C1. These 2r meridians form a free basis of the fibre group:
cutting the punctured plane along the resulting tree of stems leaves a
simply connected region. All r inner C0 meridians at the starting end lie
in the small disk containing only the C0 cluster and the central basepoint.

Away from x0 the radial system transports without mixing sectors. Near
x0 choose the disjoint collision disks. A small semicircular detour of
gamma in the x-plane exchanges the two punctures in each collision disk
by one half twist; orientation may be either convention. The full local
node relation in the TOTAL complement is

    [a_j,b_j]=1                                                (9)

with exactly these collision-disk stems. The right or left Artin rule for
a half twist sends the meridian of the newly inner C1 puncture to b_j or
to its conjugate by a_j (or the inverse-convention counterpart). Relation
(9) makes it exactly b_j in the total complement group. Half twists in
different collision disks do not mix the sectors or introduce cross-sector
conjugations. Thus at the final end the r inner C1 meridians, transported
by the same section (x,0), are exactly the original b_j in that group.

For clarity, the section through x0 is itself in the complement: all nodes
have y!=0. A section loop around x0 contracts in a small x-disk at y=0.
Hence the meridian comparison made with the detour uses the SAME based
connector class as the section crossing x0. This is not a later, independent
rewhiskering of a local group.

At the initial end all C0 punctures tend to (0,0), while C1 stays away.
Choose the end close enough that the inner disk and its radial meridians
lie in a sufficiently small local representative of that cusp. Similarly
at the other end all C1 punctures tend to (1,0), while C0 stays away.
Consequently the based cusp groups K0,K1 constructed from this section
contain respectively all a_j and all b_j in the total complement group.

Finally the equations (3) are monic in y. The generic vertical fibre group
surjects onto the affine complement group: remove the finitely many
critical x-values, use the punctured-fibre bundle, and restore the critical
fibres. A continuous large-y section supplied by the monic root bound
contracts all extra base loops. No finite-base puncture escapes and there
is no additional affine base generator at infinity. This is the same
monic affine argument reconstructed in C/288 and C/305.
Thus K0 and K1 generate the entire complement group. QED.

## 5. The original-source consumer and exact budget

Suppose (1) were the COMPLETE nonproper divisor of an actual polynomial
Keller map F:A2_source->A2_target of original field degree mu>1. Keep its
actual finite normalization, full boundary, retained labels and original
transitive mu-sheet action rho. Write e_i=mu-d_i>0. C/287--288 gives

    e_0+e_1+sum_y Delta_y=mu-1,        Delta_y>=0.           (10)

At each selected cusp there is precisely one analytic branch of its OWN
component and no branch of the other. Let A0,A1 be the actual source-point
sheet sets transported using exactly the section connectors of section 4.
Then K_i fixes A_i pointwise and

    |Omega\A0|+|Omega\A1|
       =e_0+e_1+Delta_(0,0)+Delta_(1,0) <= mu-1.           (11)

The intrinsic r-fold point and ALL mutual nodes remain in the unselected
part of (10); no component occurrence is erased there. The selected
occurrence counts are exactly c_0=c_1=1, so no repetition is charged and
no fictitious positive contact defect is used.

The union bound gives a sheet in A0 intersect A1. Section 4 says its two
stabilizing local groups generate the actual transitive image, a
contradiction. This proves the theorem for every mu>1. It is not a
counterexample, not an exclusion of a component in isolation, and not an
Euler calculation on a quotient action.

## 6. Why this reaches the failed infinity boundary

The corresponding branches at infinity have expansions

    y0=x^(1+c),
    y1=(x-1)^c(x+c)
       =x^(1+c)-[c(1+c)/2]x^(c-1)+O(x^(c-2)).              (12)

Their nonnegative Puiseux polynomial parts agree and their first difference
has NEGATIVE exponent c-1. Independent constant vertical shifts change
that contact at infinity. The two finite collapse centres also have the
same y-coordinate, so C/305's fixed disjoint y-disks cannot apply.
The rational-arc proof is therefore a real repair at this boundary, not an
application of the separated-disk theorem or an infinity-changing source
deformation. The literal primitive-root (3,5) packet C/297 is not replayed.

## 7. Controls, review scope, and residual

The companion exact checker must test (3)--(7), the degree and squarefreeness
of J on a finite calibration set, normalization substitutions, the retained
budget algebra, Artin half-twist/inverse conventions with commuting and
noncommuting mutations, and the omitted intrinsic r-fold point.
Finite checks do not prove existence of gamma or common-frame generation;
the proofs above, if independently accepted, provide the universal scope.

The bound k>=2 is essential to THIS arc proof: for k=1 its counting step
has no surviving inverse branch guarantee. The packet does not claim that
k=1 gives a Keller source or that this theorem is false there. Likewise no
claim covers arbitrary coefficients sharing a Puiseux polynomial part,
arbitrary numbers of components in a tied infinity block, or the complete
unrestricted union producer.

Dependency blobs read: C/288 db6f86eafde5aef79f1e3ad05f3a415339578f3e;
C/305 author source a42ba1435fa8ecef0c3742610f771223c2cbaf45.
Only C/287--288's numerical consumer is a logical source dependency;
section 4 rederives the monic fibre-surjectivity and based geometry.
Novelty outside the repository is UNRESOLVED. This is not an independent
review, and no red parent or full JC2 statement is promoted.
