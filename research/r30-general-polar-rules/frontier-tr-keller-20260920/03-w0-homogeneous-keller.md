# TR-Keller packet 03 — W=0 forces linear initials, which are polar

20 September 2026. Author derivation only. Independent review required.
Does not prove TR-Keller or JC2. Companion to packets 00-02.

PARENT: 3, native endgame
CONSUMER: close the W=0, J(in) not identically zero slice of Claim B1-rest

## TERMINAL CLAIM

Keep packet 02 notation. A missing Keller place with N>=2 is translated so
alpha=v_q(x)>0, beta=-v_q(y)>0. Let in P, in Q be the weighted initial forms
for wt(x^i y^j)=alpha i - beta j, and W=m_P+m_Q-alpha+beta. At q one has
x ~ xi t^alpha, y ~ eta t^{-beta} with units xi, eta nonzero in kappa(q).

**Claim B2.** If W=0 and J(in P, in Q) is not the zero polynomial, then
J(in P, in Q)=kappa as polynomials. The initial forms are themselves a
weighted-homogeneous Keller pair.

**Claim B3.** The only weighted-homogeneous Jacobian pairs in C[x,y] for this
mixed grading are, up to scaling, (a x, b y) and (a y, b x) with a b in C^*.

**Claim B4.** Neither pair can be the initial forms at q: the factor of y does
not vanish at (xi, eta), so that coordinate has valuation -beta<0, contradicting
v_q(P), v_q(Q)>=0.

Thus the slice W=0 and J(in) not identically zero cannot occur for a Keller
missing place.

Still open: J(in) identically 0; W<0 with vanishing on the branch; both-polar.

## Proof of Claim B2

If J(in P, in Q) is not identically zero then it is the lowest-weight summand
of J(P,Q), of weight W. Cross terms have weight > W. A constant kappa is pure
of weight 0, so W=0 forces J(in P, in Q)=kappa as polynomials.

## Proof of Claim B3

Let g=gcd(alpha,beta), alpha=g alpha0, beta=g beta0, gcd(alpha0,beta0)=1.
Weight-zero monomials are powers of u=x^{beta0} y^{alpha0}. Every
weighted-homogeneous polynomial of weight m is x^i y^j psi(u) with i,j>=0
and psi(0)!=0. Write in P=x^i y^j psi(u), in Q=x^k y^l rho(u).

Differentiating with u_x=beta0 u/x, u_y=alpha0 u/y gives

    J = x^{i+k-1} y^{j+l-1} * Brace(u),

    Brace = (il-jk) psi rho
          + u[(i alpha0 - j beta0) psi rho' + (beta0 l - alpha0 k) psi' rho].

Write Brace=u^s phi0 with phi0(0)!=0. Then
J=x^{i+k-1+s beta0} y^{j+l-1+s alpha0} phi0(u). For a nonzero constant one
needs i+k-1+s beta0=0, j+l-1+s alpha0=0, and phi0 constant.

i+k-1>=-1. Either s=0 and i+k=1, or s>=1 and i+k-1=-s beta0<=-1. The second
branch only allows s=1, beta0=1, i=k=0, then j+l-1=-alpha0, hence alpha0=1 and
j=l=0. Then i=j=k=l=0, the brace vanishes, J=0. Excluded.

Thus s=0, i+k=1, j+l=1, Brace a nonzero constant. Four types:

Type 1 (1,0,0,1): P=x psi(u), Q=y rho(u).
Brace=psi rho + u(alpha0 psi rho' + beta0 rho psi').
Bidegree factors 1+alpha0 q+beta0 p equal 1 at (0,0) and >=2 otherwise.
Brace constant forces psi, rho constant: (a x, b y).

Type 4 (0,1,1,0): P=y psi(u), Q=x rho(u). Same factor, (a y, b x).

Type 2 (1,0,1,0): Brace=(alpha0-beta0) u psi rho'. Zero or a positive power of u.

Type 3 (0,1,0,1): Brace=(beta0-alpha0) u psi' rho. Same obstruction.

Hence only (a x, b y) and (a y, b x).

## Proof of Claim B4

xi!=0 and eta!=0 on the branch.
If (in P, in Q)=(a x, b y) then in Q(xi,eta)=b eta!=0, so v_q(Q)=-beta<0.
If (in P, in Q)=(a y, b x) then in P(xi,eta)=a eta!=0, so v_q(P)=-beta<0.
Both contradict membership in S'_q.

## Why F_m survives

F_m has W=0 and J(in) not identically zero, but J=1+m x y^{m-1} is not
constant, so B2 does not apply. In type-1 language Q=y(1+u^r) with rho
nonconstant, whose brace is nonconstant.

## FIRST GAP

A mixed-sign missing Keller place must now be J(in)=0 (RNS common-power face),
W<0 with vanishing on the branch, or both-polar. Do not infer TR-Keller.

## EVIDENCE CLASS

AUTHOR-PROOF for B2, B3, B4.
OPEN for J(in)=0, W<0, both-polar, and TR-Keller.
NOT INDEPENDENT-PASS.
