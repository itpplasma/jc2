# Exact polynomial cost in the mixed-sign cofactor tower

2026-10-07. AUTHOR CANDIDATE. Independent reconstruction is required.
No inverse or novelty claim is made. The current target-infinity source-gap
packet supplies the elementary mixed-sign equality obstruction used below.

## Question, first gap and scope

The old obstruction is exact: weights (p,-q), p>q>0 coprime, give infinitely
many weight-(p-q) monomials XY(X^qY^p)^j. Merely adjoining ordinary degree
supplies no contradiction. The new input is the actual polynomial Keller
Euler field's cofactor equation, whose highest ordinary degree fixes j.

FIRST UNPROVED IMPLICATION: extend the rational cofactor-row construction
and its pole removal to mixed weights with POSITIVE sum p-q and positive
Hamiltonian degree. The finite-dimensional positive-weight classification
is not assumed. Section 2 reconstructs the changed completion and pole test.

Keep one literal noninvertible Keller source P,Q in C[X,Y], J(P,Q)=kappa!=0,
mu>1, and an actual target-infinity prime W. Suppose the chosen genuine source
frame is mixed: v(X)=-M<0<v(Y)=a. Write g=gcd(M,a), p=M/g, q=a/g.
The source volume and equality obstruction give M-a>=2e+1, so p>q>0.
Both outputs have actual pole e. This frame may depend on W; no simultaneous
adaptation is claimed.

The conclusion restricts the actual primitive common weighted top h of P,Q.
Write Z=X^qY^p and, after constant rescaling,

    h=X^uY^v phi(Z), u,v>=0, phi(0)!=0, k=deg phi>=1,
    D=wt(h)=pu-qv>0,
    A=u+qk, B=v+pk.                                    (H)

A,B are the exponents of h's highest ORDINARY-degree monomial. They need not
be the exponents of either complete output's ordinary top; lower weighted
parts can have larger ordinary degree and are retained.

The candidate restriction is

    u!=v, B>A, j=(B-A)/D in Z_(>0),
    number of distinct roots of phi <= j,
    deg h=A+B=D*((p+q)j+2)/(p-q).                       (T)

The associated weight-(p-q) polynomial cofactor is T0=XY R(Z), with
exact deg R=j. R has only simple nonzero roots; every root of phi
is among them, and its multiplicity l satisfies (p-q)l!=D.
For a fixed actual h the infinite tower is therefore cut to an exact degree;
no degree bound uniform over all hypothetical maps is asserted.

BEFORE: the mixed top was left unrestricted by the positive-weight theorem.
AFTER: profiles with equal axis factors u=v, B<=A, nonintegral (B-A)/D,
or too many distinct zero-weight binomial factors are excluded on the actual
source. The examples in section 4 show these exclusions are nonempty and the
surviving set is nonempty. A further ordinary-degree consequence for BOTH
outputs is

    e <= (M-a)*min(deg P,deg Q)/((p+q)j+2).             (D)

This does not force arbitrary degrees to be bounded or prove JC2.

Nearest failure: weighted-pole-descent section 7's infinite cofactor space;
polar-second-grading-screen's undefined quotient operation and lost relations.
Here the operation acts on C[X,Y], the formal computation only derives an
identity, and the second cost is FORCED by that identity. No polar quotient
or LND is introduced. The norm/Chau global budget is not used in this proof.

## 1. The actual source produces h and a nonzero cofactor row

Both actual output poles are e. Their weighted tops have positive weights
W0,V0 with g W0>=e, g V0>=e. Since M-a>2e, their sum cannot equal p-q with
nonzero leading Jacobian: if W0+V0=p-q, both individual weights are strictly
between 0 and p, so neither top contains a constant or linear monomial.
Their gradients at the source origin vanish, contradicting a constant bracket.
A sum less than p-q cannot produce the constant Jacobian at all. Thus

    W0+V0>p-q=L0.

Their top bracket vanishes and weighted Euler gives primitive common
h with P_top=c1 h^b, Q_top=c2 h^c, b,c>=1, D>0, s=b+c,
sD=W0+V0>L0. This homogeneous-kernel argument uses D!=0, not positivity
of individual coordinate weights.

The zero-weight residue Z is a nonzero constant: otherwise the leading
source volume has order a-M-1, contradicting -2e-1. If both top evaluations
were nonzero, both tops would have physical weight e, contradicting the
previous strict sum. Therefore some Z-c0, c0!=0, divides h. The homogeneous
polynomial factorization (H) follows by factoring the minimal X,Y exponents;
all remaining monomials differ by positive powers of Z, and phi has no zero
root. In particular k>=1.

Use the exact polynomial Euler field with alpha=b, beta=2c, lambda=b+2c:
E(P)=alpha P, E(Q)=beta Q, div E=lambda, E=H_K+lambda X partial_X.
Its actual integrated Hamiltonian has nonzero top scalar times h^s.
Rescale h by a constant s-th root so that K_top=h^s; this changes neither
factor multiplicities nor the listed integer data. Section 2 gives

    H_h(T0)=C0 h,
    C0=(alpha-lambda b D/L0)/s!=0.                      (1)

Indeed lambda>s and sD>L0 imply lambda D>L0. All four Euler-field entries
and both eigenfunctions remain polynomials in this SAME source.

## 2. Mixed completion and pole removal, with new hypotheses visible

Choose integers r,t with pr-qt=1 and set V=X^rY^t. The monomial change
(Z,V) is birational on the torus: its exponent determinant is -1. Hence
C(X,Y)=C(Z,V), with wt(Z)=0, wt(V)=1. Expand rational functions in the
well-defined degree completion C(Z)((V^-1)). Every actual polynomial has a
finite highest weight. No finite-dimensional weight space is required.

For rational homogeneous U of weight N with H_h(U)=0, weighted Euler and
D!=0 imply dU/U=(N/D) dh/h. The gcd-one factor multiplicities of h force
D to divide N, including N<0, and U=constant*h^(N/D).
This prevents new arbitrary coefficient functions of Z in a kernel row.

The formal root K^(1/s) has leading term h. All lower terms are rational
homogeneous functions with poles only on h, obtained by the binomial series.
For the actual eigenfunction P with top c1 h^b, subtract kernel powers of
that root down to the first forced weight bD-(sD-L0). There are finitely
many integer rows above that weight, since sD-L0>0. The exact eigenfunction
identity at the forced row gives a rational U of weight L0, poles only on h,

    s H_h(U)=alpha h-lambda b Xh_X.

Set T0=U+lambda*b*q*XY/(s L0). Weighted Euler
p Xh_X-q Yh_Y=D h gives precisely (1). The sign of this correction records
the negative Y-weight. No claim that a formal root is a polynomial coordinate
or that an operation extends to the normalizer is made.

Every irreducible homogeneous factor f of h is X, Y, or Z-c0. On its generic
smooth locus H_f is a nonzero multiple gamma of the weighted Euler field
pX partial_X-qY partial_Y. This remains true for weight-zero factors Z-c0.
If h=f^l h1 and T0=f^-m T1 has a pole m>0, then the first bracket term is

    f^(l-m-1)(l h1 H_f(T1)+m T1 H_f(h1)).

Its coefficient on f is gamma h1 T1*(l L0+m D), nonzero because L0,D>0.
Its order l-m-1 cannot equal the order l of C0 h. Thus there are no poles
on h, and there were no other poles; T0 is an actual polynomial of weight L0.
This rechecks the sign that positivity of both coordinate weights formerly
ensured. L0<=0 or D<=0 is outside the stated lemma.

## 3. The equation forces a finite second degree

All polynomial weight-L0 monomials have exponents (1+qj,1+pj), j>=0,
so T0=XY R(Z) for a nonzero polynomial R. Direct differentiation of (H)
and (1) gives the EXACT ordinary-polynomial equation

    (v-u) phi R + L0 Z phi' R - D Z phi R'=C0 phi.        (2)

At Z=0 it says (v-u)R(0)=C0, because phi(0)!=0. Thus u!=v and R(0)!=0.
At a nonzero root c0 of phi of multiplicity l, R must vanish; otherwise
L0 Z phi' R has order l-1 and cannot cancel. If R has multiplicity m there,
the first possible left order is l+m-1. C0 phi has exact order l, so m=1
(and its leading coefficient L0*l-D cannot vanish). Hence the distinct
roots of phi are simple roots of R. At a root of R outside phi,
equation (2) gives -D Z R'=C0, so that root too is simple. R(0)!=0
already excludes zero roots.

In particular j=deg R>=1. Let k=deg phi. The left side of (2) has potential
degree k+j, while the right has degree k. Its leading coefficient forces

    (v-u)+L0 k-D j=0.

But B-A=(v-u)+(p-q)k and D=pA-qB. Therefore

    B-A=D j>0,
    A=D(1+qj)/L0, B=D(1+pj)/L0,
    A+B=D*((p+q)j+2)/L0.

This proves (T), with the distinct-root count from the preceding local test.
Since deg P>=b deg h and deg Q>=c deg h, while e<=g bD,g cD,
substitution gives (D). Weighted lower parts with large ordinary degrees
only make those inequalities weaker; none are dropped.

## 4. Hostile controls and provenance

At weights (2,-1), h=X(Z-1) is impossible: D=2, B-A=0 would give j=0,
but R must have a root. h=X(Z-1)^2 gives the nonintegral j=1/2. The profile
h=XY(Z-1)^2 has integral j=2 but fails u!=v. All are legitimate weighted
polynomials with the zero-weight binomial factor; the NEW nonzero cofactor
row excludes them, not the grading alone.

Surviving exact cofactor models include

- (p,q)=(2,1), h=X(Z-1)^3, R=Z-1, C0=1, j=1;
- (p,q)=(2,1), h=X(Z-1)^5, R=(Z-1)(3-2Z), C0=3, j=2;
- (p,q)=(4,1), h=X(Z-1)^3, R=(Z-1)(5-4Z), C0=5, j=2.

These are abstract row controls, NOT Keller pairs or counterexamples. They
show that the mixed cofactor condition itself does not supply a contradiction.
The checker also solves the complete bounded-degree row systems for the
rejected models: their degree bound is derived from (2), not a search cutoff.

The original cofactor mechanism is in the project's independently reviewed
October 1 weighted-descent proof. This packet changes its completion and
checks the signs for positive-sum mixed weights, then uses the actual target
infinity producer. The second-degree accounting is a concrete version of the
OpenAI family-049 compatibility/intersection lesson; no family-049 theorem
or locally nilpotent derivation is imported. Released proof summaries suggested
retaining the exact identity until its second-degree defect is visible.

The remaining mixed profiles satisfy (2), possibly with j>1 and strict
cancellations of the actual outputs. No source automorphism reducing every
such profile, global incompatibility, polynomial inverse or JC2 proof follows.
