# Last-tail certificates and the first two remainder bands

10 September 2026. Input main: `0e78ed6767e699eb7695017d006d626a44627cf8`.
AUTHOR PROOFS; independent mathematical review pending. This audits the
preceding conversational proposals. It does not assert original unrestricted
JC2, an original-plane inverse-residual certificate, or historical novelty.

## Scope and concurrent work

Let K have characteristic zero, beta>=2, D in K[t] monic of degree beta,
A=D^6+R, and

    S=sum_(r=-5)^9 a_r A^(r/6), a_9=1,
    T_l=[t^-l]S, I_hi=(T_1,...,T_(6beta-2)).

The formal branches have leading terms t^(r beta). Numerators r=0,6 have
polynomial columns and may be omitted; every other a_r is retained. This is
the normalized p=6,q=9 tail system in the row-restoration packet, relabeled
by r=9-h. Coefficients a_r may lie in K, including K=C(z). Constant-in-z
parameters are not needed for these two statements.

The immutable negative target here is the forced scalar system
T_1=...=T_(6beta-2)=0, T_(6beta-1)!=0. Excluding this scoped family is not
an exhaustive normalization/descent theorem for original plane Keller maps.

Concurrent `0e78ed6` already improves the distinct-first-order theorem: for
odd beta and p<q<=2p-2 it excludes all positive remainder degrees below beta.
We preserve that result. The first theorem below additionally handles even
beta, resonant ranks, deg R=beta and zero/constant remainders. Its conclusion
is last-tail ideal membership, not full column rank.

## Theorem A: universal last-tail identity for deg R<=beta

Over the universal rational coefficient ring of a monic D, arbitrary R of
degree at most beta, and all a_r with a_9=1,

    T_(6beta-1) belongs to I_hi.                              (A1)

This is ordinary ideal membership, valid after base change to nonreduced
Q-algebras; there is no coefficient-parameter localization.

Write R=lambda D+E by monic division, deg E<beta, and e0=E(0). For
1<=l<beta the only contributing column is a_5 A^(5/6), so exactly

    T_l=(5/6)a_5[t^-l](E/D).                                (A2)

For example the fixed column A^(3/2) first contributes (3/8)R^2/D^3,
of degree at most -beta; A^(2/3) first contributes (2/3)R/D^2, also
of degree at most -beta. All other columns are later. The polynomial
lambda term in A^(5/6) contributes no tail.

Put D=sum_(j=0)^beta d_j t^j with d_beta=1, and define

    V_l(t)=sum_(j=1)^(beta-l) d_(j+l)t^j, 1<=l<beta.

Multiplying (A2) by D and extracting positive powers of t proves the
identity BEFORE any quotient:

    a_5(E-e0)=(6/5)sum_(l=1)^(beta-1) V_l T_l.              (A3)

Now inspect [t^(1-beta)]D^5 S. The binomial expansion is

    D^5 A^(r/6)=sum_(j>=0) binom(r/6,j)D^(5+r-6j)R^j.

The sole term that can contribute at this order is

    -(5/72)a_5 R^2/D^2.                                    (A4)

To verify the degree statement without deleting columns: for r=9,8,7 the
first negative-D terms after multiplication have degrees at most -beta,
-2beta,-3beta respectively; for r=4,3,2,1 they have bounds -beta,-2beta,
-3beta,-4beta; for r=-1,...,-5 they have bounds -beta,...,-5beta. For r=5,
j=2 gives (A4), and j>=3 has degree at most -5beta. Every nonnegative-D
power is polynomial and invisible at 1-beta<0.

Define

    k_l=[t^(1-beta)] V_l(2lambda D+E+e0)/D^2,
    D^5=t^(5beta)+sum_(i=0)^(5beta-1)b_i t^i.

All k_l are polynomials in the coefficient parameters because the only
series denominator is monic D. By (A3),

    a_5 R^2-a_5(lambda D+e0)^2
       =(6/5)sum_l V_l T_l(2lambda D+E+e0).

The coefficient of (lambda D+e0)^2/D^2 at t^(1-beta) is zero: its
nonpolynomial terms start at t^-beta. Hence the exact cofactor identity is

    T_(6beta-1)
    +sum_(i=0)^(5beta-1)b_i T_(beta-1+i)
    +(1/12)sum_(l=1)^(beta-1)k_l T_l = 0.                  (A5)

All indices other than 6beta-1 lie in 1,...,6beta-2. This proves (A1).
It specifically avoids cancelling a_5 in a nonreduced ring.

## Common initial-block lemma for beta<deg R<3beta/2

Work now over the field K. Write deg R=beta+s with 0<s<beta/2 and
R=LD+E, deg L=s, deg E<beta. Suppose the high tails vanish. Necessarily

    a_5!=0, deg E=2s.                                     (B1)

Indeed the earliest fixed-column contribution is (3/8)L^2/D, of first
negative order beta-2s. The only term that can meet or precede it is
(5/6)a_5 E/D. Every other term starts strictly later than the earlier of
these two terms. If deg E>2s, its first row forces a_5=0, leaving the
fixed contribution uncancelled. If deg E<2s, the fixed contribution is
already alone. This includes E=0 and a_5=0 strata; neither is saturated
away without the separate contradiction.

After (B1), the first denominator blocks of the negative part are

    S_-=F1/D+F2/D^2+F3/D^3+O(t^(-4beta+4s)),               (B2)

where

    F1=(5/6)a_5 E+(2/3)a_4 L+a_-1+(3/8)L^2,
    F2=(2/3)a_4 E+(1/2)a_3 L+a_-2+(3/4)LE+(2/9)a_8 L^2,
    F3=(1/2)a_3 E+(1/3)a_2 L+a_-3
          +(3/8)E^2+(4/9)a_8 LE+(7/72)a_7 L^2.            (B3)

Their degree bounds are 2s,3s,4s. These formulas result from expanding
(1+L/D^5+E/D^6)^(r/6). All unused Magnus parameters occur in the later
blocks; none has been set to zero. In particular the largest later term
at denominator four has numerator degree at most 4s. Terms with three or
more L/E factors are still later because 2s<beta. This proves (B2).

## Theorem B: exclusion of beta<deg R<4beta/3

If 3s<beta, the first beta rows see F1/D before any other block, so F1=0.
The next leading tail is then

    T_(2beta-3s)=(3/4)lc(L)lc(E)!=0.                       (B4)

Only LE supplies the degree-3s term of F2; its other terms have degree
at most 2s. The F3 block starts at 3beta-4s>2beta-3s. The displayed
index is in the required high-tail range, giving a contradiction.

Together A and B exclude the forced scalar system whenever

    deg R<4beta/3,                                        (B5)

including deg R<=0. This is an all-coefficient scoped statement over K.
Theorem B has not been converted here into an original-generator universal
nilpotence exponent; Theorem A already has the explicit identity (A5).

## Exact control outside Theorem A

Take beta=2, D=t^2+1, R=t^3, A=D^6+R, and

    S=A^(3/2)-(3/8)sum_(r=1)^5 A^(r/6)/r
       +(9/8)A^(-1/6)-(9/8)A^(-1/3)+(3/8)A^(-1/2)
       -(1/192)A^(-2/3)+(1/192)A^(-5/6).

Exact expansion gives T_1=...=T_10=0 and T_11=1/16. It is outside A and B.
This is a genuine scalar-tail point, NOT a polynomial Keller counterexample
or a Laurent family with the required original descent.

More generally Guccione--Guccione--Valqui, arXiv:1406.0886v3, Proposition 4.3
and the equivalent presentations in Section 4 provide homogeneous scalar
solutions when neither degree divides the other. Thus universal pointwise
exclusion after restoring all coefficients is not an available terminal
strategy. A surviving scalar component must subsequently be tested against
fixed-constant Laurent descent and the actual coefficient-field conditions.
Primary source inspected: https://arxiv.org/html/1406.0886v3 . No external
proof prose, code or implementation was copied, and no novelty is claimed.

## Evidence boundary and next mathematical step

The accompanying standard-library checker independently implements a
coefficient differential recurrence and a finite binomial expansion. The
initial audit passed 50 exact assertions: 21 cofactor identities, 9 dual-oracle
first-band comparisons, 2 scalar-survivor checks, and 18 second-band checks.
These are finite self-checks, not the proofs or independent review.

At 3s=beta, F2/D^2 overlaps the last row of the first block. One must retain
that quotient instead of asserting F1=0. The next task is the coupled
monic-division equations at this overlap, starting with beta=9,s=3, with all
coefficients retained. Do not assume a universal remainder bound as a new
hypothesis or delete a leading-coefficient-zero chart.
