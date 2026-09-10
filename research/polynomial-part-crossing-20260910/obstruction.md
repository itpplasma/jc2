# Nonconstant polynomial part: full mixed-power obstruction

10 September 2026. AUTHOR PROOF, independent mathematical review pending.
This is the later completion of the first-crossing analysis begun in
proof.md; it supersedes that file's provisional OPEN outcome for the two
assigned families, not its identities or controls. The concurrent boundary
search at 9eaaab689d99227f119156ef39e026762d91f664 is preserved and is not
used as evidence for this paper theorem. No historical novelty is claimed.

## Theorem

Let K be a characteristic-zero field, D in K[t] monic of degree beta>=2,
R=LD+E with deg E<beta and deg L=s. Assume

    beta/2 < s < 3beta/5.                                (T1)

Put A=D^6+R and retain every coefficient in

    S=sum_(r=-5)^9 a_r A^(r/6), a_9=1, T_l=[t^-l]S.

Then T_1=...=T_(6beta-2)=0 is impossible. Only the r=0,6 columns are
identically polynomial; all other a_r are arbitrary elements of K. No
nonzero a_5 hypothesis is imposed: the proof forces a_5=0 and then rules
out that stratum using the remaining equations.

In particular the two full all-coefficient families

    (beta,deg R)=(9,14), (11,17)

are excluded, not just the sampled monomial slices. Write

    h=2s-beta>0; then (T1) is equivalent to s>3h.          (T2)

The new theorem is for fields, including K=C(z), not a claimed ordinary
universal-ideal identity over nonreduced parameter rings. It is not JC2.

## 1. Correct five-block system in the whole interval

Use F1,...,F8 and the parameter notation from proof.md. The block formulas
are independent of the degree assumptions. Define

    C=[F1/D]_+=(3/8)[L^2/D]_+, deg C=h,
    H=[F2/D]_+, J=[F3/D]_+, K4=[F4/D]_+, M=[F5/D]_+.

The leading coefficient of C is (3/8)lc(L)^2, hence nonzero. The full high
tails imply

    F1=CD-H, HD=F2+J, JD=F3+K4, K4 D=F4+M,
    M D=F5-CL/6+Chi,                                     (1)

where

    Chi=[LH/(6D)+F7/D^2]_+, deg H<=s-1, deg Chi<=h-1.      (2)

This is the corrected system, not the predecessor's zero-polynomial-part
system. The correction Chi is at first a polynomial, not assumed constant.

For completeness the eight-block cutoff from proof.md holds throughout
s<beta, not just beta=2s-1. In a block k=5i+6j-r>=9 the numerator degree
is at most (i+j)(beta-1). For i+j<=3 this gives negative order at least
6beta+3. For n=i+j>=4, k>=5n-9 gives order at least
(4n-9)beta+n>=7beta+4. Thus no later term affects the required tails.
Only F1/D has a polynomial part. For the first four polynomial-part
equations, deg F3,F4,F5<=2beta-2, and deg F6<=3s<2beta. In the fifth,
F6=-(L/6)F1 gives the correction in (2); F8/D^3 is negative. The possible
nonnegative orders of LH/D and F7/D^2 are bounded by h-1. These observations
prove (1)-(2) with every block retained. Also D^j S_- is strictly negative
for j<=5 under the high tails, since beta>=2.

## 2. An all-parameter quotient syzygy

Set u=a_5,v=a_4,w=a_3,b=a_8,c=a_7,d=a_2,e=a_1,m_i=a_(-i).
The exact polynomial quotients satisfy

    [L^2/D]_+=(8/3)C,
    [LE/D]_+=(4/3)H-(64b/81)C.

Indeed these follow from C and the F2 quotient; the E/D,L/D and constant/D
terms are strictly negative. Eliminating [E^2/D]_+ from J,K4,M yields

    K4=r J+p H+q C,       M=k J+kappa H+lambda C,          (3)

with

    r=16b/27, k=7c/27,
    p=-256b^2/729+7c/27,
    q=4096b^3/19683-224bc/729,
    kappa=-112bc/729,
    lambda=1792b^2c/19683-49c^2/729-5u/27.

In particular kappa+kr=0. These are exact identities, including b=0,c=0
and u=0. No parameter was divided out.

Combine (1) and (3). The following expression is zero:

 G=F5-kF3-kappa F2-lambda F1
       -(lambda+kp)H-kqC-CL/6+Chi.

Direct all-parameter expansion gives the crucial identity

    G=xi E+(zeta-C/6)L+(5u/27)H+omega C+nu+Chi,          (4)

where xi,zeta,omega,nu are constants with respect to t:

 xi=(-8960b^2cu+12096bcv+6615c^2u-15309cw
                         +19683e+18225u^2)/118098,
 zeta=(-7168b^2cv+9072bcw+5292c^2v-10206cd+14580uv)/118098,
 omega=(-28672b^3c+42336bc^2)/531441,
 nu=(-1792b^2cm1+3024bcm2+1323c^2m1-5103cm3
                         +3645um1+19683m5)/19683.

For a direct check that G vanishes, substitute (1): all terms reduce to
(kappa+kr)J. Thus (4) is not merely a discovered coefficient coincidence.
The symbolic checker verifies its full expansion and its absence of L^2.

## 3. The new identity determines the E degree and kills Chi

If xi=0, the term -CL/6 in (4) has degree s+h, strictly higher than all
remaining terms: H has degree at most s-1 and C,Chi have degree at most
h,h-1. This is impossible. Therefore xi!=0, without discarding that stratum
by an unproved genericity assumption.

Define

    Z=(C/6-zeta)/xi, deg Z=h,
    E=ZL+Y,
    Y=-((5u/27)H+omega C+nu+Chi)/xi.                     (5)

It follows that deg E=s+h and deg H=2h: the sole leading contribution to
F2/D is (3/4)LE/D. Now every term in Chi is strictly negative. The largest
possible degree is

    deg(LH/D)=s+2h-beta=3h-s<0.

The L^2E/D^2 term of F7 has the same bound. Its E^2/D^2 and L^3/D^2 terms
have bounds 4h-2s and 2h-s, also negative; all remaining terms are lower.
Hence

    Chi=0, deg Y<=2h.                                   (6)

The nonconstant polynomial C has NOT disappeared; only the separately
bounded correction Chi has vanished.

## 4. Opposite quadratic coefficients force u=0

From the first equation in (1), write

    CD=(3/8)L^2+B L+P,
    B=(5u/6)Z+2v/3, P=(5u/6)Y+m1+H.                    (7)

Here deg B<=h, deg P<=2h. Set H0=C(2Z+16b/27). Expanding
C(F2-H0D), its L^2 coefficient cancels, the remaining L coefficient has
degree at most 3h and its constant part degree at most 4h. Therefore

    deg(F2-H0D)<=s+2h<beta,

using s>3h. Polynomial division by monic D proves the exact equality

    H=C(2Z+16b/27).                                     (8)

The equation HD=F2+J, after (7)-(8), is linear in L. Its constant part has
degree at most 3h (in particular deg J<=3h), whereas deg L=s>3h. Thus its
L coefficient vanishes, giving

    Y=(4/3)[(2Z+16b/27)((5u/6)Z+2v/3)-(2v/3)Z-w/2].     (9)

The coefficient of Z^2 in (9) is +20u/9. But (5)-(6), together with
C=6xi Z+6zeta and (8), give coefficient -20u/9. Since Z is a nonconstant
polynomial, an identity of polynomials in Z is injective in K[t]. Hence

    40u/9=0, i.e. u=0.                                 (10)

No inversion of u occurred anywhere. The zero-u chart is a CONSEQUENCE of
the full equations in this regime, not an input to the proof.

## 5. Third and fourth residuals forbid even the forced quartic composition

With u=0, (7)-(9) become

    B=2v/3, P=m1+H,
    Y=(8v/9)Z+128bv/243-2w/3,
    H=C(2Z+16b/27).

Define polynomials in Z

    j=Z^2+(32b/27)Z+7c/27,
    k0=(16b/27)Z^2+(14c/27)Z,
    m=(7c/27)Z^2.

Then

    J=Cj, K4=Ck0, M=Cm.                                 (11)

To verify each quotient, substitute E=ZL+Y and (7) into C(F_i-Cq_iD),
where (i,q_i)=(3,j),(4,k0),(5,m). The L^2 terms cancel; after division by C,
the remainder has degree at most max(s+2h,4h)<beta because s>3h. This proves
(11) by actual polynomial division, even when b or c vanishes.

Use JD=F3+K4 and K4D=F4+M. After substituting (7),(11) and cancelling the
nonzero polynomial C, the two residual equations are

    A3 L+B3(Z)=0,        A4(Z)L+B4(Z)=0,                  (12)

where

 A3=-(512b^2v-648bw-378cv+729d)/2187 = -Q3/2187,
 A4=-(2Z Q3+Q4)/4374,
 Q4=448bcv-567cw+729e,
 B3=jP-[(3/8)Y^2+(w/2)Y+m3]-Ck0,
 B4=k0 P-[(2b/9)Y^2+(d/3)Y+m4]-Cm.

All right-hand expressions are polynomials in Z with coefficients in K,
using C=6xi Z+6zeta. In particular

    deg_Z B3=4, [Z^4]B3=12xi!=0, deg_Z B4<=4,
    [Z]A4=A3.                                          (13)

These identities retain every lower constant, including m3,m4. If A3=0,
the first equation of (12) contradicts the nonzero quartic B3(Z). If A3!=0,
that equation forces L=-B3(Z)/A3, so s=4h and L is quartic in Z. But now
A4 has degree h in t with nonzero leading coefficient, so A4 L has degree
5h, while B4(Z) has degree at most 4h. The second equation is impossible.
This excludes the apparent compositional resonance as well as the strict
nonresonant ranges. It completes the theorem.

For an additional symbolic consistency check, the L coefficient of the
fifth residual equals C/6-ZQ4/4374. It is not needed after (12)-(13), but
is retained in the checker and gives the same obstruction in the narrower
range s>4h. We do not silently rely on that narrower inequality in (T1).

## 6. Consequence, gaps that remain, and what was actually done

The full all-parameter interval

    3beta/2 < deg R < 8beta/5                            (14)

has no high-tail solution. Together with the previous author theorem,
for ODD beta>=5 this excludes the nonzero forced scalar system throughout

    deg R < 8beta/5.                                    (15)

For even beta the exact middle degree 3beta/2 is NOT covered by (T1) or
by the predecessor's strict bound. No blanket all-beta version of (15) is
asserted. The current campaign beta9,beta11 is odd, and its coverage is
now deg R<=14 and <=17, respectively. The next uncovered degrees are 15
and 18. General approximate-root remainders can still have degree up to
5beta-1, and other p,q sectors remain.

At 5s=3beta (s=3h), the inequalities used to kill Chi and determine H by a
strictly negative remainder become equalities. New polynomial corrections
must be retained. The present proof does NOT establish their vanishing or
classify scalar components in that regime. No original-plane descent or
universal inverse-residual certificate has been obtained. No genuine scalar
survivor exists under (T1), so no descent analysis of such a survivor was
performed. The previous regime-switch guardrail remains binding.

## Evidence, provenance, and review status

The symbolic checker independently compiles all eight blocks and verifies
(3)-(4), both opposite quadratic coefficients, the terminal residual
coefficients, and the nonzero quartic coefficient in (13), with all Magnus
symbols retained. Separate exact rational series checks validate the initial
eight-block cutoff, both a_5 strata, the fifth correction, and negative
controls. Bounded integer checks support the degree bookkeeping; the
unbounded inequalities and theorem are the written argument above.

All computations here are self-checks, not independent mathematical review.
No other agent, Lean build, cluster replay, or historical priority claim is
made. The same-owner predecessor files supply the notation and upstream
strict low-remainder theorem; the new interval argument is written in full.
Primary background read in this session was arXiv:1406.0886v3. No external
proof prose or implementation was copied. The initial reduction and restricted
three-power theorem were committed before this later full obstruction was
found; they remain valid intermediate results rather than competing dashboards.
