# Independent review of complete q=1 terminal facet and root discriminator

VERDICT: PASS, within the exact facet/root scope below.
FIRST BAD BRIDGE: none within this scope.
No promotion, inverse, or ordinary-target place-existence verdict is given.

## Frozen review scope

Reviewed author inputs are immutable snapshots, not a moving worktree:

- `sol-complete-facet.md`, SHA256
  `64c6bb112d288871e755e1180c2f0ad05096c60efe672131f15060067d8ba755`.
- `sol-root-discriminator.md`, SHA256
  `8ce5ed24675e0060d11b59652fd642338395527979775ec1d554de550e302eca`.

Exact review base: `71ee03fef92c6170a1cfb046ac8cf2dbf0798586`.
Full staged+unstaged tracked patch is empty, SHA256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Snapshot copies and exact input manifest:
`/var/folders/l3/rxm2y4_d3gq1p8kqg20nlz340000gn/T/jc2-facet-review-_znmcbjk/freeze.json`.

Read mathematical contract and proof-audit skill; ran authoritative public
job command. The accepted source adapter is a named input, not re-promoted:
`sol-source-adapter.md` SHA256
`6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4`,
its audit SHA256
`d8014f429b44ec7b6b3e8d570d5c90f05b775355b357a570ad83dfa5557e3152`.
The separate all-key algebra and full-boundary selector still need their
own integration verdicts. Their read snapshots have SHA256
`e533670769ed076c573a493fff9342b4d0c271b11b2d52dd26244ce399009947`
and `405506d1a2b35358d5ec01e9cf69970e67305bd810ea455d1bd9c2645ed53872`.
This review reconstructs only their finite monic construction and support
needed for this facet; it does not certify their whole initial algebra,
field/index computation, or exhaustive ordinary-target selector.

All statements below concern ONE actual constant-J polynomial source with
the admitted common root and discrepancy. No separate edge controls are
substituted for its P,Q or B_edge. Denote B_edge by E, full characteristic
stabilizer H, minimal edge degree m, and critical constant c=b_infinity.

## Independent polynomial construction and y-degree reconstruction

The characteristic chain starts with h0=d,h1=g,nu1=e,n1=r.
At a later gcd drop, nu=S_previous+j, n=h_previous/h_new, j>=1-d.
The preceding conductor C_previous=S_previous-d+h_previous is at least
2h_previous; therefore nu>=C_previous-h_previous+1>h_previous and
n nu>C_previous. This multiple of h_previous belongs to the preceding
semigroup. The digit sums consequently give its Apéry set modulo d,
whose maximum is S. Its conductor is S-d+h. Normalization omits1, so
the conductor is at least2h. This closes the induction, proves T>=H>0,
and preserves all resonant support terms rather than deleting them.

For each truncated Phi, invariance makes its distinct conjugate norm
monic in Q with coefficients in C[P,P^-1]. Expanding in earlier monic
keys is a finite triangular change of basis: their digit Q-degrees are
exactly0,...,q_new-1. No coefficient denominator other than powers of P
is introduced. Delete negative P powers in THIS basis, not raw Q powers.
The result is a monic polynomial in the independent targets P,Q.

Every normalized rho power has unit1+X*formal. A lower scalar exponent
has positive X and nonnegative Y gap. The admitted discrepancy satisfies

    delta/rho^j in X^(p(d+j)-1)Y^(d+j-1) C[[X,Y]], j>=1-d.

Its X gap is positive and its Y gap may be ZERO at the critical slot.
Each scalar key consequently has finite support deg_y<=nu, after the
inductive deletion: a deleted digit term has scalar exponent at most
S_previous-d<nu_new. The matching factor of the terminal norm is -delta;
all other factors have the preceding strict X comparison. It has support

    Z = nonzero scalar*xy*M^B*(1+X*formal), deg_y Z<=B+1.

A deleted terminal digit term P^-a product G_i^b_i, a>=1, has y-degree
at most sum b_i nu_i-ad<=S_final-d=B. This follows also in C(x)((1/y))
from deg_y P=d; it does not assert P^-a polynomial. The final retained
Z IS polynomial, and its top coefficient y^(B+1) is unchanged by all
such deletions. Thus finite-root evaluation is legitimate before any
formal carrier is evaluated at a finite x value.

## Independent complete facet reconstruction

Let S_+ be the sum of highest differing exponents over the distinct
nonidentity cosets mu_d/mu_H and T=S_+-d. If c=0, final stabilizer H
and B=T. The one critical factor has top-y coefficient E/a^d;
all other factors contribute a^S_+. Thus

    L=[y^(B+1)]Z = gamma E a^T.

If c!=0, final stabilizer1. Each higher coset occurs H times, while ALL
H critical factors contribute (E-c eta a)/a^d, eta in mu_H. Therefore

    B+1=H(T+1),
    L=gamma a^(HT)(E^H-c^H a^H).

There is no replacement H=m. Since m divides H and T and a^m=A0,
these are polynomials in x. The H-factor norm splits into ALL H/m blocks
E^m-zeta c^m A0, zeta^(H/m)=1. No tied phase is absent.
The infinity expansion E-ca~-c0*x/(p-1), c0=-kappa/d, has nonzero
coefficient. It proves deg L=pB+1 even in the tied case.

For c=0 this expansion forces E to be linear. Every A root is a simple
E root, so A=(x-alpha)^(gp), a=(x-alpha)^p, m=1. The facet is gamma
(x-alpha)^(pB+1). The c!=0 H-factor formula must not be used here.

## Independent finite-root and count reconstruction

At an A-root of multiplicity k_alpha!=g, ord E=1 and
ord a=k_alpha/g. If c!=0 the two norm terms have distinct orders H and
Hk_alpha/g, so mixed cancellation at this order is impossible. Hence

    ord_alpha L = (Hk_alpha/g)T+min(H,Hk_alpha/g).

The c=0 formula gives (k_alpha/g)T+1. Both are integers under the
explicit divisibility conditions. The gcd with A^r has each exponent
the minimum of this value and r k_alpha; the resultant vanishes.
Outside-A facet roots must still be retained, although this gcd misses them.

For a root away from A, differentiate its active block R_zeta using the
actual row E'-(A0'/(mA0))E=c0. At R_zeta=0,

    R_zeta'=m c0 E^(m-1)!=0.

Distinct blocks have no common root away from A. All such roots are
simple. Write k0=k_alpha/h_A, l=H/m, and M=sum_(k0>m)(k0-m).
Since sum k0=mp, the common A-root order in every block is mp-M.
The distinguished block has degree (m-1)p+1, by the infinity expansion;
every other block has degree mp. Thus its outside-A count is M-p+1,
each other block's count is M, and the full count is lM-p+1.
These count distinct polynomial roots, not extensions or branches of the
ordinary-target valuation. Remove0 exactly when A(0)!=0 and R(0)=0;
at most one simple outside-A root is removed.

Every A-root is a facet root. Thus absence of all C* roots forces A=x^gp.
Then m=1,M=p-1. For c=0 the facet is monomial. For c!=0 there are
(H-1)(p-1) outside-A roots, all nonzero; their absence is equivalent to
H=1. This proves exactly the discriminator's iff, with its stated scope.
The algebraic weaker-row example satisfies its differential equation
and norm factorization; its cyclic-cover RH count also gives precisely
2genus-2=2p-5-gcd(3,2p+1). It is explicitly not an actual Keller source.

## Full mixed rows and first unresolved transfer

Putting P_hat=t^d P(alpha+u,t^-1), Q_hat=t^e Q(alpha+u,t^-1) and using
d/dy=-t^2 d/dt proves the exact identity

    t J(P_hat,Q_hat)-e Q_hat P_hat_u+d P_hat Q_hat_u
      =-kappa t^(d+e-1).

For every positive rational weight pair, initial monomial minima use ALL
finite coefficients. A common nonzero first cancellation root exists
exactly when the two initials have nonunit gcd in C[z,z^-1]. Saturating
away z=0 gives the same resultant test. This is only a first-step test;
Puiseux refinement and the same source determinant remain required.
At outside-A facet roots P,Q top rows are units, so their first gcd is
not a justified exclusion. Lower rows of the actual terminal key also
remain; none is replaced by its corner monomial.

At a simple outside-A facet root, the implicit-function theorem does give
a unique branch of the curve Z=0 at t=0. This is a terminal-key CURVE
branch, with P,Q leading poles d,e. It does not impose all scalar key
values or identify an ordinary-target valuation extension.

The first UNSUPPORTED downstream bridge would identify these polynomial
facet roots/key-curve branches with the complete ordinary-target place
ledger, assign ramification/residue degrees, or bound the total marked ef.
Neither frozen author file makes that bridge. All nonzero A-roots, every
outside-A phase root, x-zero centers, and their lower-row cancellations
remain in the unresolved same-source boundary problem. No genus-zero,
strict-Y, H=m, existence, saturation cutoff, or inverse hypothesis was
silently supplied. Separate upstream key-algebra/selector review remains
an integration dependency, not a theorem promotion by this review.
