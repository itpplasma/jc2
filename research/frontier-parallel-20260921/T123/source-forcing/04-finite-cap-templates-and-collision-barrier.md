# Finite missing-cap templates and an all-degree collision barrier

21 September 2026. Independent T123 AUTHOR-PROOF; fresh review pending.
Refreshed main a1c2a40158a0b4adf3f5825d946ed4ca0516e280; intervening
uniform/template-repair and Fable files do not change the T123 inputs.
This is a simultaneous consumer of packet 02, not an independent review
of actual-gluing/02--05. All their actual-source, solid-cap, common-marking
and coprime whole-Seifert hypotheses remain explicit dependencies.

## 1. Scope and notation

The COMPLETE irreducible nonproper divisor has polynomial normalization
of coprime coordinate degrees 2<=p<q. Finite singularities are arbitrary.
Write s=p+q. The actual lifted whole exterior is connected, has trivial
regular-fibre monodromy, and has the actual caps of packet 02. Assume T3.
Let c>=1 be the number of missing caps, t the number of EXISTING genuine
exceptional fibres, and r the number of missing caps that ADD a cone.
Their added orders are a_j>1; the other c-r missing caps have a_j=1.
Retained caps are regular. The total generic missing degree is

    m=sum_missing e_j,  mu=d+m,  d>=1.

The earlier exact source/canonical identities are

    e_j*a_j=alpha_j*s-1,
    mu*s/(p*q)-m=2-c-sum_existing(1-1/A),                 (1)

and T3 forces genus zero, t+r<=2, and

    s=(product_existing A)(product_added a)
       * abs(2-c-sum_existing(1-1/A)-sum_missing 1/a).   (2)

Each existing A divides p or q. It need not be equal to either one.
The equations use actual meridian slopes; they are not obtained by
choosing abstract fillings whose determinant happens to be one.

## 2. All possibilities for the numerical cap type

Expanding (2) exhausts the six possibilities t+r<=2:

| Existing cones | Added cones | Exact equation |
| --- | --- | --- |
| A,B | none | s=2cAB-A-B |
| A | none | s=(2c-1)A-1 |
| A | B | s=abs(2(1-c)AB+B-A) |
| none | none | s=2(c-1) |
| none | B | s=abs((3-2c)B-1) |
| none | A,B | s=2(c-2)AB+A+B |

In the final row c>=2. If two genuine cones occur, their orders must
be coprime. Every added order a must be coprime to s, as follows directly
from e*a-alpha*s=-1. These conditions only REMOVE templates; they do not
supply covers or actual source realizations.

For the one-existing/one-added row, c=1 gives B=A+s, since A<=q<s.
For c>=2 it reads s=2(c-1)AB-B+A. The sign of B-A in this row matters.
For no existing cones and one added cone, c=1 gives B=s+1; for c>=2,
 s=(2c-3)B+1.

## 3. Uniform bounds and finite enumeration for each p,q

Every actual template satisfies

    c <= floor((s+2)/2),
    each added order a <= s+q.                            (3)

For c=1 both bounds are immediate from the preceding explicit cases.
For c>=2, the six rows respectively give the lower estimates
 s>=8c-4, s>=4c-3, s>=8c-8, s=2c-2,
 s>=4c-5, and s>=8c-12; here only A,B>=2 was used.
For s>=5 each estimate implies the first bound in (3).
The added-order bound follows because, apart from c=1, every row containing
an added order gives a<s. At c=1 the orders are s+1 or s+A<=s+q.

Thus for fixed p,q there are finitely many lists of existing cone orders,
missing-cap counts and added orders to check. This is a finite list of
NUMERICAL MISSING-CAP TYPES, not a classification of all marked covers.
The number d of retained boundary tori can still grow with mu, and the
finite polynomial source has not been reconstructed.

## 4. Each actual finite arm has a bounded length and one free integer

Fix one of its missing orders a. If a>1 let alpha_0 be the inverse of s
modulo a in {1,...,a-1}, and put e_0=(alpha_0*s-1)/a. If a=1, set
alpha_0=1, e_0=s-1. Then all positive integer solutions of its canonical
relation are precisely

    alpha=alpha_0+a*k,
    e=e_0+s*k,                  k>=0.                   (4)

The minimal negative-chain tail convention of actual-gluing/04 gives
beta*e=-1 modulo alpha and 0<=beta<alpha. Subtracting e*a=-1 modulo alpha,
and using gcd(e,alpha)=1, yields

    beta=a modulo alpha.                                (5)

If alpha=1 the tail is empty. Otherwise beta is positive and the tail is
the unique negative continued fraction alpha/beta with entries at least
two. A chain of length L with all entries at least two has its denominator
continuant at least L (the minimum is the all-two chain). Hence

    finite-tail length <= beta <= a <= s+q.              (6)

For a>1 and k>=1, alpha>a and beta=a, so the tail is explicitly

    [k+1, negative_CF(a/(a-alpha_0))].                    (7)

Only its first coefficient grows; its remaining suffix is fixed by a and
alpha_0. The k=0 tail is a separately determined finite exception. For
a=1 the k=0 tail is empty and k>=1 gives the one-vertex tail [k+1].
This strengthens the earlier regular-cap length-one statement to every
cap in the coprime whole-Seifert scope. It does not bound the length of an
arbitrary source infinity tree or of a general graph-manifold decomposition.

## 5. The sheet degree lies on an arithmetic progression

For a fixed template, set E_0=sum_j e_(0,j), K=sum_j k_j and

    mu_0=(p*q/s)*(E_0+2-c-sum_existing(1-1/A)).

Equation (1) now gives

    m=E_0+s*K,
    mu=mu_0+p*q*K,
    d=mu_0-E_0+(p*q-s)*K.                                (8)

If mu_0 is not an integer the entire template is impossible. Existing
cone cycle counts supply additional residue tests: for n=p and n=q,

    mu-sum_(existing A dividing n)(n/A)

must be a nonnegative multiple of n. Its residue is fixed by mu_0; no
increase of K repairs a failed congruence. Positivity of d and mu>1 must
also be checked. None of these passport conditions proves transitivity,
T1, the actual local retained paths or a source realization.

## 6. A uniform end-to-finite-geometry inequality

**Theorem.** Under the actual source and cap hypotheses in section 1,

    mu/m <= p*q/(p+q-1).                                 (9)

In particular every finite target point must have analytic branch count

    b_p <= p*q/(p+q-1).                                  (10)

Any point with more branches excludes this entire source record in every
covering degree, regardless of its branch singularity types or tangencies.

**Proof.** In (1) write C=2-c-sum_existing(1-1/A).
If C<=0, then mu/m<=p*q/s, strictly stronger than (9).
For C>0, t+r<=2 and c>=1 leave only the following cases.

If c=1,t=0, the no-added row is impossible (s would be zero). Hence the
single cap has a=s+1, and its canonical relation says
 e+1=(alpha-e)*s. Thus m=e>=s-1, and

    mu/m=(p*q/s)*(1+1/e)<=p*q/(s-1).

If c=1,t=1, the no-added row would require A=s+1, impossible because
A<=q<s. Thus a=A+s, and the canonical relation gives
 A*e+1=(alpha-e)*s. It follows that A*m>=s-1, while C=1/A.
The same inequality proves (9).
For c=1,t=2, C=-1+1/A+1/B<=0, so there is no additional positive case.
This exhausts (9). Finally packet 01's actual local capacity gives
 b_p*m+Delta_p+n_p=mu with nonnegative Delta_p,n_p, proving (10).

Since p*q/(p+q-1)<p, a point with p distinct analytic branches is always
excluded in this scope. More generally, for (p,q)=(3,7) or (4,5), every
point with at least three branches is excluded; for (5,7), at least four
branches are excluded. These examples illustrate the ALL-p,q inequality,
not its proof by finite testing. No claim of novelty over other geometric
sector exclusions is made.

## 7. Equality and an exact finite-degree reduction

If b=p*q/(s-1) happens to be an integer and a point has b branches, all
inequalities in section 6 must be equalities. Thus Delta_p=n_p=0 and
c=1, with either

    no existing cone: m=s-1, mu=p*q, a=s+1, alpha=s;

or

    one existing A: A divides s-1,
       m=(s-1)/A, mu=p*q/A, a=s+A, alpha=m+1.

No source point may be assumed to exist above that finite target point;
surjectivity at exceptional target points has not been proved here.

More generally, if a finite point has b branches and b*s>p*q, (8) and
mu>=b*m give a finite bound for each numerical template:

    0<=K <= floor((mu_0-b*E_0)/(b*s-p*q)).                (11)

A negative upper bound eliminates the template. With (3), this is a
finite covering-degree reduction for that FIXED p,q,b and the stated
actual-capping scope. When b*s<=p*q it is not an upper bound; no finite
universal search or degree bound is asserted.

## 8. Verification scope and remaining universal implication

The companion `check_cap_templates.py` checks the six equations against
the unreduced rational determinant, tail continuants against (4)--(7),
the finite bounds, and small numerical passport controls. The hand proofs
above are the all-degree statements. The checker cannot certify actual
caps, meridian marking, a finite branched cover, or a Keller source.

The current universal residual still includes irreducible curves with
fewer branches at every point, special/noncoprime infinity without the
whole-Seifert producer, and arbitrary reducible source gluing. Even in
this coprime class, (8) can leave unbounded K when the local branch count
is too small. No universal T1/T2/T3 exclusion or JC2 completion is claimed.

Proposed evidence IDs: T123_FINITE_CAP_TEMPLATES and
T123_COPRIME_COLLISION_BARRIER, AUTHOR-PROOF, review pending. The classical
continued-fraction facts can also be checked from the stated recurrence.
Source geometry and the previous actual-capping/transfer arguments require
their own fresh independent reviews; these author consumers do not promote
them. Central PLAN/graph status remains under coordinator control.
