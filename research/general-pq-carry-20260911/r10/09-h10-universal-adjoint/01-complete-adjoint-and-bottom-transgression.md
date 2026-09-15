# Complete raw adjoint, deck block and normalized bottom transgression

2026-09-15. GPT-6 Astra Pro. **AUTHOR PROOF; independent review pending.**
Universal H10 is OPEN. Decision: FOLLOW THROUGH on the exact dual, without
using a first-page Rees symbol or a coefficient fraction field.

## 1. Exact coefficient rings and scope

Work over a commutative C-algebra A, possibly reducible or nonreduced.
All prescribed nonzero face scalars are explicitly units. Fix positive
U,V, coprime rho>h>=1, and coprime 1<m<n. The full F coefficients,
common-face parameters and their equations live in A. The source scalar
kappa may also be an A parameter; invert it only on the nonzero-source locus.

The chart is the SAME translated chart at base main
2eee20e8262c66033c8242ba76061f175d71436d:

    F=P(1+u*t^rho,t^-h), G=Q(1+u*t^rho,t^-h).

The source pins are in 00-working-packet.md. In particular R7's constant
polar bridge, U1 sections 1--5 and docs/jc2-assembly.md section 3 were
read at that SHA. R10-04's exact raw module and saturated-image notes were
read at 17d2b86f80f14dea0bd08f9ade0ba8daa237965b. The elementary identities
needed below are reproved, not imported as new registered results.

Only affine-linear G marks belong to the linear map below. An H9 relation
which is nonlinear in G remains an equation in A[g,aux] on the SAME
incidence variables. Neither projecting its image nor making it an F-only
base relation is justified here. Exact H9 continuations remain a hypothesis.

## 2. Complete raw modules and a uniform finite target envelope

For r=m,n let

 S_r={(i,j): 0<=i<=rU, rho*i-h*rV<=j<=rho*i,
                   j == rho*i (mod h)}.

Then G_raw is free on e_(q,j)=u^q*t^j, (q,j) in S_n, and

    N=rank G_raw=(nU+1)(nV+1).

The original coefficient dictionary is

 c_(a,b)(G)=sum_(k=a)^(nU) (-1)^(k-a) binom(k,a)
                                 g_(k,rho*k-h*b).          (1)

It is invertible: its inverse is the expansion of (1+u*t^rho)^a*t^(-hb).
Thus every original zero, face and highest-y mark is retained as a row
of B g=d, with its actual prescribed value in A. The highest-y family is
not reduced to its angular-constant bottom coefficient.

A convenient COMPLETE Jacobian target envelope is

 R={(i, rho*(i+1)-h*(b+1)-1):
                0<=i<(m+n)U, 0<=b<(m+n)V}.              (2)

Its size is (m+n)^2 U V. Filling an unused slot by an identically zero
row is harmless. In particular s=(0,rho-h-1) is ALWAYS present.

Proof of completeness of (2). In source coordinates, J(P,Q) has x degree
at most (m+n)U-1 and y degree at most (m+n)V-1. The chain rule multiplies
its translated pullback by -h*t^(rho-h-1). Expanding each x monomial gives
exactly (2). Alternatively, write the two input t exponents as rho*p-h*b1
and rho*q-h*b2. Their derivative coefficient is h*(b1*q-p*b2). If p+q=0
or b1+b2=0 it vanishes; otherwise the resulting source Jacobian exponents
p+q-1 and b1+b2-1 are in the stated rectangle. QED.

Write F=sum f_(p,i) u^p*t^i. Direct differentiation gives

 L_F[(p+q-1,i+j-1),(q,j)] += (p*j-i*q) f_(p,i).          (3)

Put

    T=(B,L_F): A^N -> A^M,
    b=(d,-h*kappa*e_s), M=#marks+(m+n)^2UV.               (4)

Coefficientwise equality proves T g=b is precisely the complete marked
AFFINE-LINEAR problem. All outside, middle and endpoint equations occur.
After valid U1 endpoint elimination its remaining t window is
[-hmV-1,mW-2], but no such elimination is required to define (4).

## 3. Explicit algebraic transpose

For mark weights mu and Jacobian-row weights ell_(r,s), the component of
T^vee(mu,ell) on a raw column (q,j) is exactly

 sum_l mu_l B[l,(q,j)]
 +sum_(p,i in S_m) (p*j-i*q) f_(p,i)
                         ell_(p+q-1,i+j-1),             (5)

where a weight outside (2) is zero. This is an A-linear map with no
nonconstant denominator. Formula (5) is the full discrete adjoint
recurrence, not the transpose of a truncated leading-face operator.

An adjoint is a solution of ALL N equations (5). Its source value is

    lambda(b)=sum_l mu_l d_l-h*kappa*ell_s.              (6)

The first term cannot be dropped. In particular ell_s!=0 alone is not a
source-separation theorem when face/endpoint marks are affine.

## 4. Exact two-variable coefficient-residue representation

Define the finite Laurent density

    Omega_ell=sum_((r,s) in R) ell_(r,s) u^(-r-1)t^(-s-1).

For a Laurent polynomial H supported in R,

    ell(H)=Res_(u=0) Res_(t=0) Omega_ell H du dt.         (7)

Here both residues mean coefficient extraction. No analytic convergence,
curve normalization, sheet choice, squarefree denominator or root cover
is involved. The product is finite. This is a canonical representative
supported on the reflected target lattice; no global optimal-divisor
claim is made.

Formal integration by parts, valid for Laurent polynomials over any
C-algebra, yields

 ell(J(F,G))
   =Res G*(partial_u(Omega F_t)-partial_t(Omega F_u))du dt
   =-Res G*J(F,Omega)du dt.                              (8)

The mixed derivatives cancel. Thus the row recurrence (5) is exactly the
projection of -J(F,Omega) to G_raw^vee, plus the mark covector. This proves
the adjoint sign directly. An arbitrary residue test has not become an
annihilator merely because it has the representation (7).

For completeness, Omega du dt on P1_u x P1_t has the finite pole bounds

 at u=0: (m+n)U;             at u=infinity: 1;
 at t=0: max(0,rho*(m+n)U-h);
 at t=infinity: max(0,h*(m+n)V-rho+2).                    (9)

These follow term by term from (2), including the differential factors.
They are ambient coefficient-dual bounds, NOT an assertion that such a
test belongs to a smaller allowed adjoint divisor on a source-root curve.

## 5. What the h-deck character does and does not do

Let sigma_zeta(u,t)=(zeta^-rho*u,zeta*t), zeta^h=1. Every raw G and F
monomial is invariant. Every nonzero Jacobian monomial has character

    zeta^(s-rho*r)=zeta^(rho-1),                         (10)

and the source t^(rho-h-1) has EXACTLY this character. Every monomial of
Omega_ell is invariant, since

    rho*(r+1)-(s+1) == 0 (mod h).

The volume form du dt has the inverse character zeta^(1-rho).
Consequently (7) pairs precisely the entire actual Jacobian block with
its dual character. A density of any other character pairs to zero with
EVERY actual Jacobian column AND with the source.

This is a precise obstruction to the proposed character-only rank-one
shortcut: all N actual G columns already occupy the same invariant input
block; after the Jacobian twist the whole target block (2) is the source
block. Character projection alone removes no competing actual column.
It does not imply the cokernel has rank zero, rank one, or positive rank.
A coefficient-root cover used for fractional powers is a DIFFERENT cover
and must not be identified with this h-deck action. For h=1 the assertions
reduce to the trivial action, with no lost case.

## 6. A scalar-root-free bottom source cochain on every base

Use the actual translated bottom

    F=tau*t^-d*U(u,t), tau in A^*, U in A[u][[t]], U(u,0)=1,
    d=hmV>0, a=rho-h>0, q=a/d.

Define

    W_q=t^-a*U^q,                                      (11)

using the formal binomial expansion. This requires only rational numbers
and tau^-1, NOT adjoining tau^q or a scalar root. Its coefficients are
polynomials in u over A, including when A is nonreduced. Since dq=a,

    (W_q)_u=q W_q F_u/F,
    (W_q)_t=q W_q F_t/F,
    J(F,W_q)=0.                                         (12)

All divisions here are in the Laurent series ring where F is a unit;
no new coefficient localization other than tau^-1 is introduced.

Define on the COMPLETE finite target

    beta_F(H)=Res_u Res_t u^-1*W_q*H du dt,
    M_F(G)=Res_t G F_t W_q.                              (13)

Every residue uses a finite number of coefficients of U^q, because the
raw inputs and target have finite support and W_q is bounded below in t.
M_F(G) is a polynomial in u. Equations (8),(12) give

    beta_F(L_F G)=-[u^1]M_F(G).                          (14)

Indeed J(F,u^-1 W_q)=u^-2 F_t W_q. On the actual source,

    beta_F(-h*kappa*t^(a-1))=-h*kappa.                  (15)

This is a universally source-normalized COCHAIN, not a kernel element.
Its complete, explicit adjoint defect is the covector

    c_F(G)=[u^1]Res_t G F_t W_q.                         (16)

Equations (14)--(16) are meaningful on every collision/rank/nilpotent
stratum and for either source-lag sign. They have no spectral truncation.

There is an especially simple support description. Since W_q has
nonnegative u powers, beta only uses target rows with u exponent zero.
Since ord_t W_q=-a, it only uses t rows <=a-1, and its coefficient on the
source row is exactly 1. A complete finite coefficient formula is

 beta_(0,s)=[t^(-s-1)] t^-a U(0,t)^q, beta_(r,s)=0 (r>0).

## 7. The remaining extension equation, not a hidden contradiction

Let mu be mark weights and nu further Jacobian weights. Then

    lambda=(mu,beta_F+nu)

is a genuine adjoint if and only if

    mu B+nu L_F=c_F.                                    (17)

Its exact source evaluation is

    lambda(b)=-h*kappa+mu d+nu(-h*kappa e_s).            (18)

In particular (17) together with mu d+nu(-h*kappa e_s)=0 would prove the
requested source value c*kappa with c=-h. Neither extra identity is
assumed. Formula (17) is an executable full-column extension problem;
it identifies precisely what a residue or endpoint argument still owes.

For an actual Keller pair the product rule instead gives

    M_F(G)'=h*kappa.

Thus the nonzero slope is consistent with (14), not a contradiction.
For h>1 the deck character removes its additive constant; for h=1 the
constant remains. The hostile pair F=t^-d+u*t^rho, G=kappa*t^-h has exactly
this Jacobian and M_F(G)=h*kappa*u. It is not an H9 pair: it is a check
that beta was not falsely declared to annihilate all raw columns.

## 8. Exact endpoint elimination transports the adjoint contravariantly

For any legal pivot block write T=[[P,Q],[R,S]], b=(b_I,b_K), with P
invertible ONLY on its named nonzero-minor stratum. Elimination gives

    H=S-R P^-1 Q, z=b_K-R P^-1 b_I.

Every residual covector nu with nu H=0 lifts to

    lambda=(-nu R P^-1,nu), lambda T=0, lambda b=nu z.   (19)

This is direct matrix multiplication. It includes the affine shift and
all eliminated endpoint/mark rows. Multiplying by det P clears the pivot
denominator; the zero stratum must be handled separately. Formula (19)
is the required rule for lifting a U1 moment or a corrected H5 endpoint
test to the WHOLE raw map. Separate finite/polar gauges are not used.

For the R10-04 orbit basis C, T_orb=T C and

    (T C)^vee=C^vee T^vee.

Since C is unimodular, left annihilators and their source evaluations
are unchanged. Thus both orbit filtrations may order the recurrence, but
cannot license deleting an adjoint equation. H5's full reversal factor
from R9-04 is likewise retained as an actual coordinate matrix.

## 9. Exact scope and next construction

Theorems here supply T^vee, a residue realization, the actual deck-block
identification, the normalized bottom cochain, and the precise extension
and endpoint-lift equations. They do NOT prove that (17),(18) can be
solved with nonzero source evaluation on every admissible H9 fibre.

PIVOT from a presumed single global normalized kernel vector to an
explicit finite family on scheme-theoretic rank strata. The next note
constructs those vectors, proves completeness over every field-valued
fibre, and states exactly what remains on nonlinear H9 incidence strata.
A separate checker will replay the identities from direct source
polynomials, not infer universality from the samples.
