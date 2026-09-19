# Source time-pole degree and a strict missing-sheet budget

19 September 2026. AUTHOR-PROOF; independent review pending.
Initial main inspected: 35d8af4add94d88c9981bcbfdefe9288bdb80b34.
No unrestricted JC2 proof, all-source degree collapse, or novelty claim is made.

CLAIM: the time differential gives the EXACT generic degree of every rational
mate, not just a search cutoff; the original plane then supplies a strict bound
on finite-end ramification. Give a complete positive-output consumer as well.
SOURCE: original polynomial P, its actual smooth geometrically integral generic
fiber, and its full normalized boundary. A special canonical chart is not used.
INPUTS: the generic-fiber/source constant-field interface already in R28/R30;
the pole-cutoff note supplies an optional way to compute the valuations. The
native-pencil cutoff is NOT needed for the curve or plane theorems below.
FIRST OPEN IMPLICATION: derive a violating budget, nonexactness, nonzero target
torsion, or degree one for EVERY remaining admissible source.
CONTROLS: coordinates, rational-only submersions, a nonexact submersion, and a
surjective etale punctured-curve map which is deliberately not a plane Keller pair.

## 1. The pole cutoff is an exact degree invariant on the exact locus

Let K=C(p), L=C(x,y), p=P. Assume the generic affine fiber X/K is smooth and
geometrically integral. Let Cbar/K be its smooth projective model and let

    delta=J(P,-), eta(delta)=1, eta=dy/P_x=-dx/P_y,
    E=sum_gamma max(-ord_gamma(eta)-1,0) [gamma],
    nu(P)=deg_K(E).

The source hypotheses/constant-field bridge must remain visible. For a
polynomial submersion eta is regular and nowhere zero on X: at each affine
point use the expression whose denominator is a unit. Thus every pole and
zero of eta is at the ACTUAL boundary Cbar minus X.

If a rational R in L satisfies delta R=1, then

    (R)_infinity = E,       [L:K(R)] = nu(P).          (1)

Indeed dR=eta. At a pole of R of order m>0, characteristic zero gives
ord(dR)=-m-1. At a point where R is regular, dR is regular. Hence the pole
divisors agree exactly. The degree of a nonconstant function on a smooth
projective curve is the degree of its pole divisor and equals its function-
field degree. This proves (1). In particular nu(P)>=1 if a rational time exists.
A simple pole of eta is impossible for dR, independently of this degree count.

This is NOT an exactness criterion in the other direction. A positive value
of nu(P) neither constructs R nor proves its existence. An arbitrary polynomial
Q is not to be substituted for R unless its full Jacobian identity is verified.
All rational times differ by K, and have the same pole divisor and degree.

For a polynomial mate with J(P,Q)=kappa!=0, use R=Q/kappa. Then

    [C(x,y):C(P,Q)] = nu(P).                           (2)

Thus the map degree is intrinsic to P whenever the mate exists. Normalized
finite-matrix solutions, rational integration, and source geometry must agree
on this number. It is not the total polynomial degree of Q.

## 2. The original plane forces surjectivity on the generic P fiber

A polynomial Keller map F=(P,Q):A2_C -> A2_C has finite fibers: its Jacobian
makes it etale, hence quasi-finite. Its image contains a Zariski-open set.
Its complement has no curve component, and therefore is finite.

Here is the elementary curve argument. If a dense open part of an irreducible
target curve D={h=0} were missing, h(P,Q) would be a nonconstant polynomial.
It is nonconstant because P,Q are algebraically independent. Its zero set
has an irreducible curve component C. Quasi-finiteness makes F(C) one-dimensional,
so its closure is D and its constructible image contains a dense open of D.
That contradicts the supposed missing dense open. This uses the original
polynomial plane and the constant-Jacobian identity, not just an etale map
between arbitrary affine curves.

Consequently, after passing to the geometric generic P fiber, the morphism

    Q: X_(Kbar) -> A1_(Kbar)                           (3)

is SURJECTIVE as well as etale. A missing geometric point would descend to a
closed point over a finite extension of K, whose closure in the target plane
is a curve dominating the P-line, contradicting the preceding paragraph.
The same conclusion follows by base-changing the open target subset obtained
by deleting the finite complement.

Surjective etale is NOT finite/proper; section 6 gives an explicit countercontrol.

## 3. Strict budget for finite-value ends

Work over Kbar to count geometric points, retaining every conjugate. Split the
boundary into B_pole and B_fin according to R=Q/kappa. At a finite-value end
beta with value a, put e_beta=ord_beta(R-a)>=1. Then

    ord_beta(eta)=e_beta-1.

For any given finite value a, the degree-nu map Cbar -> P1 has fiber degree nu.
At least one point above a is in X by (3), and it is unramified. Therefore

    sum_(beta in B_fin, R(beta)=a) e_beta <= nu-1.      (4)

In particular EVERY finite end satisfies e_beta<=nu-1. In contrast, a rational
time on a supplied affine curve gives only e_beta<=nu. The difference of one
comes from the actual plane source. Grouping by equal boundary values is
unchanged by adding a function of P to a rational primitive.

The following are source-only exclusion tests, requiring COMPLETE certified
boundary data, but not a solved mate equation:

* nu=0, or a simple pole of eta: no rational time;
* a boundary point with ord(eta)+1>nu: no rational time;
* a boundary point with ord(eta)+1>=nu and ord(eta)>=0:
  no polynomial Keller mate (equality can still allow a rational time).

The last test is applicable because, under the hypothetical polynomial mate,
that point is necessarily a finite-value end. It does not assume an uncomputed
boundary value, a canonical prefix, or a selected Q-degree.

Let g be the geometric genus and let b_p,b_f be the numbers of pole and finite
ends. Riemann-Hurwitz, with no affine ramification, gives

    sum_(B_fin)(e_beta-1)=nu+2g+b_p-2
                          <= b_f*(nu-2).              (5)

In particular nu=2 is impossible for a plane Keller mate: (4) makes every
finite end unramified, while the equality in (5) has positive right side
2g+b_p. This recovers a classical low-degree restriction; no novelty is claimed.
If B_fin is empty, (5) gives nu=1, g=0, b_p=1.

Do not replace (4) by a claim that finite ends cannot exist at all. For nu>=3,
(4)-(5) can be compatible. The remaining geometric coverage is real mathematics.

## 4. Adapter to actual projective source valuations

In the generic projective chart used in the pole-cutoff note, write

    f(sigma,X)=sigma^D*(P(X/sigma,1/sigma)-p), F=f_X,
    n_gamma=ord_gamma(sigma), d_gamma=ord_gamma(F),
    c_gamma=d_gamma-(D-2)*n_gamma.

For D>=2 choose the direction as in that note so every boundary point is in
this chart. Direct differentiation gives

    eta=-sigma^(D-3)*d sigma/F,
    ord_gamma(eta)=-c_gamma-1,
    nu(P)=sum_gamma [k(gamma):K]*max(c_gamma,0).         (6)

Under a mate, c>0 is a pole of time of order c; c=0 is an impossible simple
pole of eta; c<0 is a finite-time end of local degree -c. Thus

    c_gamma<0  ==>  -c_gamma < nu(P)                  (7)

is a necessary original-plane condition. A certified negative c with magnitude
at least the total positive weighted c-budget excludes polynomial mates of ALL
degrees. Strictly larger magnitude excludes rational times as well.

These valuations are along branches of f=P-p=0. They are NOT valuations along
the critical curve F=0, nor the aggregate resultant of P_x and P_y. Transport
from the primary-polar machinery must prove this source/branch identification.
Do not silently substitute the earlier I_primary value into (6).

Examples already parametrized in the repository: a coordinate y+x^D has
(n,d)=(D,(D-1)^2), hence c=1. The source x+x^m(y-x), m>=2, has pairs
(m,m^2-1),(1,0), hence c=m-1,-(m-1): nu=m-1 and (7) fails by equality.
This recovers its no-polynomial-mate conclusion without pretending that these
controls are new admissible minimal-counterexample sectors.

## 5. The degree-one positive branch has a complete inverse consumer

Suppose an exact polynomial mate has been reconstructed and the function-field
degree is one. The inverse coordinates are rational in U,V. They are in fact
polynomial, by the following argument.

Write x=A(P,Q)/D(P,Q) with coprime A,D in C[U,V]. If D is nonconstant, choose
an irreducible factor h of D. The nonconstant polynomial h(P,Q) has a curve
component C. The identity D(P,Q)*x=A(P,Q) forces F(C) into {h=A=0}, a finite
set because gcd(h,A)=1. This contradicts quasi-finiteness. Hence D is constant.
The same applies to y. Substitution gives x=X(P,Q), y=Y(P,Q); algebraic
independence then gives P(X,Y)=U and Q(X,Y)=V. Verify all four identities in
an implementation rather than reporting only one composition.

Every normalized polynomial mate of a fixed submersion P differs from another
by h(P), so its generated subalgebra and generic degree are unchanged. Once a
positive source-pencil output is available, a certified generic-fiber Groebner
basis over C(U,V) therefore has only two possible meaningful conclusions:

    dimension one: construct and check a polynomial inverse;
    dimension >one: the explicit P,Q plus that basis certify noninvertibility.

The latter would be an actual counterexample ONLY if the full constant nonzero
Jacobian and the ideal/basis/standard-monomial certificates all pass. A random
non-Keller map of degree >one is only a negative control. Rational times and
matrices alone cannot be reported as polynomial Keller counterexamples.

The generic-degree consumer is independent of the source-pencil cutoff; only
claiming that a negative finite pencil excludes ALL possible mates needs that
upstream proof. This separates final-pair certification from source-search scope.

## 6. A sharp limit: surjective etale curves do not force degree one

For any N>=3 let r(t)=t^N-N*t and

    X=A1 minus {t^(N-1)=1}.

The derivative N*(t^(N-1)-1) is a unit on X. Every critical point alpha has
r(alpha)=-(N-1)*alpha, and these values are distinct. At such a value the full
fiber has one double root alpha and N-2 other simple roots; none of the other
roots is critical. Thus r:X->A1 is SURJECTIVE and ETALE but not proper, of
geometric degree N. The boundary consists of one pole of order N and N-1
finite ends of local degree 2. All inequalities (4)-(5) hold.

Take N=6 as a control well beyond the elementary quadratic restriction. This
is an actual curve map, NOT a polynomial Keller map A2->A2 and NOT a model
known to be the full native generic fiber with its source time form. It shows
why abstract boundary arithmetic or surjective etaleness cannot replace the
missing two-dimensional source constraints.

There is also a positive-genus rational-time control: for n=b=2,d=1 in the
existing smooth P_(n,b) family, the generic field is z^2=1+p*y^4 and
eta=dy/(2*z*y^3)=d(-z/(4*y^2)). The two y=0 ends each have time-pole order 2,
so nu=4; the two y=infinity ends each have finite-time degree 4. Equality in
(7) excludes a polynomial mate although the rational primitive is explicit.
This control checks the distinction between the rational and plane bounds.

## 7. Research consequence and evidence limits

The next genuinely uniform target can be written in either equivalent form:

    every relevant noncoordinate source has I_P!=(1), OR
    on the polynomial-compatible locus, nu(P)=1.

This equivalence is a reformulation, NOT a solution. The budget (7) gives a
new source-data consumer, but no argument here makes it fail for every survivor.
Use exactness/target torsion when the budget passes. On positive instances use
the generic-degree/inverse consumer; do not leave them indefinitely unclassified.

The existing keller-fiber-degree-obstruction-20260909.md already explains why
absence of finite ends would solve the curve problem and why a degree-descent
argument cannot assume it. That boundary remains valid. What is added here is
the exact pole-divisor/map-degree bridge, the plane-specific strict grouped
budget, and an explicit positive-output certification contract.

Primary classical references inspected: Stacks Project, Lemma 53.12.2 (0C1D)
for Riemann-Hurwitz, and Section 53.3 (0CCM) for function/pole-divisor degree.
https://stacks.math.columbia.edu/tag/0C1D
https://stacks.math.columbia.edu/tag/0CCM
The plane quasi-surjectivity and rational-inverse denominator arguments are
written above; they are not imported from a current unreviewed JC claim.

Independent review and the full repository gate remain pending. At this first
proof checkpoint no new checker execution is claimed. The container cannot
resolve github.com; a full checkout is unavailable. Existing frozen records,
review statuses and proof-graph claims are unchanged.
