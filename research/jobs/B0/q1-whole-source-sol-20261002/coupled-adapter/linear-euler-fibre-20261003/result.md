# A complete retained-fibre bound for projection-linear Keller Euler lifts

3 October 2026. AUTHOR PROOF; INDEPENDENT MATHEMATICAL REVIEW NOT RUN.
Read base: e81725cb1d2657ffee18a23cdb36ce38a920056b.
Consumer: B0_NEW_GLOBAL_INPUT. Existing owner/package:
B0/q1-whole-source-sol-20261002/coupled-adapter.
No canonical graph, queue, or JC2 status is promoted.

## 0. Quantified gain and unchanged source

Keep one actual polynomial Keller pair P,Q in S=C[x,y], J(P,Q)=kappa!=0,
R=C[P,Q], K=Frac(R), L=Frac(S), mu=[L:K]. For positive integers alpha,beta,
use the normalized, actual polynomial lift

    E = alpha*P*D_P + beta*Q*D_Q = U partial_x + V partial_y,
    E(P)=alpha P, E(Q)=beta Q, div(E)=lambda=alpha+beta,
    Delta=alpha*beta != 0.

THEOREM A (complete fibre, arbitrary coefficient degrees). Suppose

    U=a(x)y+b(x), a!=0, gcd(a,b)=1.

There is an explicit squarefree polynomial H whose roots are in bijection
with ALL points of F^{-1}(0,0), not a chosen branch or a numerical model.
Writing G=monic gcd(a,a') and A0=a/G, it satisfies

    H divides H'+Delta*A0,
    #F^{-1}(0,0)=deg H <= deg rad(a)+1.                 (A)

A constant nonzero H means the fibre is empty and is permitted. If the
same target origin is already in a finite-etale open, then its complete
retained fibre has mu points and (A) is a bound on mu. No recentering is
silently made. For a noninverse source, the existing invariant-affine-line
inverse lemma supplies gcd(a,b)=1: a common root would be an invariant
vertical line of the same actual E.

APPLICATION B. In the full q=1, N=2 source

    d=rg, e=sg, g>=3, p>=2, gcd(r,s)=1, 1<r<s,
    Phi(T)=beta0*T^e+u*T^(2-d)+v*T^(1-d), u!=0,

let Aedge be the complete leading-y edge polynomial, deg Aedge=gp,
and k the number of its distinct roots. Then

    #F^{-1}(0,0) <= k+1 <= p+1                         (B)

for a noninverse source. This is a same-source, all-root, finite-fibre
UPPER bound, unlike the previously available visible-infinity lower bounds.
When this same origin has all mu sheets retained, g odd, v=0, and the
single-root edge are all excluded. The residual then has g even>=4,
v!=0, nonmonomial Aedge, and every edge multiplicity is a multiple of g/2.

APPLICATION C (additional, explicitly conditional). Combining B with the
UNREVIEWED coordinate-infinity degree identity from
edge-valuation-20261002/result.md gives, at that same full finite fibre,

    mu = D_edge + Delta_high,
    0 <= Delta_high <= 2-t <= 2,                     (C)

where t is the number of B_edge roots outside Aedge. Necessarily t<=2;
there are at most three high roots, and only four aggregate (t,h_high)
patterns survive. This does NOT prove that their remaining contributions
vanish. Application C is not promoted independently of its author premise.

Theorem A is independent of all q=1 gap/key/passport/coordinate-valuation
packets. Application B uses the reviewed q=1 gap and residue row, but
neither the new coordinate-valuation theorem nor passport sufficiency.
There is no N->N-1 descent and no unrestricted JC2 conclusion.

## 1. Every equilibrium uses both complete polynomial outputs

At a zero z of E, its two eigenidentities force P(z)=Q(z)=0. Conversely,
the definition of E gives E(z)=0 whenever P(z)=Q(z)=0. At such a point,
differentiating the eigenidentities gives

    DF(z) DE(z) = diag(alpha,beta) DF(z).

The actual DF is invertible, so every equilibrium has trace lambda and
determinant Delta, and is a simple isolated point. In particular the
zero set is finite; an algebraic curve of equilibria is impossible.
No surjectivity or existence of an equilibrium has been assumed.

Constant divergence and the assumed U give the full polynomial identity

    V=-(a'/2)y^2+(lambda-b')y+c(x), c in C[x].          (1)

All lower coefficients are retained.

## 2. Eliminate y and remove only compulsory denominator factors

On D(a), U=0 is the graph y=-b/a. Define

    R0 = a^2*c-a*(lambda-b')*b-(a'/2)*b^2,
    v0 = V(x,-b/a)=R0/a^2.                           (2)

R0 cannot vanish identically: otherwise the whole graph on D(a) would
consist of equilibria. Let xi be ANY root of a of multiplicity s>=1.
Coprimality gives b(xi)!=0. The three terms of R0 in (2) have orders
at least 2s, at least s, and exactly s-1, respectively. Consequently

    ord_xi R0=s-1.

Thus G=monic gcd(a,a') divides R0 and

    H=R0/G in C[x], gcd(H,a)=1,
    A0=a/G, deg A0=deg rad(a).                       (3)

There is no equilibrium over a root of a, because U=b(xi)!=0 there.
Every root of H therefore gives precisely one equilibrium on the graph,
and all equilibria arise this way. Removing G does not remove a source
point: its zeros are exactly the non-equilibrium denominator centres.
The raw eliminant R0 would overcount them, often with large multiplicity.

## 3. The common residue and the global degree bound

Along the graph U=0, direct differentiation gives

    det DE = -a*v0'
           = -R0'/a + 2a'*R0/a^2.                  (4)

At a root z of H, R0(z)=0 and the actual determinant is Delta, so

    R0'(z)=-Delta*a(z),
    H'(z)=-Delta*A0(z) != 0.                         (5)

H is therefore squarefree. Evaluating at every root proves

    H | H'+Delta*A0.                                (6)

For deg H>=deg A0+2 the right side is nonzero of degree deg H-1 and
cannot be divisible by H. This proves (A). If deg H=deg A0+1, the exact
stronger conclusion is H'=-Delta*A0, not merely an inequality.

Equivalently the rational differential (A0/H) dx has residue -1/Delta
at EVERY equilibrium and no poles at the deleted a-roots. Polynomial
partial fractions yield

    A0/H = Q0(x) - H'/(Delta*H), Q0 in C[x].          (7)

If its degree forced residue zero at infinity, the sum of the equal
nonzero finite residues would be zero, a contradiction. Equation (6)
proves this without choosing or numerically approximating any root.

This is a full-fibre counting mechanism. It cannot be replaced by a
leading edge whose roots have not been identified with actual equilibria.
A polynomial vector field of constant divergence alone does NOT have the
common determinant Delta and need not satisfy the bound.

## 4. Invariant lines and the target-centre guard

If a,b have a common root xi, U(xi,y)=0 for every y; the actual affine
line x=xi is invariant under E. The repository's invariant-line lemma
then proves F is an automorphism. Its proof restricts both polynomial
outputs to that actual line, obtains an affine injective component using
positive eigenvalue residues, and uses the one-line injectivity theorem.
This is an inherited inverse criterion, not a new coordinate selector.
Therefore a hypothetical noninverse source has gcd(a,b)=1.

For an arbitrary target origin write n0=#F^{-1}(0,0). It is NOT generally
mu. Set epsilon0=mu-n0>=0. One elementary justification of n0<=mu is
that the local inverse theorem supplies disjoint inverse branches near
each of the finitely many retained points, which persist at a nearby
generic target value with exactly mu preimages. Then A gives only

    mu <= deg rad(a)+1+epsilon0.                    (8)

To remove epsilon0 one must KNOW this same origin is in a finite-etale
open. The reviewed minimum-source entrance allows choosing such a centre
before defining the q=1 expansion. It does not preserve a previously
computed N under a later recentering. Subtracting a target constant can
introduce a Phi term with exponent zero and can change N to d or higher.
No argument here erases that extra term or performs such a recentering.

## 5. Apply the new bound to the complete N=2 source

In the reviewed q=1 coefficient carrier keep

    P=rho^d, Q=Phi(rho)-delta, deg_y rho=1,
    deg_y delta<=1-d, lc_y rho=w, w^g=Aedge.

The same exact calculation used in projectable-euler-20261002, but with
the additional u term retained, gives

    W=d*P*Q_y-e*Q*P_y
      =d*(2-d-e)*u*rho*rho_y
       +d*(1-d-e)*v*rho_y
       +de*rho^(d-1)*rho_y*delta-d*rho^d*delta_y.

Its actual polynomial y degree is EXACTLY one: the first term has
nonzero leading coefficient and all other terms have degree at most zero.
For the normalized Euler lift with alpha=d,beta=e,

    U=W/kappa=a(x)y+b(x),
    a=gamma*w^2, gamma=d*(2-d-e)*u/kappa !=0,
    a in C[x], deg a=2p.                            (9)

In particular rad(a) and rad(Aedge) have identical roots. Equation (B)
follows from Theorem A and the invariant-line criterion. No formal root
is declared to lie in L, and no coefficient curve replaces the source.
At a root of Aedge of multiplicity m_i, (9) gives the integral order

    ell_i=ord a=2*m_i/g.                            (10)

The source residue row provides B_edge in C[x] with

    B_edge'-(Aedge'/(g*Aedge))*B_edge=c0,
    c0=-kappa/d !=0, B_edge/w tends to v at infinity. (11)

Every Aedge root is a simple B_edge root, m_i!=g; hence ell_i!=2.
If v!=0, deg B_edge=p and B_edge is squarefree. If v=0, B_edge is
linear and (11) forces Aedge=(x-xi)^(gp). Thus k<=p in all cases.

## 6. Single-root exclusion at a full retained fibre

If Aedge has one root, then k=1 and B gives mu<=2 at a full retained
fibre. Neither degree one nor degree two permits a noninverse Keller pair.
Degree one uses the repository's terminal birational-Keller inverse lemma.
Here is a direct explanation of the degree-two exclusion, needing no
unproved stability of a finite normalizer.

A degree-two extension L/K in characteristic zero has the form K(sqrt h).
Factoring h in the UFD C[P,Q] and multiplying by a rational square gives
a nonconstant squarefree polynomial h0(P,Q) with sqrt(h0) in L. It cannot
be constant, since C is algebraically closed and the extension is nontrivial.
Its square root is integral over S and therefore lies in normal S=C[x,y].
But a Keller pullback of a squarefree target polynomial is squarefree.
To check the latter directly, each source divisor over a target curve
maps dominantly to that curve: contraction to a point would make both
P-P(z),Q-Q(z) divisible by its prime equation, forcing J to vanish there.
The generic target point is smooth, and invertibility of DF makes its
pullback divisor reduced. Distinct target components cannot share a
source divisor, again because their intersection is finite. Thus h0(P,Q)
is a nonconstant squarefree polynomial in S and cannot be a square.
Contradiction. This proves the degree-two exclusion.

If g is odd, (10) forces every m_i divisible by g. Write Aedge=w0^g
with w0 monic polynomial of degree p. From (11), f=B_edge/w0 is rational
and f'=c0/w0. At any root of w0 of multiplicity s, a simple pole of f'
is impossible; hence s>=2, and f has a pole of exact order s-1 there.
If w0 has k roots, deg f=p-k. At infinity,

    f=f(infinity)-c0/(p-1)*x^(1-p)+O(x^(-p)),

so its local degree is p-1. Therefore p-k>=p-1 and k=1. The same proof
applies whenever Aedge is a g-th power, including even g. Together with
the v=0 argument, every noninverse, full-centre N=2 source must satisfy

    g even >=4, v!=0, Aedge nonmonomial.             (12)

These exclusions retain the full-centre premise. Without it they prove
a bound on n0, not on mu.

## 7. Conditional complete infinity budget: at most two extra sheets

This section alone additionally consumes the unreviewed author theorem
edge-valuation-20261002/result.md. Its exact degree identity concerns
w_y=(-deg_y)|K, not ordinary total-degree infinity and not the finite
origin. Its identification with mu is the field-degree identity; no
individual place is transported between these three objects.

In the residual (12), the full precritical stabilizer is

    kcrit=gcd(d,e,2-d)=gcd(g,2)=2.

Let Llow be the number of Aedge roots with ell_i=1, Hhigh the number
with ell_i>=3, and t the number of B_edge roots outside Aedge. Then

    k=Llow+Hhigh=p-t, sum ell_i=2p,
    D_edge=sum_(ell_i>2)(ell_i-2)=2t+Llow.           (13)

The inherited polynomiality of w^kcrit and the degree identity are kept
at their own stated scopes. A direct row-only argument also gives

    D_edge>=p-1.                                   (14)

Indeed B_edge^2/w^2 is a rational function of x of degree D_edge;
(11) makes its value at infinity v^2 with nonzero local degree p-1,
since v!=0. Thus no converse passport theorem or root placement
assumption is required. Equations (13)-(14) imply Hhigh<=t+1.

At the same full finite fibre, the new upper bound and the conditional
coordinate-infinity identity give

    D_edge+Delta_high=mu<=p-t+1,
    Delta_high<=Hhigh+1-2t<=2-t.                    (15)

All contributions e_nu*f_nu are nonnegative integers. Consequently:

    t=0, Hhigh=1:  Delta_high<=2;
    t=1, Hhigh=1:  Delta_high=0;
    t=1, Hhigh=2:  Delta_high<=1;
    t=2, Hhigh=3:  Delta_high=0.

Every other (t,Hhigh) is impossible under these hypotheses. In particular
there are at most three high roots, and at most two extra coordinate-
infinity sheets, uniformly in p,r,s,g and every lower source coefficient.
In the zero-defect rows mu=D_edge is generally >1: this is NOT an inverse.
In the other rows the final one or two sheets have NOT been eliminated.

For an arbitrary centre the correct replacement for (15) is

    Delta_high<=Hhigh+1-2t+epsilon0<=2-t+epsilon0.

A target fibre with missing sheets is exactly the additional term; it
cannot be dropped by terminology or by importing another centre's data.

## 8. Failure of the proposed automatic induction; precise remaining task

The preceding conversation suggested an N->N-1 induction without giving
a transformation. No such step follows from these proofs. An actual
source/target automorphism or another justified noninverse-preserving
replacement must be exhibited, with a strictly decreasing measure.
General finite N is not a reason that such a replacement exists.

This packet replaces a compatible row count by a global, exact upper
bound on the complete retained fibre in the projection-linear case.
It also joins that finite-fibre bound to the complete infinity degree
identity with every missing-centre term explicit. That is its quantified
gain. It does not close q=1 N>=3, q>=2, the residual N=2 allocations, or
the opposite marked conductor inequality. A new theorem is still needed
to force the complete boundary defect to vanish or obtain the actual
marked global contradiction. JC2 is not proved by this packet.

## 9. Evidence and review

verify.py checks the universal divergence/eliminant/linearization identities,
20 genuine polynomial automorphisms, all repeated-root denominator factors
in bounded controls, wrong-sign and non-Keller mutations, and the four
conditional allocation patterns by an independent finite partition loop.
It retains a control showing why n0 cannot be replaced by mu.

These exact tests support the derivation; they are not a proof of the
unbounded mathematical claims and do not realize a noninverse source.
The author performed this reconstruction. No independent reviewer, remote
subagent, repository-wide gate, kernel check, or literature novelty is claimed.
