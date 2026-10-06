# Finite transport Lie closure is exactly the linear-shear case

2026-10-06. AUTHOR PROOF; independent mathematical review NOT RUN.
Read base: `19bfd38753a24e31e3db7d84091c9644c451c92b`, itpplasma/jc2.
No unrestricted JC2 proof, historical-priority claim, or acceptance promotion.
Only this research packet is proposed; no shared strategy or queue is changed.

## 0. The attempted closing step

The preceding multiplicative-transport packet constructs a polynomial,
time-dependent Hamiltonian generator for the formal inverse of every Keller
map. Its unsupplied conclusion is polynomial termination on both coordinates.
Here the tested extra mechanism is finite Lie closure of the homogeneous
coefficient fields, which would make ordered-exponential cancellations tractable.

We prove exactly how restrictive this mechanism is: for the canonical normalized
homothety, finite-dimensional Lie closure is EQUIVALENT to being a linear
conjugate of a shear. A familiar two-shear polynomial automorphism has explicitly
infinite-dimensional closure, and its inverse cannot be any positive finite
composition of homothetic copies of that automorphism. Thus neither finite Lie
closure nor a general root-of-unity product of those copies is a universal step.

This is not a refutation of multiplicative calculus, noncommutative factorizations
using other factors, or infinite-dimensional cancellation arguments. The theorem
below is a structural classification, not an additional hypothesis silently
imposed on every Keller pair. No claim excluding the full noninvertible domain
is made. The unrestricted inversion task remains incomplete in this attempt.

## 1. The actual source and its positively graded coefficient fields

Let F=(P,Q) be an arbitrary complex polynomial Keller map. Normalize by the
explicit invertible affine target change

    Fhat(z)=DF(0)^(-1)(F(z)-F(0)).

Then Fhat(0)=0, DFhat(0)=I, det DFhat=1. Write F for this normalized map until
Section 3. On S=C[x,y], set

    F_t(z)=t^(-1)F(tz), F_0=id,
    M_t=D_z F_t,
    v_t=-M_t^(-1) partial_t F_t,
    V_t=v_t . partial_z = sum_(j=0)^r t^j V_j.             (1)

The previous packet supplies (1), but the needed properties have short direct
proofs. If F_k is the degree-k homogeneous part, then

    F_t=z+sum_(k=2)^d t^(k-1)F_k(z).

The inverse of M_t is its polynomial adjugate, since det M_t=1. Therefore v_t is
polynomial in t,x,y. Every coefficient of t^j is homogeneous of source degree
j+2. Thus each nonzero V_j increases total degree by j+1, a STRICTLY POSITIVE
integer. One may use r<=2d-3 when d>=2; no optimal bound is needed.

Differentiate partial_t F_t=-M_t v_t and use symmetry of the Hessian rows:

    partial_t M_t=-(v_t . grad)M_t-M_t Dv_t.

The logarithmic derivative of det M_t=1 then gives div(v_t)=0, hence div(V_j)=0.
Brackets of divergence-free fields are divergence-free. Let

    g_F=Lie_C<V_0,...,V_r> subset Der_C(S).                (2)

This means the C-Lie algebra, NOT its S-module span. The latter is always an
S-submodule of a rank-two module and is not the finite-dimensional object in
this theorem. Linear source/target conjugation of the normalized F transports
(2) isomorphically. Nonlinear conjugation is not asserted to preserve it.

## 2. Exact classification theorem

**Theorem 1.** For the normalized F above, the following are equivalent:

(a) g_F is finite-dimensional over C.
(b) The coefficient fields V_j commute pairwise.
(c) There exist C in GL_2(C) and b in C[v], with b(0)=b'(0)=0, such that

        C F C^(-1)(u,v)=(u+b(v),v).                     (3)

The identity is included by b=0. Thus every map in this precisely stated class
has the explicit polynomial inverse C^(-1)(u-b(v),v)C. No inverse is assumed in
proving (a)->(c).

### Finite grading supplies a common homogeneous first integral

Because its generators are homogeneous of positive degree shift, g_F is a
positively graded Lie algebra. If it is finite-dimensional and nonzero, its
nonzero weights have a maximum N. Choose a nonzero homogeneous W in (g_F)_N.
For every j, [V_j,W] has weight N+j+1>N, so it vanishes. Thus W is central.

The homogeneous divergence-free field W has a homogeneous polynomial Hamiltonian
h of degree N+2>=3, with

    W=X_h=h_y partial_x-h_x partial_y,
    i_W(dx wedge dy)=dh.

For instance, integrate the first component in y and correct the y-independent
second component by an x-antiderivative. Homogeneity is preserved. Since W!=0,
h is a nonconstant nonzero polynomial. For every V_j, Lie differentiation gives

    d(V_j h)=L_(V_j) dh
            =i_[V_j,W](dx wedge dy)+i_W L_(V_j)(dx wedge dy)=0.

Here both terms vanish, by centrality and divergence zero. The polynomial V_j h
is homogeneous of strictly positive degree, so it cannot be a nonzero constant.
Consequently

    V_j h=0 for every j.                                (4)

### The whole polynomial map fixes a linear form

Let T_t f=f composed with F_t. Direct chain rule in (1) gives

    partial_t T_t f=-V_t(T_t f),       T_0 f=f.           (5)

The constant series h solves (5) by (4). Formal coefficient recursion in t gives
uniqueness of that solution over S[[t]], so T_t h=h. Both sides are polynomials;
therefore this is the exact identity h(F_t)=h in S[t].

Over C a homogeneous binary polynomial factors as

    h=c product_(i=1)^s ell_i(x,y)^(m_i),

where the ell_i are distinct nonzero linear forms and m_i>0. Hence

    product_i ell_i(F_t)^(m_i)=product_i ell_i(x,y)^(m_i). (6)

None of these factors is zero, since its t=0 value is ell_i. Over the integral
domain S, degree in t is additive on products. The right side of (6) has t-degree
zero. Thus every ell_i(F_t) has t-degree zero and equals its value at zero:

    ell_i(F_t)=ell_i.                                    (7)

This step uses POLYNOMIALITY in t of the full map, not only of its generator.
There is no analogous degree argument for rational factors with denominators.
Choose any ell_i and make it the coordinate v by a constant invertible linear
change C. Then C F_t C^(-1)=(A_t(u,v),v). Its determinant is one, so
partial_u A_t=1 and A_t=u+b_t(v). At t=1 this is (3); the normalization at the
origin gives b(0)=b'(0)=0. If there are two independent ell_i, (7) makes F_t=id.
If g_F=0 from the outset, (1) gives partial_t F_t=0 and again F=id.

Conversely, for (3), write b(v)=sum_(m>=2)b_m v^m. In these coordinates,

    V_t=-sum_(m>=2)(m-1)b_m t^(m-2)v^m partial_u.        (8)

All coefficient fields commute, and their C-span is finite-dimensional. This
proves (c)->(b)->(a), completing all equivalences. In the nonzero case its
dimension is exactly the number of nonzero b_m. No classification of general
polynomial automorphisms or assumption of local nilpotence entered the proof.

## 3. Both inverse compositions and a direct multiplicative cancellation

In the coordinates of (3) the inverse is (u-b(v),v); substituting either order
cancels b(v). Thus G_F=C^(-1) composed with (u-b(v),v) composed with C satisfies
G_F F=id and F G_F=id component by component. For the ORIGINAL unnormalized map
F_orig, put B=DF_orig(0) and a=F_orig(0). Its inverse in this class is

    G_orig(w)=G_F(B^(-1)(w-a)).                         (9)

Substitution proves G_orig F_orig=id and F_orig G_orig=id separately. Equation
(9) is not asserted outside the class in Theorem 1.

One can also construct the inverse by a finite product without first finding C.
Whenever the V_j commute, (5) has the formal solution

    T_t=exp(-L_t),   L_t=sum_j t^(j+1)V_j/(j+1).

Choose an integer n>r+1 and a primitive n-th root of unity zeta. Then
sum_(k=0)^(n-1)L_(zeta^k t)=0. The logarithms commute, so

    product_(k=0)^(n-1) T_(zeta^k t)=I.                 (10)

All factors act by polynomial substitutions. Therefore the formal identity is
an exact polynomial identity, and the product excluding k=0 is the polynomial
inverse of T_t. The maps themselves give both inverse compositions; their order
is immaterial here because the substitutions commute. This is a valid finite
multiplicative cancellation, but Theorem 1 identifies its restrictive premise.

## 4. A genuine automorphism with infinitely many nonzero brackets

The previous packet's fixed example is

    F=(x+y^2, y+(x+y^2)^2),
    F_t=(x+t y^2, y+t(x+t y^2)^2).

Its actual inverse is (u-(v-u^2)^2,v-u^2), with both compositions verified by
substitution. Formula (1) gives

    V_1=2x^2y partial_x-2xy^2 partial_y=X_(x^2 y^2),
    V_3=2y^5 partial_x=X_(y^6/3).

For X_h=(h_y,-h_x), [V_1,X_h]=X_(V_1 h). For every n>=0,

    ad_(V_1)^n(V_3)=X_( ((-12)^n/3) x^n y^(n+6) ).      (11)

Indeed V_1(x^n y^(n+6))=-12 x^(n+1)y^(n+7). None of (11) is zero, and their
weights 2n+4 are distinct. They are linearly independent. Thus the coefficient
Lie algebra of this GENUINE polynomial Keller automorphism is infinite-dimensional.
The contradiction to an automatic finite-closure claim is all-order, not a
finite computation failing to close a basis.

### No inverse word formed only from the homothetic copies

For every a!=0, the highest parts of F_a are a*y^2 and a^3*y^4. A word

    W=F_(a_N) composed with ... composed with F_(a_1), a_i!=0,

has second-coordinate degree exactly 4^N and leading term c_N*y^(4^N), where

    c_N=product_(j=1)^N a_j^(3*4^(N-j)) != 0.           (12)

The first-coordinate degree is 2*4^(N-1); (12) follows inductively from the two
components of F_a. The inverse of F_1 has second-coordinate degree two. Hence
NO such positive finite word is its inverse. F_0 is the identity and does not
change the statement. In particular no ordering of finitely many root-of-unity
homothetic copies produces that inverse.

This does not disprove factorizations into OTHER shears, linear conjugates, or
ordered products of independently chosen generators. The displayed inverse
already has a two-shear factorization. It rejects only the precise same-family
word-cancellation shortcut that (10) might otherwise suggest.

## 5. Mutation: a polynomial Hamiltonian generator alone is not enough

The rational family

    R_t=(x/(1+t*x), y*(1+t*x)^2)

has Jacobian one, fixes the origin with derivative I, and its generator (1) is
V=x^2 partial_x-2xy partial_y=X_(x^2 y). Its coefficient Lie algebra has dimension
one and h=x^2 y is invariant. But R_t is not polynomial on all C_t times A2:
the first component has a genuine denominator. Its inverse has 1-t*x in place
of 1+t*x. Equation (6) now has rational factors whose t-degrees can cancel;
the polynomial proof of (7) is inapplicable. This is not a Keller counterexample.

## 6. What the attempt did and did not finish

The general finite-Lie-closure assertion is refuted by (11), not merely unproved.
Theorem 1 completely classifies the maps that would satisfy it. The root-of-unity
factorization is proved under its commuting premise; (12) prohibits its proposed
same-family extension even on a very small genuine automorphism.

What remains missing for JC2 is a theorem ensuring polynomial termination of the
INFINITE-DIMENSIONAL ordered transport generated by an arbitrary Keller pair,
or a different source-forced obstruction. Infinite-dimensionality is compatible
with both a hypothetical counterexample and the explicit automorphism above.
No formal series is evaluated at t=1 without proven termination, and no assertion
C[P,Q]=C[x,y] is made for an arbitrary pair. This session did not complete JC2.
The rejected finite-closure mechanism is stopped; it is not made a new lane.

## 7. Provenance and verification

Read current main, AGENTS.md, docs/agent/rules.md, and the complete preceding
multiplicative-transport-20261005/result.md at the pinned base. Searches for
ordered transport/termination, roots of unity/commuting transport, and the
identifier 0509135 did not identify an earlier instance of Theorem 1; this is
not an exhaustive novelty audit. The prior packet owns (1), (5), and the explicit
two-shear generator. Their new uses are the finite-closure classification, exact
bracket tower, and same-family word obstruction.

Primary-literature check: Wenhua Zhao, Noncommutative Symmetric Functions and the
Inversion Problem, arXiv:math/0509135v2 (9 September 2005), official abstract and
metadata at https://arxiv.org/abs/math/0509135 . It already connects substitution
operators, differential-operator Hopf algebra specializations and inverse series.
Full HTML retrieval failed; no theorem from its unread proof is imported. General
multiplicative/formal inversion machinery is not claimed as novel. All arguments
used here are supplied above.

verify.py contains exact rational-polynomial identity tests and deliberate scope
mutations. The all-degree classification and infinite bracket tower are proved
above, not certified by finitely many successful samples. The checker was run
by the author. Independent reconstruction, formal-kernel certification, and full
repository CI have NOT run. Shared target and acceptance status are unchanged.
