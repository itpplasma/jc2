# R12-09. Exact Euler corrections for a Keller pencil

Date: 2026-09-16. Branch: `worker/r12-09-euler-pencil-20260916`.
Base: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Evidence: AUTHOR PROOF, requiring independent review. The unrestricted target
is OPEN. The checker checks identities and hostile examples, not JC2.

## 0. Working packet

TERMINAL CLAIM: for every complex plane polynomial Keller map, prove
properness/degree one and all four polynomial inverse identities.
ESTABLISHED INPUTS: étaleness; finite geometric degree; constructible Euler
integration; the plane nonproperness theorem [JL]; resolution and Stein
factorization for surfaces; plane-curve Milnor semicontinuity [GP]. The
invertibility consumers additionally quote [AMS] and [GW].
FIRST GAP AT START: the sign and content of the atypical-fibre correction in
Fable 18. FIRST GAP AFTER THIS PACKET: a global obstruction to the positive
boundary/contact blocks computed below. Positivity alone does not exclude them.
FALSIFIERS: a missed intersection stratum; a missing puncture; a smooth
submersion with negative generic Euler characteristic; confusing the
normalization of the nonproperness curve with the Keller-sheet covering.
FORBIDDEN INFERENCES: affine submersion implies topological fibration;
componentwise Euler addition across intersections; generic connectedness implies
all fibres connected; trivial affine critical locus implies trivial monodromy.
CHECK: independent curve/topological derivations and `check_euler_pencil.py`.

Notation below uses `d` for geometric degree, not polynomial degree or a Milnor
number. It corresponds to `mu` in `docs/target.md`.

## 1. The exact constructible defect

Let `F=(P,Q): A^2 -> A^2`, with `det DF=kappa != 0`, and put

    d = [C(x,y):C(P,Q)],  N(z)=#F^{-1}(z),  w(z)=d-N(z).

All affine fibres are reduced and finite. Let `S` be the nonproperness set.
The usual degree criterion for a quasi-finite polynomial map says `S={w>0}`;
over its complement F is a degree-d finite étale covering. The degree criterion
is also stated in [CH, section 2]. By [JL], S is empty or a finite union of
polynomially parametrized irreducible curves `S_i`. The normalization of each
`S_i` is A1: a nonconstant polynomial parametrization extends from P1 to the
smooth projective model, making the latter rational, and all preimages of its
points at infinity must lie at the single point infinity of the parameter.
There is at least one point at infinity, so there is exactly one.
Write

    nu_i:A1 -> S_i,  n_i=deg S_i,
    w_i = generic value of w on S_i,  Sigma=sum_i w_i*n_i.

In fact `1<=w_i<=d-1`. For the upper bound, the étale image is open and cannot
omit a divisor: its reduced equation pulled back by F would be a nowhere-zero
nonconstant polynomial on A2. Thus its complement has no curve component.
We do NOT assume that every target point is attained; `w(z)=d` is retained.

Use compactly supported Euler characteristic (equal to ordinary Euler
characteristic on the complex algebraic varieties here). Constructible
integration for F, with its finite fibres, gives the exact identity

    d-1 = integral_S w dchi.                                      (1)

Choose a finite T containing intersections, singularities, and changes in w.
The disjoint-strata version is

    d-1 = sum_i w_i*chi(S_i minus T) + sum_{z in T} w(z).           (2)

Equivalently, if `b_i(z)=#nu_i^{-1}(z)` and

    epsilon_z = w(z) - sum_i w_i*b_i(z),

then, with zero terms outside T,

    d-1 = sum_i w_i + sum_z epsilon_z.                            (3)

Proof of (3): push the constant function w_i forward from the normalization
A1; its value at z is `w_i*b_i(z)` and its Euler integral is w_i. The remaining
constructible function is supported at T. This explicitly includes both
self-intersections and intersections of different components. Epsilon is NOT
assumed nonnegative. The unnormalized alternative is

    d-1 = sum_i w_i*chi(S_i)
          + sum_{z in T}(w(z)-sum_{i:z in S_i}w_i).                 (4)

Fable 18, Theorem 2b.1 omits this intersection correction when it sums over
whole overlapping components. Its formula is correct in the disjoint case
with its other stratification assumptions, not in the asserted general scope.

## 2. Every affine line has an exact fibre formula

For any affine line L not contained in S, let `C_L=F^{-1}(L)`. It is smooth,
possibly disconnected: a nonzero linear combination of dP,dQ cannot vanish.
Stratifying L into its finitely many points on S and their complement gives

    chi(C_L) = d - sum_{z in L intersect S} w(z).                  (5)

This is a sum over DISTINCT target points, not intersection multiplicities.
For a generic affine line,

    chi(C_generic) = d-Sigma.                                    (6)

There is no genus assumption in (5). In particular it remains valid at a
reducible smooth affine fibre.

For a nonzero affine linear form l, `f=l o F` is a polynomial submersion.
Its generic fibre is connected. Indeed the polynomial-composition criterion
for a nonprimitive polynomial on A2 would give `f=h(g)` with `deg h>1`;
a root of h' is attained by the nonconstant polynomial g and gives a critical
point of f. This contradicts submersivity. The criterion is recalled in [NN].
It does NOT assert connectedness of special fibres.

## 3. Parallel pencils: the entire correction is at infinity

For any polynomial submersion f, let `C_t=f^{-1}(t)` and let C_* be a generic
fibre. Let `Cbar_t` be its plane projective closure of fixed degree D, and
`I={f_D=0}` on the line at infinity. Define

    lambda_infinity(t) = sum_{p in I}
          (Milnor_p(Cbar_t)-Milnor_p(Cbar_*)).

Then

    chi(C_t)-chi(C_*) = lambda_infinity(t) >= 0,                  (7)
    sum_t lambda_infinity(t) = 1-chi(C_*).                        (8)

Here all affine fibres are reduced, so projective singularities are isolated;
the set I is fixed. The projective curve formula
`chi(Cbar_t)=-D(D-3)+sum_p Milnor_p(Cbar_t)` and subtraction of #I prove (7),
since there are no affine singularities. Upper semicontinuity at each fixed
infinity point proves its sign. Constructible Euler integration over A1,
whose Euler characteristic is 1, proves (8). These are exactly the
submersion specialization of Suzuki--Gavrilov [GP, p.124]. In this setting a
value is atypical precisely when lambda_infinity is positive [GP, Cor.4.2].

There is also an explicit target-normalization calculation of every term.
Choose l generic so each `phi_i=l o nu_i` is a polynomial of degree n_i.
Let e_s be its local degree at a finite normalization point s. The number of
distinct roots of `phi_i=t` is
`n_i-sum_{phi_i(s)=t}(e_s-1)`. Substituting this into (5) and then (3) gives

    lambda_infinity(t)
       = sum_i w_i sum_{phi_i(s)=t}(e_s-1)
         - sum_{l(z)=t} epsilon_z,                               (9)
    Lambda := sum_t lambda_infinity(t) = Sigma-d+1.               (10)

In (9) there is no omitted finite correction and no puncture at a finite
value of phi_i: phi_i is polynomial, so its unique pole is over infinity.
The unsigned-looking local ramification sum does not justify dropping the
SIGNED epsilon term. Section 4 computes the allowed replacement.

## 4. Local contact correction, including collision strata

For a normalization branch s over z, let m_s be its plane-branch multiplicity,
namely the smaller of the orders of the two coordinate differences. Define

    M_z = sum_{i,s over z} w_i*m_s,
    zeta_z = M_z-w(z).                                           (11)

THEOREM 4.1. For every z in S, `zeta_z>=0`. At every smooth point of the
REDUCED UNION S, `w(z)=w_i`, hence `zeta_z=0`. All nonzero zeta are supported
on the finite singular set of S.

Proof. First take T as in section 1. Choose l to separate its point values,
be transverse to every branch tangent at T, and have no other critical point
of phi_i with a value l(z), z in T. Such l exists: for a fixed z, tangency
elsewhere of a line through z is governed on each nonlinear parametrized
component by
`det(nu_i(s)-z,nu_i'(s))=0`, a nonzero polynomial. If it were identically
zero the component would be a line through z, and a nonconstant generic
projection has no critical point on that line. Only finitely many directions
are excluded. At s over z the local degree of phi_i is m_s. Consequently
(9), at t=l(z), becomes

    lambda_infinity(l(z))
      = sum_{i,s over z}w_i(m_s-1)-epsilon_z = zeta_z.

Equation (7) proves nonnegativity. At a smooth point, m_s=b_i=1, so
`zeta_z=w_i-w(z)`. The opposite inequality follows from the persistence of
each of the finitely many affine inverse branches under a small target
perturbation: `N(z)<=N(generic nearby)`. Thus equality holds. Outside T this
was true by its definition. QED.

This proves that exceptional additional sheet loss cannot occur on the smooth
locus of S. It does NOT assert constancy through a cusp or an intersection.
In normalized form the exact conversion is

    epsilon_z = sum_{i,s over z}w_i(m_s-1)-zeta_z.                 (12)

For a node with two smooth branches, epsilon is `-zeta`, not a positive
additional-loss term. At a unibranch cusp epsilon can have the other sign.

## 5. Radial pencils: explicit positive terms and exact total

Choose ANY `a outside S`, translate it to the origin, and let
`rho_a:A2 minus {a}->P1` be direction from a. The radial pencil is
`g=[P-a_1:Q-a_2]` on `A2 minus Z`, with `Z=F^{-1}(a)` and #Z=d.
For each component the map

    rho_i=rho_a o nu_i:P1 -> P1

has degree n_i. The two parameter polynomials have no common finite root,
and their maximum degree is n_i. Denote by e_s its finite local degrees;
denote its local degree at infinity by e_i,infinity and its value there by
c_i,infinity. Let `C_c=F^{-1}(L_c)` for the line in direction c through a.

THEOREM 5.1. Every directional Euler correction is the following explicit sum:

    delta_c := chi(C_c)-(d-Sigma)
       = sum_{i,s finite,rho_i(s)=c} w_i*(e_s-m_s)
         + sum_{z in L_c intersect Sing S} zeta_z
         + sum_{i:c_i,infinity=c} w_i*e_i,infinity >= 0.          (13)

Here m_s=1 at a smooth point. All sums have finite support in c. In particular

    C_rad := sum_c delta_c = 2*Sigma-d+1.                         (14)

Proof. For a degree-n_i map of P1,

    n_i - # {s finite:rho_i(s)=c}
       = sum_{s finite,rho_i(s)=c}(e_s-1)
         + e_i,infinity * [c=c_i,infinity].

Insert this count and epsilon in (5), and use (12). At a finite s over z,
`e_s` is the intersection multiplicity of L_c with the normalized branch:
the nonvanishing denominator in the local direction coordinate is a unit.
Therefore `e_s>=m_s`. The other terms are nonnegative by Theorem 4.1.
For the total, Riemann--Hurwitz gives

    sum_{s finite}(e_s-1)+e_i,infinity = 2*n_i-1.

Thus `sum delta_c=sum_i w_i(2*n_i-1)-sum epsilon_z`, and (3) proves (14).
Alternatively the leaf `C_c minus Z` has generic Euler characteristic -Sigma,
while the total source has Euler characteristic 1-d. Integration over P1
immediately gives `1-d=-2*Sigma+C_rad`. The two derivations agree. QED.

The infinity term in (13) has e_i,infinity, NOT e_i,infinity-1. The extra one
is the missing normalization point. This is the precise correction that a
proper-family analogy alone does not compute.

This settles the Fable (1,1) F-SIGN question, including its individual
corrections. It does not establish the stronger desired inequality:

    2*Sigma-C_rad = d-1.                                        (15)

In particular proving only `C_rad>=0` does not imply degree one. Weighted
pencils with general coprime (m,n) are NOT silently substituted in this proof;
the ordinary radial pencil is already sufficient for the stated bypass.

## 6. The generic radial member is irreducible, without a new hypothesis

Resolve the pencil on a smooth projective rational surface X. At each point
of Z the two generators are local coordinates. A single blow-up therefore
produces an exceptional P1 on which g has degree one: a section. In the Stein
factorization `X->B->P1`, the degree of `B->P1` divides the degree of g on any
such section, hence is one. The proper fibres are connected. The generic
proper fibre is smooth, so is irreducible; deletion of its finitely many
boundary points preserves irreducibility. This removes the noncomposite
qualification in Fable 18/14 for a centre outside S.

If g_0 is its genus and r its number of infinity places, then

    d-Sigma = 2-2*g_0-r,  Sigma=d+2*g_0+r-2.                     (16)

This is a numerical identity, not an argument forcing g_0=0.

## 7. An affine-line COMPONENT suffices; a small-bifurcation theorem

THEOREM 7.1. If any component of `F^{-1}(L)` for ANY affine target line L is
isomorphic to A1, then F is a polynomial automorphism.

Proof. F restricted to that component is an unramified nonconstant polynomial
map A1->L=A1. Its derivative has no zero, hence it has degree one. Straighten
the source component by Abhyankar--Moh--Suzuki [AMS]. The resulting Keller map
is injective on a source affine line, so [GW, Theorem 1.1] makes it a polynomial
automorphism. Compose with the straightening automorphism. QED.

This strengthens Fable 19/21: no whole-fibre irreducibility, level-zero
restriction, or already-proper target line is necessary for this consumer.
It does not provide the required component.

THEOREM 7.2. If for some nonzero l the generic fibre of `f=l o F` has
nonnegative Euler characteristic, OR f has at most one atypical value, then
F is a polynomial automorphism.

Proof. Every smooth connected affine curve has Euler characteristic
`2-2g-r`, r>=1, positive precisely when it is A1. Thus any fibre with positive
total Euler characteristic has an A1 component, and Theorem 7.1 applies.
If chi_generic>0 we are done. If chi_generic=0, (8) forces a positive
correction and hence a fibre of positive Euler characteristic. With no
atypical value (8) gives chi_generic=1. With exactly one, at t_0, (8) gives
`chi(C_t0)=1`. This proves both assertions. QED.

COROLLARY 7.3. A hypothetical Keller nonautomorphism necessarily satisfies,
for EVERY nonzero l,

    chi(C_generic(l)) <= -1,
    Lambda(l)>=2,
    0<lambda_infinity(t)<=Lambda(l)-1 at every atypical value,
    # {atypical values of l o F} >= 2.                            (17)

For generic l these additionally imply

    Sigma>=d+1,  C_rad=2*Sigma-d+1>=d+3.                          (18)

So the total radial correction has a definite positive sign on a bad map,
not the vanishing/sign needed to force d=1. No bound on polynomial degree is
imposed in Theorem 7.2 or in these necessary conditions.

For reference, the direct one-variable consumer is constructive at its exact
scope. Choose target linear coordinates u=alpha*P+beta*Q, v=gamma*P+delta*Q.
If u is a source variable with coordinate partner z, constant Jacobian gives
`v=A*z+B(u)`, A!=0. If H is the polynomial inverse of source coordinates
(x,y)->(u,z), define

    g(r,s)=H(alpha*r+beta*s,
             (gamma*r+delta*s-B(alpha*r+beta*s))/A).

The source-coordinate identities and the invertible target linear matrix give
SEPARATELY `g1(P,Q)=x`, `g2(P,Q)=y`, `P(g1,g2)=r`, `Q(g1,g2)=s`.
Theorem 7.1 supplies existence of an inverse via its quoted theorem rather
than pretending to have constructed a variable for every Keller map.

## 8. Compactified-pencil refinement with all genus/graph terms retained

This calculation makes explicit why a rational-pencil formula cannot be used
before rationality is proved. Resolve g as in section 6, further resolving
its exceptional fibre supports at infinity to normal crossings. No additional
affine critical points are introduced. Let D be the complement of A2 minus Z;
its components are the total transform of the infinity line and the d affine
base-point exceptional sections. Let m be their number, h the number horizontal
for g, and v_c the number vertical in the fibre over c. Thus

    chi(X)=m+2,  m=h+sum_c v_c,  h=d+h_infinity.

For the connected reduced fibre over c, let r_c be the number of components
meeting the affine plane, G_c the sum of their normalization genera, and
beta_c the first Betti number of its dual graph. Every boundary component is
rational. Inclusion-exclusion at its nodes gives

    chi(g^{-1}(c)) = r_c+v_c+1-2*G_c-beta_c.

If the generic genus is g_0, integration on P1 yields the EXACT formula

    sum_c [(r_c-1)+2*(g_0-G_c)-beta_c] = h-2+4*g_0.              (19)

Only finitely many terms are nonzero. Chau's rational-tree formula is the
specialization g_0=G_c=beta_c=0, not a formula valid for every smooth affine
Keller pencil.

For complete boundary subtraction, in the infinity-boundary intersection
with a fibre, let q_c count nodes between its vertical components, and let
b_c count DISTINCT remaining intersection points on horizontal infinity
components, not already on a vertical component. Because the infinity
boundary is a normal-crossing tree of rational curves,

    chi(D_infinity intersect g^{-1}(c))=2*v_c-q_c+b_c.            (20)

Subtract (20) from the compact fibre Euler characteristic to obtain chi(C_c).
The d base-point sections are NOT subtracted for C_c; they are subtracted
when passing to the punctured radial leaf. For a generic fibre, b_c is the
sum of the degrees of the horizontal infinity maps, not their number.

Fibre multiplicities have not been assumed to be one. They do not alter the
Euler characteristic of the underlying support, but they DO enter adjunction:
for the actual fibre divisor H=sum_j a_j C_j,

    2*g_0-2=(K_X+H).H=K_X.H,  H.H=0.                            (21)

Replacing this divisor by its reduced support in (21) is invalid. Neither
(19) nor (21) gives a sign eliminating genus or a boundary tree without an
additional theorem. Section 02 of this packet refines the lost multiplicities
and contacts by monodromy instead of discarding them.

## 9. Status and exact terminal gap

Obtained: exact disjoint-strata correction; the local inequality w(z)<=M_z;
no sheet-cardinality drops on smooth S; the fully nonnegative radial formula
(13); generic radial irreducibility; small-bifurcation invertibility and the
necessary bounds (17)-(18); genus/graph/multiplicity accounting (19)-(21).
These are AUTHOR PROOFS, not independently reviewed project promotions.

Not obtained: a proof that some l has chi_generic>=0 or at most one atypical
value, or that the monodromy/contact blocks of 02 cannot glue on a Keller
compactification. Positivity is compatible with d>1 by (15). A terminal proof
must constrain the GLOBAL attachment of the boundary cycles, including the
Keller volume form, not just their Euler dimensions or individual eigenvalues.
No properness theorem for every Keller map, no unrestricted inverse, no H9 or
H10 closure is asserted.

## Primary sources and exact use

[GP] J. Gwozdziewicz, A. Ploski, *Formulae for the singularities at infinity of
plane algebraic curves*, Univ. Iagell. Acta Math. 39 (2001), 109-133.
https://emis.de/ft/47878 . Use: projective Euler formula, p.111; submersion
specialization of Suzuki--Gavrilov and typical-value criterion, p.124.

[JL] Z. Jelonek, M. Lason, *Quantitative properties of the non-properness set of
a polynomial map*, arXiv:1411.5011. https://arxiv.org/abs/1411.5011 . Use: the
nonproperness set is covered by polynomial curves. Combined with purity (also
stated in [CH]) this gives the plane normalization A1 used here. No numerical
degree bound from that paper is used.

[CH] N. V. Chau, *Pencil of irreducible rational curves and Plane Jacobian
conjecture*, arXiv:0905.3939v3. https://arxiv.org/pdf/0905.3939 . Use: checked
comparison with the rational-pencil theorem and its compactification formula;
section 2 degree criterion and polynomial parametrization statement. Its
hypothesis that pencil members are irreducible rational is NOT inferred from
Keller. The new calculations here retain the missing genus terms.

[GW] J. Gwozdziewicz, *Injectivity on one line*, arXiv:alg-geom/9305008.
https://arxiv.org/pdf/alg-geom/9305008 . Use: Theorem 1.1 only, a plane Keller
map injective on a source line is an automorphism.

[AMS] S. Kaliman, *One more proof of the Abhyankar--Moh--Suzuki theorem*,
arXiv:1606.01955. https://arxiv.org/pdf/1606.01955 . Use: a closed smooth
embedded A1 in A2 is a coordinate line.

[NN] W. Neumann, P. Norbury, *Vanishing cycles and monodromy of complex
polynomials*. https://www.math.columbia.edu/department/neumann/preprints/monodromy3.pdf .
Use: primitive polynomial/composition criterion; warning that regularity in
a fibration/monodromy theorem means topological regularity, not merely absence
of affine critical points. No vanishing of monodromy is imported.
