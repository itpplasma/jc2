# q=1 endpoint lemma and the finite-prefix falsifier

2 October 2026. Public capsule
B0/whole-source-completion-sol-20261002/q1-fullpair-endpoint;
consumer B0_NEW_GLOBAL_INPUT. Exact conditional endpoint lemma and scoped
no-go; NO NEW FULLPAIR EXCLUSION. Independent review pending; controller
owns promotion. No children, shared-state edits, commits, pushes, hosts,
clusters, finite degree scans, root-classification repeat, or key consumer.

## Frozen source and accepted input

Base `a85f42fba21617d29fa86724766b9cb65f26665a`; full staged plus unstaged
`git diff --binary HEAD` SHA-256:
`e5de5a6a42819fb57ba2a667b210a5913abbb87c391ff2d64f28d3eb3c8050c1`.
Exact patch and read-input copies are preserved in manifest
`/var/folders/l3/rxm2y4_d3gq1p8kqg20nlz340000gn/T/jc2-q1-finite-recurrence-freeze-2xocs3we/freeze.json`.
Untracked mathematical inputs read in q1-whole-source-sol-20261002/
coupled-adapter:

- sol-source-adapter.md:
  `6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4`.
- sol-source-audit.md:
  `d8014f429b44ec7b6b3e8d570d5c90f05b775355b357a570ad83dfa5557e3152`.

Tracked mathematical contract SHA-256:
`9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`;
lead-synthesis rules SHA-256:
`d827ebef2317620b937739ed55c33dd7573f15cc5bfe5bbe30dd6bf713f685f2`.
Read public status and both the adapter and new endpoint job capsules,
then the B0 architecture. No literature assertion is imported.

Use ONE actual closed q=1 RNS Keller pair, corners (rgp,rg),(sgp,sg),
p>=2,g>=3,coprime 1<r<s,d=rg,e=sg,J(P,Q)=kappa!=0. Its complete top-y
coefficients are A^r,beta A^s, deg A=gp. The accepted adapter supplies
rho=P^(1/d), Phi with cutoff 1-d and critical constant b_infinity, and

    delta=Phi(rho)-Q=X^(dp-1)Y^(d-1)(S0(X)+XY G(X,Y)),
    X=1/x,Y=1/y, rho=M f^(1/d), M=x^p y,
    f=P/M^d in 1+X C[X,Y], S0(0)=-kappa/[d(p-1)].

The complete pure-X boundary S0, all roots, proper-power cases and minimal
cyclic degree are retained. None is replaced by a generic g-sheet label.

## 1. Reference recurrence and actual finite endpoint

Write ORIGINAL polynomial coefficients P=sum_0^d p_i y^i and
Q=sum_0^e q_j y^j, with p_d=A^r. These q_j are not rho coefficients.
Define, with i=d+j-l and only 0<=i<d,

    R_j=sum_(l>j)(l p_i' q_l-i p_i q_l').

Comparing the coefficient of y^(d+j-1) in the original Jacobian gives

    d A^r q_j'-j(A^r)'q_j=R_j,             j=e,...,0.   (REC)

The exact remaining endpoint is the d-1 bottom coefficients

    sum_(i+l=k+1)(l p_i' q_l-i p_i q_l')
       =kappa*[k=0],                     k=0,...,d-2.  (END)

For a GIVEN finite polynomial Q, (REC)+(END) is equivalent to the complete
Jacobian identity. This is only a uniform rewrite; it supplies no new
incompatibility beyond that identity. In particular mate existence alone
cannot yield a contradiction for the actual source.

Nevertheless polynomial coefficients impose useful explicit forcing tests
at ALL roots of A, including repeated roots:

    A^r/rad(A) divides R_j for j>=1; A^r divides R_0.

Indeed at a root of multiplicity m both left terms of (REC) have order
at least rm-1; for j=0 only the first remains, with order at least rm.
The bottom row p_0' q_1-p_1 q_0'=kappa also makes each of
(p_0',p_1), (q_0',q_1), (p_1,q_1), (p_0',q_0') a unit ideal in C[x].
These conditions involve unrestricted LOWER original coefficients; they
are not an additional bound on A alone.

## 2. Exact conditional tail-closure lemma

LEMMA. Extend the coefficient stream downwards, bounded above by e, using

    d A^r q_j'-j(A^r)'q_j=R_j-kappa*[j=1-d].

If EVERY coefficient q_j of this ENTIRE stream belongs to C[x], and
q_-1=...=q_(1-d)=0, then all subsequent negative coefficients vanish.

Proof. At j=-d the sole possible nonnegative forcing term has i=l=0,
so it is zero. At j<-d all forcing terms involve previously vanishing
negative coefficients. A homogeneous polynomial coefficient at j<0 would
satisfy q_j'/q_j=(j/g)A'/A. At any root of A of multiplicity m, its order
would be jm/g<0, impossible for a polynomial. Induction proves the claim.

The ENTIRE polynomial-coefficient hypothesis is essential, not a condition
proved by checking finitely many slots. In the minimal edge field
C(x,a), a^g=A, degree n=g/gcd(g,{all root multiplicities}), homogeneous
modes are constant times a^j. Rational modes occur only when n divides j,
and their negative powers have finite poles. The mode a^-d=A^-r is always
rational, regardless of proper powers or n; character arguments cannot
remove it. First critical rho exponent 1-d is not an original q_j index.

## 3. Exact finite-prefix falsifier, preserving the accepted gap

Starting from ANY actual source in the assigned scope, choose lambda!=0
and set Q_lambda=Q+lambda/P. Exactly,

    J(P,Q_lambda)=kappa, Q_lambda-Q=lambda rho^-d.

The change is below cutoff 1-d. It leaves the entire finite Phi, B_edge,
b_infinity, S0, every edge root, and minimal cyclic degree unchanged. Since
P^-1=X^dp Y^d/f, the discrepancy still has the SAME permitted double gap:

    delta_lambda=delta-lambda/P,
    G_lambda=G-lambda/f.

Its ORIGINAL negative-y tail starts precisely at j=-d, with coefficient
lambda A^-r. Every preceding d-1 negative slot vanishes. Q_lambda is
rational, not polynomial: modulo P its numerator PQ+lambda is nonzero.
This is not an actual polynomial Keller source or counterexample. It
refutes ONLY the transfer from accepted finite Phi, critical residue,
repaired gap and finitely many preceding tail slots to full polynomiality.

For any prescribed longer finite prefix, Q+lambda/P^N has its first new
original tail slot at -Nd and also preserves those same adapter data.
Thus no finite-prefix length alone repairs this falsifier. Actual original
polynomiality excludes all these rational mutations; the gap does not.

## 4. Exact residual

The endpoint lemma removes an infinite tail obligation ONLY under complete
polynomial x-coefficients. The exact mutations show why that hypothesis
cannot be inferred from the accepted adapter or finitely many tail slots.
The displayed divisibilities and boundary unit are necessary original
source constraints, but no source-uniform contradiction follows here.
First missing producer: an incompatibility or inequality using unrestricted
lower coefficients in the COMPLETE finite endpoint, beyond the Jacobian
rewrite. No marked conductor allocation, lawful key replacement, properness,
or inverse is supplied. Key algebra and complete facets remain with their
assigned descent and pencil leads.
