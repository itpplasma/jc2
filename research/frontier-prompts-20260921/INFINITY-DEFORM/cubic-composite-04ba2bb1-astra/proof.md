# A complete cubic-composite producer, including both exceptional strata

21 September 2026. Author: GPT-6 Astra Pro.
**AUTHOR-PROOF / PENDING FRESH INDEPENDENT REVIEW.**
No universal special-infinity or JC2 closure is asserted.

## 0. Contract and coordination

This packet occupies only `INFINITY-DEFORM/cubic-composite-04ba2bb1-astra/`.
Initial main was `04ba2bb11782e916c9bb4a82451fcfc62c5bf6e0`. The checkpoint
was committed by the contents API at `8ec2293019063695423a77895823afcc13f2c45c`.
The adjacent normal-order packet is preserved. PLAN and Fable torsion/48
assign the general conjugate-separation theorem to another author. We do
not claim that theorem as new or assume its pending conclusion. Instead we
prove an explicit family classification and a direct two-block consumer.
The N-sheet corridor worker's open producer is not an input.

The notation below concerns the actual reduced image of the displayed
polynomial normalization. Coordinate degrees `(6,3L)` are never identified
with the original Keller field degree `mu`. Only a COMPLETE irreducible
nonproper divisor can be substituted in the source consequence.

## 1. Exact theorem and the entire parameter split

Let L>=3 be an odd integer and b,c be arbitrary nonzero complex numbers. Set

    h(t)=t^3+c,  p(t)=h(t)^2,  q(t)=h(t)^L+b*t^2,
    Gamma=image(p,q) with reduced structure,
    k=(L-1)/2,  rho=b^3/c^(3L-2),
    A_L=27*L^2*(L-1)/((3L+1)*(3L-2)^2),
    T_L=54*L^3/((3L+1)^2*(3L-2))*A_L^(3*(L-1)/2).

In particular A_L is nonzero and T_L>2, so the two exceptional loci below
are disjoint. The parametrization is finite birational for every b,c.

**Theorem.**

(a) The finite singularities have precisely one of these three profiles:

* rho outside {2,T_L}: one ordinary cusp, and `(9L-3)/2` ordinary nodes;
* rho=2: one cusp/smooth-branch union with intersection multiplicity two,
  and `(9L-7)/2` ordinary nodes;
* rho=T_L: one ordinary cusp, one ordinary tacnode, and `(9L-7)/2` nodes.

There are no other finite singularities, no triple images, and no omitted
complex parameter values in these alternatives.

(b) Define the fixed-p contact-preserving space V_inf by requiring that a
polynomial direction m, deg(m)<3L, have strictly higher conjugate-difference
order than q at every nonidentity conjugate of p at infinity. Define I by
membership in the ACTUAL completed local algebra at every finite nonnode,
and V=V_inf intersect I. Then

    V_inf = C[h]_(degree in h < L) + C*t.

Write A(h)=S(p)+h*R(p), with deg(S)<=k and deg(R)<=k-1. On the ordinary
locus V consists of all such A(h). On either exceptional locus it consists
exactly of those A(h) with

    (p-a)^2 dividing R(p),
    a=c^2 when rho=2,  a=A_L*c^2 when rho=T_L.

Thus the dimension of V modulo its shear subspace is k ordinarily and
max(k-2,0) exceptionally. In particular a non-shear direction exists on
BOTH exceptional loci if and only if L>=7.

(c) Whenever rho is outside {2,T_L}, or whenever L>=7 without any exclusion
on rho,

    pi_1(C^2 minus Gamma) = Z.

Consequently Gamma cannot be the complete reduced nonproper divisor of a
polynomial Keller map with original field degree mu>1.

Explicit directions for (c) are

    m=h                              on the ordinary locus,
    m=h*(p-c^2)^2                     when rho=2,
    m=h*(p-A_L*c^2)^2                 when rho=T_L.

Their degrees in h are 1 or 5 and hence are strictly below L in the stated
applications. The result covers every odd L>=7 and all b*c!=0, including
both nongeneric multibranch strata. It is not an enumeration theorem.

For every L>=5, the old radial protected space W and the previous
strict radial-plus-high-order space E are both exactly span(1,p). Thus (c) is a
producer beyond both earlier spaces. The four exceptional cases with
L=3 or 5 are NOT excluded by this theorem. Section 9 gives an exact
shear-only control and reduces those residuals to four target-equivalence
classes, without claiming any of them is a Keller source.

## 2. A literal equation, normalization inverse, and infinity coordinates

More generally write q_f=h*f(p)+b*t^2 for a polynomial f. In target
coordinates (u,v), put

    E_f=v^3+3*v*u*f(u)^2-b^3*(u+c^2),
    G_f=3*v^2*f(u)+u*f(u)^3-2*b^3*c,
    F_f=E_f^2-u*G_f^2.

Substitution gives E_f(p,q_f)=h*G_f(p,q_f), hence F_f(p,q_f)=0. The
rational functions

    h=E_f/G_f,
    t=b*(h-c)/(v-h*f(u))

recover the ORIGINAL normalization parameter on a dense open of the image.
These are normalization inverses, NOT polynomial inverses of Keller maps.
The denominators do not vanish identically. For nonzero f of degree j,
G_f(p,q_f) has leading term 4*h^2*f(h^2)^3 of t-degree 6+18j; the other
terms have degrees 5+12j, 4+6j and zero. If f=0, G_f=-2*b^3*c is nonzero.
Also v-h*f(u) pulls back to b*t^2. Thus C(p,q_f)=C(t) for EVERY f.

Since p is monic, t is integral over C[p,q_f]. The affine normalization
is exactly A^1_t. The polynomial F_f is monic of degree six in v. The
field degree [C(t):C(p)] is six, so F_f is the minimal polynomial of q_f
and is reduced and irreducible. This supplies the actual universal
incidence equation later, not an unrelated algebraic model.

For the original q, in w=1/t the embedded infinity ring is literally
C[[X,Z]] inside C[[w]], where

    X=w^(3L-6)*(1+c*w^3)^2/((1+c*w^3)^L+b*w^(3L-2)),
    Z=w^(3L)/((1+c*w^3)^L+b*w^(3L-2)).

Use the uniformizer v0=h^(-1/3)=w*(1+c*w^3)^(-1/3) with leading coefficient
one. Then p=v0^(-6) and

    t=v0^(-1)*(1-c*v0^3)^(1/3),
    q=v0^(-3L)+b*v0^(-2)*(1-c*v0^3)^(2/3).                 (1)

These are identities with the actual coefficients. No semigroup-only
membership test or formal target coordinate change of a Keller map occurs.

## 3. All-parameter contact and delta calculation

The completed extension above p=infinity has conjugates v0 -> zeta*v0,
zeta in mu_6. The three zeta with zeta^3=-1 give q-difference order -3L;
L is odd, so the leading coefficient does not cancel. The two nonidentity
zeta in mu_3 give order -2, with coefficient b*(1-zeta^(-2)) nonzero.
Thus the five orders are

    -3L, -3L, -3L, -2, -2.                               (2)

Every m=A(h) with deg_h A<L is invariant under mu_3; its other differences
have order strictly greater than -3L. Consequently q+lambda*m preserves
(2) for EVERY lambda in C, not just nearby or generically. The degree
remains 3L. The explicit inverse in section 2 separately proves every
member birational, since our directions have the form h*R(p) (or, more
generally, the shear part is removed by a triangular target translation).
For arbitrary A(h), one may instead use (2): all six conjugates are distinct,
so the local minimal degree over C((1/p)) is six and forces C(p,q+lambda*A)=C(t).

Here is a direct finite-delta proof, so no generic-infinity adapter is
silently imported. S=C[t] is free over C[p] with basis 1,t,...,t^5. For a
birational member B=C[p,q_lambda], the basis 1,q_lambda,...,q_lambda^5 is
free over C[p], by its monic minimal polynomial. The quotient S/B has
finite complex length equal to the sum of the finite local deltas.
A basis-change matrix M over C[p] satisfies

    Disc(B)=(det M)^2*Disc(S),
    dim_C(S/B)=deg_p(det M).

The second equality follows from Smith normal form over C[p]. The trace
discriminant of S is Disc_T(p(T)-u), of u-degree five. The discriminant of
B is the norm of the product of the five conjugate q-differences. Formula
(2) gives its u-degree 9L+4: taking the norm multiplies the v0-order by six,
and u=v0^(-6) converts back by dividing by minus six. Therefore, for EVERY
parameter,

    Delta_fin=(9L+4-5)/2=(9L-1)/2.                         (3)

Localization identifies this length with the sum over all finite points;
there is no omitted infinity contribution in this calculation. The unique
point of the projective normalization over infinity and degree 3L then
also give constant infinity delta by the plane genus formula.

For completeness the contact space is exactly the one in part (b).
Write uniquely m=A(h)+t*B(h)+t^2*C(h). Under the mu_3 conjugates these
summands have three different characters. Every nonzero C gives a pole
of order at least two; every nonconstant B gives a pole of order at least
four. They cannot cancel each other. A constant B is allowed, of order
minus one, and A is invariant. The other three conjugates impose no
additional condition on directions of degree below 3L. This proves V_inf.

## 4. Exhaustion of all finite singularities

The derivatives are

    p'=6*h*t^2,  q'=3*L*h^(L-1)*t^2+2*b*t.

Their only common zero is t=0: at a zero of h one has t!=0 and q'=2bt!=0.
At zero, p-c^2=2ct^3+t^6 and q-c^L=bt^2+L*c^(L-1)t^3+... . Thus this
branch is an ordinary (2,3) cusp. Indeed h is the square root of p near
h=c!=0, so its actual branch ring contains t^3=h-c and t^2=(q-h^L)/b.
Conversely both coordinates lie in C[[t^2,t^3]]. The branch ring is exactly
C[[t^2,t^3]] in the fixed parameter, with certified conductor t^2*C[[t]].

Suppose distinct t,u map to one point. From p(t)=p(u), either their h-values
agree or are opposite. Agreement and q(t)=q(u) give t^2=u^2, whereas h
agreement gives t^3=u^3. Hence t=u, impossible. Therefore write

    H=h(t)=-h(u)!=0,
    2*H^L+b*(t^2-u^2)=0.                                (4)

For each prescribed h-value, t^2 and t^3 determine t uniquely. Thus a fibre
has at most two distinct parameters, and no triple image occurs. All finite
singularities are now either the unique nonimmersed branch or solutions
of (4). This is exhaustive because a finite birational parametrization
is an isomorphism near a point with one immersed preimage.

### 4.1 The cusp meets another branch exactly on rho=2

At t=0, (4) requires u^3=-2c and b*u^2=2c^L. Eliminating u gives
b^3=2c^(3L-2), and conversely on that locus

    u=-b*c^(1-L)

satisfies both equations. It is unique and nonzero. That branch is smooth
and p'(u)!=0. Its tangent is not the cusp's vertical tangent p=c^2, so
its intersection multiplicity with the cusp is exactly two.

### 4.2 Tangencies between smooth branches

Assume t*u!=0 in (4). Both branches are graphs over p, since H!=0. Put
S0=t+u and T0=t*u. One has S0!=0 because

    S0^3-3*S0*T0=-2c.

The equality of their q/p slopes is equivalent to

    3*L*H^(L-1)+b*S0/T0=0.

Also H=(t-u)*(S0^2-T0)/2, so (4) gives
H^(L-1)*(S0^2-T0)=-b*S0. Eliminating yields, with K=3L+1,

    T0=S0^2/K,
    S0^3=-2c*K/(K-3),
    H^2=A_L*c^2,
    b=-3*L*S0/K*(A_L*c^2)^((L-1)/2).                      (5)

Cubing the last identity gives exactly rho=T_L. Conversely that equation
specifies the unique nonzero S0 by the last identity in (5). Its cube is
the required one; take T0=S0^2/K and the roots t,u of z^2-S0*z+T0.
Their product and discriminant are nonzero, since K>4. Equations (4) and
the slope equality follow from (5), using that L-1 is even. There is thus
exactly ONE unordered tangent pair on this locus, not three choices of S0.

To check its order, use H as a local coordinate and the branches
 t(H)^3=H-c, u(H)^3=-H-c. Define

    D(H)=2H^L+b*(t(H)^2-u(H)^2).

At a tangency D=D'=0, while

    D''=2L(L-1)H^(L-2)+(2b/9)*(-1/t^4+1/u^4)
       =-L*(L-1)*(3L-2)*(3L+1)*H^(L-2) != 0.              (6)

The last equality follows by inserting T0=S0^2/K and
(t-u)^2=S0^2-4T0. Since p=H^2 has nonzero derivative, the two smooth
branches have intersection multiplicity exactly two: an ordinary tacnode.

### 4.3 The two exceptional loci cannot meet

Set d=4/((3L+1)*(3L-2)^2), e=(9L+2)/(27L^3), and j=3(L-1)/2.
Direct identities give A_L=1-d and T_L=2*(1-d)^j/(1-e). Here 0<d,e<1,
while

    j*d=6*(L-1)/(27*L^2*(L-1)+4)<2/(9*L^2)<e.

Bernoulli's inequality gives (1-d)^j>=1-jd>1-e, hence T_L>2. This is an
exact all-L argument, not a numerical separation. All other double images
are transverse nodes. Their counts in (a) follow from (3): the deltas of
a cusp, tacnode, and cusp/smooth union here are respectively 1,2,3.
The last value is 1+0+2; the direct local exact sequence in section 5
also proves this additivity. This completes the finite exhaustion.

## 5. Literal local-algebra conditions and the exact producer threshold

At t=0, every A(h) is a formal function of p: take the square root near
h=c!=0. It therefore belongs to the actual cusp local algebra. The extra
direction t in V_inf does not: its linear coefficient is nonzero. Hence
V has no t summand, on any of the three strata.

At the exceptional two-branch point, let a be its p-value, c^2 or A_L*c^2.
On the two branches h is respectively +sqrt(p) and -sqrt(p), with a!=0.
For A(h)=S(p)+hR(p), the restrictions are

    S(p)+sqrt(p)*R(p),  S(p)-sqrt(p)*R(p).

Let O=C[[p-a,q-q0]], with branch equations f1,f2. The exact sequence

  0 -> O/(f1*f2) -> O/(f1) direct-sum O/(f2) -> O/(f1,f2) -> 0

has last map the difference of restrictions. At a tacnode both branches
are graphs over p and their difference has order two, so
O/(f1,f2)=C[[p-a]]/((p-a)^2). At the cusp/smooth point the smooth branch
is a graph over p; the cusp has vertical tangent and multiplicity two.
Substituting this graph into the cusp equation again has exact order two
in p-a. The same intersection algebra results. Since sqrt(p) is a unit,
our pair of restrictions comes from the actual union algebra if and only if

    R(a)=R'(a)=0.                                        (7)

This proves necessity as well as sufficiency, with the actual coefficients
and branch identifications. It is not just a conductor sufficient bound.
The two rows (evaluation and derivative) on 1,p,...,p^(k-1) have rank
min(2,k), proving the dimensions claimed in (b).

A separate conductor certificate verifies the displayed directions without
any truncated-jet inference. For two smooth branches of intersection two,
branch-supported germs of orders at least two are in the union ring: multiply
a representative on one branch by the other branch equation, and add the
two supported terms. For the cusp/smooth union the same construction gives
orders at least four on the cusp and at least two on the smooth branch.
Indeed the other equation has order two on each, and the isolated cusp
conductor is two while the smooth branch conductor is zero. These are
certified conductor ideals, not guessed short cutoffs.

The exceptional direction h*(p-a)^2 has orders two on both tacnode
branches, or orders six and two at the cusp/smooth union (p-a has orders
three and one). It lies in these certified ideals. At an isolated cusp
it is already a function of p. On the ordinary locus h itself is a
function of p at the sole nonnode. Thus every stated direction satisfies
ALL finite nonnode conditions. It is a nonzero odd polynomial in h and
cannot belong to C[p]=C[h^2]. This proves the explicit producer.

## 6. Full affine family, finite profile, and actual-member transfer

Choose the corresponding m=h*R(p) of degree below 3L and set
q_lambda=q+lambda*m, with lambda ranging over the WHOLE affine line.
Section 3 gives birationality, fixed degree and fixed finite delta for
every parameter. There is no excluded nonbirational parameter.

At a marked nonnode the original completed ring A_P contains p and m.
Hence the completed algebra generated by the new coordinate pair lies in
A_P, inside the same product of normalized branch rings. Its delta is at
least the original delta. The marked parameters retain a common residue;
birationality keeps them distinct branches. Distinct original image points
stay separate for small lambda. Each original node persists by the implicit
function theorem on p(t)=p(u), q_lambda(t)=q_lambda(u), whose parameter
Jacobian is the nonzero determinant of its original transverse tangents.
These marked points and nodes already exhaust (3). Therefore nearby
parameters have no further singularities or extra branches, and the
marked rings equal A_P by equality of finite codimensions. Multiplicities
are unchanged: local-algebra membership prevents a lower order, and the
original first nonzero coefficient stays nonzero nearby.

Here is the exact application of the reviewed abstract C/122 section-1
line lemma; neither C/290's coprime scope nor the new general separation
packet is substituted for it. Choose a generic finite eta for the original
curve, and use target coordinates z=v-eta*u, ell=u, with inverse
u=ell, v=z+eta*ell. There are finitely many excluded directions. In particular
the dual parametrization alpha=q'/p', beta=q-alpha*p is birational:
d beta/d alpha=-p in C(alpha,beta), so p,q belong to that field and it
is C(t). Thus bitangent/flex exceptions are finite. Tangents through the
finitely many singular points and singular-point joins add finitely many
exceptions; a whole dual line would force p constant by the same identity.
The derivative pencil after its common gcd has simple roots generically.

For that direction form the literal resultant

    H(lambda,z,ell)=(-1)^(3L) Res_t(q_lambda(t)-eta*p(t)-z, p(t)-ell).

It is monic of degree 3L in ell for EVERY lambda, since deg m<3L. Every
member is birational, so no entire z-line over any parameter lies in the
reduced discriminant support. Near lambda=0 the established finite
profile fixes the singular-point count and branch multiplicities. If G is
the sum of multiplicity minus one over its finite branches, the residual
projection derivative has degree 3L-1-G and fixed nonzero leading term.
Its simple critical points and their values continue analytically; so do
the distinct singular-point values. There are exactly

    N0=#Sing(Gamma)+(3L-1)-G

distinct bifurcation values, expressed locally as disjoint analytic graphs.
No new singularity can enter from infinity because (3) is exhausted; no
critical point escapes because the derivative degree and leading term are
fixed. Thus for the global reduced discriminant d(lambda,z), its generic
z-degree is N0 and at zero both leading_z(d) and disc_z(d) are nonzero.
These are precisely C/122's exceptional-set tests. The lemma gives the
ACTUAL inclusion isomorphism

    pi_1(C^2 minus Gamma) -> pi_1(Y),
    Y={(lambda,u,v): F_(u^k+lambda*R(u))(u,v)!=0}.          (8)

The lemma's proof uses the monic punctured-line bundle and its outer
section; the good z-line surjects onto the base discriminant complement,
and filling its vertical discriminant divisors gives the same van Kampen
relations. C/122 is an unchanged real dependency; the present noncoprime,
multibranch applicability is new author mathematics requiring review.

## 7. Direct marked two-block cyclicity; no pending general theorem

Choose a generic u0, avoiding zero, c^2, the zeros of R and all actual
p-coordinates of double images. The roots of p=u0 split into two sets of
three, with h=+sqrt(u0) and h=-sqrt(u0). The six affine lines in the
(lambda,v) slice of Y are

    v=h_i^L+b*t_i^2+lambda*h_i*R(u0).

Within a block the slopes agree and the three intercepts are distinct:
t_i^3=h_i-c!=0, whose three roots have distinct squares. The two blocks
have opposite nonzero slopes. Their nine cross-intersections are distinct
ordinary finite double points; a triple would contain two distinct
parallel lines. This verifies the full arrangement directly. No generic
triple-cover or pending separation consumer is needed.

Oka--Sakamoto's product theorem applies to the two unions of three parallel
lines: their degrees are three and their nine finite intersections are
distinct. The abstract complement group is F_3 times F_3. To retain marking,
use the NATURAL forgetting map to the product of the two class complements.
Common vertical-fibre meridians map to their own free generators in one
factor and to the identity in the other. This map is surjective. A finite
product of finitely generated free groups is Hopfian, so, in view of the
abstract product, it is an isomorphism. Thus these actual two factor
subgroups are normal and commute in the SAME based fibre frame.

For clarity the elementary Hopfian input follows from residual finiteness:
a reduced nontrivial free word is separated by completing its finite
labelled path to finite permutations. Products remain residually finite.
In a finitely generated residually finite group a surjective endomorphism
permutes the finitely many normal subgroups of each given finite index
by inverse image, forcing its kernel into their intersection, hence to one.

The monic-in-v equation F_f has a continuous root-bound outer section over
the entire affine (lambda,u) base. Over the discriminant complement the
fibre is a six-punctured line. Perturb loops off vertical discriminant
divisors and use the bundle plus that section: base loops lifted by the
section contract in Y, so the generic fibre surjects onto pi_1(Y). The
whole two-line-block slice contains that fibre and also surjects. Images
of the two marked factors remain normal, commuting, and generate pi_1(Y).

At lambda=0 a large u-circle has the actual full six-cycle root monodromy
of the monic degree-six p. It exchanges the two h-blocks. Its outer-section
lift contracts in Y, so braid transport identifies the two normal factor
images. Based meridians can acquire conjugating words, but normality
absorbs precisely those words; the inverse loop gives the reverse inclusion.
The common factor image commutes with itself and generates the group.
Thus pi_1(Y) is abelian. The same six-cycle identifies all six meridians,
so the group is cyclic. It is infinite: the reduced irreducible polynomial
F_f defines a winding map Y -> C* carrying a small positive meridian to
one in Z. Consequently pi_1(Y)=Z, and (8) proves (c).

The only non-elementary external group import is the abstract product
theorem of M. Oka and K. Sakamoto, J. Math. Soc. Japan 30 (1978), 599--602,
DOI 10.2969/jmsj/03040599. The primary theorem page 599 and proof page 601
were read, including PDF screenshots. Marking and the source application
are proved here, not silently attributed to that theorem. This is not an
argument that H1=Z alone forces pi1=Z.

## 8. Original polynomial Keller-source consequence

Let F=(P,Q) be an actual polynomial Keller map, and suppose its COMPLETE
reduced nonproper divisor is this Gamma in the stated target coordinates.
Keep R=C[P,Q] subset S=C[x,y], their fields K subset L_source, and the
actual normalization X of the target in L_source. The Zariski-main
factorization is the original open immersion j:A2_source -> X followed
by the finite pi:X -> A2_target. All retained/missing sets are unchanged.
Over U=A2_target minus Gamma the original source is a connected finite
etale cover of degree mu=[L_source:K]; its original sheet action is transitive.

For a reduced equation g of Gamma, g(P,Q) is a nonconstant polynomial.
A component of its nonempty zero set cannot be contracted by the etale map,
so it dominates Gamma. A generic smooth target point therefore has an
actual retained smooth source preimage. The local inverse function theorem
there supplies a sheet fixed by the primitive positive meridian. Connector
choices merely conjugate this actual action and preserve fixed-point
existence. No abstract action or alternative filling is substituted.

But pi1(U)=Z, whose primitive meridian generates it. In a transitive finite
cyclic action that generator acts as a single mu-cycle. A fixed sheet forces
mu=1. Thus every stated family member is excluded as a complete nonproper
divisor for mu>1. A component inside a larger divisor is NOT covered.

For the sector endgame, a birational Keller map has rational inverse
coordinates A,B. Any target irreducible pole divisor of one inverse
coordinate has a component of its polynomial pullback dominating it, by
the same noncontraction argument. At a generic point etaleness preserves
the pole order, contradicting A(P,Q)=x and B(P,Q)=y. Hence A,B have no finite
divisorial poles and are polynomials. The four rational identities become

    A(P,Q)=x, B(P,Q)=y, P(A,B)=u, Q(A,B)=v.

This derives all four identities only AFTER the family's complete-divisor
hypothesis; it does not establish that hypothesis for arbitrary sources.
Indeed an automorphism has empty nonproper divisor, so the asserted nonempty
Gamma could not occur then either.

## 9. Rigidity controls and a proved finite residual within this family

For L>=5, s=3L>12=2 deg p. If m/q=F(X,Z) belongs to the original infinity
ring and deg m<s, F has zero constant term. Multiplying its monomials by q,
the linear terms give p and 1. Every monomial of total degree at least two
has strictly negative Laurent degree: p^i/q^(i+j-1) has degree
6i-s(i+j-1)<0. Formal completeness cannot add a nonnegative degree from
these terms. Taking polynomial parts proves

    W_inf=span(1,p),  W=span(1,p).

In the previous normal-order packet's notation a=s-6. From (1),

    X=v0^a/(1+b*v0^(s-2)*(1-c*v0^3)^(2/3)),
    Z=v0^s/(1+b*v0^(s-2)*(1-c*v0^3)^(2/3)).

Normalizing r=X^(1/a) gives

    Z=r^s+(6b/a)*r^(2s-2)+higher terms.

Because gcd(a,s)=3 and gcd(3,2s-2)=1, the last separation order in that
chart is B=2s-2. Its low-degree allowance D=2s-B is two. Thus
E_inf=span(1,p,t). The finite cusp condition removes t, even when that cusp
shares its image with the smooth branch. Hence E=span(1,p), throughout
this L>=5 family. We used exact expansions, not a guessed conductor cutoff.

At L=5 and rho=2 or T_5, part (b) gives exactly

    V=span(1,p,p^2).

For an exact rational control choose c=4,b=512,L=5. The cusp at t=0
shares its image with t=-2. This is a genuine polynomial curve control
where even the enlarged fixed-p contact producer is shear-only, not a
polynomial Keller counterexample. The false mutation 'one vanishing factor
is enough' accepts h*(p-c^2), but (7) rejects it because its derivative at
p=c^2 does not vanish. The square repairs membership, but then h-degree
five equals L, violating the all-parameter fixed-degree guard. No closure
is claimed for this control. At lambda=-1 the attempted direction
h*(p-a)^2 cancels the leading term: q-m=2a*h^3-a^2*h+b*t^2
when L=5. The degree falls from 15 to 9, while the explicit normalization
inverse still proves birationality. Thus birationality alone would not
repair the lost fixed-degree/delta hypothesis.

There is a proved finite residual within the ENTIRE displayed family:
L=3 or 5, each with rho=2 or rho=T_L. Choose alpha^3=c, reparametrize t=alpha*z,
and make the invertible target scaling (u,v)->(u/c^2,v/c^L). Its inverse is
(u,v)->(c^2*u,c^L*v). This gives c=1 and coefficient beta with beta^3=rho.
The three cube roots of beta^3 are equivalent by z->omega*z. Thus precisely
four parameter-equivalence representatives remain outside (c), not an
unbounded search. Their source exclusion is not supplied by this packet;
they are concrete handoffs to other mechanisms, not assumed corridor cases.

## 10. Evidence, imports, and first global gap

The self-contained family algebra above is AUTHOR-PROOF. Its new
noncoprime/multibranch application of C/122 and the marked product needs a
fresh independent review; existing C/298, C/301 or C/290 labels do not
review this packet. No available fresh reviewer was invoked in this session.

Read dependencies include the original C/122 line lemma, C/265--266 and
TEMPLATE-REPAIR/03 local-profile/composition, C/290's marked product proof,
C/298--301, C/304's silent-cone control, the adjacent normal-order proof,
Fable torsion/48 and the current PLAN/proof-graph scope. C/243 is not an
extra hypothesis: the directional count used above was reconstructed
with its profile supplied by (3), not imported from an old minimal-jet cell.
The checker tests explicit formulas and countercontrols; it is not a
proof of universal topology. Literature novelty is UNRESOLVED, consistent
with docs/literature.md and docs/state-of-art-and-novelty.md. The contact
method and marked consumer are acknowledged as concurrent/existing work,
not inventions claimed by this family packet.

First still-open global implication: arbitrary polynomial Keller-source
conditions have not been proved to place the complete divisor in this
family or to force a non-shear direction outside it. The universal
protected-rigid/special-infinity parent remains OPEN, as do any unclosed
reducible-support and core-generation applications. No status promotion
of that parent or unrestricted four-identity theorem follows here.
