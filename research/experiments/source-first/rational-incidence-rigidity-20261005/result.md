# Rational affine-incidence rigidity without monicity

2026-10-05. AUTHOR PROOF; independent mathematical review NOT RUN.
Read base: `414fba1f0dff9100bfa4b7b507876117f4048ef3`, `itpplasma/jc2`.
No solution of unrestricted JC2, historical-priority claim, or mathematical
acceptance promotion. This packet removes a real hypothesis from the preceding
incidence theorem. It does not supply an incidence presentation for an arbitrary
Keller extension. No strategy, instruction, queue, or proof graph change.

## 0. Question and outcome

The preceding packet treats a polynomial source parameter, and treats a rational
parameter only when a monic relation makes it polynomial. The first question here
is whether rational poles can defeat that incidence obstruction. The answer in
complex dimension two is no. The missing monicity hypothesis can be removed
completely by retaining the coprime polynomial numerator and denominator.

The key new calculation is a rational reconstruction with Jacobian

    J(Theta_1,Theta_2) = d(2-d) w^2 / J(A,B).

For d >= 3 the binary Jacobian J(A,B) has at least two distinct linear factors.
The source Keller identity would make the Jacobian of two source polynomials
divisible by their product. Ordinary polynomial degree makes that impossible.
For d=2 the reconstructed target map has zero Jacobian. Thus d=1 is forced.

This gives a complete exclusion of every nonlinear rational one-parameter family
of affine-line incidences, including nonmonic ones. The proof is specifically
planar at the reconstruction/degree step. The three-variable control satisfies
the earlier homogeneous unit equations, but has a third target unknown and is
not subject to that step.

The attempted unrestricted conclusion still fails at a different premise:
no argument here makes every nontrivial Keller extension admit such an incidence
parameter. Section 7 tests and disproves a proposed deduction of that premise
from finiteness, rationality, smoothness, and a polynomial-plane source alone.

## 1. Exact theorem

Let S=C[x,y], P,Q in S, and J(P,Q)=kappa in C*. Put K=C(P,Q), L=C(x,y).
Let r in L be nonconstant. Let a,b,c in C[T] be a nonzero primitive triple,
meaning gcd(a,b,c)=1. Suppose

    a(r) P + b(r) Q + c(r) = 0.                       (1)

**Theorem.** The number d=max(deg a,deg b,deg c) is exactly one. In particular

    r = -(a0 P+b0 Q+c0)/(a1 P+b1 Q+c1) in K,           (2)

where a(T)=a1 T+a0, and similarly for b,c, and the denominator is nonzero.

No monicity, integral parameter, degree bound, birationality, complete vector
field, or smooth-normalizer hypothesis is assumed. Both numerator and denominator
of r may be nonconstant, with base points. All source polynomiality arguments
are in the original S, not in a localization. A constant r is excluded from the
statement and cannot produce a nontrivial field extension.

Equivalently, an irreducible polynomial H(U,V,T), affine of total degree one
in the TWO target variables and of T-degree >=2, has no root in L after
substitution (U,V)=(P,Q). This is an obstruction to a specified class of
subextensions, not a claim that every subextension belongs to this class.

## 2. Polynomial-parameter input, reconstructed

Use the source-polynomial Keller derivations

    D_P=(Q_y partial_x-Q_x partial_y)/kappa,
    D_Q=(-P_y partial_x+P_x partial_y)/kappa.

They commute and act on P,Q as coordinate derivatives. Their commutator kills
P,Q, hence is zero since the Jacobian matrix is invertible over S.

Suppose initially f in S is nonconstant and a(f)P+b(f)Q+c(f)=0 for a primitive
triple. If a,b have a common root theta, then c(theta)!=0, and reduction modulo
f-theta says a nonconstant source polynomial divides a nonzero constant. Thus
gcd(a,b)=1. The case a=b=0 is impossible by primitivity and the relation.

Set W=a'(f)P+b'(f)Q+c'(f). Differentiation gives

    W D_P(f)=-a(f),          W D_Q(f)=-b(f).

A univariate Bezout identity for a,b makes W a unit in S, hence a nonzero
constant w. Commutation then implies ab'-ba'=0 by injectivity of evaluation
C[T] -> S at nonconstant f. A rational function in C(T) with derivative zero is
constant; coprimality makes a,b constants (also when one is zero). Finally
c'(f)=w, so c has degree one. In particular f is affine linear in P,Q.

This is the preceding packet's polynomial theorem, not a second novelty claim.
It also treats the case where r becomes polynomial after a fractional-linear
change of its parameter, as follows.

Write r=f/g with coprime f,g in S, g!=0. If a nonzero constant linear combination
alpha f+beta g is a constant, that constant cannot be zero (r is nonconstant).
Complete (alpha,beta) to an invertible constant matrix. Its other row yields a
nonconstant polynomial h; the ratio of that row to alpha f+beta g is polynomial.
It is a fractional-linear transform of r. Homogenizing a,b,c to their common
maximum degree d, this parameter change preserves d and the absence of common
projective zeros. Dehomogenization therefore gives a primitive polynomial triple
of the same maximum degree d. The polynomial-parameter result forces d=1.

Henceforth assume that every nonzero constant linear combination of f and g
is nonconstant. This case includes genuine rational parameters with no polynomial
fractional-linear transform.

## 3. The homogeneous incidence forces a constant source unit

Let A(u,v), B(u,v), C(u,v) be the homogenizations of a,b,c of common degree d.
They have no common projective zero: finite zeros are excluded by primitivity,
and not all leading degree-d coefficients vanish. The number d is positive,
since a degree-zero relation would contradict independence of P,Q.

The relation is

    A(f,g)P+B(f,g)Q+C(f,g)=0.                            (3)

First A and B have no common projective zero. For otherwise let ell be the
corresponding linear form and choose an independent linear form k. Modulo ell,
C is a nonzero constant times k^d. The nonconstant polynomial ell(f,g) has an
irreducible source factor p. Relation (3) makes p divide C(f,g), hence k(f,g).
Independence of ell,k would make p divide both f and g, a contradiction.
In particular A,B are nonzero coprime binary forms of degree d.

Their source pullbacks are also coprime. A common irreducible source divisor
would divide ell(f,g) and k(f,g) for one linear factor of A and one of B.
These are independent because A,B have no common projective root. It would
again divide f and g.

Define polynomial source functions (partial differentiation is in u,v ONLY)

    H_u=A_u(f,g)P+B_u(f,g)Q+C_u(f,g),
    H_v=A_v(f,g)P+B_v(f,g)Q+C_v(f,g).

Euler's homogeneous identity gives f H_u+g H_v=0. Coprimality of f,g gives

    H_u=g W,                H_v=-f W                   (4)

for some W in S. Applying the actual polynomial D_P,D_Q to (3) gives

    W(g D_P f-f D_P g)=-A(f,g),
    W(g D_Q f-f D_Q g)=-B(f,g).                         (5)

Thus W divides two coprime source polynomials, and

    W=w in C*.                                        (6)

No global Bezout identity for f,g or A(f,g),B(f,g) is assumed; coprimality of
polynomials, not equality of their ideals with S, suffices for this divisibility
argument. Their possible isolated common zeros are not removed.

## 4. Rational reconstruction and its exact Jacobian

In independent variables u,v write [F,G]=F_u G_v-F_v G_u and put

    Delta=[A,B].

It is a nonzero homogeneous form of degree 2d-2. Indeed A/B is a nonconstant
rational function on P1; its derivative is nonzero in characteristic zero.
Also Delta(f,g)!=0: a nonzero homogeneous polynomial vanishing there would
make the nonconstant r=f/g algebraic over C.

Solving the TWO linear equations (4), with (6), for P,Q gives

    P=Theta_1(f,g),          Q=Theta_2(f,g),
    Theta_1=(d w B+[B,C])/Delta,
    Theta_2=(-d w A-[A,C])/Delta.                       (7)

These are identities in L; no assertion that Theta is polynomial is needed.
The formula uses Euler's identities uB_u+vB_v=dB and uA_u+vA_v=dA.

Here is a full calculation of its Jacobian. The defining equations give

    A Theta_1+B Theta_2+C=0,
    A_u Theta_1+B_u Theta_2+C_u=w v,
    A_v Theta_1+B_v Theta_2+C_v=-w u.

Differentiating the first identity therefore gives

    A dTheta_1+B dTheta_2=-w(v du-u dv).                (8)

For the Euler field R=u partial_u+v partial_v, the [B,C]/Delta and
[A,C]/Delta terms have degree zero, whereas A/Delta and B/Delta have degree
2-d. Consequently

    R(Theta_1)=d(2-d)w B/Delta,
    R(Theta_2)=-d(2-d)w A/Delta.

Contract dTheta_1 wedge dTheta_2 with R and use (8):

    i_R(dTheta_1 wedge dTheta_2)
       = d(2-d) w^2/Delta * (u dv-v du).

Since i_R(du wedge dv)=u dv-v du is nonzero, this proves the rational identity

    J(Theta_1,Theta_2)=d(2-d) w^2/Delta.                (9)

For d=2 the determinant is zero, contradicting J(P,Q)=kappa through (7).
For d>=3, the chain rule gives the exact source-polynomial identity

    J(f,g)=kappa Delta(f,g)/(d(2-d)w^2).                (10)

It also proves that f,g are algebraically independent. This independence
was not assumed in deriving (3)--(7).

## 5. Two critical parameter values force an impossible polynomial degree

A coprime pair A,B of homogeneous degree d>=2 has a binary Jacobian Delta
with at least two distinct projective zeros. Here is the elementary reason,
without importing a ramification-classification theorem.

At any point of P1, make an invertible constant combination of A,B so the
denominator does not vanish there, and use a local affine coordinate. If
phi=A/B takes the value lambda there, the order of phi-lambda is at most d:
its numerator A-lambda B is a nonzero homogeneous degree-d form. In
characteristic zero the derivative has zero order at most d-1. Locally Delta
is that derivative times a unit and a nonzero constant. Thus no projective
root of Delta has multiplicity greater than d-1. Its total degree is 2d-2,
so at least two distinct roots occur.

Choose corresponding independent linear factors ell_1,ell_2. The source
polynomials h_1=ell_1(f,g), h_2=ell_2(f,g) are nonconstant by the case
assumption in Section 2. Equation (10) and the constant linear change give

    0 != J(h_1,h_2),             h_1 h_2 divides J(h_1,h_2).    (11)

This is impossible for polynomials in exactly two source variables:

    deg J(h_1,h_2) <= deg h_1+deg h_2-2
                      < deg(h_1 h_2).

Therefore d>=3 is impossible as well. Only d=1 remains. Expanding the original
coefficients a,b,c gives (2). The denominator cannot vanish identically, by
algebraic independence of P,Q and the fact that d=1. This completes Theorem 1,
including rational poles, base points, the resonant d=2 case, and arbitrary d.

## 6. What is now excluded

No nonconstant r in L can solve an irreducible affine-target incidence polynomial
of parameter degree >=2, whether or not its leading coefficient is constant.
In particular there is no NONTRIVIAL intermediate field K(r) of that form.

For clarity, a primitive H(U,V,T)=a(T)U+b(T)V+c(T) is irreducible in the full
polynomial ring: it is a nonconstant linear polynomial over C(T), and primitive
as a polynomial in U,V over C[T]. Gauss's lemma applies. It is then irreducible
over C(U,V) as a polynomial in T, since any content in U,V would itself factor H.
Thus a hypothetical root for d>=2 really would define a degree-d subextension.

The conclusion applies to any rational one-parameter family of affine lines,
not only tangents to a polynomial curve. If

    Theta(t,s)=Gamma(t)+s V(t),    Gamma,V in C(t)^2, V!=0,

its line incidence has rational coefficients in t, which may be cleared and
made primitive. A factorization F=Theta(r,s), with nonconstant r in L, forces
that incidence to have degree one. A nonlinear curve in the dual projective
plane, or a multiple parameterization of a line pencil, is excluded.

In particular tangents to a nonlinear RATIONAL plane curve cannot be selected
by r in L to pass through F. If the reduced tangent incidence had parameter
degree one, the tangent lines would form a pencil with a projectively linear
parameter. All tangents of the envelope would then pass through one fixed
projective point. In an affine chart, differentiation of the incidence along
the parametrized envelope shows that it is that point or a line: writing
ell(t)=ell_0+t ell_1, tangency gives both ell(t)(gamma(t))=0 and
ell_1(gamma(t))=0, hence ell_0(gamma(t))=0. A nonlinear envelope is impossible.
This reasoning includes rational poles and uses only a dense parameter open.

If (r,s) generate L and a rational line-family factorization does exist, degree
one gives r in K and then the nonzero component of V gives s in K. Hence L=K.
The existing birational Keller conclusion applies. The packet does not assert
that an arbitrary Keller map has a generative rational line-family factorization.

## 7. The unrestricted reduction was attempted, not assumed

The possible closing premise would be: a nontrivial plane Keller extension L/K
must contain r outside K satisfying some affine-target incidence. Theorem 1
would immediately exclude it. No argument establishes that premise here.

In particular it CANNOT follow merely from a finite free map of smooth
polynomial planes with rational source. Consider the actual finite map

    U=x,       V=y^2+x^3 y,
    R0=C[U,V] subset C[x,y],       K0=C(U,V), L0=C(x,y).

The equation y^2+U^3 y-V=0 is irreducible (use linearity in V and Gauss),
so this is a finite free extension of degree two, with basis 1,y. Its source
and its entire normalization are the same smooth affine plane. Put

    D=U^6+4V.     Then L0=K0(sqrt(D)), via sqrt(D)=2y+x^3.

The polynomial D is irreducible and has total target degree six. There is
NO primitive affine-target incidence of parameter degree >=2 with a root
in L0. Otherwise irreducibility as in Section 6 and the tower law force its
parameter degree to be two. Write it as alpha T^2+beta T+gamma with alpha,
beta,gamma affine in U,V. Its nonzero discriminant delta=beta^2-4alpha gamma
has total degree at most two. Equality of the quadratic fields would make
delta/D a square in K0. At the irreducible divisor D, this rational function
has odd valuation -1, since D cannot divide a degree-at-most-two delta.
That is impossible for a square.

This control has J(U,V)=2y+x^3, not a constant. It refutes the proposed
GENERIC finite/rational-source presentation step, not the missing Keller-specific
version. An affine target change preserves the degree distinction. A nonlinear
target change may change this example's presentation, so no theorem about all
nonlinear target normalizations is being refuted.

Likewise choosing r=x on an arbitrary polynomial Keller source does not supply
an affine-target equation: even high-degree automorphisms have nonlinear inverse
coordinates. A generic primitive-element theorem supplies polynomial target
coefficients of uncontrolled target degree, not the coefficient class of Theorem 1.
A boundary parameter supplies an algebraic root on its own incidence cover, not
membership in the original field L. No universal reduction or source inverse
coordinates have been constructed.

## 8. Controls, verification, and provenance

Positive controls: P=x+y^m, Q=y+P^k, m,k>=2, with both inverse compositions
from y=V-U^k, x=U-(V-U^k)^m. For example r=(2P+3Q+1)/(P-2Q+5) has the allowed
primitive linear incidence (T-2)P+(-2T-3)Q+5T-1=0 and w=1.

Whole-plane non-Keller control: P=x^d, Q=-y^d, r=y/x solves r^d P+Q=0.
Here J=-d^2 x^(d-1)y^(d-1), and W=d(xy)^(d-1) is not a source unit.
The polynomial inverse-frame premise in (5) fails.

Full-J Laurent control: P=x^2/(3y), Q=-y^2/(3x) on the two-dimensional torus
has J=-1/3 and r=y/x satisfies r^3P+Q=0. Its W=xy is a NONCONSTANT UNIT.
Both global polynomial extension of P,Q and the source's constant-unit property
are absent. It does not refute the theorem.

Dimension control: use the exact three-variable map in docs/control-normalization.md.
With source polynomials f=1+xy and g=x, its cubic relation is

    c f^3 - 2 f^2 g + b f g^2 - 2 a g^3=0.

The two homogeneous derivative identities are H_f=2g and H_g=-2f: even W=2
is constant on this genuine polynomial Keller source. There are THREE target
unknowns a,b,c and only TWO homogeneous derivative equations. Reconstruction (7)
does not apply, and neither does the planar determinant/degree step. The code
checks these statements from the original map and checks its determinant -2.

The checker independently differentiates the rational reconstruction for several
coprime binary pairs, checks the d=2 degeneracy, parameter ramification counts,
both polynomial inverse compositions, the source/torus controls, and the quadratic
extension control. Finite exact checks support algebraic identities; the arguments
above carry the unrestricted quantifiers. They are not an independent review.

Nearest repository input: ../affine-incidence-rigidity-20261005/result.md,
Sections 1--3, at the pinned read base. Its polynomial case is credited and
reproved in Section 2. Repository searches for rational incidence, parameter,
Wronskian, and homogeneous terms found no matching rational theorem in the
retrieved packets; this is not an exhaustive novelty audit. The generic
finite-residual-cover packet was also read before proposing the presentation
step: it supplies finite rational constructions, not an affine incidence equation.

External verification: the primary abstract of Gao, arXiv:2608.00222, was checked
for the three-variable mechanism's provenance. No result from it is imported
into this proof; its explicit source map is recomputed. Searches of neighboring
rational-pencil literature did not supply the missing source presentation theorem.
No claim of global priority, independent acceptance, or JC2 completion follows.
