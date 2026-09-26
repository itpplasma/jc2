# A finite beta-support bound from all conjugate infinity branches

**AUTHOR-LEVEL — independent review required.** Consumer `W16_SCOPE_ASSEMBLY`.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`. No shared state changed.

**New delta.** A single actual chart, with arbitrary q>1 and arbitrary finite
beta, imposes a degree-independent support bound and a stronger source
leading-coefficient bound. They follow from the full polynomial source
membership condition at all deck-conjugate infinity branches, not a row
prefix. The conjugate branches lie above the *same* missing prime; their
number is not the number r of actual missing primes.

## Exact statement and scope

Retain one source S=C[x,y], P,Q in S, J(P,Q)=kappa in C*, and one actual
whole admitted chart, including u=0 and c=0:

    x=u^(-q), y=u^n(c-beta(u^-1)), n=q+e, q>1, e>=1.

Keep C(x,y) properly inside C(u,c); u is not a source coordinate. Define
I_beta={F in S: F(u^-q,u^n(c-beta(u^-1))) in C[u,c]}. Thus P,Q lie in
this literal source intersection, not merely in the invariant cover field.
Every row of the reviewed source-membership predicate is retained.

List the nonzero beta support as k_1>...>k_t>=1 and put

    g_0=q,  g_j=gcd(g_(j-1), n-k_j),  g=g_t,  s=q/g,
    B_beta=q*n-sum_(j=1)^t k_j*(g_(j-1)-g_j),  C_beta=B_beta/q.       (1)

The symbol B_beta is a number, not a source or target ring. Zero differences
in (1) contribute nothing. All actual admission conditions, including
b_e=0, nonempty interior support, gcd(g,e)=1 and the quotient-point
restriction when g>1, remain necessary; none is replaced by (1).

**Theorem.** For every nonzero F in I_beta of y-degree D>0, writing
A=deg_x(lc_y(F)),

    q^2*A <= B_beta*D.                                             (2)

If equality holds, s divides D. Moreover an actual nonzero-J source forces

    B_beta>0.                                                     (3)

For the reviewed terminal pair with y-degrees dh,dk, gcd(h,k)=1,
h,k>=2, leading coefficients alpha*rho^h,gamma*rho^k, R=deg rho,
and G=gcd(d,R)>=3, this gives

    q^2*R <= B_beta*d; equality implies s divides d.                (4)

In particular, let K be the largest supported index not congruent to n
mod q, if there is one. Then

    K*(q-gcd(q,n-K)) < q*n,   and hence K<2*n.                      (5)

This is uniform in source degree and r, and applies when r=1. It is
strictly stronger than the old next-row bound on K, which grows with d.

## Proof: regularity at conjugate branches

Work with the u-adic valuation v(u)=1, extended to an algebraic closure
of C((u)). Extend it to polynomials in an independent c by the Gauss
valuation (minimum coefficient valuation). For zeta in mu_q set

    a_zeta(u)=-sum_k b_k*zeta^(n-k)*u^(n-k).

There are exactly s distinct centers, denoted a_1,...,a_s. Two centers
coincide precisely when their ratio of labels fixes every beta monomial,
whose stabilizer has order g. For distinct centers define

    K_ij=max{k: b_k!=0 and their zeta^(n-k) factors differ},
    v(a_i-a_j)=n-K_ij<n.                                          (6)

The deck group permutes the s centers transitively and preserves valuation.
For fixed i, sum_(j!=i) K_ij is independent of i. Among the q roots of
unity, exactly g_(j-1)-g_j first cease to fix the descending support at
k_j. Each distinct center is counted g times. Consequently

    n-(1/s)*sum_(j!=i) K_ij = C_beta.                             (7)

Actual source invariance is essential here. Substituting zeta*u into the
regular pullback of F, then rescaling c by a nonzero constant, shows

    v(F(u^-q,a_i+u^n*c))>=0 for every i.                           (8)

These are conjugates of one polynomial identity, not separately chosen
source arrays or newly postulated actual missing primes.

Factor F(u^-q,Y)=f_D(u^-q)*product_(ell=1)^D(Y-r_ell), with roots counted
with multiplicity in the valued algebraic closure. Since f_D is a nonzero
polynomial of degree A, v(f_D(u^-q))=-q*A. Gauss multiplicativity gives

    v(F(u^-q,a_i+u^n*c))=-q*A+
                         sum_ell min(v(a_i-r_ell),n).              (9)

No cancellation at equality v(a_i-r_ell)=n is lost: c is an independent
residue variable, so the corresponding linear factor still has value n.

For any root r, choose i_0 maximizing v(r-a_i), allowing infinity. If
t=v(r-a_i0)<n, then for j!=i_0, ultrametricity and maximality give
v(r-a_j)<=v(a_i0-a_j): when t equals that center distance, a larger
root distance would contradict maximality. If t>=n, all other root
distances equal the center distances because (6) is strict. Therefore

    (1/s)*sum_i min(v(r-a_i),n) <= C_beta,                         (10)

with equality exactly when r lies in one of the disjoint disks
v(r-a_i)>=n. This also covers s=1, with no off-diagonal terms.

Average (9) over i and use (8),(10). This yields q*A<=D*C_beta, hence
(2). If equality holds, each root lies in exactly one disk. Extending the
deck automorphisms to the valued algebraic closure permutes both the root
multiset of F(u^-q,Y) and the disks transitively. Thus every disk contains
D/s roots counted with multiplicity; s divides D. Applying (2) to the two
terminal outputs and using gcd(h,k)=1 proves (4).

If B_beta<0, (2) and A>=0 exclude every positive-y-degree member of I_beta;
degree-zero members are constants since C[u^-q] intersect C[u,c]=C.
Hence I_beta=C. If B_beta=0, (2) gives A=0 for every positive-degree
member. Equations (8)--(10) then show that its pullback has valuation
exactly zero at every center. The same holds for nonzero constants. Thus
restriction to u=0 gives an **injective** C-algebra map I_beta -> C[c].
Its transcendence degree is at most one. Neither case permits the
algebraically independent P,Q forced by kappa!=0. This proves (3).

For (5), all support indices above K satisfy q|(n-k), so they cause no
gcd drop. The first drop costs K*(q-gcd(q,n-K)); all later costs are
nonnegative. Now use (3), and the fact that a proper divisor of q is at
most q/2. This completes the proof without a finite source-degree cutoff.

## Finite support consequence and lawful transport

There are at most floor(log_2(q)) strict gcd drops in (1), so the entire
bound uses a finite, explicitly computed list of contact changes. No
classification of roots of P or Q needs to be computed.

The reviewed marked source shear removes exactly beta terms in
w^n C[w^q]. Under y_new=y+h(x), set

    beta_new(w)=beta(w)-w^n*h(w^q),
    F_new(x,y_new)=F(x,y_new-h(x));  c_new=c.

This is a polynomial source automorphism with determinant one. It preserves
the actual chart substitution, exact Jacobian, and y-degree/leading
coefficient, and carries the original pair and its generated ring along
the displayed isomorphism; it does not assert a stabilizer of literal R.
Remove only these terms. By (5) the remaining beta has degree <2n.
All interior coefficients, b_e=0, endpoints, and g are preserved. This is
a finite beta-support normal form for each fixed q,e, not a bound on q,e
or on source polynomial degrees, and not a q=1 chart selection.

## Hostile controls and what is actually new

The original task's top-row and off-residue bounds already hold at r=1.
No numerical bound in that packet requires a second prime; only imposing
different actual charts on the same rho is genuinely a multi-prime step.
The reviewed terminal adapter already gives h,k>=2 and G>=3 at r=1.
Rederiving those facts or scalar compatibility is dominated work.

For beta=w^2,q=2,e=1, (1) gives B_beta=4,s=2. Equation (4) becomes R<=d,
with even d at equality, exactly recovering the reviewed q2 family theorem.
The reviewed general q2 even-tail theorem is stronger on q=2,e=1 tails;
no new q2 exclusion is claimed. The new scope is arbitrary q and complete
beta support, including multiple successive gcd drops.

For example q=3,e=1,beta=w^2+lambda*w^6 (lambda!=0) has B_beta=0, so
cannot support an actual Keller pair. It passes the old scalar filters
with (d,R,h,k)=(3,0,2,3): G=3, g=1, b_1=0, and every off-residue bound
holds. This is a scalar witness defeated by the new *full-source* theorem,
not a purported Keller example. For q=4,e=3,beta=w^2+lambda*w^9,
the two gcd drops 4->2->1 give B_beta=8 and the bound 2R<=d.

Conversely beta=w^2,q=2,e=1 and C=x^2*y^2-x give full-membership controls
P=C^6,Q=C^9, with d=R=6,h=2,k=3 and G=6. They saturate (4), including
s|d, but J=0. Thus the new bound is no exclusion of all surviving profiles.
Removing source invariance also destroys (2): on that cover,
w^3*y+w^2=c is regular, although its leading coefficient has pole degree
3>C_beta*1=2. It is not a polynomial in x=w^2,y.

The exact bounded oracle in `oracle.py` independently expands every source
monomial with x-degree<=6 and y-degree<=6 for nine charts, computes the
kernel of *all* negative-u coefficients, and checks (2), equality divisibility,
and injective reduction when B_beta=0 throughout each degree filtration.
It also checks positive, negative, zero-J, and deliberately non-source
controls. `oracle-output.json` records the result. These checks are
falsification aids; the all-degree proof is (6)--(10).

## First gap, surviving suffix, next discriminator

First gap: B_beta>0 and (4) still permit many actual-source degree profiles;
neither their full exact-J system nor r=1 is excluded. Actual admission is
not supplied, and no reciprocal integrality is proved.

The reviewed full membership equations, terminal G>=3 filter, q2 residual
B2 consumer, and retained-reciprocal contradiction consumer all survive.
The next different test is whether the finite normalized q>1 beta profiles
with B_beta>0 force a source curve contraction or another nonzero-J
obstruction. For q=3,e=1, (5) reduces normalized support to {2,3,5}, with
at least one of 2,3 present; do not revisit arbitrarily high tails. This
remains a same-source question and does not transfer q=1 recurrences.

Cross-profile transfer: provide (1)--(5) to the boundary/leading-form and
q>1 profile leads. The gcd-contact proof is independent of the interior
coefficient-cancellation package. It cuts off entire high-tail regimes
before that package runs, while preserving its valid positive-budget cases.
Exact input/output hashes and the result patch digest are in `provenance.json`.
