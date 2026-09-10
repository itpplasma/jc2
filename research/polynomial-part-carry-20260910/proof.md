# Nonconstant polynomial-part obstruction beyond the half-degree threshold

10 September 2026. Input main: `1ba6034c807084885bcd7b4fb64360816296e4b8`.
AUTHOR PROOF; independent mathematical review pending. Original unrestricted
JC2 remains open. No historical novelty is asserted. This packet proves a
new scoped statement, not a general small-remainder hypothesis.

## 1. Statement and all coefficient strata

Let K be a characteristic-zero field. Let D be monic of degree beta and
A=D^6+R, with deg R=beta+s and

    beta/2 < s < 2beta/3.                                  (1)

Set S=sum_(r=-5)^9 a_r A^(r/6), a_9=1, and T_l=[t^-l]S, using the formal
branches with leading t^(r beta). The r=0,6 columns are polynomial; all
other Magnus coefficients remain arbitrary elements of K.

**Theorem:** the equations T_1=...=T_(5beta)=0 are inconsistent under (1).
Consequently there is no full high-tail solution and no forced scalar-tail
solution in this family. The theorem includes (beta,deg R)=(9,14),(11,17),
and also (11,18). It applies over K=C(z), without assuming that the a_r
are constant in z. There is NO division by a_5 or any other Magnus parameter.

The previous initial-stratum condition a_5!=0, deg E=2s is NOT reused:
once 2s>beta it would be incompatible with the monic-division remainder.
Here R=LD+E is monic division, with deg L=s and deg E<beta from the start.

## 2. Retain the newly polynomial term

Write u=a_5, v=a_4, w=a_3, b=a_8, c=a_7, d=a_2, e=a_1, m_i=a_(-i).
Define

    P=(3/8)[L^2/D]_+, h=deg P=2s-beta>0.                 (2)

P is an auxiliary polynomial part, NOT an original Keller target. Its
leading coefficient is (3/8)lc(L)^2, so it is nonzero even when u=0.
Under (1), 0<h<s<beta and s+h=3s-beta<beta.

The all-column binomial expansion groups into polynomial terms and the
following negative-D blocks:

    F1=(5/6)u E+(3/8)L^2+(2/3)v L+m1,
    F2=(3/4)LE+(2/3)v E+(2/9)b L^2+(1/2)w L+m2,
    F3=(3/8)E^2+(4/9)b LE+(1/2)w E+(7/72)c L^2+(1/3)d L+m3,
    F4=(2/9)b E^2+(7/36)c LE+(1/3)d E+(1/6)e L+m4,
    F5=(7/72)c E^2+(1/6)e E-(5/72)u L^2+m5,
    F6=-(L/6)F1,
    F7=-(5/72)u E^2-(3/16)L^2E-(2/9)v LE-(1/6)m1 E
          -(4/81)b L^3-(1/8)w L^2-(1/3)m2 L.             (3)

A term with i copies of L and j copies of E in block k=5i+6j-r has
coefficient a_r binom(r/6,i+j) binom(i+j,i). Thus every effective column
is retained. Of the displayed ratios F_k/D^k, only F1/D has a polynomial
part, exactly P. The negative t-part is

    S_-=(F1-PD)/D+F2/D^2+F3/D^3+... .                    (4)

In particular S_- is NOT sum F_k/D^k without subtracting P.

## 3. Exact five-quotient system with the extra correction

Put

    H=[F2/D]_+, J=[F3/D]_+, K4=[F4/D]_+, M=[F5/D]_+.

Each has degree below beta, and deg H<=s-1. The latter follows from
max(deg F2)<=max(s+deg E,2s,s,0) and deg E<=beta-1.

Polynomial parts of D^j S_- for j=1,2,3,4 give

    F1=PD-H,  HD=F2+J,  JD=F3+K4,  K4 D=F4+M.           (5)

At j=5 the newly nonnegative terms must also be retained. The result is

    M D=F5-LP/6+Omega,
    Omega=[LH/(6D)-(3/16)L^2 E/D^2]_+,
    deg Omega<=h-1.                                    (6)

These equations follow already from the first 5beta zero tails, since
[D^j S_-]_+ depends only on T_1,...,T_(j beta).

Here are the cutoff details. F3,F4,F5 have degree <2beta. F6 has degree
<2beta because 3s<2beta and s+deg E<2beta. For j<=4 all undisplayed
ratios are negative. At j=5 only F6/D and F7/D^2 can add polynomial terms.
By F6=-(L/6)F1 and (5), the first equals -LP/6+LH/(6D). In F7/D^2, only
-(3/16)L^2E/D^2 can contribute: deg E^2<2beta, deg LE<2beta, and
3s<2beta. If epsilon=deg E, then

    deg [LH/D]_+ <= max(2s+epsilon-2beta,3s-2beta),
    deg [L^2E/D^2]_+ <= 2s+epsilon-2beta <= h-1.

A negative bound means the polynomial part is zero. This proves (6).

For every block k>=8, its monomials have degree <(k-5)beta. To verify the
infinite tail, use deg L<2beta/3 and deg E<beta. For i+j>=4,
(13i/3+5j-r-5)>0, with r<=9, so is+ j deg E <(k-5)beta. For i+j=3,
the only extremal cases needing separate checks are (i,j)=(3,0),(2,1):
k>=8 then forces r<=7,8 respectively, giving strict inequalities; (1,2)
and (0,3) are already strict even for r=9. For i+j<=2 the inequality
follows from k-5>=3. Thus no later block can affect (5)-(6).

## 4. Two quadratic cross-block relations

The first five F_i are quadratic polynomials in L,E. Define constants

    A4=16b/27,
    B4=(189c-256b^2)/729,
    C4=-32b(189c-128b^2)/19683,
    A5=7c/27,
    B5=-112bc/729,
    C5=-(3645u+1323c^2-1792cb^2)/19683.

Eliminating E^2, LE, L^2 in that order gives exact identities

    F4-A4 F3-B4 F2-C4 F1 = eta E+theta L+iota,
    F5-A5 F3-B5 F2-C5 F1 = kappa E+lambda L+mu.           (7)

The six residual coefficients in (7) are defined by these identities; all
are polynomials in the Magnus coefficients with rational denominators.
No coefficient parameter is inverted. Their crucial relations are

    A4^2+B4-A5=0,  A4 B4+C4-B5=0,
    A5 A4+B5=0,    A5 B4+C5=-5u/27,
    U=A4 C4-C5,
    kappa=theta+A4 eta+(5u/6)U.                          (8)

These can be checked by direct coefficient extraction. For the last one,
the E-coefficients of (7) are

    eta=d/3-A4*w/2-B4*(2v/3)-C4*(5u/6),
    kappa=e/6-A5*w/2-B5*(2v/3)-C5*(5u/6),

and the L-coefficient of the first relation is

    theta=e/6-A4*d/3-B4*w/2-C4*(2v/3).

Subtraction, followed by the first two identities in (8), proves the last.
This is a universal algebraic identity, not a generic nonvanishing premise.

## 5. Contradiction with all newly polynomial terms retained

Substitute (5)-(6) in (7). Every quotient H,J,K4,M, every residual
eta E+theta L+iota, and also LP and Omega have degree below beta.
Monic division by D therefore separates the D-multiple and remainder:

    K4=A4 J+B4 H+C4 P,
    M=A5 J+B5 H+C5 P.                                   (9)

The remainders simplify, using (8), to

    U P=eta E+theta L+iota,                              (10)
    -(5u/27)H+A5 C4 P+LP/6-Omega
       =kappa E+lambda L+mu.                            (11)

The term LP/6 in (11) has degree s+h, greater than s. All other left-hand
terms have degree at most s-1 or h, and Omega has degree at most h-1.
The right-hand terms except kappa E have degree at most s. Hence

    kappa!=0, deg E=s+h=3s-beta.                         (12)

This also deals with E=0 and kappa=0 without deleting them by saturation.
Now (10) has the four distinct degrees s+h,s,h,0, so it forces

    eta=theta=U=iota=0.                                 (13)

But (8) then gives kappa=0, contradicting (12). This proves the theorem.
Notably u=a_5 may be zero throughout; no old nonzero-u assumption is used.
The polynomial part P, rather than being ignored, supplies the unique
highest term LP/6 which makes the contradiction possible.

## 6. Consequences and remaining scope

The two requested first changed-regime families are empty:

    (beta,deg R)=(9,14): s=5,h=1, (12) would force deg E=6;
    (beta,deg R)=(11,17): s=6,h=1, (12) would force deg E=7.

The theorem also excludes (11,18): s=7,h=3, forced deg E=10.
For odd beta>=5, combining with the earlier author theorem deg R<3beta/2
therefore excludes the nonzero forced scalar system for deg R<5beta/3.
The word ODD matters: the present proof does not cover the equality
s=beta/2 when beta is even. No assertion for that equality is imported.

This is an all-coefficient family theorem over fields, NOT an explicit
ordinary universal ideal-membership certificate over nonreduced rings.
It does not supply a bound forcing arbitrary residual Keller pairs into
this range, and it does not address every admissible p,q.

No full scalar component survives in the assigned families, so a Laurent
realization/descent test of a survivor is neither needed nor claimed here.
The mandatory switch in the predecessor strategy-guardrail remains intact.
Abstract scalar existence is not refuted by a theorem in this strict band.

## 7. Exact boundary of this proof and provenance

At s=beta/2, P is constant and the distinct-degree step in (10) fails.
The existing beta2,D=t^2+1,R=t^3 scalar survivor remains outside the theorem.
At 3s=2beta, LP has degree beta and F6/D^2 can have a polynomial part;
then the quotient splitting (9) and the four-step chain both need repair.
For example D=t^3,L=t^2,E=0, a_9=1, all other effective a_r=0 gives
F6/D^2=-1/16. This is an exact countercontrol to dropping that term,
not a full high-tail solution. The next uncovered campaign degrees are
15 for beta9 and 19 for beta11; they must not reuse (5)-(9) unchanged.

The cross-block identities were rederived from the binomial formula in
this session. Their symbolic replay and direct Laurent-series/degree
controls are recorded separately. Self-checks are not independent review.
Upstream inputs: research/nonzero-carry-20260910 and
research/tail-block-overlap-20260910 at the pinned input main. Earlier
proof/review boundaries and all cluster data are preserved.

Primary background inspected in HTML: Guccione--Guccione--Valqui,
*A system of polynomial equations related to the Jacobian Conjecture*,
arXiv:1406.0886v3, Sections 1 and 4,
https://arxiv.org/html/1406.0886v3 . The canonical scalar setting and its
existence guardrail are background; no external proof prose or code was
copied and no historical novelty or full JC2 proof is claimed.
