# Nonzero carry: exact quotient and a fifth-block obstruction

10 September 2026. Input main: a3d1f95a22a296c35f8c5836d96034e0524a74e5.
AUTHOR PROOF; independent mathematical review pending. This is a scoped
p=6,q=9 theorem, not original unrestricted JC2 or an original-plane universal
radical certificate. No historical novelty is claimed.

The prescribed first nonzero-carry cases (beta,deg R)=(9,13),(11,16) have
NO full high-tail solutions. The carry is retained and determined, not set
to zero. The proof works in the whole interval beta/3<s<beta/2, where
deg R=beta+s. All coefficients and effective Magnus parameters are retained.

## 1. Setup and first-stratum audit

Let K be a characteristic-zero field, D in K[t] monic of degree beta>=2,
A=D^6+R, and

    S=sum_(r=-5)^9 a_r A^(r/6), a_9=1,
    T_l=[t^-l]S, T_1=...=T_(6beta-2)=0.                   (1)

The r=0,6 columns are polynomial; every other parameter remains arbitrary
in K. In particular K=C(z) is permitted, although an actual Keller family
requires the separate fixed-constant/descent conditions. Powers are the
formal branches with leading t^(r beta).

Write deg R=beta+s with 0<s<beta/2 and R=LD+E, deg L=s, deg E<beta.
The first possible fixed-column negative term is (3/8)L^2/D, at order
beta-2s. The only term that can meet or precede it is (5/6)a_5 E/D.
If deg E>2s, its leading tail forces a_5=0, after which the fixed term is
uncancellable. If deg E<2s (including E=0), the fixed term is alone.
Consequently any solution of (1) must satisfy

    u:=a_5 !=0, deg E=2s.                                (2)

All other columns start strictly later in this comparison. This separately
discharges the zero-u and wrong-E-degree strata before dividing by u.

Use v=a_4,w=a_3,b=a_8,c=a_7,d=a_2,e=a_1 and m_i=a_(-i).
Here beta is the degree and b is a Magnus parameter; they are different.

## 2. Six denominator blocks, including the previously unused syzygy

Group the binomial expansion of S_- by negative powers of D. The first
six numerators are exactly

    F1=(5/6)u E+(3/8)L^2+(2/3)v L+m1,
    F2=(3/4)LE+(2/3)v E+(2/9)b L^2+(1/2)w L+m2,
    F3=(3/8)E^2+(4/9)b LE+(1/2)w E+(7/72)c L^2+(1/3)d L+m3,
    F4=(2/9)b E^2+(7/36)c LE+(1/3)d E+(1/6)e L+m4,
    F5=(7/72)c E^2+(1/6)e E-(5/72)u L^2+m5,
    F6=-(5/36)u LE-(1/16)L^3-(1/9)v L^2-(1/6)m1 L.

In particular the following identity holds BEFORE any quotient:

    F6=-(L/6)F1.                                        (3)

These are all-column identities: a term with i copies of L and j copies
of E occurs in block k=5i+6j-r, with coefficient

    a_r binom(r/6,i+j) binom(i+j,i) L^i E^j.

All displayed fractions are rational constants. The polynomial columns
have no negative-D contributions. Each F_i/D^i is strictly negative in t
under deg E=2s<beta.

Let [ ]_+ denote the polynomial part at t=infinity and define

    H=[F2/D]_+, J=[F3/D]_+, K4=[F4/D]_+, M=[F5/D]_+.

Polynomial parts of D S_- and D^2 S_- give

    F1=-H, HD=F2+J.                                     (4)

For 3s>=beta, H has exact degree k=3s-beta, with nonzero leading
coefficient. In what follows 0<=k<s. The next three polynomial parts give

    JD=F3+K4, K4 D=F4+M, M D=F5.                        (5)

Here is the important truncation justification. By (3)-(4),
F6=LH/6 has degree s+k=4s-beta<beta, so F6/D contributes no polynomial
part to D^5 S_-. For every block j>=7, each numerator monomial has degree
at most (j-3)s, which is strictly less than (j-5)beta. To check this for
arbitrary later terms, write j=5i+6h-r. Then the numerator weight is
(i+2h)s, and i+2h<=j-3 when j>=7 and -5<=r<=9. If i+h>=3 this follows
from 4(i+h)-r>=3; for i+h=1 or 2 it follows directly from j>=7.
Thus no unrecorded block contributes to any of the five polynomial parts.
Also (1) makes D^j S_- strictly negative for j<=5, since beta>=2.

The identities (4)-(5), not a zero-carry assumption, are the exact necessary
five-block system used below.

## 3. Determine the nonzero carry without solving coefficients

Set

    alpha=-9/(20u), zeta=-6/(5u),
    E_*(X,Z)=alpha X^2-(4v/(5u))X-(6m1/(5u))+zeta Z.

Equation F1=-H is E=E_*(L,H). Substitute this into the F_i, writing
F_i(X,Z) for the resulting two-variable polynomial, and put

    f(X)=F2(X,0), g(X)=partial_Z F2(X,Z), f3=[X^3]f=3alpha/4.

All denominators here are powers of the already nonzero u and rational
integers. Polynomial division in X gives q_i=[F_i/F2]_+^(X):

    q3=(-81X+160bu-72v)/(360u),
    q4=-(486Xb+320b^2u+432bv-945cu)/(3645u),
    q5=-7c(243X+160bu+216v)/(29160u).

These quotients are independent of Z, including when b or c vanishes.
Define

    lambda3=alpha, lambda4=-4b/(15u), lambda5=-7c/(60u),
    U=[H^2/L]_+.

Then the exact quotient formulas are

    J=H q3(L)+alpha U,
    K4=H q4(L)+lambda4 U,
    M=H q5(L)+lambda5 U.                                (6)

In particular the old nonzero carry is

    W=J-H q3(L)=alpha [H^2/L]_+.                         (7)

It can genuinely be nonzero. No leading-coefficient-zero parameter chart
has been removed apart from (2), which was proved necessary.

Proof of (6). From (4), D=(F2+J)/H. Define

    G_i(X,Z)=F_i-q_i F2-Z q_i q3, i=3,4,5.

Direct expansion, with all parameters retained, gives support contained in

    {X^2 Z, X^2, X Z, X, Z^2, Z, 1},

and the coefficient of X^2 Z is f3*lambda_i. First the same division for
i=3 gives deg W<=2k-s (or W=0 if this bound is negative): in

    H F3/(F2+J)-Hq3

both the remainder after X-division and the denominator correction have
this degree bound. Now write, for each i,

    H F_i/(F2+J)-Hq_i=H(G_i-q_i W)/(F2+J).

The numerator's sole term capable of a nonnegative quotient is
f3*lambda_i H^2 L^2. All other terms divided by F2+J have degree <0:
their bounds include k-s, 2k-2s and 3k-3s. The q_i W term has bound
3k-3s<0. Replacing the denominator by f3 L^3 changes the quotient by a
term of degree at most (2k-s)-s<0, since its lower terms have degree at
most 2s (J has degree at most s+k<2s). The polynomial part is therefore
lambda_i[H^2/L]_+, proving (6). This proof includes k=0 and zero b,c.

## 4. Eliminate the carry: a constant offset forces H to be constant

Treat X,Z,Y as independent polynomial symbols and set

    Dnum=F2(X,Z)+Z q3(X)+alpha Y,
    J_*=Z q3+alpha Y,
    K_*=Z q4+lambda4 Y,
    M_*=Z q5+lambda5 Y,
    Psi3=Z(F3+K_*)-J_*Dnum,
    Psi5=Z F5-M_*Dnum.

By (4)-(6), both Psi3 and Psi5 vanish at (X,Z,Y)=(L,H,U).
An exact universal polynomial identity eliminates Y entirely:

    Psi5-(7c/27)Psi3
      = Z(B2 X^2+B1 X+BH Z+B0),                         (8)

where B2,B1,BH,B0 depend ONLY on the Magnus constants and u^-1.
For explicit verification, put

    N=-8960b^2cu+12096bcv+6615c^2u-15309cw+19683e.

Then

    B2=-(N+18225u^2)/(262440u),
    BH=-N/(98415u),
    B1=(840bcuw-896bcv^2-945cdu+1134cvw-1458ev)/(10935u),
    B0=(-448bc m1 v+560bc m2 u+567c m1 w-945c m3 u
          -729e m1+3645m5u)/(3645u).

In particular the decisive identity is

    BH-(8/3)B2=5u/27 !=0.                               (9)

This is an algebraic identity, not a generic-nonvanishing assumption about
N or any lower parameter. It also applies when c=0.

Because H!=0 and K[t] is a domain, (8) gives

    B2 L^2+B1 L+BH H+B0=0.                              (10)

If 0<k<s, the four degrees 2s,s,k,0 are distinct. Successive leading
coefficients force B2=B1=BH=B0=0, contradicting (9). Thus the five-block
system has no solution with nonconstant H in the recorded degree interval.
If k=0, (10) instead imposes B2=B1=0 and BH H+B0=0; it is not a
contradiction. This distinction is essential to retain compositional cases.

## 5. Classification and scoped consequence

For beta/3<s<beta/2, k=3s-beta is positive, so (1) is impossible.
This covers the entire two requested all-coefficient families:

    beta=9, deg R=13: s=4, k=3, deg W<=2;
    beta=11, deg R=16: s=5, k=4, deg W<=3.

There is no genuine scalar survivor in those two families to which a Laurent
or Kummer test could be applied. The earlier partial two-block varieties
are not full-tail survivor components. Equations (6)-(10) explain why.

At k=0, (6) reduces to the already proved constant-H composition mechanism:
D is cubic in L and E is quadratic in L. If beta=3s with s>=2, the first
nonzero t-tail order is a multiple of s and cannot equal 6beta-1=18s-1.
The s=1 endpoint is not excluded by that composition argument.

Combining the present theorem with first-bands.md and the constant-H
composition proof in ../tail-block-overlap-20260910/overlap.md gives:

    beta>=4, A=D^6+R, deg R<3beta/2
       => T_1=...=T_(6beta-2)=0 forces T_(6beta-1)=0.      (11)

All coefficients of D,R and all effective Magnus parameters are allowed.
This covers deg R<=13 for beta9 and <=16 for beta11. It does not exclude
whole Keller degree sectors, general p,q, or the full approximate-root
range deg R<5beta. The new argument is over a field, NOT an asserted
ordinary ideal identity over a nonreduced parameter ring.

## 6. Boundary, evidence, and provenance

At 2s=beta, the first fixed contribution (3/8)L^2/D has degree zero,
not a negative degree. The first-stratum argument (2) and subsequent degree
comparisons therefore cannot be used unchanged. For beta9 and beta11 the
next remainder degrees are 14 and 17, respectively; their quotient degrees
s=5,6 are already beyond this threshold. Do not call this an induction to
universal scalar emptiness or insert a universal small-remainder bound.

The live strategy-guardrail remains in force: a genuine scalar component,
not a partial block solution, triggers fixed-Magnus Laurent/descent analysis.
The exact beta2,deg R3 scalar survivor in the preceding packet lies at the
excluded boundary and must remain accepted. No survivor is inferred from
an incomplete quotient system or from a vanishing minor.

The new independently written symbolic checker compiles the first six
blocks directly from the binomial formula, checks (3), all quotient formulas,
the remainders' support, (8)-(9), and exact partial controls with nonzero W
in both requested families. It passed 56 exact assertions before this proof
commit. These are self-checks, not independent review; the general degree
arguments are written above. Frozen replay files are integrated separately.

Internal inputs: tail-block-overlap-20260910/first-bands.md, overlap.md and
strategy-guardrail.md at the input commit. These author proofs retain their
independent-review qualifications. External primary context inspected in this
run: Guccione--Guccione--Valqui, A system of polynomial equations related to
the Jacobian Conjecture, arXiv:1406.0886v3, Sections 1 and 4,
https://arxiv.org/html/1406.0886v3 . The canonical tail framework and scalar
existence guardrail are background, not a novelty claim or an imported proof
of (11). No external code or proof prose was copied.
