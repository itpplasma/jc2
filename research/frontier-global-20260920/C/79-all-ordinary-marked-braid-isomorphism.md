# The marked braid isomorphism on the full ordinary graph-dual locus

21 September 2026. DISCOVER / AUTHOR-PROOF, pending fresh independent review.
No repository edits, integration or promotion. Research main was observed at
`d00c38895b8914cdd694fb05cf11bf1ff126af50` during this task. Inputs are
the frozen peripheral packet `/tmp/astra-general-peripheral.md` (SHA-256
`3fd108e484906bfbde538a0e7f63f1b069f7f6715034c8c6f2774e794de71c2d`),
the generic complement packet `/tmp/sol-general-marked-braid-import.md`
(SHA-256 `0b2e5527eae1b18456bf773181758a20057b8e333d3419db43dbdaaf30c19681`),
and its review `/tmp/luna-review-general-marked-braid.md`.
The latter review's SHA-256 is
`5cf8dd0a2f6d190852b8fa4cb07ff05349e0d90186363af1c63748b5a6761601`.

**Result.** The projective pairs `(Dbar_c,L_infinity)` are locally smoothly
trivial as embedded pairs over the entire squarefree-puncture locus `W`.
The proof constructs simultaneous local analytic coordinates at every
node, cusp and infinity point, then patches horizontal vector fields on
the compact projective plane. It supplies actual embedded trivializations,
not just a constant singularity ledger. The literal root maps remain
homotopic along these trivializations. Hence the generic marked `B_n`
isomorphism propagates to every `c in W`.

Section 6 also discharges the generic theorem's nonverticality and
compactified-punctured-line bundle inputs explicitly. Its remaining
topological input is the standard Zariski--van Kampen comparison already
specified and reviewed in the generic packet.

## 1. Family, hypotheses and statement

Fix `n>=4`, put `m=n-2`, and write

    f_c(z)=z^n+sum_(j=2)^(n-1)c_j z^j,       c in C^m,
    h_c(t)=(-f_c'(t), t f_c'(t)-f_c(t)),
    q_(c,t)(z)=[f_c(z)-f_c(t)-f_c'(t)(z-t)]/(z-t)^2,
    H_c(t)=f_c''(t) disc_z(q_(c,t)),
    W={c: H_c is squarefree}.

Let `D_c` be the image of `h_c` in coordinates `(a,b)`, equivalently the
discriminant of `f_c(z)+az+b`. The peripheral packet proves that `H_c`
has degree `m^2` with a nonzero leading coefficient independent of `c`.
Thus `W` is Zariski open. In proving a statement for a given `c in W`,
`W` is nonempty, and therefore path connected. Its curves have exactly
`m` ordinary cusps and `m(m-1)/2` ordinary nodes and no other affine
singularities. This is also exactly the ordinary family stipulated in
the task, with cusp/node collisions and multiple tangencies excluded.

Write `[A:B:Z]` for projective coordinates, `a=A/Z`, `b=B/Z`, and
`L_infinity={Z=0}`. The normalization extends to a morphism

    hbar_c: P^1 --> P^2,

of degree `n`; it is birational onto `Dbar_c`. The coprime coordinate
degrees `n-1,n` establish birationality. There is exactly one point of
`Dbar_c` at infinity, namely `O=[0:1:0]`.

For every `c_0 in W` there is a small coefficient ball `V subset W` and
a smooth fibre-preserving diffeomorphism

    Phi: P^2 x V --> P^2 x V,
    Phi_(c_0)=identity,
    Phi_c(Dbar_(c_0))=Dbar_c,
    Phi_c(L_infinity)=L_infinity.                       (1)

No global product trivialization over all of `W` is asserted; monodromy
around loops in `W` may remain. Local triviality (1) is sufficient.

## 2. Moving finite singular points and their analytic product charts

The roots of `H_c` can be labelled holomorphically on a sufficiently
small `V`, since they are simple. Cusp parameters are the roots of
`f_c''`; each gives a holomorphic cusp section in the target.
At a node parameter `t(c)`, the unique double root `u(c)` of
`q_(c,t(c))` also varies holomorphically: solve for its critical point
using `partial_z^2 q != 0`. It is the other normalization parameter
of that node, and their common image gives a holomorphic node section.
The pairing is locally constant. Distinct node and cusp sections stay
disjoint after shrinking `V`.

At a node, both parametrized branches are immersions, with tangent
directions `(-1,t(c))` and `(-1,u(c))`. They are transverse. The
holomorphic inverse function theorem, with parameters, gives local
defining functions `g_1,g_2` for the two branches. Their gradients are
independent at the node, so

    (a,b,c) |--> (g_1(a,b,c),g_2(a,b,c),c)

is a local ambient holomorphic coordinate change. The family becomes
`XY=0`, with node section `X=Y=0`, times the coefficient ball.

Here is an explicit simultaneous cusp construction. Let `t_0(c)` be its
simple root of `f_c''` and put `s=t-t_0(c)`. Translate the cusp to zero
and use the target coordinates

    X=-(a-a_0(c)),
    Y=b-b_0(c)+t_0(c)(a-a_0(c)).

On the normalization these satisfy

    X=s^2 A(s,c),        A(0,c)=f_c'''(t_0(c))/2 != 0,
    Y=s^3 B(s,c),        B(0,c)=f_c'''(t_0(c))/3 != 0.   (2)

Choose a local holomorphic square root of the nonvanishing `A` and
set `u=s sqrt(A(s,c))`. This is an invertible parameter change and
`X=u^2`. Express the other coordinate as `Y=Y(u,c)`. Its convergent
series starts in degree 3 and its cubic coefficient is nonzero. Splitting
that series into its even and odd parts gives convergent holomorphic
functions `E,C` with

    Y(u,c)=E(u^2,c)+u^3 C(u^2,c),       C(0,c) != 0.

The ambient coordinate change

    (X,Y,c) |--> (X, [Y-E(X,c)]/C(X,c), c)

is invertible and makes the entire cusp family the fixed parametrized
curve `(X,Y)=(u^2,u^3)`, equivalently `Y^2=X^3`. It preserves the
singular section. This proves a genuine local ambient product model,
including its coefficient dependence.

The normalization map is proper. Near any point of a fibre, after
shrinking the target neighbourhood and `V`, no other normalization
preimages appear besides the one or two just used. Otherwise compactness
of `P^1` would give an extra preimage in the original fibre. Thus these
charts describe the whole local curve, not an arbitrarily selected branch.

## 3. Exact simultaneous chart at infinity

Set `u=1/t` and introduce the holomorphic polynomials

    F(u,c)=u^n f_c(1/u)=1+sum c_j u^(n-j),
    G(u,c)=u^(n-1) f_c'(1/u)=n+sum j c_j u^(n-j).

The extended normalization near infinity is exactly

    [A:B:Z]=[-uG : G-F : u^n].                         (3)

Since `(G-F)(0,c)=n-1`, use the fixed ambient chart `B!=0`, with
`x=A/B`, `y=Z/B`. On the curve,

    x=-uG/(G-F),        y=u^n/(G-F),
    partial_u x(0,c)=-n/(n-1) != 0.                   (4)

The parametric inverse function theorem gives a holomorphic inverse
`u=u(x,c)`. Define

    v(x,c)=(-1)^n [(G-F)^(n-1)/G^n] evaluated at u(x,c).

This is a holomorphic unit with the coefficient-independent value

    v(0,c)=(-1)^n (n-1)^(n-1)/n^n != 0.

Equations (4) now give the exact graph equation

    Dbar_c: y=x^n v(x,c).

Consequently the simultaneous ambient coordinate change

    (x,y,c) |--> (x,y/v(x,c),c)                        (5)

makes the pair precisely `Y=X^n` together with `Y=0`, times `V`.
It fixes the infinity line pointwise in this chart. In particular the
infinity branch is smooth; its intersection with the infinity line has
constant order `n`. Formula (5), not that numerical order alone, is the
required uniform embedded statement at infinity.

## 4. Global ambient triviality by compactly supported local lifts

Let `M=P^2`, and consider the total pair in `M x V`. The singular sections
have the ambient product charts constructed above. At all remaining
points of the divisor, the normalization is a relative immersion with
one local branch; the inverse function theorem gives a relative smooth
divisor chart. Away from the divisor use an ordinary product chart.
Compactness of `M` allows a finite cover of the fibre over `c_0` by such
charts. Shrinking `V` gives a cover of `M x V` of the same kind.

Regard `V` as a ball in `R^(2m)`, with real coordinates `xi_j`. In each
chart lift every base coordinate vector `e_j` using its product structure.
The resulting local smooth
vector field projects to `e_j` and is tangent to the smooth curve and line
strata and to every node, cusp and infinity section. On charts meeting
the infinity line the ambient component of the lift can be zero on that
line, by (5); on its other charts use the ordinary constant-line lift.

Use a smooth partition of unity subordinate to the cover to patch the
local lifts into global fields `X_j` on `M x V`. Because their projections
are all `e_j`, the patched field still projects to `e_j`; because tangent
spaces are linear, it remains tangent to each indicated stratum. It can
also be taken to have zero ambient component on the infinity line.

For `c` near `c_0`, flow the field

    X_c = sum_j (xi_j(c)-xi_j(c_0)) X_j

for time 1 starting on `M x {c_0}`. Its base path is the straight segment
`c_0+s(c-c_0)`. Choose a smaller ball with closure inside `V`; compactness
of `M` gives existence throughout `0<=s<=1`. Smooth dependence on initial
conditions and reverse flow give a diffeomorphism of the fibres. The
fields preserve the singular sections and the smooth divisor strata.
A point of a smooth stratum cannot reach a singular section in finite
time: reverse-flow uniqueness and invariance of that section would place
its initial point on the section. Thus the entire pair is preserved.
This constructs (1), in fact fixing `L_infinity` pointwise.

Equivalently, the displayed local products supply the desired simultaneous
Whitney stratification: smooth divisor/line strata, the node/cusp sections,
the infinity section, and the open ambient stratum. For each curve model
the tangent and secant limits at its singular point agree branchwise;
for the cusp this follows from `(u^2,u^3)`, and for infinity from
`Y=0,Y=X^n`. Taking products with `V` preserves Whitney (a),(b).
The projection is a submersion on every stratum and is proper on the
ambient projective space. The explicit vector-field proof above avoids
needing an unverified general equisingularity or isotopy import.

## 5. Transport preserves the literal root-map marking

Let `V_c=C^2\D_c` and let

    nu_c: V_c --> Conf_n(C)/S_n

send `(a,b)` to the roots of the literal polynomial `f_c(z)+az+b`.
There is one continuous map on the total affine complement, given by
this same formula with `c` variable. Along a coefficient path `c(s)`
and its ambient isotopy `Phi_s`, the maps

    x |--> nu_(c(s))(Phi_s(x))

form a homotopy. A basepoint moves along the corresponding path in root
configuration space, so the induced homomorphisms on fundamental groups
are intertwined by the associated basepoint change, up to conjugation.
In particular, if `nu_*` is an isomorphism at one point of `W`, it is an
isomorphism at every point joined to it by a path in `W`.

Because `W` is path connected, a generic seed `c_* in W` therefore gives

    (nu_c)_*: pi_1(C^2\D_c) ~=> B_n  for every c in W.  (6)

The small normal meridian has its actual polynomial-root half-twist
marking throughout. This is stronger than abstract constancy of the
isomorphism class of the complement group.

## 6. Explicit inputs for the reviewed generic seed

Here we verify the two generic geometric conditions left explicit by the
C/68 review. Let `g(z)=f_c(z)+az`, and in the base `C^(m+1)_(c,a)` let
`Ca` be the caustic (a repeated critical point) and `Ma` the closure of
the Maxwell locus (distinct critical points with equal critical value).
The complement `T` consists precisely of polynomials with simple critical
points and pairwise distinct critical values. Critical roots cannot
escape while coefficients stay bounded, because `g'/n` is monic. Thus
a limiting equal-value pair can leave the distinct-point incidence only
by collision, which is already in `Ca`; no extra finite locus is omitted.

The caustic is irreducible: its incidence is parametrized by `t` and
`c_3,...,c_(n-1)`, solving `f_c''(t)=0` linearly for `c_2`, followed by
`a=-f_c'(t)`. Its fibres over `(c,a)` are finite, so its image is an
irreducible hypersurface. It dominates `C_c^m`, since every `f_c''` has
a root and the required `a` can be chosen.

For Maxwell, take `t!=u` and impose

    f_c'(t)=f_c'(u),
    f_c(t)-t f_c'(t)=f_c(u)-u f_c'(u),
    a=-f_c'(t).

The coefficient matrix of the first two equations on `(c_2,c_3)` is

    [ 2(t-u)        3(t^2-u^2) ]
    [ -(t^2-u^2)   -2(t^3-u^3) ],

whose determinant is `-(t-u)^4`. The incidence is consequently isomorphic
to an affine space of free coefficients over `{(t,u):t!=u}`, and is
irreducible of dimension `m`. Its map to `(c,a)` has finite fibres, since
a degree-`n-1` derivative has only finitely many ordered root pairs.
Hence `Ma` is an irreducible hypersurface. It dominates `C_c^m`: every
`c in W` has `m(m-1)>0` node parameters by the nonzero fixed leading
coefficient of `disc(q_(c,t))`, and each supplies a Maxwell point above `c`.

The two hypersurfaces are distinct. An all-degree witness in `Ma\Ca` is

    g(z)=z^n-(n-2)z^3+(n-3)z^2.

The distinct critical points 0 and 1 both have value 0. All its critical
points are simple: writing `m=n-2`, its derivative is `z h(z)`, where
`h(z)=(m+2)z^m-3mz+2(m-1)`. A common root of `h,h'` would have to be
`2/3` and satisfy `(m+2)2^(m-1)=3^m`, whereas the left side is strictly
smaller for all `m>=2` (start with `8<9` and induct). Also `h(0)!=0`.

Let `K(c,a)` be a reduced polynomial equation of `Ca union Ma`.
Neither irreducible factor is vertical. Thus as a polynomial in `a`
over `C(c)`, `K` is squarefree and each factor has positive degree.
In characteristic zero there is a nonempty Zariski open

    U_0={c: lc_a(K)(c) disc_a(K)(c) != 0}.

Over this open set the punctures of the `a`-line are exactly a fixed
number of simple roots of `K(c,a)`. Label them in disjoint small discs
and move them by local ambient isotopies of the line, with compact
support. This gives the required punctured-line fibration

    T|_(U_0) --> U_0

and its compactification in `P^1_a` with the infinity point fixed.
Nonzero leading coefficient gives a uniform root bound on compact base
neighbourhoods; thus this construction supplies the boundary condition
explicitly. Every fibre meets both irreducible components transversely
away from their intersection and singularities, because all roots of
the reduced product `K` are simple.

The fibre image in `pi_1(T)` is now normal, by the bundle exact sequence
and surjectivity of `pi_1(T|_(U_0)) --> pi_1(T)`. It contains a meridian
of each of `Ca,Ma`. Those normally generate the complement group in
simply connected affine space, so that fibre image is all of `pi_1(T)`.
These are exactly the inputs needed in C/68's van Kampen comparison.

For clarity about that remaining standard input: forgetting the constant
coefficient `b` gives over `T` a fibre consisting of the plane minus the
`n-1` critical values, with group `F_(n-1)`. The monic polynomial gives
bounded critical values over compact base sets, and there is a continuous
section on the whole derivative-coefficient base: take `b` positive real
and larger than all their absolute values. Standard affine Zariski--van
Kampen identifies the total configuration group with `F_(n-1)` modulo
the monodromy relations for `pi_1(T)`, and the fixed-c plane group with
the relations for the punctured `a`-line. Their images are equal by the
preceding paragraph, so these normal relation closures coincide. The
isomorphism obtained is the one induced by the actual root inclusion.
This is the comparison already reviewed in C/68; no general-plane
Lefschetz claim is used here.

Take the seed in `U_0 intersect W`, which is nonempty since both are
nonempty Zariski opens in the irreducible coefficient space. Sections
2--5 then extend this exact marked isomorphism to every `c in W`.

## 7. Exact bounded checks and review scope

Executed `python3 /tmp/astra-all-ordinary-braid-check.py` with Python
3.14.7 and SymPy 1.14.0; exit status 0. Exact arithmetic verifies the
Maxwell determinant, the infinity graph/unit identities and derivative
for `n=4,...,12`, the same nine all-simple-critical Maxwell witnesses,
and the explicit quartic cusp expansion `X=12u^2+4u^3`,
`Y=8u^3+3u^4`. The generic sample used for each infinity identity is
`f(z)=z^n+sum_(j=2)^(n-1)(j^2+1)z^j`.
Script SHA-256:
`48b0009810ec701b4967efd9c2768910ff15c56ced2df7726be4bd352c4c565e`.
These finite checks do not certify the global topological argument.

The conclusion is (6) for exactly the ordinary graph-dual family. The
essential new bridge is the simultaneous ambient construction at finite
singularities and infinity, followed by compact global integration.
Together with the separate peripheral packet it gives actual peripheral
centralizer equality in the marked full complement group at author scope.
The downstream Euler, retained-cusp compatibility and pure-braid-source
conditions still require their own established interfaces. No other
nonproper-curve family or unrestricted JC2 conclusion is claimed here.

The independent audit should check: the parameter-dependent cusp even/odd
coordinate change; absence of additional branches in the local charts;
the exact infinity unit (5); the patched-field flow preserving the pair;
and naturality of the literal root maps. Section 6 should be audited as
the explicit discharge of C/68's stated generic geometric inputs, with
its standard van Kampen premise kept identifiable.

MODE / RESULT: DISCOVER / complete author proof of all-W embedded local
triviality and the marked-isomorphism extension.
FIRST GAP: none identified in the new bridge; independent review required.
EXTERNAL PREMISE: the standard affine van Kampen comparison stated and
reviewed in C/68. Its nonverticality and infinity hypotheses are checked
explicitly in section 6.
NEXT DISTINCT ACTION: fresh review, then scoped integration by the owner.
