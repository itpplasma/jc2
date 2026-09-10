# Second polynomial quotient: an open-band obstruction and an exact descent boundary

10 September 2026. Continuation after import commit c8ca2e1 and replay
561a8768c51a66ef9efbfac61fc945c359bfdb5d. AUTHOR PROOFS, independent
mathematical review pending. Original unrestricted JC2 remains OPEN.
No historical novelty, original-plane universal ideal certificate, or
complete classification of every scalar component is asserted.

## 1. Results and their different hypotheses

Use p=6,q=9, D monic of t-degree beta, A=D^6+R, and

    S=sum_(r=-5)^9 a_r A^(r/6), a_9=1, T_l=[t^-l]S.

Retain every effective Magnus coefficient, omitting only polynomial columns
r=0,6. The formal branches have leading t^(r beta).

**Theorem I (scalar open band).** Over any characteristic-zero field, if

    5beta/3 < deg R < 7beta/4,

then T_1=...=T_(5beta)=0 is impossible. All coefficients are arbitrary.
In particular (beta,deg R)=(11,19) has no full high-tail solution.

**Theorem II (exact boundary with source descent).** Let beta=3d, d>=2,
and deg R=5d. Work over C(z), keep all a_r in C FIXED, and suppose A has
the source-root deck property

    A(zeta*z,zeta^alpha*t)=A(z,t), zeta^beta=1,
    gcd(alpha,beta)=1.                                    (SD)

Then the forced scalar system T_1=...=T_(6beta-2)=0,
T_(6beta-1)!=0 is impossible. This includes the actual residual (9,15)
family. It is NOT a claim that every abstract scalar point at (9,15)
is excluded. Its exceptional scalar parameter stratum is ruled out using
fixed constants and the specific source-root action (SD), not by identifying
that action with coefficient-field or inverse-sheet monodromy.

## 2. Corrected equations throughout beta/2<s<beta

Write deg R=beta+s, R=LD+E, deg L=s, deg E<beta. To avoid confusion with
original target P, call the polynomial part Pi. Set

    Pi=(3/8)[L^2/D]_+, h=deg Pi=2s-beta,
    N=[L Pi/D]_+, V=L Pi-ND,
    H=[F2/D]_+, J=[F3/D]_+, K4=[F4/D]_+, M=[F5/D]_+.

Here [ ]_+ is the polynomial part at infinity. The F1,...,F7 are exactly
those in ../polynomial-part-carry-20260910/proof.md, with u=a_5, v=a_4,
w=a_3, b=a_8, c=a_7, d0=a_2, e=a_1 and m_i=a_(-i). In this note d in
Theorem II is a degree, not a Magnus coefficient.

When 3s>=2beta, N has exact degree j=3s-2beta and leading coefficient
(3/8)lc(L)^3. Always 0<=j<h<s<beta. The first five zero polynomial parts
of D^k S_- give the corrected chain

    F1=Pi D-H,
    HD=F2+J,
    JD=F3+K4,
    K4 D=F4+M-N/6,
    MD=F5-V/6+Omega,                                    (1)

where

    Omega=[LH/(6D)-(3/16)L^2E/D^2-(4b/81)L^3/D^2]_+,
    deg Omega<h.                                        (2)

In particular BOTH the fourth and fifth equations change at the second
polynomial quotient. Neither N nor its associated remainder V is omitted.

Proof of cutoffs. Each F3,F4,F5 has degree below 2beta, and H has degree
at most s-1. F6=-(L/6)F1 still holds. The first three polynomial parts are
unchanged since deg F6<3beta. The extra fourth contribution is
[F6/D^2]_+=-N/6: the difference F1-Pi D has degree below beta, so multiplying
that difference by L and dividing by D^2 remains strictly negative.
After the fourth equation, the fifth polynomial part gives
(M-N/6)D=F5+[F6/D]_++[F7/D^2]_+. Substituting F1=Pi D-H proves (1)-(2).
Only L^2E and L^3 in F7 can contribute. Their quotient degrees are at most
2s+deg E-2beta<=h-1 and 3s-2beta=j<h respectively; LH/D also has degree
at most h-1.

For every k>=8 the block monomials L^i E^r have i+r<=k-5. Indeed their
block number is k=5i+6r-nu, -5<=nu<=9. For i+r<=3 this follows from k>=8;
for i+r>=4 use k>=5(i+r)-9. As deg L,deg E<beta, every such monomial
has degree strictly below (k-5)beta. This bounds ALL later terms, not a
truncated compiler sample. The first 5beta zero tails suffice for (1).

## 3. Universal cross-block identities with the new quotient retained

Use A4,B4,C4,A5,B5,C5,U,eta,theta,iota,kappa,lambda,mu defined by equations
(7)-(8) of the predecessor. Their universal identities, including

    kappa=theta+A4 eta+(5u/6)U,

are unchanged. All have rational constant denominators only. Substituting
(1), and taking remainders modulo the monic D, now gives

    U Pi+N/6=eta E+theta L+iota,                           (3)
    -(5u/27)H+A5 C4 Pi+V/6-Omega
        =kappa E+lambda L+mu.                            (4)

The quotient equations remain K4=A4J+B4H+C4Pi and
M=A5J+B5H+C5Pi. Every remainder in this splitting has degree below beta;
in particular V is the actual division remainder, not L Pi itself.
These claims are identities with (1), not generic rank assertions.

## 4. Proof of Theorem I: a forced LN term

Assume 2beta/3<s<3beta/4. Then j>0 and s+j<beta.
If eta=0, distinct degrees s,h,j,0 in (3) first force theta=U=0,
and then the nonconstant N would equal the scalar 6iota. This is impossible.
Thus eta!=0, justified before division. Write

    E=A0 L+B0 Pi+C0 N+D0,
    A0=-theta/eta, B0=U/eta, C0=1/(6eta), D0=-iota/eta.    (5)

In particular deg E<=s. Since
F2=(3/4)LE+(2v/3)E+(2b/9)L^2+(w/2)L+m2, its quotient is exactly

    H=alpha0 Pi+beta0 N,
    alpha0=2A0+16b/27, beta0=3B0/4.                     (6)

Indeed [L^2/D]_+=8Pi/3 and [L Pi/D]_+=N, while L N has degree s+j<beta;
all remaining terms in F2 have degree at most s<beta. Also deg J<=h<s.
Equation (4) now gives deg V<=s.

Use HD=F2+J, Pi D=F1+H and ND=L Pi-V. The polynomial

    F2+J-alpha0(F1+H)-beta0(L Pi-V)                      (7)

must vanish. Substituting (5) cancels its L^2 and L Pi coefficients. Its
only term of degree greater than s is

    (3/4)C0 L N = (1/(8eta)) L N.

Every other term in (7) has degree at most s; but deg(LN)=s+j>s and its
coefficient and leading factors are nonzero. This is a contradiction.
No a_5 division is used, and the eta=0 stratum was separately discharged.

## 5. Theorem II, eta!=0: composition at the exact boundary

Put beta=3d,s=2d. Then deg Pi=d and N=n is a nonzero element of K=C(z).
Equation (5) becomes E=A0 L+B0 Pi+C0 with scalar-in-t coefficients.
Formula (6) becomes H=alpha0 Pi+h0, h0=3B0 n/4. The same degree cutoffs
show Omega is scalar in t: only L^3/D^2 can contribute in its E-dependent
part, and [L^3/D^2]_+=8n/3. Consequently (4) has the form

    V=vL L+vP Pi+v0,
    Pi D=(3/8)L^2+gL L+gP Pi+g0,                        (8)

with all v's and g's in K. No assumption that n is constant in z is used
in this case. Eliminate D using nD=L Pi-V. The result is

    L(Pi^2-vL Pi-n gL-(3n/8)L)
       =vP Pi^2+(v0+n gP)Pi+n g0.                       (9)

Let Q2(X)=(X^2-vL X-n gL)/(3n/8). The right side has degree at most 2d
in t, whereas L has degree 2d. Therefore Q2(Pi)-L is constant in t.
It follows that L is quadratic in Pi, D is cubic in Pi, and E is quadratic
in Pi. Thus A and its formal fractional powers, hence S, are Laurent
series in Pi over K, with polynomial nonnegative part after composition.
Monicity of D makes the leading sixth-root factors powers of lc(Pi)^-3,
which belong to K; no extra algebraic coefficient extension is required.

If S has a first nonzero negative t-coefficient, its order is divisible
by d. For d>=2 it cannot be 6beta-1=18d-1. This proves forced scalar
exclusion in the eta!=0 stratum, without any source-descent assumption.
For d=1 this divisibility argument is not asserted to give a contradiction.

## 6. Theorem II, eta=0: a source-root character obstruction

On eta=0, (3) at the exact boundary has distinct degrees s>h>0, so

    theta=U=0, n=6iota.                                 (10)

When the Magnus coefficients are fixed complex constants, iota is constant
in z. The leading coefficients of the two monic divisions give

    n=(3/8)ell(z)^3, ell=lc_t(L),
    ell(z)^3=16iota in C*,                              (11)

where n!=0 by its degree. Since ell belongs to C(z), (11) forces ell to
be a nonzero complex constant. For example differentiation gives ell'=0;
C is the constant field of C(z).

On the other hand, (SD) passes from A to its unique monic approximate
sixth root D by uniqueness and to R, L and E by monic division. Thus

    L(zeta*z,zeta^alpha*t)=L(z,t),
    ell(zeta*z)=zeta^(-alpha*s)ell(z).                   (12)

For beta=3d,s=2d and gcd(alpha,beta)=1, beta does not divide alpha*s.
A primitive beta-th root therefore gives a nontrivial character in (12),
incompatible with the nonzero constant ell in (11). This proves this
stratum impossible for an actual source-descending family.

This is a UNIFORM NECESSARY-STRATUM EXCLUSION, not a claim that a full
abstract scalar survivor has been constructed and tested. It is legitimate
to use a source-specific condition before enumerating scalar components.
The fixed-Magnus hypothesis is essential; allowing those coefficients to
vary with z removes the inference (11)=>ell constant.

### Why (SD) applies to the repository's actual chart

With Delta=beta-alpha the signed-strip packet has

    Ahat(z^beta,w)=z^(6beta Delta) A(z,w/z^Delta),
    z^(Delta*j)u_j(z) in C[z^beta].

It follows that u_j(zeta*z)=zeta^(alpha*j)u_j(z). Since the t-degree
6beta is divisible by beta, this is exactly (SD). It is the mu_beta action
of the SOURCE-root coordinate x=z^beta. It is not the mu_Delta action of
the coefficient-field cover over the scalar and not a Keller-sheet action.
Application to general residual maps retains the upstream normalization
and signed-strip proof/review qualifications. Within (SD), the argument
above is independent of the coefficient-field degree and endpoint budgets.

## 7. Controls, combined scope, and unresolved next step

For beta=3d,s=2d and any nonzero scalar ell, take

    D=t^(3d), L=ell*t^(2d), E=0,
    a_9=1, a_(-4)=ell^3/16, all other effective a_r=0.

Here Pi=(3ell^2/8)t^d, n=3ell^3/8, eta=theta=U=0 and iota=ell^3/16.
The first possible two negative contributions, at order 12d, cancel.
The next is T_(25d)=-7ell^4/384, so every high tail through 18d-2 and
the scalar tail at 18d-1 vanish. This is an exact eta=0 high-tail control,
NOT a nonzero forced scalar survivor. It violates (SD) when ell is fixed
and d>=1 with gcd(alpha,beta)=1. It must not be excluded as an abstract
high-tail point by Theorem II, which includes the nonzero scalar condition.

For beta=9,alpha=5 one may instead choose ell=z^6. Then (SD) holds and
the original first polynomial is x^30*y^54+x^9*y^15. But
 a_(-4)=z^18/16 is no longer a fixed Magnus constant. This is not a Keller
pair; it shows exactly why fixed constants and source characters must be
used together. No positive evidence of a JC2 counterexample is inferred.

Combining the predecessor with Theorems I-II, for ODD beta>=5 and actual
fixed-constant source-descending data, the forced scalar system is excluded
when deg R<7beta/4. The exact 5beta/3 boundary uses Theorem II, whereas the
open bands have stronger scalar exclusions. Thus the assigned (9,15) case
is closed WITH descent, and (11,19) is closed already at scalar level.
This does not classify the unrestricted scalar eta=0 boundary variety.

At 4s=3beta, L N can contribute another polynomial quotient. Formula (6)
must then include [LN/D]_+ and the degree argument (7) no longer applies
unchanged. The next campaign remainder degrees are 16 at beta9 and 20 at
beta11. The full approximate-root range still extends to 5beta-1 and other
p,q are untouched. No universal small-remainder bound is assumed.

Exact symbolic/rational checkers accompany this proof. Their tests are
self-replay and alternative algorithms, not independent mathematical review.
Earlier proofs, evidence and concurrent cluster records are not overwritten.
Primary context: Guccione--Guccione--Valqui, arXiv:1406.0886v3, Sections 1
and 4, rechecked in HTML. The canonical scalar setting and its existence
results remain background controls, not a universal scalar-emptiness claim.
No external code or proof prose was copied and no novelty is asserted.
