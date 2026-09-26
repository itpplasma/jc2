# Amplification: finite-point capacity and a derivative-content cocycle

26 September 2026. AUTHOR DERIVATIONS; independent mathematical review pending.
Read base: 1938f76183e39f8499d387f1bad51f1110506095.
Universal target U2. Existing consumer W16_SCOPE_ASSEMBLY; continuation for
W16_GLOBAL/boundary/same-source-image-capacity. No worker is launched and no
shared queue, proof-graph status, or scheduling policy is changed.

## 0. Outcome and globality contract

The attempted closure was: amplify a hypothetical counterexample until its
ramified boundary exceeds a source-global capacity. The calculation below
obtains an actual finite-point capacity formula and an exact composition law.
It also exhibits a source-sensitive derivative-content quantity whose value
normalized by mu-1 is UNCHANGED by amplification. These formulas do not make
the amplified map impossible. The missing degree-independent bound or another
incompatible source constraint has not been proved.

Globality:
- kind: theorem
- claim: Complete finite boundary points have the capacity formula (4), under
  the explicit smooth-disjoint-line boundary hypothesis. The marked boundary
  weights and derivative contents obey the exact composition laws (7)-(10).
- quantifiers: Every complex plane Keller map, every finite composition, all
  source degrees and all ramification indices at the stated boundary scope.
- gain: Identify the finite-point correction and its compensation under
  amplification. This supplies a joint constraint, not a universal exclusion;
  the existing amplification theorem does not violate this capacity by growth.
- failure: Dropping a boundary component, replacing a singular boundary curve
  by separate normalization branches, or fixing the field degree during
  iteration invalidates the claimed consequence.

This is not a claim of JC2 closure or literature priority. The Euler integration,
DVR rules and polynomial chain rule are standard; their source-specific
combination is reconstructed here. No probability of success is assigned.

## 1. The actual carrier and an explicit geometric dependency

Let F:X=A2_C -> T=A2_C be a polynomial Keller map. Use its original source
S=C[x,y], literal R=C[P,Q], field degree mu, and finite normalization
pi:Y=Spec(A)->T with X open in Y and pi|X=F.

For the positive finite-point formula assume exactly:

(H) The COMPLETE reduced divisorial boundary consists of pairwise disjoint
smooth curves M_i isomorphic to A1. Any remaining isolated omitted points form
a finite set Z disjoint from those curves. No point of the boundary is omitted
from these two sets.

This is an explicit input, not something proved from generic chart parameters
in this packet. W16 applications must supply its actual one-prime-open and
smooth-boundary adapters. The existing actual-overlap result establishes the
disjointness from the one-prime opens; it must not be replaced by disjointness
of chosen subcurves. A statement only about NORMALIZATIONS M_i^nu=A1 would be
insufficient for (H). Section 7 gives the precise nodal failure.

Set Gamma_i=pi(M_i). Let e_i be the NORMAL DVR ramification along M_i, and
f_i=[C(M_i):C(Gamma_i)]. Include unramified missing primes as well as ramified
ones. These are neither the Kummer degree nor a chart stabilizer.

The normalization of Gamma_i is A1. Indeed the finite map from M_i=A1 factors
through its normalization; its smooth projective completion is rational, and
an omitted point can have preimages only at the single point infinity of the
source P1. There is exactly one omitted point. Hence the induced map

    h_i: M_i=A1 -> Gamma_i^nu=A1

is polynomial of degree f_i. For z in M_i write k_i(z) for its local degree.
Thus k_i(z)=ord_z(h_i-h_i(z)) and sum_z(k_i(z)-1)=f_i-1.

The normal surface Y is Cohen-Macaulay. At a closed point, its finite map to
the regular target has equal local dimension and zero-dimensional fibre;
miracle flatness therefore makes pi finite flat, of rank mu. Define

    ell_pi(z)=length_C(O_(Y,z)/m_(pi(z))*O_(Y,z)).

The sum of these local lengths over ANY target fibre is mu. On X the map is
etale, so ell_pi=1. The lengths are constructible and generically equal e_i
on each M_i.

## 2. A nonnegative correction at every finite boundary point

For z in M_i,

    ell_pi(z) >= e_i*k_i(z).                            (1)

Here is the local-degree argument, including singular Y and singular Gamma_i.
Choose disjoint analytic neighbourhoods of the finitely many points over
pi(z), and shrink the target neighbourhood so the finite map splits into the
corresponding proper local pieces. Flatness keeps the total fibre length in
the z-piece equal ell_pi(z). Now move the target to a nearby generic smooth
point of the analytic IMAGE branch selected by h_i(z) in Gamma_i^nu. There are
k_i(z) nearby points of M_i in this piece, each with generic local degree e_i.
Any other points in the piece have nonnegative length. This gives (1).
Choosing the image branch via normalization is essential at a target node;
we do not add the contributions of different image branches to one inequality.

Put epsilon_i(z)=ell_pi(z)-e_i*k_i(z). These are nonnegative integers and
vanish outside a finite set. Define

    W(F)=sum_i e_i*f_i,
    E(F)=sum_i sum_(z in M_i) epsilon_i(z)
                          +sum_(z in Z) ell_pi(z).       (2)

E includes singular-normalizer points, tangency/covering exceptional points,
and isolated omitted points. No generic-point calculation sets it to zero.

Euler integration gives

    mu-chi_c(X) = integral_(Y\X) ell_pi d chi_c.          (3)

For clarity, choose a finite adapted algebraic stratification for pi and the
local-length function. Finite maps on the strata are finite topological covers;
Euler characteristic multiplies by their sheet number. Summing strata proves
Fubini for this constructible function. Its target pushforward is the constant
mu by flatness. On X its value is one. This proves (3), without assuming F
itself is proper or surjective.

Under (H), integrate along each M_i=A1:

    integral_Mi ell_pi d chi_c
      = e_i*(1+sum_z(k_i(z)-1))+sum_z epsilon_i(z)
      = e_i*f_i+sum_z epsilon_i(z).

Since chi_c(A2)=1, the COMPLETE finite-point budget is

    mu-1 = W(F)+E(F),              E(F)>=0.              (4)

In particular 2*a(F)+u(F)<=mu-1, where a counts ramified missing primes and
u counts unramified missing primes. This is not an absolute bound: mu varies.
For a different etale source open, replace the 1 by its actual chi_c(X).

## 3. Exact boundary-weight transport under composition

Write C=H o G, with original planes X2 --G--> X1 --H--> X0. Use the ACTUAL
pullback field tower, not an abstract cover with the same degree. Let mu_H,
mu_G denote the two field degrees; mu_C=mu_H*mu_G.

Normalize X0 in the two successive fields. There is a finite map
rho:Y_C->Y_H. Normalization commutes with restriction to X1, so
rho^(-1)(X1)=Y_G, with its actual source open X2. Consequently the generic
missing primes of C split into two disjoint collections:

(a) primes N above missing primes M of H;
(b) closures of missing primes M of G in the open Y_G.

For collection (a), the fundamental DVR equality is
sum_(N over M) e_rho(N/M)*f_rho(N/M)=mu_G. Ramification and residue degrees
multiply in the tower, so these primes contribute mu_G*e_H(M)*f_H(M) to W(C).

For collection (b), let

    d_j(H)=[C(Gamma_j):C(closure H(Gamma_j))]

be the generic degree of H on the image curve of M_j of G. It is finite and
positive: H is quasi-finite and cannot contract this curve. The normal
ramification e_j is unchanged because H is etale on X1, while the residue
field degree becomes f_j*d_j(H). This restriction degree need NOT equal mu_H.
Thus, retaining coincident image curves as distinct prime contributions,

    W(H o G)=mu_G W(H)+sum_j e_j*f_j*d_j(H).              (5)

Assuming (H) for the participating normalizers, substitute (4):

    E(H o G)=mu_G E(H)+E(G)
                          -sum_j e_j*f_j*(d_j(H)-1).     (6)

This is a genuine source constraint because E(H o G)>=0. For example, if
E(H)=E(G)=0, every d_j(H)=1 and E(H o G)=0. It does not prove that any map
has E=0, or that some restriction degree must exceed one.

Neither (5) nor (6) treats target image coincidences as prime identifications.
Primes over an isolated omitted point have dimension zero and contribute to E,
not W. The new map has its own source coefficients and finite normalization.

## 4. A whole-polynomial restriction-degree invariant on each image curve

Let gamma:A1->Gamma be a PRIMITIVE normalization parametrization of an
irreducible plane curve with normalization A1. Define

    D_Gamma(t)=monic gcd(gamma_1'(t),gamma_2'(t)),
    c(Gamma)=deg D_Gamma+1 >=1.

At least one derivative is nonzero. A change of normalization parameter is
affine, so c is well defined. Nodes need not contribute to D_Gamma; it counts
common derivative vanishing, not every plane-curve singularity or conductor.

For a Keller map H, the matrix Jac(H)(gamma(t)) is invertible over C[t], since
its determinant is a nonzero constant. Therefore the ideals generated by the
two entries of gamma' and of (H o gamma)' are IDENTICAL.

Normalize Gamma'=closure H(Gamma), and factor

    H o gamma = eta o h,

where eta is a primitive polynomial parametrization and h is a polynomial of
degree d=[C(Gamma):C(Gamma')]. The existence and polynomiality follow from the
same finite-normalization/one-point-infinity argument as in section 1.
Write eta'=D_Gamma'*(a,b), with gcd(a,b)=1. A polynomial Bezout identity remains
one after substitution h. Hence

    gcd((eta_1 o h)',(eta_2 o h)')
                    = h' * D_Gamma'(h),                up to a scalar.

Comparison with the unchanged derivative ideal gives

    c(Gamma) = d*c(Gamma').                             (7)

This uses the FULL Keller differential, not only its highest weighted part.
It applies to arbitrary singularities and restriction degrees. In particular d
divides c(Gamma), and products of successive restriction degrees are bounded
by the initial c(Gamma). It does not force any restriction degree to be >1.

## 5. The weighted invariant does not grow relative to the field degree

On the complete actual prime list put

    V(F)=sum_i e_i*f_i*c(Gamma_i).

Under (H) every image normalization is A1, so the definition is available.
Unlike the positivity statement (4), this cocycle only requires those image
normalizations to be A1, not smoothness or disjointness of the missing curves.
The transport in section 3 and (7) give the exact law

    V(H o G)=mu_G*V(H)+V(G).                            (8)

Indeed collection (a) contributes mu_G V(H). For each prime in collection (b)
its contribution is e_j*f_j*d_j(H)*c(H(Gamma_j)), which is exactly
 e_j*f_j*c(Gamma_j) by (7). The factors d_j do not create additional V.

For an automorphism, its missing boundary is empty, mu=1 and V=0. Therefore
interposing arbitrary polynomial automorphisms does not affect the following
formula. A word K_n containing n copies of a fixed noninverse F of degree
mu>1, with any such interposed automorphisms, obeys

    mu(K_n)=mu^n,
    V(K_n)=V(F)*(mu^n-1)/(mu-1),
    V(K_n)/(mu(K_n)-1)=V(F)/(mu-1).                     (9)

These formulas follow by induction from (8); they are not asymptotic bounds.
In particular translations used to create distinct image curves do not make
this normalized derivative-content budget diverge.

The finite-point correction does not restore the desired contradiction:
(6) describes exactly how it compensates changes in the restriction degrees.
No universal inequality relating V to E beyond those proved here is asserted.
In particular V<=mu-1 is NOT established and must not be inferred from W<=mu-1.

For comparison, without (H) even the pointwise fibre count obeys

    delta_(H o G)(a)=mu_G*delta_H(a)
                            +sum_(b in H^(-1)(a)) delta_G(b), (10)
    delta_F(a)=mu_F-#F^(-1)(a).

The identity follows by partitioning the finite composite fibre. It includes
empty fibres and every exceptional value. The outer deficit is multiplied by
mu_G rather than held fixed during amplification.

## 6. Why the proposed amplification/capacity closure has not succeeded

The current amplification theorem can produce arbitrarily many ramified primes
and, with suitable translations, distinct ramified image curves. Equations
(4)-(10) do NOT contradict it. They describe growing degree and capacity on the
same actual composite, not a fixed source to which new primes were attached.

There is even an all-n formal model of these SCALAR equations: take
mu_n=5^n, W_n=5^n-1, E_n=0, r_n=(5^n-1)/2, with e_i=2,f_i=1,c_i=1 and every
restriction degree equal to one. It satisfies the weight/capacity and V
recurrences, with unbounded r_n. This is NOT a finite normalizer, not a
configuration proved realizable by plane curves, and not a Keller source.
It shows only that the displayed scalar recurrences cannot by themselves
supply a threshold contradiction. A new geometric realizability restriction
could still refute this assignment.

A successful closure needs something absent here: a degree-independent
capacity, a strictly changing normalized invariant forced by the actual
source, or an incompatible global restriction on the image/boundary geometry.
None is supplied by naming a defect, by a number of components, or by (9).
The prior claim that amplification itself put the proof close to completion
was not justified. This packet neither gives a proof-distance percentage nor
claims that all amplification-based arguments are exhausted.

## 7. Exact controls and indispensable hypotheses

(a) Finite maps with a smooth critical line. For every m>=2,

    A=u+t^m, B=u*t+m*t^(m+1)/(m+1), J(A,B)=u.

They are finite of degree m+1: t obeys the monic equation
 t^(m+1)-(m+1)*A*t+(m+1)*B=0 and u=A-t^m. The polynomial is irreducible
over C(A,B), by primitivity and linearity in B. At the origin the local degree
is m+1; e=2,f=1 and the excess is m-1. Elsewhere on u=0 the image is immersed
and the local degree is two. Their etale open is Gm x A1, of Euler zero,
NOT A2. Accordingly mu-chi(X)=m+1=2+(m-1). Setting chi(X)=1 falsely produces
an obstruction. The checker also computes the local degree by a Groebner
quotient, independently of the displayed monic equation.

(b) The existing degree-eight finite control
 A=t^4+u*t, B=t^6+3*u*t^3/2+3*u^2/8
has J=-3*u^2/4, boundary covering h=t^2, e=3,f=2 and local degree eight at
the origin. Hence epsilon=8-3*2=2 and 8=6+2 at chi(X)=0. It is not a Keller
source. Its full equations and the degree-eight irreducibility argument are
in simple-ramification-boundary-test-20260926.md, not inferred from a jet.

(c) The map (x^3-3x,y) has two disjoint critical lines, each e=2,f=1, and
an etale open with chi=-1. Thus 3-(-1)=4. Disjoint lines alone do not permit
replacing its actual open by A2.

(d) The repository's nodal-boundary control has J=4*(x^2+y^3-y^2) and one
nodal omitted curve. Its normalization has two points above the node, while
the finite-map local degree there is three. Counting the two normalized
branches separately as e*k=2+2 would give excess -1. This is the precise
reason (H) requires actual smooth disjoint boundary curves, not only their
normalizations. It is not a counterexample to (1) at its stated hypotheses.

(e) The derivative-ideal check uses actual triangular and Henon polynomial
automorphisms and primitive cusp, node, line and parabola parametrizations.
Separate h-composition tests retain h'; dropping it fails at (t^4,t^6).
The non-Keller map (x^2,y) fails derivative-ideal preservation, as it should.
None of these controls is offered as a hypothetical noninverse Keller map.

## 8. Review and provenance

The checker passed 113 named exact assertions with SymPy 1.14.0. It checks
polynomial Jacobians/inverses, derivative gcds, monic equations, local quotient
dimensions, symbolic cocycles and the declared countercontrols. It does NOT
check arbitrary finite-normalizer geometry, Euler stratification, or any
universal threshold theorem. Formula proofs, not assertion counts, carry the
quantifiers; fresh independent review remains necessary.

Inputs read at the base above:
- W16_GLOBAL/ramified/exceptional-record-selection/result.md: actual finite
  normalization tower and the author-level amplification claim;
- W16_GLOBAL/boundary/genus-cover-defect/result.md: the already recorded
  conductor/adjunction/RH dependency, which is NOT repeated as a new constraint;
- W16/chart-coverage/actual-overlap/result.md: actual disjointness dependency;
- W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage/
  simple-ramification-boundary-test-20260926.md and singleton-singular-image-20260926.md;
- coord-20260926/connector-global-bridges/proofs.md section 4: nodal control.

Primary foundational statements read as HTML, with their actual hypotheses:
- Stacks Project 00R4, miracle flatness: https://stacks.math.columbia.edu/tag/00R4
- Stacks Project 0BRL, multiplication of DVR indices and residue degrees:
  https://stacks.math.columbia.edu/tag/0BRL
- Stacks Project 0EXQ, Remark 15.113.6, sum e*f in the normalized finite
  separable DVR extension: https://stacks.math.columbia.edu/tag/0EXQ

First review targets: conservation of local degree in (1), the COMPLETE
boundary and its Euler characteristic in (3)-(4), the finite field tower and
restriction degrees in (5), and polynomial normalization/Bezout in (7).
Retain singular or intersecting-boundary corrections if (H) is not supplied.
Do not label this review as completed by author reconstruction or checker PASS.

No arbitrary Keller source has been excluded. U1, U2, U3, W16 and JC2 stay OPEN.
