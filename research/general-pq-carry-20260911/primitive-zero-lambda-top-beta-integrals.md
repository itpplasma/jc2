# A beta-step top-coefficient integral ladder in the primitive lambda=0 square core

11 September 2026. AUTHOR PROOF; independent review pending. This extends the
single leading first integral to the first full source-character block.
Original unrestricted JC2 remains OPEN.

## 1. Setup

Keep the primitive lambda=0 first-intermediate-band system

    N^2=H Q+R,
    [N,Q]-2H_zR_t=(8/3)J,                               (1)

with

    deg H=g=beta*d,
    deg N=s,
    g/2<=s<2g/3,
    R=c t^r+lower,
    c in C*,
    r=beta*k>0.                                          (2)

Assume the non-descent branch of the degree-collapse theorem, so

    deg H_z<=h:=3s-g-r.                                  (3)

Write

    N=sum_(i>=0) n_i t^(s-i),
    n_0=u!=0.                                             (4)

Because H=P(t^beta)+U with deg U<=h, every coefficient of H in the range

t^(g-1),...,t^(g-beta+1)

is zero.  Therefore the first beta coefficients of the Euclidean quotient Q
are exactly those obtained by dividing N^2 by t^g:

    Q=sum_(j=0)^(beta-1) q_j t^(2s-g-j)+lower,
    q_j=sum_(a+b=j)n_a n_b,                              (5)

for every j<beta for which the displayed t-degree is interpreted in the usual
formal top-coefficient sense.

Put

    C_j=sum_(a+b+c=j)n_a n_b n_c,                        (6)

so C_j is the j-th top coefficient of N^3/t^g.

## 2. Top beta coefficients of [N,Q]

Let

    M=3s-g-1.

For 0<=j<beta, the coefficient of t^(M-j) in [N,Q] is

    **-(g/3) C_j'.**                                     (7)

Proof.  Using (5), the coefficient is

    sum_(i+k=j) [
      n_i' (2s-g-k) q_k
      -(s-i)n_i q_k'
    ].                                                   (8)

Expand q_k as the two-fold convolution of the n_a.  Fix an ordered triple
(i,a,b) with i+a+b=j and put the z-derivative on n_i.  In the first term its
weight is

    2s-g-(a+b).

In the second term the derivative can arise from either factor of q_k; after
renaming the differentiated index to i, the two weights are

    -(s-a) and -(s-b).

Their sum is

    2s-g-(a+b)-(s-a)-(s-b)=-g.                           (9)

Hence (8) equals

    -g sum_(i+a+b=j)n_i' n_a n_b.

But by symmetry

    C_j'=3 sum_(i+a+b=j)n_i' n_a n_b,

which proves (7).

This is an exact coefficient identity; no genericity or division by a
coefficient is used.

## 3. Only the top R monomial enters before the beta-th step

Since R lies in C[t^beta], its next term below c t^r has degree at most
r-beta.  Therefore for 0<=j<beta the coefficient of t^(M-j) in H_zR_t can
only come from c t^r.  Write v_m(z) for the coefficient of t^m in H and set
v_m=0 for m<0.  Then

    [t^(M-j)] H_zR_t = r c v_(h-j)'.                     (10)

Whenever M-j>0, the right side of (1) contributes no t^(M-j) coefficient.
Equations (7),(10) therefore give

    -(g/3)C_j' -2 r c v_(h-j)'=0.                        (11)

Thus:

    **(g/3)C_j+2 r c v_(h-j)=K_j in C**                  (12)

for every

    0<=j<beta,  M-j>0.                                   (13)

For j=0 this is the previously proved leading first integral.

## 4. Source character kills all but at most one K_j

The source-root action gives the coefficient n_i of t^(s-i) character

    zeta^(-alpha(s-i)).

Hence every term of C_j has character

    zeta^(-alpha(3s-j)).                                 (14)

The coefficient v_(h-j) has character

    zeta^(-alpha(h-j)).

Because

    h=3s-g-r

and both g,r are divisible by beta, (14) is the same character.  Therefore the
whole left side of (12) has one source character.

A nonzero complex constant has trivial character.  Since gcd(alpha,beta)=1,

    **K_j=0 unless beta divides (3s-j).**                 (15)

Among j=0,...,beta-1 there is exactly one congruence class

    j == 3s mod beta                                     (16)

where a nonzero K_j is even allowed.  Thus in a full beta-block at least
beta-1 of the integrals (12) are homogeneous.

If j>h, then v_(h-j)=0.  In that case (12) says C_j itself is constant, and
unless (16) holds it forces

    **C_j=0.**                                            (17)

## 5. Genuine frontier examples

For beta=5,g=20,s=11 one has M=12.  All five j=0,...,4 equations are above the
scalar row.  The only potentially nonzero integration constant is j=3.
Therefore four of the five top relations are homogeneous.

For beta=7,g=21,s=11 one has M=11.  All seven j=0,...,6 equations are above the
scalar row.  The only potentially nonzero integration constant is j=5.  In the
degree-7 remainder branch h=5, equation j=6 has v_(h-j)=0 and hence forces

    C_6=0.                                                (18)

This supplies an algebraic top-coefficient constraint before any lower tail or
endpoint computation.

## 6. Significance and next step

The first-intermediate square core is no longer governed by one isolated
leading integral.  It has a beta-step triangular top block whose integration
constants are almost entirely killed by the actual source character.

The next exact attack is to combine these homogeneous equations with the
Euclidean identity N^2=HQ+R.  In the cheap beta=5 and beta=7 frontiers this
reduces the surviving top coefficients to a finite algebraic system.  A
contradiction, a vanishing coefficient of R, or a lower-degree Keller descent
at that stage closes the corresponding stratum.

No post-scalar tail is set to zero in this argument.
