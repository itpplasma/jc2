# Independent review: boundary degree versus sheet degree

19 September 2026. This is a fresh Luna review of
frontier-cross-domain-20260919/08-boundary-degree-versus-sheet-degree.md
on current main. It preserves the bounded 118/119 reconstruction result,
the degree-two component review 120, and packet 03 as controls.

CLAIM: Under the finite Y_a reconstruction contract, the monic projection
and transposition graph give N <= deg(P|E)+1; facts (A)--(C) give
N=3+C, hence every finite reconstruction has both nonconstant boundary
coordinates of degree at least C+2 >= 3. The monomial cusp
(s^m,s^(m+1)) is then excluded.

SOURCE: packet 08, the literal Y_a surface note section 3, and the frozen
controls 118/119, 117/120, and packet 03.

INPUTS: characteristic zero; finite dominant pi:Y_a -> A2; the smooth
integral Y_a source; Keller restriction on the plane open; and the
source-note facts (A)--(C), audited below. No unrestricted normalization
classification is assumed.

FIRST OPEN IMPLICATION: the abstract lemma must explicitly mean that the
finite cover is etale over A2 minus D. If “only branch curve” means only
codimension-one branch components, this conclusion does not follow for the
abstractly stated merely irreducible Y; in the smooth Y_a application,
purity supplies the missing condition.

CONTROLS: 118/119 remain the exact bounded P=q control; 117/120 remains
the total-degree-<=2 plane Keller classification; packet 03 independently
excludes the affine-in-one-source-coordinate class without finiteness.

EVIDENCE: direct algebra/topology reconstruction below, exact surface and
degree-two checker replays, and an independent local symbolic calculation for
monomial cusps m=2,...,7.

## Verdict and frozen inputs

VERDICT: **PASS WITH SCOPE**

The explicit etale-outside-D hypothesis has now been added to packet 08, and
the Y_a smoothness/purity application remains stated there. Facts (A)--(C)
are independently supported at their stated Y_a scope. The pass is scoped to
finite Keller maps on this Y_a surface; it does not promote a general
finite-normalizer classification or JC2.

The controls and the pre-repair packet were frozen at base
HEAD=0da885758373ed8543542ad9749020c5a39a70f7; packet 08 is now reviewed with
the explicit repair in the worktree and the digest recorded below:

~~~text
78c0d3f8f699cd8fedeef2b6a0ddfc8086c05bc9f8093088f175d8e81013c02d  frontier-cross-domain-20260919/08-boundary-degree-versus-sheet-degree.md
8cd6b36d00cd0401b7d520f3661cac2bd99966912e0a0fc9bfc98796b3ee3faa  frontier-native-fiber-trace-20260919/02-finite-normalizer-and-surface-control.md
882dee79c0339621a1a794be242c284f938540c5074b26ccbe43de31fca140ed  118-reconstruction-lane/README.md
c4234d6aa1835aea0a36a91ecf880d2cf1082cb6bf65cf8b144e648caf1512d5  119-reconstruction-review/119-reconstruction-review.md
fa4190d09db3be1893a1242d6407c1577e199cecbecb5e158d9c5ac375beac8c  117-parameter-component-lane/degree-two-keller-component.md
ca08d6f4ac9a01c8554e9bc58e75cf5993875ea6e5b07f531405e954c20a5d2e  120-parameter-component-review/120-parameter-component-review.md
0258022a85b0b2a4ec2b368595563ea28d85970c874bf9659f8d75c49ce934da  123-reconstruction-screen-review/123-reconstruction-screen-review.md
~~~

No PLAN, proof graph, route ledger, frozen registry, or existing source file was
edited.

## BD-1: monic projection and transposition graph

Let E=A1_s map finitely to an irreducible branch curve
D subset A2_(U,V), with U=A(s), V=B(s) and C(A(s),B(s))=C(s). For nonconstant A,
put d=deg A.

First, C[s] is finite over C[A(s)], and C[A(s),B(s)] is a finite
intermediate C[A(s)]-algebra. Its generic rank is
[C(s):C(A(s))]=d. Since B(s) is integral over C[A(s)] and
C[U] is integrally closed, the minimal polynomial
f(U,V) of B over C(U) lies in C[U][V], is monic in V, and
has V-degree d. Birationality makes f=0 the irreducible curve
D, not a larger reducible equation.

Let Z be the finite set of critical values of the U-projection of
D. Over C minus Z, the complement of D is a locally trivial bundle of
V-lines punctured at the d roots of f(U,V). The base-loop
generators do not survive in the full complement: for
f=V^d+a_(d-1)(U)V^(d-1)+...+a_0(U), the continuous section
U -> (U,2+sum_j |a_j(U)|) misses all roots by the usual monic root bound
and is defined over the entire U-plane. A lifted base loop along this
section contracts through the same section after the finitely many critical
values are filled. Any loop in the full complement can be perturbed, relative
to its base point, away from the finite vertical fibers over Z; those
fibers have real codimension two. Thus inclusion of the regular-U part
surjects on fundamental groups, and the full complement group is generated
by the d fiber meridians.

Here is the needed hypothesis boundary. The argument now requires
pi^(-1)(A2 minus D) -> A2 minus D to be finite etale. If “only branch curve”
is intended to mean the entire branch locus has support D, this is already
included. If it means only the codimension-one branch components, an isolated
non-etale point is not excluded by the abstract statement Y irreducible;
the etale conclusion is then the first unsupported bridge. In the smooth
Y_a application, the source is smooth and purity of the branch locus excludes
such an extra codimension-two branch point once the ramification divisor is
known.

Under the explicit etale condition, the preimage of the complement is a
connected cover: it is a nonempty open subset of irreducible Y. Each
fiber meridian is a generic meridian of D, hence acts by a transposition
under the packet hypothesis. Draw one edge on the N sheet vertices for
each of the at most d transpositions. The monodromy group is transitive
because the cover is connected. A transposition-generated transitive graph is
connected, so it has at least N-1 edges. Therefore

~~~text
N - 1 <= d = deg A,       or       N <= deg A + 1.
~~~

Repeated transpositions or relations can only reduce the generated image;
they cannot require more than the d fiber generators. The same argument
applies to B, or after a polynomial target automorphism, provided the
chosen coordinate is nonconstant.

## BD-2: the upstream Y_a facts (A)--(C)

For a != 0, the surface is

~~~text
q r = w(w-1),       q s = (w-1)(r-a),       w s = r(r-a),
q=x,                w=1+xy,                 r=y(1+xy),
s=y(y(1+xy)-a),
E={q=w=0,r=a} ~= A1_s.
~~~

The three equations vanish under the embedding. The relation
a=qs-wr+wa+r modulo the second equation covers the surface by
D(q),D(w),D(r); the first two patches recover x,y, and the only
points in D(r) not in the plane open are w=0,r=a. On D(r),
q=w(w-1)/r and the remaining hypersurface equation is
ws=r(r-a). Its possible singular point would have
w=s=0,2r-a=0, incompatible with the equation for a !=0. Together
with the plane patches, this gives the required smooth integral affine
surface and the proper boundary line.

### (A) Ramification divisor

On D(r),

~~~text
x = w(w-1)/r,       y=r/w,
dx wedge dy = (1/r) dw wedge dr
             = w/[r(2r-a)] dw wedge ds.
~~~

At the generic point of E, r=a and 2r-a=a are units, so the
rational source form omega=dx wedge dy has a simple zero along E and
no zero or pole on the plane open. Hence div_Y(omega)=E. If
pi=(P,Q) restricts on the plane to a Keller pair with Jacobian kappa !=0,
then in the common function field

~~~text
pi^*(dU wedge dV) = kappa * omega.
~~~

The target form is nowhere-vanishing, so the finite-map ramification divisor
is exactly the smooth reduced line E, with coefficient one. On the open
plane the map is etale. Since Y_a and the target are smooth in
characteristic zero, purity rules out an additional isolated branch locus.
Thus (A) supplies precisely the etale-outside-D condition needed in BD-1,
after taking D=pi(E).

### (B) Boundary normalization has no extra degree

The finite image D=pi(E) is irreducible. Its normalization D^nu has
rational function field contained in C(s), hence is rational by Luroth.
A unit on D^nu pulls back to a unit in C[s], so D^nu has only constant
units. A smooth affine rational curve with only constant units is A1; write
its coordinate as a normalization parameter.

It remains to rule out a finite degree greater than one from
E=A1 to D^nu=A1. At any point of E, the differential of pi
has rank one: rank zero would put the determinant in the square of the local
maximal ideal, contradicting the simple ramification divisor E. Choose
local coordinates so pi=(u,g(u,v)) and E={g_v=0}.

If g_vv !=0, the implicit-function theorem makes E a graph over
u, and the restriction to E is immersed. If g_vv=0, smoothness
of E gives g_uv !=0, so E is u=phi(v) with phi'(0)=0. Along E,

~~~text
d(g|E)/d(u|E)=g_u|E,
d(g_u|E)/dv at the point = g_uv != 0.
~~~

The slope on the left is a rational function of the image curve and therefore
of D^nu. Its pullback is regular at the point, so the slope itself is
regular there. If E -> D^nu had ramification index m>1, the pullback
of a regular function minus its value would have order at least m, while
the displayed slope has order one. Hence the boundary map is unramified at
every point. A finite unramified map A1 -> A1 over C has degree one
(for example by Riemann--Hurwitz), so E -> D^nu is an isomorphism. This
establishes (B), including the no-extra-covering-degree point needed by BD-1.

### (C) Euler/cusp-excess identity

The finite map is dominant because its restriction to the plane is Keller.
It is finite flat: the source and target are smooth surfaces, and the finite
dominant map satisfies the standard miracle-flatness criterion. Let
mu_p be the local fiber length at p in E. Generic points of E
have mu_p=2 by (A), and only finitely many points have mu_p>2.

For a target point, flat degree N says the sum of local fiber lengths is
N. The fiber's set-theoretic cardinality is therefore N minus the
sum of mu_p-1 over its ramified points. Euler integration over the target,
with contributions from all points of E added before integration, gives

~~~text
chi_c(Y_a)
  = N - integral_E (mu_p-1) d chi_c
  = N - 1 - sum_(p in E)(mu_p-2).
~~~

Since the plane open and boundary line give
chi_c(Y_a)=chi_c(A2)+chi_c(A1)=2, this is

~~~text
N = 3 + C,       C=sum_(p in E)(mu_p-2) >= 0.
~~~

The pure-fold case C=0 forces N=3. Two points of E cannot then
map to the same target point, since each has local length two. A singular
unibranch image point would have the local form from the previous subsection
with phi(v) of order at least two; after setting u=0, the second
coordinate has order at least three, so its local fiber length is at least
three. Thus C=0 has no cusp; combined with the no-double-point observation,
D is a smooth embedded A1.

By Abhyankar--Moh--Suzuki, a target polynomial automorphism carries D to
a line. The complement has fundamental group Z. Its connected
degree-three etale cover would require a transitive cyclic monodromy,
hence a 3-cycle, but the meridian is one transposition with a fixed sheet.
This is impossible. Therefore the pure-fold case is excluded and

~~~text
N >= 4.
~~~

This independently checks (A)--(C) at the exact Y_a finite-map scope;
it does not assert that every JC2 normalization is Y_a.

## Consequences for boundary degree and controls

With (A), (B), and (C), a generic meridian of
D=pi(E) has exactly one ramified point of index two, hence is one
transposition. For

~~~text
A(s)=P(0,0,a,s),       B(s)=Q(0,0,a,s),
~~~

BD-1 yields

~~~text
deg A >= N-1 = C+2 >= 3,       deg B >= N-1 = C+2 >= 3.
~~~

If one boundary coordinate is constant, the other is affine-linear because
E -> D^nu is an isomorphism; applying BD-1 to the nonconstant coordinate
gives N<=2, contradicting N>=4. Thus both are nonconstant.

Every polynomial in q,w,r,s of coordinate degree at most two restricts on
E to a polynomial in s of degree at most two. Hence no such first
component can occur in a finite Keller reconstruction on Y_a, whatever the
mate degree. This is a finite-map consequence and is not a claim about
nonfinite regular maps.

The controls remain correctly scoped. 118/119 establish the exact bounded
P=q candidate/rank obstruction, but do not supply the finite-map hypothesis
or a higher-degree extension. 117/120 classifies the literal
total-degree-<=2 plane Keller locus as automorphisms; that is not a
classification of coordinate-degree-<=2 functions on Y_a. Packet 03
already excludes its affine-in-x class without finiteness. None of these
controls proves the new finite-normalizer contract.

## Monomial cusp calculation

For the local normal form

~~~text
pi(u,v)=(u, g(u,v)),
g(u,v)=u*v-v^(m+1)/(m+1),
E={u-v^m=0},
~~~

the determinant is g_v=u-v^m, so E is smooth and reduced. On E,

~~~text
(u, g|E)=(v^m, m/(m+1)*v^(m+1)).
~~~

After the harmless target shear, these have orders m,m+1, so the cusp
multiplicity is m. At the cusp, setting u=0 leaves a polynomial of
order m+1, hence local fiber length mu=m+1. Away from the cusp,
g_vv=-m v^(m-1) is nonzero and the local fold length is two. Therefore

~~~text
C = (m+1)-2 = m-1,
N = 3+C = m+2.
~~~

The U-projection degree is d_A=m, while BD-1 gives
N<=m+1, a strict contradiction. An independent SymPy 1.14.0 calculation
checked these determinant, cusp-length, and order identities for
m=2,3,4,5,6,7. The symbolic family itself supplies the all-m
argument; the replay is only a behavioral check.

## Post-repair status, suffix, and non-claims

FIRST BAD BRIDGE (pre-repair): literally read, the abstract sentence
“the finite etale cover pi^(-1)(A2 minus D) is connected” does not follow
from “Y irreducible” plus “only branch curve D” unless the latter means the
complete branch locus or an explicit etale-outside-D hypothesis is added.
Packet 08 now states the explicit finite-etale-over-A2-minus-D hypothesis, and
its Y_a application retains (A), smoothness, and purity. Therefore no first
bad bridge remains after the scoped repair; no further gap was found in the
monic projection, transposition graph, (A), (B), (C), or monomial cusp
calculation.

CONDITIONAL SUFFIX THAT SURVIVES: the
boundary bounds, the coordinate-degree-<=2 finite-reconstruction exclusion,
and the monomial cusp-family exclusion PASS WITH SCOPE at their stated Y_a
finite-map scope.

REPLACEMENT ARGUMENT: applied in packet 08 by adding “pi is finite etale over
A2 minus D” to the abstract lemma; the smooth Y_a/purity application is
retained. The connected-transposition graph proof then applies verbatim.

UNNECESSARY DEPENDENCIES: 118/119, 117/120, and packet 03 are controls only;
none is needed for the covering lemma or (A)--(C). The canonical class
calculation beyond div(dx wedge dy)=E and the old generic-degree solver
are also unnecessary for this packet.

NON-CLAIMS: no arbitrary finite normalizer is classified; no finite
reconstruction on Y_a is shown to exist; boundary degree at least three
is necessary, not sufficient; non-monomial cuspidal curves and other
normalizer surfaces remain open; and unrestricted JC2 remains open. No
statement is made for a=0.

REMAINING FINITE-Y_a BOUNDARY: boundary degree at least three is only
necessary, not sufficient. Non-monomial cuspidal curves, other branch
profiles, and other finite-normalizer surfaces remain open; the reviewed
result does not classify them or close unrestricted JC2.

## Post-repair confirmation

Packet 08 now contains the explicit hypothesis

~~~text
pi^(-1)(A2 minus D) -> A2 minus D is finite etale.
~~~

The Y_a application explicitly retains the smooth-source/target purity
argument supplying this condition from (A). The updated packet SHA-256 is

~~~text
78c0d3f8f699cd8fedeef2b6a0ddfc8086c05bc9f8093088f175d8e81013c02d  frontier-cross-domain-20260919/08-boundary-degree-versus-sheet-degree.md
~~~

The review artifact hash before this confirmation append was

~~~text
86d2c96aa5cd138e7f50becf45779257cbc6710f851d4eb2d75a3214a7237b14  125-boundary-degree-review.md
~~~

After the repair, the review status is **PASS WITH SCOPE** with the remaining
finite-Y_a boundary stated above. The final post-repair review digest is
reported in the handoff because embedding a file's own SHA-256 would be
self-referential.
