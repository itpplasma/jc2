# Horizontal degree, common-source compatibility, and the surviving positive jets

20 September 2026. **AUTHOR-PROOF; independent review required.**
Continuation of notes 01--02 in this directory. Concurrent SG note156 is
preserved as the source of the separately recorded positive-tail reduction;
its review is not replaced by this note. No universal JC2 conclusion or
repository-wide gate execution is claimed.

## 1. The precise setting after polynomialization

Use the same hypothetical polynomial Keller source and the notation of
note02:

    R(z,w)=(z^-m,phi(z)+z^(m+e)w),
    G=(G1,G2)=F composed with R in C[z,w]^2,
    J(G1,G2)=-m z^(e-1),
    g=gcd(m,{r:c_r!=0}),    gcd(g,e)=1.                    (1)

The root extension C(z,w)/C(x,y) has degree m, and F has field degree N.
The condition that BOTH components of G belong to the original source
subring is essential:

    B_phi=C[z^-m,phi(z)+z^(m+e)w],
    G1,G2 belong to B_phi intersect C[z,w].               (2)

Write K_0=C(G1,G2)=C(P,Q) for the target function field. The auxiliary
parameter field k=C(w) is used only for the generic horizontal-line
calculation; root automorphisms need not fix w and are therefore not
automorphisms over k(G1,G2).

A polynomial map G having the monomial Jacobian in (1), without (2), is
not a polynomial-plane Keller realization of the jet.

## 2. A new common-source field-degree restriction

Let k=C(w), and let n denote the degree of the polynomial parametrization
of a GENERIC horizontal line:

    n=[k(z):k(G1(z,w),G2(z,w))].                          (3)

This is neither m, nor N, nor the degree of the boundary parametrization.

**Theorem 1.** At the stated Keller/source scope,

    n divides e,      n divides N,      gcd(n,m)=1,        (4)

and for every r with c_r!=0 and m not dividing r,

    r = m modulo n.                                     (5)

In particular, if N is prime, then n=1. This does not exclude prime N;
it says that a surviving prime-degree map must have a generically
birational horizontal parametrization in this auxiliary family.

### 2.1 Polynomial one-variable normalization

For any two nonconstant-in-combination polynomials in k[z], their generated
field has a polynomial generator h(z):

    k(G1,G2)=k(h),   G1=A(h), G2=B(h), A,B in k[T].

Here is the geometric justification for the polynomial assertion. The
normalization of the projective image has genus zero, and the image of the
k-rational point z=infinity is a rational point. All poles of G1,G2 lie
there, and its inverse image is just infinity. Choosing a coordinate h with
its sole simple pole at that point makes h a polynomial in z; regular
functions on the corresponding affine line are polynomials in h. This is
the polynomial form of the one-variable normalization/Luroth argument,
not a polynomial automorphism statement about the two-dimensional source.

Differentiate with respect to z, keeping w constant. The derivative h_z
divides both G1_z and G2_z, hence divides J(G1,G2) in k[z]. By (1),

    h_z=c(w) z^(n-1),     h=a(w)z^n+b(w),

with a(w)!=0. Thus G1,G2 are polynomials in z^n over k. Since they already
belong to C[z,w], their nonzero z exponents are all multiples of n, with
coefficients in C[w]. Their Jacobian therefore has exponents congruent to
n-1 modulo n. Equation (1) implies n|e.

### 2.2 Two finite groups in the SAME function field

The transformations

    tau_epsilon(z,w)=(epsilon z,w),  epsilon^n=1,

fix G1,G2, and hence are automorphisms over the target field K_0.
So are the root automorphisms from note02,

    sigma_zeta(z)=zeta z,
    sigma_zeta(w)=zeta^(-M)[w+delta_zeta(z)],
    delta_zeta=(phi(z)-phi(zeta z))/z^M,
    zeta^m=1, M=m+e.                                    (6)

Both groups lie in the finite group Aut(C(z,w)/K_0), because that function
field extension has degree mN. A commutator of a tau and a sigma fixes z
and sends w to w+a(z). A nonzero translation in characteristic zero has
infinite order. Therefore all these commutators vanish.

Equivalently delta_zeta(epsilon z)=delta_zeta(z). For a term c_r z^r with
m not dividing r, choose zeta^m=1 with zeta^r!=1. Its nonzero contribution
to delta has exponent r-M. Invariance under every epsilon^n=1 forces
n|(r-M). Since n|e, this is (5).

If a prime divided both m and n, then it would divide e and every exponent
r in the support: multiples of m automatically, and the other exponents by
(5). This contradicts gcd(m,e,J)=1 from note02. Hence gcd(n,m)=1.
The two commuting cyclic groups consequently have trivial intersection and
product order mn. The order of a finite automorphism group divides the
field-extension degree mN, so n|N. This proves (4)--(5).

### 2.3 The prime-degree corollary has a source input

Over any target divisor of a dominant quasi-finite polynomial-plane map,
a retained prime exists: the nonconstant polynomial h(P,Q) has a curve
component, and quasi-finiteness prevents it being contracted. This is the
retained-prime argument audited in M1/review153. At a missing prime the
fundamental degree sum therefore gives

    e <= N-1.                                            (7)

If N is prime, n|N and n|e imply n=1. The use of (7) is indispensable;
no conclusion is drawn by confusing e with N.

## 3. The distinguished central curve is also constrained

Because the jet has a positive coefficient, the curve parametrized by

    (x,y)=(z^-m,phi(z)),  z in C*,                        (8)

has normalization C* with coordinate xi=z^g. Indeed
The generic fiber of z -> (z^m,phi(z)) consists of the roots epsilon z,
epsilon^m=1, for which phi(epsilon z)=phi(z); this stabilizer is exactly
mu_g. Hence the map has degree g, and
C(z^-m,phi(z))=C(z^g) by the degree comparison. Both ends
are missing: x has a pole at z=0 and phi has a pole at z=infinity.
Algebraically C[x,y] restricted to this curve has integral closure
C[xi,xi^-1]. For example xi^-1 is integral using x, and the highest
positive Laurent term in y then makes xi integral too.

G(z,0) is nonconstant: otherwise (8), a nonconstant curve in the actual
source, would be contracted by F. Let h0(z) be the polynomial normalization
parameter of its target image. Applying the derivative-divisibility proof
from section 2 to this specialization gives

    h0(z)=a z^n0+b,       1<=n0<=e.                       (9)

The central specialization is invariant under z->zeta z for zeta^g=1,
so g|n0. Consequently the induced map of curve normalizations is

    C*_xi -> A1_h0,       h0=a xi^(n0/g)+b.               (10)

This is an exact power-law restriction on one polynomial source curve and
its image. It does not identify that image with a component of the actual
nonproper locus. The specialized degree n0 need not equal the generic n
of (3), and its powers cannot be substituted into (4).

## 4. Polynomial-plane control with a positive jet at the same endpoint

The following small control illustrates the boundary of the result without
inventing a Keller counterexample. Set in the ORIGINAL polynomial plane

    P_c=x0^2 y0^2-y0,
    Q_c=x0+x0^2 P_c.                                     (11)

The pair is quasi-finite: for any (U,V), first solve

    U x0^2+x0-V=0,

which is never the zero polynomial in x0, then solve
x0^2 y0^2-y0-U=0, also never the zero polynomial in y0.
Generically the field degree is four.

Its Jacobian is

    J(P_c,Q_c)=(1-2x0^2 y0)(1+2x0 P_c),                  (12)

which is NOT constant. In the orientation-preserving global source
coordinates X=y0, Y=-x0, put

    X=z^-2,    Y=-z+z^3 w.                               (13)

This is a primitive positive jet m=2,e=1,phi=-z,c_2=0. The pulled-back
polynomials are

    P_c=-2w+z^2w^2,
    Q_c=z-z^3w+(z-z^3w)^2 P_c.

The divisor z=0 maps to Q_c=0 and is generically unramified. The source
curve x0^2 y0=1 has the retained germ w=0 at (z,w)=(0,0), with

    (x0,y0)=(z,z^-2),      (P_c,Q_c)=(0,z).

It escapes to a finite target node. The actual nonproper set is the union
U V=0: if U,V remain bounded away from zero, the two displayed equations
bound x0 away from zero and infinity and then bound y0; U=0 has an escape
with x0 tending to infinity, and V=0 has one with x0 tending to zero and
the large root of the quadratic in y0. These construct every point of
both axes as a limiting value, including their intersection.

Along the retained branch the Liouville residue is zero and (12) is -1.
Thus a primitive positive jet, the full polynomial source, a genuine
retained endpoint and local nonzero Jacobian along that branch coexist.
What fails is GLOBAL constant Jacobian and therefore the two global
Keller primitive identities. In particular, (7), (4) and (9) must NOT be
applied to this non-Keller pair merely by setting e=1 in (13).

Concurrent note156 supplies a different multi-boundary polynomial control.
Preserve its distinct equations and proposed audits rather than identifying
that degree-12 control with (11).

## 5. Multiple-boundary realization does not kill the positive tail by itself

There is a concrete algebraic gluing test on the root cover. Put t=1/z and
A(t)=t^M phi(1/t), a polynomial with only positive t exponents because
all exponents of phi are <M. Glue two affine planes by

    z=1/t,
    w=t^M y-A(t),             t!=0.                       (14)

This is an affine-line torsor over P1. The underlying line-bundle transition
is that of O(-M). Changing y by a polynomial in t and w by a polynomial in
z changes A by an element of

    t^M C[t]+C[t^-1].

The nontrivial gluing class is thus represented by the terms

    A(t) modulo [t^M C[t]+C[t^-1]],

namely those t^j with 1<=j<=M-1. They correspond exactly to the positive
coefficients c_r, 1<=r<=M-1, in phi. The residue equation c_m=0 removes
only the coefficient of t^e; it does not remove the other gluing classes.

This gives honest algebraic surfaces with such local boundary jets; their
fiberwise projective completions and resolutions have actual principal
divisors and intersection matrices. Therefore the existence of a consistent
multi-boundary intersection picture is not by itself the missing Keller
obstruction.

For m>1 the chart t is a root of the original x=t^m. The torsor is then a
model on the root cover, NOT a completion of the original A2 without
further descent. For m=1 its first affine chart is the original polynomial
plane, but (14) still supplies no pair of global target functions with
Jacobian one. No affineness assertion, finite target map, or realization
of every SG source condition is being smuggled into this control.

## 6. What each of the required attacks produced

**Polynomial-plane valuations.** Note02 computes the exact root extension,
primitive gcd condition, residue field and boundary quotient. Primitive
positive jets do occur as valuations; mere divisorial existence cannot
exclude them. The residual cyclic restriction g<e is an additional
Keller-polynomial consequence, not a valuation-existence condition.

**Same-point retained branch.** The auxiliary morphism of note02 reaches
every actual point q of E. Missing primes are disjoint and the only possible
surface singularity on each E is its specified cyclic quotient. One must
still pull back the ACTUAL retained ideal through this cover. Neither an
arbitrary polynomial factor nor the central curve (8) may replace it.
The retained curve can escape in the polynomial control (11), so endpoint
incidence alone is insufficient.

**Global polynomial realization.** Equations (4)--(5) and (9)--(10) use
polynomial target functions on the SAME root chart. They are restrictions
on field degree and on a genuine source curve. But n=1 is allowed, as are
positive jets with g=1. No contradiction has been derived on that class.

**Multiple boundaries.** The explicit gluing (14) demonstrates why a
principal-divisor/intersection consistency argument needs more than a
single allowed positive jet. On an actual Keller source, all missing and
pole divisors, retained ideals and target functions must still come from
one common model. No independent hypothetical boundary can be chosen to
improve an inequality.

**Jet depth.** Note01 proves the sharp family theorem and the finite degree
threshold. Endpoint-implies-growth remains unproved: on any actual Keller
pair Q is itself a bounded-degree solution at all depths. A lower bound
must contradict this using an additional endpoint restriction, not by
assuming no mate or by equating local order and polynomial degree.

## 7. The sharply specified survivor

The remaining generic data have all of the following features:

    M=m+e,  m>=1, e>=1;
    phi finite Laurent, supported below M;
    c_m=0 and at least one positive c_r is nonzero;
    gcd(m,e,support(phi))=1;
    g=gcd(m,support(phi)); if g>1 then g<e;
    n|gcd(e,N), gcd(n,m)=1;
    n|(r-m) for all supported r not divisible by m.

In addition, two elements of the intersection algebra (2) must have the
exact Jacobian -m z^(e-1), with nonconstant boundary restriction, and must
be realizable by the SAME original polynomial pair across all boundary
charts. The actual normalizer has the boundary structure of note02;
SG retained ideals, codifferent constraints, filling and discriminant
relations retain their exact original-source labels and scopes.

This is a smaller explicitly constrained class, not a finite list and not
a claimed decidable exhaustive search at fixed N. In particular m and the
negative exponents have not been bounded in terms of N.

**Next exact theorem target.** On this remaining positive-tail class, derive
an additional restriction on the simultaneous polynomial membership (2)
and the ACTUAL retained-prime pullback at q that excludes a Jacobian-one
pair. The n=1,g=1 class must be addressed; neither the root-group argument
nor the torsor class above excludes it. A theorem about all subalgebra
Jacobians, without using a particular same-source retained ideal or another
new global input, would still require a new proof and is not assumed here.

## 8. Evidence and handoff

All proofs in this note are author derivations. No fresh Luna review,
finite CAS run, or repository-wide gate is represented as completed.
Review Theorem 1's polynomial normalization, finite-group commutator and
degree divisibilities together, not only individual equations. Separately
check note02's normalizer/quotient argument before using its endpoint
classification. Theorem 1 is not a Galois-case proof of JC2.

Primary background for the cyclic valuation calculation is listed in
note02. Its geometric-basis prior-art warning applies here too. The
one-variable normalization argument has been spelled out so that the
polynomial-source assumptions are visible. Keep both new notes at
AUTHOR-PROOF until their exact source adapters pass independent review.
