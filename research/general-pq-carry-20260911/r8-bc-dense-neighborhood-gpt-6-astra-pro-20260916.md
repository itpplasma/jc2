# R8-4: an effective complex exclusion neighborhood, including m != 0

**Hypotheses and scope.** Work over C in the FULL corrected normalized GGV
system of [D1], with monic q of degree d>=4, q(0)=m, q'(0)=0,
deg A=2d, A(0)=-m^2/4, A'(0)=b, c=[y^2]A, and BOTH roots of
F_d(a)=(6-8d)a^2-3a+3/8=0. The theorem below treats BOTH m=0 and m!=0
and unrestricted complex mixed coefficients in an EXPLICIT neighborhood;
it does not assert that every solution can be normalized into that
neighborhood. **AUTHOR PROOF, unreviewed.** The unrestricted bc!=0
exclusion, and hence the full B16 mission, remain OPEN.

    TERMINAL CLAIM: no full bc!=0 solution, every d, both roots/strata.
    ESTABLISHED: [D1] Theorem 1 and its proved positive-Green-kernel
      estimate; [A] Theorem 2's exact high-row construction.
    NEW CLAIM: a quantitative open complex set, including nonzero m,
      is excluded by the actual origin row E4 alone after all high rows.
    FIRST GAP: no argument places arbitrary mixed supports in this set.
    FALSIFIER: violation of the uniform base-gap or coefficient-majorant
      bound; a claimed normalization decreasing arbitrary coefficients.
    FORBIDDEN: continuity without a radius; positivity of complex traces;
      m=0 conclusion advertised as m!=0; finite tests as uniform proof;
      c=mu3; inversion of a possibly zero free coefficient outside its chart.
    CHECK: check_r8_dense_neighborhood.py, including the adjacent [D1]
      checker; 90 PASS, 0 FAIL, 12.281 s, with a 55-second total cap.

Branch: worker/r8-bc-many-point-gpt-6-astra-pro-20260916.
Base head: a8d3b9bd1b75ac9ab1a4d58b43ac88652c77a61b.
Main read: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
References relative to this directory:
[D1] r8-bc-dense-drop-one-gpt-6-astra-pro-20260916.md, Sections 1--5.
[A] r3-resj-uniform-gpt-6-astra-pro-A-20260914.md, Theorem 2.
[O] r8-bc-support-band-exclusions-gpt-6-astra-pro-20260916.md.
The parameter called c in the miner's presentation is m HERE; the
geometric c in every statement below is [y^2]A, not that parameter.

## 1. Explicit theorem on the complex coefficient space

Write

    q=y^d+sum_(r=1)^(d-2) p_r*y^(d-r)+m,
    B_d=32*d^3,
    eta_d=1/(2^69*d^8*B_d^(8d)).                         (1)

**Theorem 1.** Every full normalized solution with p_1!=0 satisfies

    max( |m/p_1^d|, max_(2<=r<=d-2)|p_r/p_1^r| ) > eta_d. (2)

In particular the CLOSED polydisc with the reverse weak inequality is
empty of full solutions. No bc!=0 assumption is needed for this stronger
local assertion. Both leading roots, both m strata, all complex phases,
and every zero stratum of the OTHER coefficients are retained.
There is no assumption about the locations or multiplicities of A's roots.

Weighted dilation with h=p_1 sends

    qbar(Y)=h^(-d)q(hY), Abar(Y)=h^(-2d)A(hY),
    mbar=m/h^d, bbar=b/h^(2d-1), cbar=c/h^(2d-2),
    Ebar(Y)=h^(-4d)E(hY).                               (3)

It fixes a and makes pbar_1=1. Thus it suffices to consider the d-2
complex variables xi=(pbar_2,...,pbar_(d-2),mbar). It does NOT change the
ratios in (2), so (3) cannot shrink a point outside the asserted region.
The p_1=0 chart is left untouched, not removed from the mission.

Let R4(xi) denote [Y^4]Ebar AFTER [A]'s full high-row construction.
That construction is polynomial in xi, since all its divisors are
nonzero constants. The proof supplies uniform constants g_d and M_d with

    |R4(0)| >= g_d=2^(-55)*d^(-7),
    |R4(xi)| <= M_d=2^12*B_d^(8d) on |xi_i|<=1.          (4)

Sections 2--3 prove (4). On the half-unit polydisc, the one-variable
Cauchy integral formula in each coordinate, on a circle of radius 1/2,
gives |partial_i R4|<=2M_d. Integrating the derivative along t*xi,
0<=t<=1, gives

    |R4(xi)-R4(0)| <= 2(d-2)M_d*max|xi_i|
                  <= 2d M_d eta_d = g_d/2.              (5)

Since eta_d<1/2, this estimate applies throughout the stated polydisc.
Consequently |R4(xi)|>=g_d/2>0 there, contradicting E=0. QED.
The analytic estimate uses absolute values only; it does not assume
real coefficients, a positive trace form, or a real-rooted divisor.

## 2. A uniform lower bound for the one-drop residual gap

Use [D1]'s notation theta, epsilon, C, beta, rho, e, N, ell, l_r, U_r,
K, Q8 and the positive causal Green kernels of its Section 3. At xi=0,

    -R4(0)=G_d=6K*l_N*l_(N-2)+2*l_(N-1)^2
              >=2*l_(N-1)^2.                            (6)

Both terms are positive by [D1]. We now make its positivity quantitative.

**Lemma 2.** For every integer d>=4 and either leading root,

    G_d >= 2^(-55)*d^(-7).                               (7)

Proof for positive a, theta<=-2 (d>=12 on this branch). Strengthen
[D1]'s bound e*C^2<4 to e*C^2<15/4. Indeed the numerator
(15/4)(C-2)-beta(beta-1), at theta=-2-z, equals

    9z^2+(57/2)z+15/2 > 0, z>=0.

The initial possible relative decrease delta satisfies delta<1/C and
ell<C/2. Thus its loss is less than 1/2; the Volterra potential loss is

    e*ell*(ell+1)/2 < 15/32.

The proof of [D1] (12) therefore gives a homogeneous base solution
at least U_4/32 throughout the window. If delta<=0, the stronger
increasing-base estimate applies instead. Every forcing contribution is
nonnegative because the causal Green kernels are positive. Hence

    U_r >= U_4/32,                   4<=r<=N.             (8)

For negative a, theta>=4 (d>=48), improve the bound for products of
mu_r from 2 to 8/5. Its square is bounded by
(C-4)/(C-N)<C/(C-N)<64/25, because

    [64(C-N)-25C]_(theta=4+z)=84z^2+438z+472 > 0.

[D1] proves lambda_N*ell*(ell+1)<1. The Volterra loss is therefore
less than 4/5. Its base is increasing, so U_r>=U_4/5; in particular
(8) holds on this branch too. These are bounds for the homogeneous base
and its Green response, NOT the unsupported assertion U_r<=W_r for
the full nonlinear solution. The nonlinear contribution has the correct
nonnegative sign and is added after the homogeneous estimate.

For both analytic ranges, Q8>=1000*|theta|^8. For an explicit polynomial
certificate, the coefficients in descending order of Q8-1000theta^8 are

    at theta=4+z:
      2456,69952,865568,6071200,26366420,72466006,
      122776575,116810640,47517663;
    at theta=-2-z:
      2456,47936,403232,1913312,5608340,10407050,
      11943123,7750044,2176779.

All are positive. Also |2theta-1|>=|theta|, and the absolute values of
[D1] (13)'s denominator factors are bounded respectively by

    6theta^2, 8theta^2, (8theta^2)^2, (16theta^2)^4.

It follows directly from that formula for l_4 that

    |l_4| >= [3000/(4*6*8*64*16^4)]*|theta|^(-7)
           > 2^(-19)*|theta|^(-7).

Since rho<2 and theta^2=d/3,

    U_4=|l_4|/rho^4 > 2^(-23)*d^(-7/2),
    |l_(N-1)|=rho^(N-1) U_(N-1) >=2^(-28)*d^(-7/2).

Equation (6) proves (7) throughout the two analytic ranges.

The finite complement is d=4..47, both roots (a superset of the required
remaining cases). The exact outward-rounded dyadic algorithm of [D1]
computes an interval for G_d-g_d whose lower endpoint is strictly
positive in EVERY case. It uses integer arithmetic and denominator
2^2048; no float determines a sign. check_r8_dense_neighborhood.py
replays all these finite certificates after the complete [D1] checker.
This supplies the finite part of the proof, not an extrapolation in d.
QED.

## 3. A coefficient majorant for arbitrary complex mixed data

**Lemma 3.** On the normalized unit polydisc |xi_i|<=1, every coefficient
of the reconstructed Abar has absolute value <=H=B_d^(4d). Moreover
|R4(xi)|<=2^12 H^2.

Proof. Suppress bars and write z=1/y, q=y^d Q(z), A=y^(2d)L(z).
Every coefficient of Q has absolute value <=1, including Q_0=Q_1=1
and its last coefficient m. Put kappa=6-8d. For 1<=r<=N=2d-1,
[A]'s numerator is precisely

    H_r=(kappa+2r)[z^r]L_<r^2 -3[z^r]L_<r Q^2
       +3m[z^(r-d)]L_<r Q +3/8[z^r]Q^4
       -3m/4[z^(r-d)]Q^3.                               (9)

The ordinary divisor is alpha_r=(12-16d+4r)a-3; at r=N the
ACTUAL divisor is instead 3theta. For 1<=r<=N, |alpha_r|>=1.
It suffices to check the last, smallest absolute value:

    |alpha_N|=(6theta^2-6theta+1)/|2theta-1| >=1.

For theta>=1, subtracting the positive denominator gives
2(3theta-1)(theta-1)>=0. For theta<=-1 the analogous numerator is
6theta^2-4theta>0. Earlier absolute values are larger because C>r.
The actual final divisor has absolute value 3|theta|>3.
Also |a|<=1/4. These estimates treat both roots separately and cover
every degree d>=4, including degrees where the roots are rational.

We prove by induction |a_r|<=B_d^(2r-1), 1<=r<=N. The a_0 term is
bounded by 1/4. At step r, with the new coefficient absent from L_<r,
each of the five terms in (9) is bounded by B_d^(2r-2) times,
respectively,

    16d^2, 18d^2, 6d, 2d^3, 4d^2.                       (10)

Here the first bound uses |kappa+2r|<=8d and fewer than 2d products
of two earlier positive coefficients. For the second, each coefficient
of Q^2 has at most 3d summands and there are fewer than 2d L-coefficients.
The third has at most 2d summands. The fourth uses
[z^r](1-z)^(-4)=binom(r+3,3)<=(3d)^3/6 since r<=2d-1,d>=4;
its scalar 3/8 leaves less than 2d^3. The fifth is bounded by the
corresponding binom(r-d+2,2) estimate. Negative-index coefficients
are zero; these bounds do not assume they are present.

Their sum is 38d^2+6d+2d^3<16d^3<B_d. Dividing by a scalar of
absolute value >=1 proves the induction. The initial low coefficient
A(0)=-m^2/4 is also bounded, so every coefficient, including b and c,
is bounded by H=B_d^(4d).

Finally use the ORIGINAL square, not a guessed residual formula:

    B0=mq/4-by/6,
    E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2+mc*y^2q+2bc*y^3.

For coefficient indices 0..4, |B0_i|<=H and
|(A-q^2/4+B0)_i|<=3H: each q^2 coefficient has at most five terms
of absolute value <=1, and H>=5/4. The six contributions to |E4|
are bounded by

    270H^2, 40H^2, 30H^2, 4H^2, H^2, 0,

respectively. The derivative term uses sum_(j=1)^4 j=10. Thus
|E4|<=345H^2<2^12H^2. This proves Lemma 3 and completes (4).
QED.

## 4. One-active-drop corollary and why this is not all of B16

**Corollary 4.** For every d>=4 and both leading roots, no full
normalized m=0, bc!=0 solution has at most ONE active drop coefficient.

Proof. Drop 1 is excluded by [D1], including all complex values of its
coefficient. For a single drop r>=2, high-row homogeneity gives b of
weight 2d-1 and c of weight 2d-2, both polynomials in p_r alone.
Nonzero b and c would therefore require r to divide two consecutive
integers, impossible. With no active drop, the high rows give b=c=0.
This uses [A]'s polynomial construction, not the stronger assertion
that the unrestricted residual ideal is primary. QED.

The neighborhood theorem goes beyond that one-dimensional family:
it allows every other drop coefficient and m to be nonzero complex
numbers in the stated bounds. However these weighted ratios are
invariants of dilation. No covering theorem puts the full coefficient
space inside the displayed neighborhood or its allowed dilates.
In particular the p_1=0 chart, large ratios, and arbitrary m!=0
remain genuine open parts of the terminal claim.

## Controls, predictions, and first gap

The checker reconstructs the original square under complex weighted
dilation, proves all fixed polynomial inequalities, certifies the finite
gap cases by outward integer arithmetic, and replays the complete [D1]
checker, including its original-square ascending-y oracle at both d=12
roots and its bracket/homogeneous controls. Exactly 90 PASS, 0 FAIL,
12.281 s locally; the two scripts together enforce a 55-second cap.
The dependent checker check_r8_dense_drop_one.py has SHA256
80d26ad27083d200df4b7625c1d12518356b0b1a0da76e44dc2b720456c198c8.

No mathematical prediction failed in this checkpoint. The radius is
intentionally conservative and is not described as optimal. There is
no claim that the low-row scalar is nonzero everywhere in coefficient
space. No rational Groebner computation was performed.

The four chart controls (completion f+alpha*w, finite-row family,
(32,48) near-Keller pair, extreme-row control) remain upstream scope
checks, not executed images in this GGV coefficient chart. Their full
replays are NOT counted in the 90 checks. No descent/perfect-power
argument is introduced. Independent review and the repository-wide
gate remain with the controller; neither has been run here.

**First gap:** prove incompatibility outside the explicit normalized
polydisc, including general p_1=0 and arbitrary m!=0. Holomorphic
continuation of a nonzero value does not preclude zeros elsewhere;
that inference is forbidden and is not used in Theorem 1.
