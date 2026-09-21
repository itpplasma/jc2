# Defect dispersal and concentrated intrinsic singularities

21 September 2026. Independent T123 author work; fresh independent review pending.
Initial source c4565b2222be2486f30a5726c993738ad85802a1; refreshed source
ee755739f388b2ec4a06905c99c599ea7e12d896. The intervening C203--213 work
concerns separate quintic/septic source arguments and does not change the
T123 inputs below. This packet does not re-prove those sectors.

## Contract and dependencies

Work with the ACTUAL finite-normalization/open-source setup of
`../higher-singularities/01-local-branch-budget.md`, whose blob is
530f68f71cbaf8902cebf24e28e4a7d382caebce. The normal finite map is
pi:Y->A2 of degree mu, X=Y\M is smooth etale, and the FULL SNC deleted
boundary has connected rational-homology-sphere boundary. Each complete
target component D_i has affine normalization A1. Actual plane Keller
sources supply the boundary hypothesis; alternatively the connected-core
T1/T2 argument in higher-singularities/02 supplies it at its stated scope.

C/126 independently reviews only sections 1--3 of the first packet
(boundary separation and local branch support). Its review must NOT be
misreported as covering all later Euler consumers. We rederive the short
counting step here. All new conclusions are AUTHOR-PROOF.

For a component put m_i=mu-d_i, its missing generic sheet degree. At a
finite target point p write b_(i,p) for the number of analytic branches of
D_i there, and n_p for the number of actual X-points over p. Let S be a
finite set containing the singular points. Define Delta_p as below.
No ordinary singularity, coprime coordinate degree, product complement,
constant-infinity deformation, or Seifert filling hypothesis is used.

## 1. Exact local and global inputs

On each local monodromy orbit over a missing y, C/126 leaves one missing
analytic source branch, lying over a single target branch. Every other
branch retains the whole orbit. If r_y counts retained sheets over the
one distinguished target branch, summing local retained tests gives

    Delta_p = sum_i b_(i,p)*d_i - (b_p-1)*mu - n_p
            = sum_(missing y over p) r_y >= 0.

Here b_p=sum_i b_(i,p), and r_y can be positive at an intrinsically singular
branch. Therefore, with A_p=mu-sum_i b_(i,p)*m_i,

    n_p + Delta_p = A_p.                                      (1)

If all analytic branches at p are smooth, kill the meridians of all but
the distinguished branch on each missing orbit. The residual local group
is Z; its transitive action is one cycle, with no retained fixed sheet.
Thus Delta_p=0. Arbitrary tangencies among smooth branches remain allowed.

Normalization of the target and stratified Euler characteristic give

    chi(X)=mu-sum_i m_i-sum_p Delta_p.                        (2)

Indeed chi(D)=k-sum_p(b_p-1), while
chi(D_i^o)=1-sum_p b_(i,p); inserting these and n_p into the source
Euler formula cancels to (2). Thus T2, chi(X)=1, prescribes

    Dtot := sum_p Delta_p = mu-1-sum_i m_i.                   (3)

All degrees here are actual sheet/residue degrees, not polynomial degrees.

## 2. Exact elimination of the unknown defect allocation

Let T subset S contain every point with an intrinsically singular analytic
branch. Set Delta_p=0 outside T. Keeping ONLY (1)--(3) and nonnegativity,
an integer allocation of Delta_p and n_p exists if and only if

    Dtot >= 0,
    A_p >= 0 for every p in S,
    Dtot <= sum_(p in T) A_p.                                (4)

Necessity follows by summing 0<=Delta_p<=A_p. Conversely, order T and
successively put Delta_p=min(A_p, remaining Dtot). The last inequality
ensures that the remaining amount reaches zero. Set n_p=A_p-Delta_p;
all entries are nonnegative integers and satisfy (1)--(3). For T empty,
(4) says precisely Dtot=0, together with the local capacities.

This is equivalence for the NUMERICAL relaxation only. An allocation is
not a local representation, a global cover, an etale source, or a T3
certificate. The retained-group and geometric conditions are not erased.
The advantage is that an infeasibility result from (4) needs no search over
ADE/Puiseux corrections or monodromy degree-by-degree.

Writing s=|T|, the final inequality is equivalently

    (s-1)*mu >= sum_i (sum_(p in T)b_(i,p)-1)*m_i - 1.      (5)

The empty-set case is still handled by (4). The sum counts analytic
branches, never their intersection multiplicities or Milnor numbers.

## 3. Collision concentration theorem (arbitrary intrinsic types)

**Theorem.** Let the COMPLETE D be irreducible with normalization A1.
Assume there is a point p with at least two analytic branches and that
every intrinsically singular finite analytic branch of D is at p.
Under the actual source/boundary hypotheses above and chi(X)=1, no
nontrivial Keller source of degree mu>1 exists.

The point p may combine arbitrary Puiseux types, including several
singular branches and arbitrary contacts. Elsewhere D can have any number
of contacts among smooth branches. No restriction is imposed on its
coordinate-degree gcd or link at infinity.

**Proof.** Write m=mu-d. There must be divisorial ramification somewhere
over D: otherwise purity for the normal finite Y over the regular A2
makes pi finite etale everywhere, and a connected finite etale cover of
complex A2 has degree one. Every ramified prime is missing because X is
etale. Its contribution e*f is at least two. Hence m>=2.

All Delta_q with q!=p vanish by section 1. Equations (1) and (3) imply

    n_p=mu-b_p*m-(mu-1-m)=1-(b_p-1)*m.

For b_p>=2 and m>=2 this is negative, contradicting that n_p counts
actual source points. This proves the theorem. The argument does not
assume that every missing prime is ramified; it only needs one ramified
prime somewhere over the complete irreducible D.

## 4. Dispersal forced in every surviving irreducible case

Without the concentration hypothesis, the same computation gives

    sum_(q!=p) Delta_q >= (b_p-1)*m-1                     (6)

at every multiple-branch point p. In particular every such point forces
a positive defect at ANOTHER intrinsically singular point when mu>1.
The singularity at p cannot pay its own right-hand side.

For s=|T|>=2, (5) specializes to

    (s-1)*mu >= (sum_(p in T)b_p-1)*m-1.                  (7)

Do not sum (6) as if its left-hand supports were disjoint. Formula (7)
counts each Delta_q exactly s-1 times. If every p in T has b_p>=2,
this gives (s-1)*mu >= (2s-1)*m-1. This constrains but does not exclude
all values of mu; no universal degree bound is asserted.

## 5. Reducible consequence without a product-group hypothesis

For a reducible complete D, if all intrinsic singularities lie at p, (1)
and (3) give

    n_p = 1 - sum_i (b_(i,p)-1)*m_i.                      (8)

Thus sum_i(b_(i,p)-1)*m_i>=2 excludes the source. If every component
passes through p, these summands are nonnegative, and a ramified
component with two branches at p is sufficient. This conclusion is
conditional on that particular component being ramified: m_i>=2 must
NOT be assumed separately for every component. If a component misses p,
its b_(i,p)=0 term is negative and must be retained in (8).

This is a source-action consequence in the nongraph reducible direction,
not a proof of marked products, kernel triviality, or deformation invariance.

## 6. Sharp numerical boundary and unresolved endpoint

The irreducible assignment mu=5, m=2, with one smooth two-branch collision
and one separate intrinsically singular unibranch point, has

    Delta_collision=0, n_collision=1,
    Delta_singular=2, n_singular=1.

It satisfies (1)--(4). This is the earlier local/numerical control, not a
source counterexample. Moving the singular defect to the two-branch point
would fail by the theorem. For two intrinsic two-branch points, mu=6,m=2,
Delta_1=1,Delta_2=2 gives n_1=1,n_2=0 and is numerically feasible.
Consequently concentration is essential, and neither (4) nor (7) proves
universal T1/T2/T3 incompatibility.

The universal source-forcing endpoint remains OPEN. A sufficient endpoint
would still be Lambda>=mu for every actual mu>1 source record, or a T3
obstruction on all equality cases Lambda=mu-1. This packet genuinely
excludes the concentration class but does not claim that all sources
belong to it.

## Provenance and integration

Classical purity and simple connectivity are exactly the imports already
used in higher-singularities/03. New arithmetic and source consumers are
derived here; novelty remains unresolved. No independent review, Lean,
repository-wide gate, or computational execution is claimed by this file.

Proposed evidence IDs for coordinator integration:
T123_DEFECT_ALLOCATION_ELIMINATION and T123_CONCENTRATED_INTRINSIC_EXCLUSION,
both AUTHOR-PROOF, review pending; dependencies are the actual C/126 branch
separation, exact stratified source Euler, and (for the exclusion) purity.
The inspected graph r35 and PLAN correctly keep universal source forcing
OPEN. No closed C-sector is reopened and no authoritative status is promoted.
