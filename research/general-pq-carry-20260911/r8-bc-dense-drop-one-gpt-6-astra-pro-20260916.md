# R8-4: nonlinear disconjugacy excludes the dense-semigroup one-drop family

**Hypotheses and scope.** Work over C in the corrected normalized GGV
system, with m=mu3=0, q monic of degree d>=4, q(0)=q'(0)=0,
deg A=2d, A(0)=0, b=A'(0), c=[y^2]A, and the COMPLETE equation E=0
below. Both roots of F_d(a)=(6-8d)a^2-3a+3/8 are retained.
The theorem excludes q=y^d+u*y^(d-1) with EVERY complex u!=0, not just
real coefficients. It makes no assumption on A's roots or multiplicities.
**AUTHOR PROOF, unreviewed**; the general bc!=0 mission remains OPEN.

    TERMINAL CLAIM: exclude every full bc!=0 solution, all d>=4,
      both leading roots and both m strata.
    ESTABLISHED: [A] Theorem 2's exact descending construction;
      [O] Theorem 1's original-square origin row E4.
    NEW CLAIM: the entire one-active-drop-1 family is empty for u!=0.
    FIRST GAP: arbitrary mixed supports and m!=0 are not reduced to it.
    FALSIFIER: a failed strict sign in the stated finite window, or a
      failed Volterra bound; a sign beyond that window is NOT claimed.
    FORBIDDEN: positivity of complex coefficients; formal completion as
      polynomial solution; finite samples as a uniform proof; replacing
      the actual b pivot by the ordinary source-free pivot; c=mu3.
    CHECK: check_r8_dense_drop_one.py; original-square oracle, exact
      dyadic finite certificates, fixed polynomial identities; <55 s.

Branch: worker/r8-bc-many-point-gpt-6-astra-pro-20260916.
Preceding head: 58784368248c57e2fb105341904e17c4304dab49.
Main read: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
References, relative to this directory:
[A] r3-resj-uniform-gpt-6-astra-pro-A-20260914.md, Theorem 2.
[O] r8-bc-origin-window-gpt-6-astra-pro-20260916.md, Section 1.
[S] r8-bc-support-band-exclusions-gpt-6-astra-pro-20260916.md.

## 1. Statement and the actual contradiction

Put B=-by/6. The original equation, specialized only to m=0, is

    E=6(A-q^2/4+B)^2-4yAA'-6B^2+byq^2+2bc*y^3.          (1)

**Theorem 1.** Under the hypotheses above, u must be zero if
q=y^d+u*y^(d-1). In particular this whole closed family contains no
bc!=0 solution, for any d>=4, either leading root, any complex u.

The semigroup Gamma=<1> is all of N, so [S]'s missing-weight argument
cannot exclude ANY nonzero-u point in this family. The present proof is
an amplitude/sign obstruction after extracting the common complex phase,
not another missing-weight argument.

Set theta=1/2-1/(8a), so d=3theta^2 and

    a=1/(4(1-2theta)), epsilon=sign(theta),
    N=2d-1, kappa0=6-8d.

Both theta are real and |theta|>1. Form the SOURCE-FREE formal response
L(z)=sum l_r*z^r, l_0=a, to q=y^d(1+z), z=u/y:

    kappa0*L^2+4zLL'-3(1+z)^2 L+3(1+z)^4/8=0.          (2)

Only l_0,...,l_N will be used. The scalar pivot for l_r is

    alpha_r=(12-16d+4r)a-3.

The actual descending construction gives, for 2<=j<=2d,

    [y^j]A=l_(2d-j)*u^(2d-j),
    b=K*l_N*u^N, K=alpha_N/(kappa0*a-3/2)>0.            (3)

Indeed source terms first enter at drop N; there the pivot changes to
kappa0*a-3/2=3theta, exactly [A]. Both alpha_N and 3theta have sign
epsilon. NO assertion is made that (2) remains the actual equation after
that row. This distinction is essential.

**Lemma 2 (finite-window sign theorem).** For every d>=4, BOTH roots,

    epsilon*(-1)^r*l_r > 0,              3<=r<=N.        (4)

The proof occupies Sections 2--5. Once (4) holds, [O] or direct expansion
of (1) gives

    E4=-(6b*[y^3]A+2c^2)
       =-[6K*l_N*l_(N-2)+2*l_(N-1)^2]*u^(4d-4)!=0.     (5)

The quantity in square brackets is STRICTLY POSITIVE REAL: N and N-2
are odd, so their two coefficients have the same sign. For complex u,
its nonzero common power is extracted before making any sign assertion.
This proves Theorem 1. At u=0 the high rows instead give b=c=0 and the
homogeneous solutions A=a*y^(2d) remain; that boundary is not discarded.

## 2. A nonlinear recurrence with a small oscillatory potential

Use the following scalar parameters:

    C=12theta^2-6theta, beta=3-6theta, C=beta(beta-3)/3,
    rho=C/(C-1), e=beta(beta-1)/((C-2)C^2),
    N=6theta^2-1, ell=N-4.

C>N and C>2. The first two coefficients of (2) are

    l_1=2a*rho, l_2=a*rho^2*(1+e), alpha_r=4a(r-C).      (6)

These follow by substitution into the first two coefficients of (2).
For r>=5, its remaining terms involving l_0,l_1,l_2 give

    alpha_r*l_r+[2(kappa0+2r)l_1-6]l_(r-1)
      +[2(kappa0+2r)l_2-3]l_(r-2)
      +(kappa0+2r) sum_(i=3)^(r-3) l_i*l_(r-i)=0.       (7)

There are no omitted terms: (1+z)^4 has degree four. Define

    U_r=epsilon*(-1)^r*l_r/rho^r, r>=3,
    Delta_r=U_r-U_(r-1).

Using (6), equation (7) is exactly

    Delta_r=mu_r*Delta_(r-1)-lambda_r*U_(r-2)+F_r,
    mu_r=1-2beta/(C(C-r)),
    lambda_r=[e(C-beta-r)+beta/C^2]/(C-r),
    F_r=-(kappa0+2r)/(4|a|(C-r))
                       *sum_(i=3)^(r-3) U_i*U_(r-i).    (8)

All nonlinear forcing is nonnegative as soon as preceding U_i are
positive. This is valid through r=N, including the ordinary auxiliary
l_N (subsequently corrected by K in (3)). Since kappa0+2N=4-4d<0,
its displayed scalar is strictly positive. Crucially, every i in F_r
is smaller than r. Also

    lambda_r=e+beta(1/C^2-e)/(C-r),
    e-1/C^2=((2/3)beta^2+2)/((C-2)C^2)>0.              (9)

The second-order LINEAR part is mildly oscillatory, not coefficientwise
positive. The next lemma is what prevents its negative term from
invalidating the induction. A naive positive-coefficient induction fails.

## 3. The disconjugacy estimate, proved here

Consider indices r=j+1,...,n and the linear recurrence

    Delta_r=mu_r Delta_(r-1)-lambda_r U_(r-2),
    mu_r>0, 0<=lambda_r<=Lambda.

Suppose every product of consecutive mu_r is <=P, with P>=1, and there
are at most ell steps. Remove the lambda terms and call the resulting
free solution W. Discrete summation gives EXACTLY

    U_n=W_n-sum_r lambda_r U_(r-2) K(n,r),
    K(n,r)=sum_(s=r)^n product_(h=r+1)^s mu_h,
    0<K(n,r)<=P(n-r+1).                                (10)

Empty products are one. This identity follows by solving the first-order
recurrence for Delta and summing; thus it needs no spectral theorem.

If initial U_j>0 and Delta_j>=0, W is positive and nondecreasing.
Before a hypothetical first nonpositive U_n, (10) gives
0<U_k<=W_k<=W_n. Therefore

    U_n >= W_n*[1-Lambda*P*ell(ell+1)/2].               (11)

A bracket strictly greater than zero rules out that first index.
The same proof applies to an impulse with two previous zero values:
its first new U and Delta are both one. Hence all causal Green kernels
are positive on this window under the same bound.

There is a useful decreasing-initial-data version. Suppose P=1,
0<mu_r<=1, initial U_j>0 and Delta_j=-delta U_j with 0<delta.
Then W_k is between U_j(1-delta*ell) and U_j. Applying (10) at a
first nonpositive value yields

    U_n>=U_j*[1-delta*ell-Lambda*ell(ell+1)/2].          (12)

If this bracket is positive, the base solution is positive as well.
Finally, add forcing F_r depending only on earlier positive U_i. Each
such F_r is nonnegative, and the just-proved positive Green kernels
propagate it positively. Duhamel's finite sum or induction now proves
positivity for the NONLINEAR recurrence (8). This is the precise
nonlinear-disconjugacy argument used below.

## 4. Uniform bounds: no degree scan is used here

For compactness write

    P5=432theta^5-972theta^4+726theta^3-153theta^2-40theta+15,
    Q8=3456theta^8-8640theta^7+7200theta^6-864theta^5
             -2220theta^4+1302theta^3-137theta^2-72theta+15.

Directly from the coefficients at r=3,4 of (2),

    l_3=-2(2theta-1)(3theta^2-3theta+1)
       /[(4theta^2-2theta-1)(6theta^2-3theta-1)(C-1)^3],
    l_4=3(2theta-1)Q8
       /[4(4theta^2-2theta-1)(6theta^2-3theta-2)
                           (6theta^2-3theta-1)^2(C-1)^4],
    delta:=U_3/U_4-1=-P5/Q8.                            (13)

### Positive leading a: theta<=-2 (every d>=12 on this branch)

U_3,U_4>0 by (13). Here beta>=15, C-N-beta=2d-2>0, so
0<mu_r<=1 and 0<lambda_r<=e for 5<=r<=N. Furthermore

    delta<1/C,    e*C^2=beta(beta-1)/(C-2)<4,
    ell+1=N-3<C/2.                                     (14)

The first inequality is an explicit rational-polynomial inequality:
its numerator, when theta=-2-z, has coefficients in descending order

    (3456,58752,428400,1740240,4269828,
                      6383316,5515699,2349310,290719),

all positive; its denominator is 6theta(2theta-1)Q8>0.
Q8(-2-z) also has all positive coefficients. For the second inequality,
4-e*C^2=(6theta^2+3theta-7)/(6theta^2-3theta-1)>0;
its numerator at theta=-2-z is 6z^2+21z+11. The last inequality
follows directly from beta>0. Thus

    max(delta,0)*ell+e*ell(ell+1)/2 < 1/2+1/2=1.

Use (11)--(12) with P=1, Lambda=e, followed by the positive nonlinear
forcing argument. This proves (4) for this WHOLE half-line of theta.

### Negative leading a: theta>=4 (every d>=48 on this branch)

P5,Q8>0 on theta>=4, as their expansions at 4+z have strictly positive
coefficients; hence (13) gives U_4>U_3>0. Now beta<0, mu_r>1 and
lambda_r increases with r, so Lambda=lambda_N is valid. Since

    mu_r=1+1/(theta(C-r)), theta>=4, C-r>=1,
    mu_r^2 <= 1+1/(C-r),

consecutive products telescope to at most
sqrt((C-4)/(C-N))<2. The latter follows from
4(C-N)-C=2(6theta^2-9theta+2)>0. Finally

    lambda_N*ell*(ell+1)<1.                             (15)

After substituting the displayed parameters, the numerator of 1 minus
its left side is

    J7=36theta^7-216theta^6+360theta^5-150theta^4
                             -97theta^3+69theta^2+10theta-10,

and its denominator is
2theta^2(2theta-1)(6theta^2-6theta+1)(6theta^2-3theta-1)>0.
The exact positive expansion is

    J7(4+z)=36z^7+792z^6+7272z^5+35850z^4
                    +101183z^3+159609z^2+123394z+30254.

Consequently Lambda*P*ell(ell+1)/2<1. Equation (11) proves positivity
of the base solution and all Green kernels; (8)'s positive forcing
proves (4). This is a uniform analytic estimate, not extrapolation.

## 5. The finite remainder is an exact certificate

The only degrees not covered by Section 4 are d=4..11 at positive a
and d=4..47 at negative a. The checker certifies the stronger finite
list d=4..47 at BOTH roots. It evaluates recurrence (2) by rational
OUTWARD-ROUNDED DYADIC INTERVALS with denominator 2^2048. To initialize
sqrt(d/3), use the integer

    h=isqrt(floor(d*2^4096/3)),
    h/2^2048 <= sqrt(d/3) <= (h+1)/2^2048.

All additions, multiplications and inversions use integer floor/ceiling,
so every interval contains the exact algebraic value by induction.
Every interval for epsilon*(-1)^r*l_r, 3<=r<=2d-1, has STRICTLY
POSITIVE lower endpoint; K and the coefficient in (5) do too.
No floating-point sign, rational Groebner basis, genericity assertion,
or guessed root is used. The complete short algorithm is the certificate.
Independent checks compare interval arithmetic against exact rational
arithmetic and compare the actual original-square descending construction
at BOTH d=12 rational roots against the predicted nonzero origin row.
Thus the finite certificate plus Section 4 proves Lemma 2 for all d>=4.

## 6. Scope, controls, and first gap

This excludes arbitrary complex u, not merely a real slice: the exact
weight (4d-4) is extracted in (5). Only a and the universal response
multipliers are real. It uses the actual high rows and actual E4; formal
solutions violating later descent or source equations are not admitted.
No claim depends on the number, reality, or multiplicity of A's roots.
It therefore genuinely sees the many-simple-root sector in this family.

Executed: 78 PASS, 0 FAIL, under 10 s locally, with a 55-second hard cap.
The checker derives the load-bearing rows from the original square and
verifies all fixed symbolic inequalities independently. Homogeneous u=0
solutions remain at BOTH leading roots; the altered b pivot is checked.
The Abhyankar, triangular-automorphism, and Jacobian-zero brackets are
computed directly and are not mislabeled as normalized GGV solutions.
The completion f+alpha*w, Max finite-row family, (32,48) near-Keller pair,
and extreme-row control remain upstream scope checks: no map to the
present literal q-family is asserted and their full tests are not claimed
as executed. There is no perfect-power or descent inference here.

Prediction record: the earlier alternating-tail SCOUT is now proved at
exactly 3<=r<=2d-1. A constant-ratio positivity barrier failed: the linear
recurrence has a negative term and can have negative discriminant. That
failed shortcut was replaced by (10)--(15), not silently assumed.
A raw symbolic expansion of the two new recurrence checks exceeded the
45-second execution cap; cancellation before expansion repaired the runtime
to 7.820 s without changing any mathematical formula or prediction.
The preliminary square-completion and direct degree-counting approach
produced no contradiction; it is NOT used in Theorem 1.

**First gap for the full mission:** a general Q(z) has more than two
nonzero coefficients. Then the fixed quadratic linear part of (7) and
its nonnegative nonlinear forcing are no longer supplied by this proof.
No reduction of mixed supports or m!=0 to Theorem 1 has been established.
Those are still the exact remaining obligations; B16 is not promoted.
Independent referee review and the repository-wide integration gate
remain with the controller; neither is claimed here.
