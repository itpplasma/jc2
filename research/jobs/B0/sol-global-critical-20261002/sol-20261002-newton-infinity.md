# Translated cusp pencils: exact infinity-contact no-go

RESULT: exact scoped no-go for the center-shift/Newton-contact mechanism.
No conductor allocation, global sign, properness, or inverse claim.
2 October 2026. Controller owns review, integration, and promotion.

Frozen controller input: base `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`;
controller-supplied worktree patch SHA256
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
Worker checked HEAD agrees; this is not a recomputation of that patch digest.
Read mathematical-contract.md, b0-path.md C, general-hamiltonian.md,
and general-review.md. No children, shared-state edits, commits, pushes,
remote hosts, clusters, literature imports, or numerical searches used.

## 1. Actual source, complete branches, and genericity

Fix one actual polynomial Keller pair F=(P,Q), J(P,Q)=kappa!=0, and
mu=[C(x,y):C(P,Q)]. Fix coprime 1<r<s and beta!=0. Write

    U=(Q-b)^r-beta^r(P-a)^s,
    Gamma: (q-b)^r=beta^r(p-a)^s,
    p=a+z^r, q=b+beta*z^s.

Take the original center generic. Precisely, require Gamma not contained
in the complement of a finite-etale target open V for F, and (a,b) in V.
Such an open exists by localizing the algebraic equations for x,y over
C(P,Q), then using J!=0. The first condition excludes only the possibility
that Gamma equals one of finitely many components of the bad target set;
translated cusps have distinct singular centers. Thus Gamma meets the bad
set at finitely many z-values. No finiteness of F outside V is assumed.

Let C_i be every irreducible source component of U=0, d_i its projective
plane degree, and Ctilde_i its complete projective normalization. The
actual map z_i:Ctilde_i -> P1 has degree n_i, with sum_i n_i=mu.
The affine components are reduced and disjoint: away from z=0 the target
cusp is smooth and F is locally etale; over its singular center the local
source curve is one irreducible cusp. On Ctilde_i retain every infinity
place p and its line-at-infinity order ell_p, so sum_p ell_p=d_i.

At a pole of z_i of order m_p>0, the exact source identities give

    ord_p(P-a)=-r*m_p, ord_p(Q-b)=-s*m_p.

These are BOTH-polar places, without any approximation or truncation.
All remaining infinity places have finite z_i, hence finite P,Q values.
Denote the two complete sets by Bpol_i and Bfin_i. The pole-degree identity
is sum_(Bpol_i) m_p=n_i. No branch is discarded for an algebraic tail.

## 2. Exact translated-pencil valuation

Shift the target center by (alpha,eta), retaining the original source
components and their original z_i maps. Put

    Uprime=(Q-b-eta)^r-beta^r(P-a-alpha)^s,
    Dprime=deg(Uprime).

On every original component its restriction is the SAME polynomial

    h(z)=(beta*z^s-eta)^r-beta^r(z^r-alpha)^s.

If alpha!=0 then

    deg h=N=r*(s-1),
    h_top=s*beta^r*alpha*z^N,

since r(s-1)>s(r-1). Consequently at EVERY pole place
ord_p(Uprime)=-N*m_p, irrespective of all subleading branch coefficients.
At every finite-z infinity place choose the shift with h(z_i(p))!=0;
then ord_p(Uprime)=0.

These exclusions are finite algebraic conditions on the shift. Also
exclude h(0)=0 and require simple roots of h avoiding the finitely many
bad target z-values. The resulting open is nonempty. For example eta=0,
alpha!=0 gives, with w=z^r,

    h(z)/beta^r=w^s-(w-alpha)^s.

Its s-1 roots in w are distinct and nonzero, so all N roots in z are
simple. For each additional forbidden z-value, h(z) is not identically
zero as a polynomial in (alpha,eta), so its exclusion preserves a
nonempty open. Finally require no common component with U, which follows
already from h being nonzero.

Do NOT replace Dprime by deg(U) without a degree-genericity check. If the
original center and shift are both in the open of maximal pencil degree,
the degrees agree. All identities below keep Dprime and remain valid
when degree drops.

## 3. Complete infinity contact and Bezout

Choose a projective affine-chart denominator L nonzero at a given
infinity place. The degree-Dprime homogenization restricts there as

    (Z/L)^Dprime * Uprime(X/Z,Y/Z).

Thus its order on the original normalized branch is EXACTLY

    I_p(C_i,Uprime)=Dprime*ell_p-N*m_p, p in Bpol_i,
    I_p(C_i,Uprime)=Dprime*ell_p,       p in Bfin_i.       (1)

The notation means the branch contribution; summing branches gives the
intersection multiplicity at their common projective point. Formula (1)
includes contacts with every shifted component automatically, since it
uses the entire polynomial Uprime. Nonnegativity gives a local necessary
bound Dprime*ell_p>=N*m_p on each both-polar place.

All N target intersections are smooth and transverse and lie in V.
Their preimages on C_i consist of n_i points each, also transverse because
F is etale. The entire affine intersection is therefore N*n_i. Bezout
and (1), with every infinity place retained, give respectively

    I_infinity(C_i,Uprime)=d_i*Dprime-N*n_i,              (2)
    I_infinity(C_i,Uprime)
       =Dprime*sum_all_infinity ell_p-N*sum_(Bpol_i)m_p
       =d_i*Dprime-N*n_i.                               (3)

Equations (2) and (3) are identical. Their only conservation laws are the
plane degree identity and the degree of z_i. Componentwise summation
adds no information: with D=deg U=sum_i d_i, both totals are
D*Dprime-N*mu.

For the special direction alpha=0, eta!=0, use instead
N=s*(r-1), with leading coefficient -r*beta^(r-1)*eta.
Simple-root and finite-value exclusions work identically. Again the
actual Dprime is retained and the resulting equation is the same
pole-degree identity, with a different common multiplier N.

## 4. Controls, scope, and first missing bridge

Exact actual-source calibration: P=x,Q=y, r=2,s=3,beta=1,a=b=0.
The projective cusp y^2=x^3 has d=3, one infinity place ell=3,
map degree n=1, and pole order m=1. A generic alpha shift has N=4,
Dprime=3, giving infinity intersection 9-4=5 and affine intersection 4.
For a pure eta shift N=3, the infinity intersection is 6. Both agree
with Bezout. These are mathematical controls, not evidence about mu>1.

A degree-sensitive control is the polynomial automorphism
P=x,Q=y+x^k, with rk>s. Its original cusp parameterization is
x=z^r, y=beta*z^s-z^(rk), so d=ell=rk and n=m=1.
Formula (1) gives d*Dprime-N; large source degree changes neither the
pole-degree conservation nor its lack of conductor information.

The local inequalities from (1) are legitimate necessary conditions;
they constrain the pole strata only. The global translated-pencil
identities have NO total conductor exponent c_p anywhere. The finite-z
infinity contribution is Dprime*ell_p, independent of c_p. Consequently
this mechanism does not supply the required marked inequality

    sum_(Bfin)c_p >= (D-3)*sum_(Bfin)ell_p.

This is a no-go for deriving a new marked producer from these complete
cross-pencil Bezout/valuation identities alone, not a no-go for using a
new independent local extension or conductor theorem together with them.
The first missing bridge is an actual-source condition tying the
finite-z infinity conductor to its pole/line data. Neither a top Newton
form nor an N=1 primitive Hamiltonian supplies that bridge for arbitrary
sources. Every both-polar place and every possible essential algebraic
tail was retained; no tame, proper, or single infinity-value assumption
entered the proof.
