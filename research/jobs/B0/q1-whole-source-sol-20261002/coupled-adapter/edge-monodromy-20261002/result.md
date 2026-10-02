# The complete q=1 edge row: three-point covers and an exact passport criterion

2 October 2026. AUTHOR SOURCE-ADAPTER; FRESH INDEPENDENT REVIEW PENDING.
Base: c697a39c4e84bc43cd6fc90cec815f9573d7513e.
Consumer: B0_NEW_GLOBAL_INPUT. Existing owner: B0/q1-whole-source-sol-20261002/coupled-adapter.
No canonical graph, queue, or inverse status is promoted.

## 0. Quantified gain and the unchanged source

Keep one actual polynomial Keller pair P,Q in S=C[x,y], J(P,Q)=kappa!=0,
R=C[P,Q], K=Frac(R), L=Frac(S). Use the reviewed q=1 source adapter,
d=rg, e=sg, p>=2, coprime 1<r<s. Its complete leading y edge and finite
BOTH-output residue give

    lc_y(P)=A(x)^r, lc_y(Q)=beta*A(x)^s, deg A=g*p, A monic,
    B'-(A'/(g*A))*B=c0, c0=-kappa/d != 0.                (0.1)

The counterexample application retains g>=3. The row theorems below are
valid for every integer g>=1. Write E=B/c0, so

    g*A*E'-A'*E=g*A.                                    (0.2)

No residue function is asserted to belong to K. No coefficient curve is
substituted for the original plane, and no cover degree is identified with
mu=[L:K]. We classify the COMPLETE polynomial row (0.2), not a finite jet.
The source-to-row construction is inherited, not claimed as new.

Before this packet, the available root bound used h_A=gcd(g,positive root
multiplicities of A). After: the full divisor gcd gives a stronger necessary
bound; the exact SAME bound is sufficient for a multiplicity passport to
occur in (0.2). Moreover fixed p,g leave only finitely many normalized edge
rows, all algebraic, described by finite monodromy triples. None of this
asserts that a row solution extends to the two polynomial Keller outputs.

## 1. The inherited root classification, with off-A roots retained

Every polynomial solution has deg E=1 or p. Degree one gives precisely

    A=(x-alpha)^(g*p), E=(x-alpha)/(1-p).                (1.1)

In the degree-p case E is squarefree. List ALL p roots alpha_i of E, and put

    m_i=ord_(alpha_i) A >= 0, sum_i m_i=g*p, m_i != g.

This list includes m_i=0 at every root of E outside A. Conversely (0.2)
forces no other A roots. At these points

    (1-m_i/g)*E'(alpha_i)=1.                            (1.2)

For completeness, division of (0.2) by g*A shows that an A root must be
an E root. The constant right side forces a simple E zero there and (1.2).
At an E root outside A it gives E'=1, again a simple zero. If deg E>1,
comparison at infinity forces deg E=p; a constant E is impossible. The
linear case integrates A'/A and gives (1.1). These are the previously
reviewed facts, including the distinction between roots of A and of E.

## 2. A three-point cover of the entire edge

Assume deg E=p and let eta=lc(E)!=0. Define the ACTUAL rational function
on the coefficient projective line

    F=E^g/(eta^g*A) in C(x), F(infinity)=1.             (2.1)

Equation (0.2) gives exactly

    F'/F=g/E.                                         (2.2)

At alpha_i its signed divisor order is v_i=g-m_i, never zero. Thus its
zero orders are the positive v_i (each at most g), its pole orders are
-v_i for v_i<0, and there are no other finite zeros or poles. In particular

    D=deg F=sum_(m_i>g)(m_i-g)=sum_(m_i<g)(g-m_i)>0.    (2.3)

At any other finite point (2.2) makes F' nonzero. At source infinity,

    F=1-g/(eta*(p-1))*x^(1-p)+O(x^(-p)).                (2.4)

Consequently infinity has local degree p-1 over the value 1; all its other
preimages are simple, and there are exactly D-p+1 of those. This includes
p=2: the distinguished infinity point is then UNRAMIFIED, not a critical
point. There may be fewer than three actual branch values.

Thus F is a connected genus-zero Belyi map (unramified outside 0,1,infinity)
with complete ramification partitions

    above 0:        (g-m_i : m_i<g),
    above infinity: (m_i-g : m_i>g),
    above 1:        (p-1, 1 repeated D-p+1 times).       (2.5)

No infinity point or off-A root is omitted. As a check, the total
ramification is (D-n_zero)+(D-n_pole)+(p-2)=2D-2, since
n_zero+n_pole=p. This is a consistency identity, not a contradiction.

## 3. The sharp full-divisor gcd bound

Define

    delta=gcd(|g-m_1|,...,|g-m_p|).                    (3.1)

It is NOT generally h_A and need not divide g. Every divisor order of F
is divisible by delta. Factoring its zeros and poles on P1 constructs a
rational H with F=H^delta and H(infinity)=1. (Choose the root of the
constant so that this normalization holds.) In characteristic zero the
power map is unramified at 1, so (2.4) gives local degree p-1 for H too.
Its degree D/delta cannot be less than this local degree. Therefore

    D/delta >= p-1.                                   (3.2)

This elementary necessity uses the WHOLE rational divisor; it does not
require Belyi arithmetic or the existence theorem imported below.
Furthermore h_A=gcd(g,delta). If E has any root outside A, its entry m_i=0
makes delta divide g, so delta=h_A. The strengthening is material when
ALL p roots belong to A and delta is larger than gcd(g,delta).

For example g=3,p=4 and multiplicities (1,1,5,5) satisfy the prior
conditions m_i!=g, sum m_i=12 and D/h_A=4>=3. But delta=2 and
D/delta=2<3, so NO polynomial row exists with those multiplicities.

Uniform exclusion: for any n>=2 and integers 1<=t<g, the p=2n profile
with n entries g-t and n entries g+t is impossible. Here D=n*t,
delta=t, and D/delta=n<2n-1. For t>gcd(g,t) many such profiles pass the
older bound. This is an unbounded source-edge exclusion, not a fixed search.

## 4. Exact converse: this closes multiplicity-passport feasibility for the row

THEOREM. Fix integers p>=2,g>=1 and a list of p nonnegative integers m_i
with m_i!=g and sum m_i=g*p. Positions of the p distinct roots are NOT
prespecified. Define D and delta by (2.3),(3.1). There exist distinct
complex alpha_i and polynomials A,E satisfying (0.2), with A monic of
degree g*p, E squarefree of degree p, and ord_(alpha_i) A=m_i, IF AND
ONLY IF (3.2) holds.

Necessity is Section 3. For sufficiency, form partitions of D

    alpha=(g-m_i : m_i<g), beta=(m_i-g : m_i>g).

They have p parts in total and common part-gcd delta. Apply the classical
Davenport-Zannier existence theorem in exactly this scope: monic coprime
complex polynomials U,V with these respective root multiplicities and

    deg U=deg V=D, deg(U-V)=D-p+1                       (4.1)

exist if p<=D/delta+1. This is Pakovich-Zvonkin, arXiv:1306.4141v1,
Theorems 2.24 and 3.1 (printed pp.10-11), via weighted plane trees.
This imported theorem concerns one-variable polynomials only, NOT a Keller
source. Its exact adapter is the partitions above. No new literature
priority is claimed. Read depth and the independent classical reference
are recorded in sources.md.

Set W=U'*V-U*V'. If u_i is a root of U of order a_i and v_j a root of V
of order b_j, then W has those roots with orders a_i-1 and b_j-1.
Their total is 2D-p. Writing U=V+(U-V) and using (4.1) gives deg W=2D-p:
the leading coefficient is nonzero because (D-p+1)-D=1-p!=0. Therefore
these are ALL roots of W. Put

    F=U/V, E=g*U*V/W=g*F/F',
    A=prod_i(x-u_i)^(g-a_i) * prod_j(x-v_j)^(g+b_j).  (4.2)

All exponents in A are nonnegative: a_i=g-m_i<=g. E is a polynomial
of degree p with simple roots exactly the roots of U and V, and A is
monic of degree g*p. If C is the monic product of these p linear factors,
then E is a nonzero scalar times C and

    A'/(g*A)=C'/C-(F'/F)/g.

Substitution of E=g*F/F' proves (0.2). It recovers precisely the prescribed
multiplicities, including every zero entry. This proves the converse.
The leading-coefficient normalization recovers (2.1) from (4.2), since
both sides have the same logarithmic derivative and value 1 at infinity.

This is an EXACT criterion for the polynomial residue row. It is not a
sufficiency theorem for a Keller pair, for a common-Phi source, or for
any missing-prime allocation. Even feasible multiplicities cannot be
placed at arbitrary preassigned positions.

## 5. Fixed-degree continuous edge moduli disappear after lawful normalization

In this section deg E=p. The linear case (1.1) contributes one further
affine class; the numerical bound (5.1) concerns degree-p rows only.

The ramification lists in (2.5) are passports, not full monodromy. Distinct
covers can have the same passport. Full data consist of a transitive triple

    sigma_0*sigma_1*sigma_infinity=1 in S_D,

up to simultaneous conjugation, together with the distinguished point
above 1 which is source infinity. The classical covering correspondence
[S1, propositions 1.2 and 1.4] determines the cover up to source Mobius
isomorphism. Fixing that distinguished point reduces these to affine maps.
Marking two distinct roots of E and sending them to 0 and 1 removes the
remaining affine freedom. The marking is essential also for p=2.

For fixed p,g there are only finitely many possibilities. Indeed D>=p-1,
and if H is the number of high roots, D<=g*p-g*H<=g*(p-1). For fixed D
there are at most (D!)^2 labeled triples, at most D choices of the point
above 1, and at most p*(p-1) ordered root markings. Hence a crude finite
upper bound for the number of normalized rows is

    sum_(D=p-1)^(g*(p-1)) D*p*(p-1)*(D!)^2.           (5.1)

Reconstruction (4.2) proves that a marked normalized F determines A,E;
there is no continuous choice of a new edge coefficient left over.

In fact normalized A,E have algebraic-number coefficients. One may use
the marked Belyi correspondence, or the following explicit descent argument.
Consider monic A of degree g*p and E of degree p as coefficient variables,
impose the polynomial identity (0.2), E(0)=E(1)=0, and invert lc(E) and
Disc(E). These are finitely many equations and inequations over Q. Their
complex solution set is finite by (5.1). Its reduced coordinate algebra
is therefore zero-dimensional and finite over Q, so every coefficient
at each complex point is algebraic. This avoids confusing a field of
moduli with a particular unmarked source coordinate.

This normalization is legal for the ORIGINAL source. For x_old=s*x+t,
s!=0, take

    P_new=s^(-d*p)*P(s*x+t,y),
    Q_new=s^(d*p-1)*Q(s*x+t,y).                       (5.2)

These affine-source and diagonal-target automorphisms preserve kappa,
noninverse behavior, field degree and the closed rectangles. They give

    A_new=s^(-g*p)*A(s*x+t), E_new=s^(-1)*E(s*x+t),
    F_new=F(s*x+t).

The finite source-residue formula for B transforms by the same factor s^(-1),
so this is the actual source-derived E, not a freely chosen row solution.
Thus two actual edge roots may be normalized without an illegal rational
source substitution. Actual source/target markings are transported by
these isomorphisms; no numerical conductor bound is inferred.

The conclusion fixes only the EDGE row. Lower coefficients of P,Q,
p,g themselves and the missing-boundary equations are still unrestricted.
It is false to infer that the complete Keller source has finite moduli
or that every coefficient of both outputs is algebraic from this argument.

## 6. Relation to the actual critical stabilizer and the unresolved degree sum

Continue in the degree-p case (nonzero critical limit). Let k be the FULL
precritical stabilizer in the reviewed source adapter.
Then k divides g and A^(k/g) is polynomial. Define

    F_k=E^k/(eta^k*A^(k/g)); F=F_k^(g/k).

This is an identity of rational functions on the coefficient line. The
full divisor gcd of F_k is delta*k/g (an integer), and deg F_k=k*D/g.
Its reduced power has degree D/delta and infinity local degree p-1.
The distinction between k, delta, h_A and the minimal cyclic edge degree
is preserved; none of them is the source map degree mu.

If one additionally uses the UNREVIEWED coordinate-valuation theorem in
edge-valuation-20261002/result.md, its visible degree is k*D/g and
mu=k*D/g+Delta_high. The present packet proves neither Delta_high=0 nor
k*D/g=1. It makes no unconditional promotion of that earlier author claim.
The ordinary-target valuation and finite-target conductor are different
objects. Belyi monodromy of F is not the mu-sheet monodromy of (P,Q).

## 7. Uniform controls and the exact limit of the classification

For every g>=3,p>=2 and integer 1<=t<g, set

    A=x^(g+(p-1)*t)*(x^(p-1)-1)^(g-t),
    B=x^p-x, c0=(p-1)*t/g, E=B/c0.

Direct differentiation gives (0.2), and the full rational map is

    F=(1-x^(-(p-1)))^t.

Its degree is t*(p-1), divisor gcd t, and (3.2) is sharp. At the other
extreme A=x^(g*p), E=(x^p-x)/(p-1) gives the same expression with t=g
and D=g*(p-1). Both include every off-A root of E when present. Thus
these classifications leave infinitely many degree families; there is
no implied bound on p,g or the original output degrees.

Moreover EVERY row has a rational full-J realization:

    P_0=A^r*y^(r*g),
    Q_0=beta*A^s*y^(s*g)+c0*E*y^(1-r*g)/A^r,
    J(P_0,Q_0)=-r*g*c0.

It lives on D(A*y), not on the entire plane: Q_0 has a genuine y pole.
For the fixed polynomial P_0, J(P_0,T) is divisible by y^(r*g-1) for
EVERY polynomial T. No such T is a Keller mate. This identifies exactly
why solving the edge row or its full three-point monodromy does not
construct a polynomial Keller source. Changing the lower P,Q rows is
an additional problem, not covered by the edge correspondence.

The remaining universal task is to use both whole polynomial outputs
to forbid every surviving edge extension or force the complete boundary
defect to vanish. No such implication is proved here. The q>=2 mixed
family, q=1 high-root contributions, marked conductor allocation and
unrestricted JC2 remain open. The progress is a finished classification
of the first-row multiplicity problem and finite normalized edge data,
not another purported inverse theorem.

## 8. Evidence boundary

The verifier checks symbolic identities, the converse on exact examples,
source transport, and a separate permutation-cover oracle for all degrees
D<=7. It includes valid row controls, invalid gcd profiles, and mutations
that drop off-A roots or infer arbitrary root placement. Its finite runs
are supporting checks, not proofs of the unbounded claims above or of
any actual source existence. Independent mathematical review and the
repository-wide gate have NOT been run. Shared status files are unchanged.
