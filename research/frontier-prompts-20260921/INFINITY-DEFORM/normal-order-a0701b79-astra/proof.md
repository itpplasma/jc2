# Radial-plus-high-order deformations beyond protected rigidity

21 September 2026. Author: GPT-6 Astra Pro.
**AUTHOR-PROOF / PENDING INDEPENDENT REVIEW.** This is not a reviewed closure
of special infinity or JC2. The claimed theorem, its source application,
exact controls, and residual producer are separated below.

## 0. Scope and relationship to the live lane

Initial source main was `2657acd48a9351cdb3c1a2cc207c6fba19f4527e`.
Mathematical dependencies were reread through
`dcb0c686abcd36ac18d833fa73f86d7b2322b577`.
C/301 already supplies the reviewed implication from a protected non-shear
direction to cyclicity. C/304 already supplies its direction dictionary.
Neither result is claimed again as new. The contribution here is a strictly
larger deformation space, including arbitrary numbers of infinity
characteristic stages, and an exact protected-rigid example in that space.

The argument uses the actual parametrization and its completed rings. It
never replaces a source by an abstract permutation action. Its formal
coordinate maps act only on germs at infinity, not on the polynomial Keller
source. The direct actual-sheet corridor construction belongs to the
INFINITY-CORE lane and is not assumed here.

## 1. Statement with exact quantifiers

Let `p,q in C[t]` be monic, `2 <= n=deg p < s=deg q`, and assume
`C(p,q)=C(t)`. Monicity is harmless: separate nonzero target-coordinate
scalings achieve it. Write `Gamma=image(p,q)` with reduced structure and
put, in the actual normalization coordinate `w=1/t`,

    a=s-n,  X=p(1/w)/q(1/w),  Z=1/q(1/w),
    A_inf=C[[X,Z]] subset C[[w]].

The leading coefficients of X and Z are one. Set `v=X^(1/a)=w+...`, using
the root with leading coefficient one, and expand

    Z=z(v)=sum_(k>=s) z_k v^k.

For `a>=2` and each nontrivial `zeta in mu_a`, define

    k(zeta)=ord_v(z(v)-z(zeta*v)),  B=max_(zeta!=1) k(zeta).

These numbers are finite, since the actual branch is primitive. They are
computed from its actual coefficients. In particular no claim that a
valuation-semigroup guess determines embedded membership is made. For
`a=1` set `B=s`; the branch is smooth and the root-separation conditions
below are vacuous. In all cases `B>=s`. Define

    D=2s-B <= s,
    L_D={l in C[t]: deg l < D} if D>0, and L_D={0} otherwise,
    W_inf={r in C[t]: deg r<s and r/q in A_inf},
    E_inf=W_inf+L_D.

The zero polynomial is admitted in every direction space. At each finite
singular point P of Gamma that is not an ordinary node, keep its actual
normalization preimages and actual embedded completed local ring

    A_P subset T_P=direct-sum_j C[[t-a_(P,j)]].

Let I be the vector space of polynomials whose full germ tuple belongs to
A_P for every such P. Put

    E=I intersect E_inf,
    delta_bad=sum_(P nonnode) dim_C(T_P/A_P).

**Theorem R.**

1. For every `u in E_inf`, `(p,q+u)` is birational onto its image, has degree
   s as a projective curve, and has the same infinity delta as `(p,q)`.
2. In an analytic neighborhood of zero in the full affine space E, every
   original marked nonnode has its original embedded local algebra in the
   fixed normalization. The original ordinary nodes persist, and these are
   all the finite singularities. Branch multiplicities are unchanged.
3. If `E` is not contained in `C[p]`, then

       pi_1(C^2 minus Gamma) = Z.

4. Consequently no polynomial Keller map of generic field degree greater
   than one has this Gamma as its **complete reduced nonproper divisor**.
   This assertion is for an irreducible complete divisor, not merely one
   component of a reducible divisor.

A sufficient producer is

    delta_bad < dim E_inf - dim(E_inf intersect C[p]).             (R1)

In particular, for D>0 the easier, potentially weaker inequality

    delta_bad < D-1-floor((D-1)/n)                                (R2)

suffices. Neither inequality is asserted universally or as an equivalence.
This theorem includes the old protected alternative because `W subset E`.
The case n=1, omitted from the notation, is a polynomial graph with
complement `C x C*`, and needs none of these arguments.

## 2. Root separation determines the needed delta

Write `R=C[[v^a,z(v)]]` and `T=C[[v]]`. Primitivity says the stabilizer of
z under `v -> zeta*v` is trivial. Indeed `C((v))/C((v^a))` is cyclic with
these automorphisms, so a nontrivial stabilizer is exactly a proper
intermediate field containing both coordinates. Thus the minimal polynomial
of z over `C((v^a))` has degree a. Its conjugates are `z(zeta*v)`.

Put x=v^a. The minimal polynomial has coefficients in `C[[x]]` (symmetric
in the conjugates and integral) and reduces to `Y^a` at x=0. Weierstrass
division gives the free `C[[x]]` basis `1,z,...,z^(a-1)` for R. The
normalization T has basis `1,v,...,v^(a-1)`. For the latter basis its trace
discriminant is a nonzero constant times `x^(a-1)`.

Let M be the basis-change matrix from the R basis to the T basis. Smith
normal form over the DVR `C[[x]]` gives

    ord_x det M = length_(C[[x]])(T/R) = dim_C(T/R).

Trace discriminants change by `(det M)^2`. The discriminant of the z-basis
is, up to sign, the norm of
`product_(zeta!=1)(z(v)-z(zeta*v))`. Its x-order is `sum k(zeta)`:
taking the norm multiplies v-order by a and converting v-order to x-order
divides by a. Consequently

    2 delta_inf = sum_(zeta!=1) k(zeta) - a + 1.                  (R3)

For a=1 both sides are zero. This proves the delta formula actually used
here, without importing a semigroup-based equisingularity assertion.

For the one-pair controls below, if after subtracting a polynomial H(X)
the orders are a and beta with gcd(a,beta)=1, all k(zeta)=beta. The same
basis argument gives semigroup `<a,beta>`: basis terms have distinct
valuations modulo a, so their leading orders cannot cancel. Its conductor
is `(a-1)(beta-1)`. Successively subtracting elements with a prescribed
leading term in every order at or above this conductor, and using
completeness, proves

    w^((a-1)(beta-1)) C[[w]] subset A_inf.

Thus the conductor exponents used by the finite-jet controls are certified,
not guessed from an insufficient prefix.

## 3. A weighted perturbation lemma and the enlarged infinity space

**Lemma.** Suppose a parametrized branch with coordinate orders a,s is
changed by

    X_new-X=O(w^(a+e)),  Z_new-Z=O(w^(s+e)),  e>0.

Then its normalized first coordinate satisfies
`v_new=X_new^(1/a)=v+O(v^(e+1))`, with inverse of the same order. Since z
starts in degree s, writing the new second coordinate in v_new changes
z only by `O(v_new^(s+e))`. If `s+e>B`, all coefficients through B remain
unchanged. Each k(zeta), including the coefficient witnessing its first
nonzero term, is therefore unchanged. The new stabilizer is trivial,
the new parametrization is primitive, and (R3) proves equal delta.

For a=1 the first coordinate is still a uniformizer and both branches
are smooth. This handles that exception directly.

If `l in L_D` has degree d, put e=s-d. The exact coordinates of the
polynomial member q+l are

    X_l=X/(1+l/q),  Z_l=Z/(1+l/q).

The denominator is a unit with constant term one and `ord(l/q)=e`.
Thus the lemma applies because `s+e=2s-d>B`. This is an assertion for
**every finite coefficient choice** of l, not just a generic or small one.
It also applies with l replaced by lambda*l for every lambda in C.

Now take `r in W_inf`. The germ r/q is an element F(X,Z) of the maximal
ideal of the actual ring A_inf. Lift it to a formal series in two variables.
The formal plane map

    Phi(X,Z)=(X/(1+F(X,Z)), Z/(1+F(X,Z)))

has identity derivative at the origin and is invertible. It carries the
original infinity parametrization to that for q+r. Its inverse is radial
as well: it multiplies both coordinates by the same formal unit. This
follows either by solving on each formal ray, or by applying the inverse
function theorem to `u=1+F(uX,uZ)` with u(0)=1.

Radial maps and their inverses preserve the error box

    (O(w^(a+e)), O(w^(s+e))).

For example, if the common unit U changes under such an error, then its
change has order at least a+e; multiplying this change by X or Z has order
at least 2a+e or s+a+e. The original errors multiplied by U retain their
respective bounds. Formal substitution justifies this term by term.

Add l to q+r. The new coordinates differ from the q+r coordinates in this
same box, because `l/(q+r)` has order e. Apply Phi inverse. The result is
the original parametrization plus an error in the box. The lemma gives
primitivity and the original delta. Since every element of E_inf can be
written r+l, assertion 1 at infinity follows for the entire space.

This is the decisive repair: **equality of the original embedded infinity
ring is not necessary**. Radial equivalence followed by a sufficiently
high-order error is enough. No global polynomial coordinate change is
being asserted for Phi.

## 4. Actual normalization and finite-profile exhaustion

For every member, monicity of p makes `C[t]` finite over `C[p,q+u]`.
The projective map has only t=infinity above the line at infinity. In the
finite normalization of its image, the global degree of the map from P1
equals the ramification degree at this unique preimage: the sum of local
degrees over that point is the global degree. Section 3 gives a primitive
local branch, hence local degree one. Therefore the global map is
birational. Its projective degree is s, since the pullback of a generic
line has degree s. Its normalization is the original P1, with the original
finite normalization A1, not a substitute cover.

The genus formula consequently fixes for every member

    Delta=sum_(finite P) delta_P=(s-1)(s-2)/2-delta_inf.          (R4)

We now prove the finite profile, rather than assume a generic one. For
u in E, the marked coordinate germs p and q+u at a nonnode P lie in A_P.
Their residues agree on its marked branches. The new marked branch algebra
therefore satisfies

    A_(u,P) subset A_P subset T_P,
    dim(T_P/A_(u,P)) >= delta_P.

The formal-series closure in this inclusion is legitimate because the
finite conductor quotient is Artinian and the completed rings are closed.
Distinct marked branches remain distinct normalization branches by global
birationality. Additional branches only increase local delta.

After shrinking an analytic neighborhood of zero, distinct original
singular points remain separate and the first nonzero coefficient giving
each branch multiplicity remains nonzero. Every translated element of A_P
has order at least that branch multiplicity, so it cannot decrease either.
An original ordinary node with preimages t1,t2 persists by the implicit
function theorem on

    p(t1)=p(t2),  (q+u)(t1)=(q+u)(t2):

its Jacobian is the nonzero determinant of the two original tangent
vectors. Its two branches remain smooth and transverse.

If there were N_nodes original nodes, these lower bounds already contribute
`delta_bad+N_nodes=Delta`. Equation (R4) forces equality everywhere. There
are no additional finite singularities, extra branches at a marked point,
or missing nodes, including events hypothetically arriving from infinity.
Equality of the finite codimensions and the algebra inclusion imply
`A_(u,P)=A_P`. This proves assertion 2 in a neighborhood in the FULL affine
space E; it does not replace that space by an exact-type open stratum.

Certified conductor jets implement I exactly. For each P choose its actual
conductor ideal `c_P subset T_P` and impose membership in
`A_P/c_P subset T_P/c_P`. The difference of any accepted germ from an A_P
representative lies in the conductor and hence in A_P. Chinese remainders
at the distinct normalization parameters show

    codim_(C[t]) I = sum_P dim(T_P/A_P) = delta_bad.             (R5)

No unproved bound on a truncated cutoff is used.

## 5. A marked cyclicity consumer under the new hypotheses

Choose `m in E minus C[p]` and write `q_lambda=q+lambda*m`. Sections 3--4
supply the two inputs formerly obtained from coprimality: all-parameter
birationality and the finite-profile neighborhood. Consider the actual
universal incidence complement

    Y={(lambda,u,v): (u,v) notin image(p,q_lambda)}.

### 5.1 No persistent triple concurrence

For a generic u with p-fibre `t_1,...,t_n`, the slice is the arrangement

    v=q(t_i)+lambda*m(t_i),  i=1,...,n.                         (R6)

We prove that u can be chosen with no triple intersection; parallel classes
are permitted. Consider each irreducible component of the finite ordered
triple root cover of the u-line away from the critical values of p. The
concurrence determinant is a rational function there. If nonzero, it has
only finitely many zeros. Suppose instead it vanishes identically and the
three lines are nonparallel. Their concurrence lambda is a rational
function on this curve.

If lambda is constant, q_lambda identifies distinct normalization parameters
for infinitely many u, contradicting birationality. If nonconstant, its
image is cofinite in C even after deleting the finitely many original
nonnode p-values and the other finite exceptions. It therefore gives
arbitrarily small nonzero lambda with a new three-branch point outside the
marked nonnodes. This contradicts section 4. For three parallel lines
concurrence is impossible; for a partially parallel triple it would require
identical lines, excluded on a generic fibre by birationality of (p,q).
There are finitely many root-cover components, so one common generic u0
avoids all remaining exceptions. Cross-class intersections in (R6) are
ordinary double points, all distinct.

### 5.2 The product has the required marking

The field tower `C(p) subset C(p,m) subset C(t)` gives n=h*k. Generic roots
split into h classes of size k according to their m-values. Here h>=2:
if m belongs to C(p), it is polynomial in p, since a finite pole of a
rational function of p would give a finite pole after polynomial pullback.
This is precisely the excluded case.

The complement of each parallel class is `C x (C minus k points)`, with
group F_k. Any two unions of distinct classes meet in exactly the product
of their degrees, at distinct finite points, as just proved. Oka--Sakamoto's
product theorem, iterated, gives an abstract product of h copies of F_k.

Marking does not follow from that abstract statement alone. Take the
natural forgetting map from the arrangement complement to the product of
the class complements. A common vertical fibre with disjoint meridian arcs
has n based generators. Each maps to its own class meridian and to the
identity in the other classes; within each class these are a free basis.
Thus the natural map on groups is surjective. A finite product of finitely
generated free groups is Hopfian, so this map is an isomorphism, since the
abstract groups have already been identified. One elementary justification
of Hopficity is residual finiteness: a nontrivial free word is separated by
completing its finite labelled path to a finite permutation action; products
remain residually finite. For a finitely generated residually finite group,
a surjective endomorphism permutes the finitely many normal subgroups of
any bounded index by inverse image, so its kernel lies in all of them and
is trivial. Consequently the actual class factors are normal and mutually
commuting in the **same** marked fibre frame.

### 5.3 Fibre surjection and block fusion

The resultant `Res_t(p(t)-u,q_lambda(t)-v)`, up to its constant sign, is
monic of degree n in v. Over the complement of its reduced discriminant
in the affine base `C^2_(lambda,u)`, the fibres are n-punctured lines. A
continuous section on the positive real v-axis, larger than a polynomial
root bound, exists over the entire base. Its lifted base loops are null
homotopic in Y. Any loop in Y can be perturbed off the inverse image of the
discriminant; the punctured-line bundle then expresses its class as a
fibre word times a section lift. Hence the generic fibre group surjects
onto pi_1(Y). The whole arrangement slice at u0 contains that fibre, so
its group surjects too. Images of its class factors are therefore normal
in pi_1(Y) and mutually commuting.

Take at lambda=0 a sufficiently large u-circle avoiding the finitely many
critical and collision values. Its root monodromy for the polynomial p is
a full n-cycle. It permutes the intermediate-field blocks transitively:
a block system invariant under a regular cyclic action consists of cosets
of a subgroup. The outer-section lift of this loop contracts in Y. Its
braid action therefore identifies the images of successive class factors.
Individual meridians may be conjugated during transport, but the factor
images are normal, so those conjugators do not change these inclusions;
using the inverse loop gives equality. All h factor images are equal.
Because h>=2 and different factor images commute, their common image is
abelian; it generates pi_1(Y), which is therefore abelian.

The same full cycle makes all root meridians equal after abelianization,
so pi_1(Y) is cyclic. It is infinite: the reduced incidence divisor is
irreducible, being the finite image of the irreducible `(lambda,t)` space
(finiteness follows from monic p(t)-u). A reduced defining polynomial gives
a winding-number map to Z sending a generic meridian to 1. Thus

    pi_1(Y)=Z.                                                 (R7)

In particular this proof does not infer pi_1=Z from H_1=Z.

Primary import: M. Oka and K. Sakamoto, *Product theorem of the fundamental
group of a reducible curve*, J. Math. Soc. Japan 30 (1978), 599--602,
DOI `10.2969/jmsj/03040599`. The primary PDF theorem and its reducible-curve
application were checked. The natural marked map above is additional
reasoning, not a marking silently attributed to that theorem.

## 6. Transfer to the original member: the noncoprime check

We give the exact C/122 section 1 hypotheses for the one-dimensional affine
parameter line just used. This is a fresh application, not an inheritance
of C/243, C/265--266 or C/290's coprime conclusions.

Choose a generic finite slope eta for the original curve and use target
coordinates `b=v-eta*u`, `ell=u`. The directional resultant

    F(lambda,b,ell)=(-1)^s Res_t(q_lambda(t)-eta*p(t)-b,p(t)-ell)

is monic of degree s in ell for every lambda. Every member is birational,
so no entire b-line over any lambda belongs to its discriminant support.
Indeed the degree-s projection has finitely many critical values and the
curve finitely many singular points; elsewhere its roots give s distinct
ell-values.

A suitable eta excludes only finitely many directions. To justify the
bitangent and flex statement, put `eta(t)=q'(t)/p'(t)` and
`xi(t)=q(t)-eta(t)*p(t)`. The function eta(t) is nonconstant since s>n.
In the finite separable field `K=C(eta,xi)`, differentiation gives
`d xi/d eta=-p`, so p,q lie in K. Birationality implies K=C(t). The dual
parametrization is therefore birational and has finitely many exceptional
singular, self-intersection and ramification points. Tangents through a
fixed singular point cannot fill the dual curve: that would give a linear
relation between xi and eta and force p constant by differentiation.
The derivative pencil after removing its common gcd is squarefree outside
finitely many parameters, by the finite critical values of its nonconstant
rational ratio. This supplies the remaining direction exclusions.

For such an eta the original number of distinct bifurcation values is

    N0=#finite singular points+(s-1)-sum_branches(multiplicity-1).

Section 4 fixes the singularities and multiplicities near lambda=0. Their
projected values are analytic, and the ordinary nodes vary analytically.
The residual derivative polynomial has fixed degree and nonzero leading
coefficient, and its simple roots at zero continue analytically. Their
projected values, and those of the singular points, remain distinct.
There is no additional event arriving from infinity: finite singularities
already exhaust (R4), while the residual derivative has fixed degree and
nonzero leading coefficient. Thus locally the reduced bifurcation divisor
is exactly N0 disjoint graphs over lambda.

Let d(lambda,b) be its global reduced equation. Its generic b-degree is
N0, because the preceding neighborhood meets the Zariski-generic set and
has exactly these graphs without escape. There is no parameter-only factor
by the no-whole-line property. At lambda=0 both `leading_b(d)` and
`disc_b(d)` are nonzero. These are the literal hypotheses of C/122's line
lemma, and inclusion induces

    pi_1(C^2 minus Gamma) ~= pi_1(Y).                            (R8)

For clarity, that abstract lemma uses no coprimality. Over the complement
of d=0 the monic projection is a punctured-line bundle with the outer
section. A good b-line surjects on the fundamental group of the base
complement: project to the lambda-line minus its finite exceptional set,
then restore its nonempty vertical divisors; base meridians become fibre
words. Van Kampen therefore gives the same free-group braid relations
for the good member and the total space, based at the same outer section.
No whole-line degeneracy and monicity are exactly what permit this step.
Equations (R7)--(R8) prove assertion 3.

## 7. The actual Keller-source application and the producer inequality

Let F=(P,Q) be an actual polynomial Keller map. Keep the normalization of
the target in the original field C(x,y), with the Zariski-main factorization

    A2_source --j--> X --pi--> A2_target,  F=pi o j.

Here j is the actual open immersion, pi is finite, and the missing set is
`X minus j(A2_source)`. We do not choose a new filling. Suppose its complete
reduced nonproper divisor is Gamma. Over `U=A2_target minus Gamma`, the
original source restriction is connected finite etale of degree mu. Thus
its original sheet action is transitive.

Take a reduced irreducible equation h of Gamma. Dominance makes h(P,Q)
a nonconstant polynomial. Its zero set contains a source curve; no such
curve can be contracted by the etale map F. A component therefore dominates
Gamma. At a generic smooth point of Gamma it supplies an actual retained
point of the source. The local inverse function theorem at that point
makes the corresponding sheet fixed by a primitive target meridian.
Connector choices only conjugate this action; fixed-point existence is
unchanged. No retained/missing labels have been replaced.

But pi_1(U)=Z by assertion 3. Its primitive meridian generates the group;
a transitive action of a cyclic group has its generator acting as one
mu-cycle. The fixed sheet forces mu=1, contradicting mu>1. This proves
assertion 4 for every curve in the stated class, not merely the example.
It makes no conclusion when Gamma is only one component of a larger
complete divisor. C/201 records the same source-normalization interface;
no boundary plumbing or local-core hypothesis is needed here.

If desired as a sector endgame, degree one gives all four inverse identities
without an abstract-source reconstruction. Let A,B be the rational inverse
coordinates. If A or B had a pole along an irreducible target divisor g,
a component of g(P,Q)=0 would dominate it and, by etaleness, have ramification
index one. Pullback would retain that pole, contradicting A(P,Q)=x and
B(P,Q)=y. Thus A,B have no finite divisorial poles and lie in C[u,v], a UFD.
The rational inverse identities are consequently polynomial identities:

    A(P,Q)=x,  B(P,Q)=y,  P(A,B)=u,  Q(A,B)=v.

This only applies after the sector's hypotheses have been established for
the actual complete divisor. Those hypotheses are not proved universally.

Finally (R5) implies `dim E >= dim E_inf-delta_bad`. If (R1) holds this is
larger than the entire shear intersection, so E contains a non-shear.
The low space alone has dimension D and shear intersection of dimension
`1+floor((D-1)/n)`, proving (R2). Constants and p lie in I; no invariance
of W_inf under multiplication by p is assumed. These are sufficient
inequalities only.

### An explicit producer for a uniform finite-ordinary subclass

Suppose the original finite singularities are exactly c ordinary cusps and
ordinary nodes. Put `g=gcd(p',q')`, made monic. Then g is squarefree of
degree c, and the actual finite-algebra conditions are exactly `g | f'`.
In particular c<=n-1. There are two explicit conclusions:

    c<=n-2 and B<=2s-c-2  ==>  take m=integral g(t) dt;
    c=n-1  and B<=2s-n-2  ==>  take m=integral t*g(t) dt.

In the first case `deg m=c+1<n` and `deg m<D`, so m is not a shear and
belongs to E. In the second case `deg m=n+1<D`; n+1 is not divisible by
n>=2, so again m is not a polynomial in p. Both directions satisfy every
finite cusp condition by their displayed derivative. Theorem R proves
cyclicity and the complete-source exclusion throughout these classes.
This is a constructive, all-degree producer, not an appeal to a dimension
inequality being true in an unspecified source. It includes the c=0
case with m=t whenever D>=2. It does not cover finite nonordinary points
or the deeper infinity levels that fail the displayed bounds.

## 8. An exact protected-rigid example and its exhaustion certificate

Set, with zero integration constants,

    g=t^5+t^2+1,
    p=8 integral g(t)(t^2+1) dt
     =t^8+(4/3)t^6+(8/5)t^5+(16/3)t^3+8t,
    q=10 integral g(t)(t^4+2) dt
     =t^10+(10/7)t^7+(10/3)t^6+2t^5+(20/3)t^3+20t,
    m=integral g(t) dt=t^6/6+t^3/3+t.

The coordinate degrees are (8,10); they are not a source sheet degree.
At infinity the exact expansion gives

    Z-X^5+(20/3)X^6=-(16/7)w^13+O(w^14).

Consequently a=2, B=13, delta_inf=6 and the certified conductor is c=12.
The exact conductor-jet matrix gives `dim W_inf=4`. The five finite cusp
conditions give

    I intersect W_inf=span(1,p),
    m notin W_inf,   m in I,
    E_inf=W_inf+C[t]_(<7),   dim E_inf=8,
    I intersect E_inf=span(1,p,m).

Indeed all elements of W_inf have degree at most eight, p has degree eight,
and the low part degree at most six, so the shear intersection is exactly
span(1,p). Thus `delta_bad=5 < 8-2=6`, whereas the old sufficient inequality
`5 < 4-2` fails. Theorem R applies despite old protected rigidity.

Here is the complete finite-profile certification, not numerical evidence.
The derivatives have gcd g. It is squarefree; `a0=t^2+1`, `b0=t^4+2` are
coprime and nonzero at its roots. Also
`gcd(g,a0'*b0-a0*b0')=1`. Hence each of the five common critical parameters
is an ordinary cusp. In its fixed normalization parameter, its ring has
conductor two and equals the series with zero linear coefficient. Thus
its finite condition on a polynomial f is exactly f'(t)=0 modulo g.

Clear denominators and primitive-normalize the divided differences

    f(x,y)=(p(x)-p(y))/(x-y),  h(x,y)=(q(x)-q(y))/(x-y).

The checker computes their exact y-subresultants. The primitive resultant
is `g(x)^2 H(x)`, with H squarefree of degree 50 and coprime to g. The
penultimate subresultant is `A(x)y+B(x)` and `gcd(A,g^2 H)=1`. The leading
y-coefficients of f,h are fixed nonzero constants, so specialization cannot
create a root at infinity. The subresultant criterion says every candidate
parameter has exactly one common partner counted as a distinct root of the
gcd. Modulo g this partner is x itself; modulo H it is never x, because
`gcd(Ax+B,H)=1`. Thus there are no extra branches at cusps, no cusp-cusp
identifications and no triples among the remaining finite fibres.

For direct node transversality the certificate uses the good prime 1009.
H has invertible leading coefficient there. In the rank-50 finite free
algebra `Z_(1009)[x]/(H/LC(H))`, A is a unit: its reduction has the recorded
polynomial inverse. Define `y=-B/A` there and

    J=p'(x)q'(y)-q'(x)p'(y).

The certificate supplies J and its inverse modulo 1009 and H. Multiplication
by J therefore has determinant a unit modulo 1009, hence a nonzero rational
determinant. After tensoring with C, J is nonzero at every root of H.
This proves transverse smooth branches over all 50 parameters. The
finite-free rank and invertible leading coefficient are essential; a
bare modular-ideal test would not justify this lift.

Each of the 50 parameters has exactly one distinct partner, so they give
25 ordinary nodes. Together with the five cusps their delta is 30, equal
to `(10-1)(10-2)/2-6`. Every finite singularity has been exhausted by the
resultant and the derivative test. Thus the example is an exact instance
of the theorem, not an unchecked assumption that all other points are nodes.
Its complement is cyclic at author-proof status; it cannot be the complete
nonproper divisor of a degree-greater-than-one Keller source if Theorem R
passes independent review. This is not a Keller counterexample and is not
a claim that no other existing route excludes it.

## 9. Controls, rejected premises, and the remaining producer

The checker `check_normal_order.py` uses rational identities and one
explicit finite-field certificate. Its generated `certificate.json`
contains integer H,A,B coefficients and modular A and J inverse vectors.
No finite enumeration proves the general theorem; sections 2--7 do that.

* The displayed (8,10) expansion is checked symbolically for every lambda
  in q+lambda*m. With the disallowed boundary direction t^7 the same w^13
  coefficient is `-16/7+4lambda`, which vanishes at lambda=4/7. At that
  parameter the normalized first odd term moves to degree 15 with
  coefficient -32/3, raising infinity delta from 6 to 7. Thus equality
  at the strict cutoff does not preserve delta, not merely a chosen prefix.
* The actual polynomial infinity control `p=t^8+t^6+t^3, q=t^12` has
  normalized coefficients z_14=-3, z_17=-3, with no intervening odd first
  stage. Its k-values are 14,14,17, giving delta_inf=21. The permitted
  direction t^6 preserves the prefix through 17. This is an infinity-only
  multistage control: no finite-profile or source exclusion is claimed for it.
* The user calibration `p=t^4+t, q=t^6+t^5` still accepts
  `m=t^2-t+1`, with certified conductor 6. It is not claimed as a new sector.
* For `p=t^4+t, q=t^6+(3/2)t^3`, subtraction of the even terms gives first
  odd normal order 15, so c=14, B=15 and D=-3. Certified membership gives
  W_inf=span(1,p). A false cutoff 6 accepts t^2; cutoff 14 rejects it.
  This example remains outside the new producer. An initial checker
  expected cutoff 12 to fail, but it does not: ranks were recomputed and
  that mistaken test expectation was corrected to the explicit cutoff-6
  countercontrol. The paper theorem was not changed by that test repair.
* For `p=t^2,q=t^7`, W_inf is not a C[p]-module: p is accepted and p^2 is
  rejected. Even though infinity is coprime here and the low space is all
  degrees below 7, the finite cusp algebra accepts only 1,t^2,t^4,t^6,
  all shears. Thus the enlarged non-shear producer is not automatic either.

**First still-open implication.** The actual polynomial Keller-source
conditions have not been shown to force `E not subset C[p]`, nor (R1), nor
an independent contradiction when E is shear-only. In particular arbitrarily
deep root separation can leave D<=0. This paper proves a class obstruction,
not exhaustive coverage of the protected-rigid class or special infinity.
The N-sheet lane's open corridor conclusion is not an assumption here.
A next genuine step is a source-forced lower bound on the rank of these
actual coefficient/finite-algebra constraints, or a separate source
contradiction for E contained in C[p]; another finite enumeration is not
an exhaustion theorem.

## 10. Review dependencies and nonclaims

The proof rereads and narrows, rather than promotes, these repository inputs:
C/122 section 1 (actual monic line lemma); C/243 and its torsion/40 author
proof; C/265--266 and TEMPLATE-REPAIR/03 sections 1--5 (local profile and
literal exceptional-set argument); canonical-parallel-slice-rigidity and
C/290 (marked product and fusion); infinity-protected-conductor and C/298;
infinity-protected-cyclicity-controls and C/301; the protected-direction
dictionary and C/304; C/201 for the actual source factorization.

The new all-parameter infinity proof, the enlarged-space application of the
marked consumer, and the example are all AUTHOR-PROOF. An independent
reviewer must check them, including the modular lifting and exact scope.
The existing reviews do not review this paper. Global novelty has not been
assessed. No authoritative graph parent is changed to PASS by this packet.
