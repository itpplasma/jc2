# Finite branch capacity forces a single cap and a bounded degree parameter

21 September 2026. Independent T123 AUTHOR-PROOF, pending fresh review.
Source: actual-gluing/07--08 and higher-singularities/01--03. Their actual
source/minimal-cap premises remain explicit unreviewed dependencies. This
is a new JOINT finite-source and actual-end consequence, not a claim that
all topological exterior covers extend to Keller sources.

## Statement

Supply the exact complete irreducible coprime source category of /05--07:
normalization degrees 2<=p<q, gcd(p,q)=1, actual source Euler one, full
source-boundary S3, N=1, and the marked minimal solid caps with
 e_j*a_j=alpha_j*(p+q)-1. Put L=p+q and R=p*q-L.
No condition on finite analytic singularity type or tangency order is added.
For a finite point z of the target divisor let b=b_z count its ANALYTIC
branches. Let n_z>=0 be its actual source fibre count and Delta_z>=0 the
local retained/missing defect from higher-singularities/01.

Then every such point satisfies

    b*(p+q-1)<=p*q.                                     (B)

There is also a sharper finite-parameter conclusion whenever b*L>p*q.
There must be exactly ONE missing prime/cap, and either no existing cone
(A=1 by convention) or exactly one existing cone of order A dividing p or q.
The missing cap is nonregular, and for an integer r>=1,

    a=L+A,
    mu=(p*q/A)*r,
    e=(L*r-1)/A,
    alpha=((L+A)*r-1)/A,
    d=(R*r+1)/A,
    L*r=1 (mod A),
    1<=r<=floor(b/(b*L-p*q)),                           (P)
    A*(n_z+Delta_z)=b-r*(b*L-p*q).                      (D)

Thus an actual sufficiently high branch-count point bounds the remaining
source-degree parameter. This is stronger than the cap-order-only result
of /07 and directly addresses /08's unbounded-degree alternative.

All these statements are necessary consequences under the specified
actual-source/cap hypotheses. They do not cover special-infinity m'>1,
reducible nongraph exteriors, or a point count below the strict threshold.

## 1. Capacity in the original finite source

Write m=mu-d=sum_j e_j. For the COMPLETE irreducible divisor the local
branch-budget identity is exactly

    mu=n_z+Delta_z+b*m.                                  (1)

In particular b*m<=mu. It counts analytic branches, not intersection
multiplicity, and includes collisions involving singular branches. Its
source-boundary separation proof is higher-singularities/01; /03 states
the local capacity consequence with all missing labels retained.

This is the ingredient absent from a bare exterior-cover filling. For
example /08's family has p=3,q=4, mu=10+12k, m=6+7k. A two-branch point
would give mu-2m=-2-2k<0, so NONE of those exterior covers can extend to
an actual source in this category with a finite multiple-branch point.
This does not assert that they extend over a unibranch target either.

## 2. Positive capacity forces exactly one missing cap

Let t be the number of existing cones, c the number of missing caps, and
put

    C=2-t-c+sum_i 1/A_i.

The covered-base Euler identity from /07 gives

    d=mu*(1-L/(p*q))+C,
    m=mu*L/(p*q)-C.                                     (2)

If b*L>p*q, substitution into b*m<=mu yields

    mu*(b*L-p*q)<=b*p*q*C.                              (3)

The left side is positive. Hence C>0. The S3 filling has at most two
total genuine cones; in particular t<=2, while c>=1 and every A_i>=2.

For c>=2, C<=0 in all three possibilities t=0,1,2. For t=2,c>=1,
C<=-1+1/A_1+1/A_2<=0. Therefore C>0 forces c=1 and t=0 or 1.

The only cap cannot be regular. If t=0 with one regular cap, /07's
six-case equation would give L=0. If t=1 with existing order A and one
regular cap, it would give L=A-1, impossible because A divides p or q
and A<L. Thus there is one nonregular cap. The positive-difference rows
of /07 yield a=L+1 for t=0 and a=L+A for t=1.

Set A=1 in the first case. In both cases the signed filling determinant
is POSITIVE and its order factor is A*a. Consequently transfer gives

    mu/(p*q)=alpha/a+1/(A*a).                           (4)

No alternate filling sign is silently selected: it was forced by the
actual six-case equation once c=1 and C>0 were established.

## 3. Solve the one-cap equations completely

Combining a=L+A with e*a=alpha*L-1 gives

    A*e+1=L*(alpha-e).

Set r=alpha-e. It is a positive integer, since the left side is positive.
Solving and inserting into (4) gives every formula in (P):

    e=(L*r-1)/A, alpha=((L+A)*r-1)/A,
    mu=p*q*r/A, d=mu-e=(R*r+1)/A.

The integer condition is exactly L*r=1 modulo A; mu is automatically
integral because A divides pq. The case A=1 is included.
Equation (1) now reads

    A*(n_z+Delta_z)=b-r*(b*L-p*q).

Nonnegativity proves the bound on r, including the exact remainder (D).
If a consumer has independent positive lower bounds on n_z or Delta_z,
it can use them in (D), rather than discarding these two nonnegative terms.

## 4. Branch-count theorem and equality case

Suppose (B) failed. Then b*L-p*q>b>0. Section 2 applies, but (D) is
negative for every r>=1, a contradiction. This proves (B) without a
singularity census, a degree cutoff, or a braid-group classification.

At equality b*(L-1)=p*q, equation (D) becomes

    A*(n_z+Delta_z)=b*(1-r).

Hence r=1 and n_z=Delta_z=0. The point is entirely missing from the
affine source, and the numerical end record has

    mu=p*q/A, e=(L-1)/A, alpha=1+(L-1)/A.

This equality alternative is not excluded here. In particular one cannot
assume surjectivity of an arbitrary Keller map to dismiss n_z=0.

Some precise consequences:

* A point with p analytic branches is impossible, since
  p*(p+q-1)>pq for p>1. The same holds for any larger b.
* If p=2, every finite point is unibranch, since 2q/(q+1)<2. This is a
  geometric consequence, not an invocation here of a separate unibranch
  plane-curve classification theorem.
* For (p,q)=(3,4) and b=2, the one-cap list has r=1 and A=1,2,3;
  thus mu is 12,6,4 respectively and n_z=Delta_z=0. It is not a claim
  that any of those numerical records is realized; the other lane already
  supplies stronger exclusions for its reviewed complete families.
* For (p,q)=(3,5) and b=2, r<=2. The arithmetic possibilities are
  (A,r,mu)=(1,1,15),(1,2,30),(3,2,10),(5,2,6), subject to all the
  remaining actual target-cycle, source, peripheral and end conditions.

## Boundary of this proof

The condition b*L>pq is essential for (P). If b*L<=pq, inequality (3)
does not force C>0, and multiple missing caps or growing parameters are
not excluded. Intrinsically singular UNIBRANCH points never reach the
threshold for the present p,q. They remain in the finite-defect/source
forcing problem. Mixed singularities in reducible divisors require their
separate multi-component local capacity and multi-piece end data.

Do not replace the actual source S3 filling by the mere existence of an
abstract filling of the same exterior. Packets 02,04,05 supply the intended
source marking and remain the main independent-review gate. This packet
uses no false all-singularities=B_n statement, no product complement
conjecture, and no generic deformation of special infinity.

Proposed author evidence: T123_FINITE_BRANCH_CAP_FORCING. Dependencies are
T123 global transfer/six patterns and the higher-singularity local capacity,
with their actual source assumptions. Consumer: geometric source exclusion
or exact bounded remaining degrees at a named high-branch point. The
universal T1/T2/T3 parent remains OPEN. The companion checker compares the
uncancelled capacity with (D), rejects every forbidden branch count, and
checks the listed small-degree arithmetic cases. It is not an independent
review of these source-theoretic premises.
