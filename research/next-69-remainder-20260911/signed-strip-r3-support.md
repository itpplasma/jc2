# Signed-strip support bound for the third Euclidean remainder

11 September 2026. AUTHOR PROOF conditional only on the recorded signed-strip
polynomial-descent theorem; independent review pending. This is a finite-support
reduction, not a contradiction or unrestricted JC2 proof.

## 1. Filtered polynomial division

For N>=0 let F_N be the C-vector space of polynomials H(x,w) satisfying

    deg_x [w^j]H <= N-j                                  (1)

for every j, with the convention that absent coefficients are ignored. Thus
F_N consists exactly of polynomials of ordinary total degree at most N in
(x,w).

If G is monic of w-degree d and G in F_d, and H in F_N, then monic Euclidean
division in w,

    H=QG+R,       deg_w R<d,

satisfies

    Q in F_(N-d),       R in F_N.                        (2)

Proof. Descending division cancels the current highest w^k term of H by a
coefficient whose x-degree is at most N-k, multiplied by w^(k-d). This quotient
term has total degree at most N-d. Multiplication by every lower coefficient
of G stays inside F_N. Induction on k proves (2).

## 2. Signed-strip normalization

Use the actual residual chart

    Delta=beta-alpha,
    x=z^beta,
    w=z^Delta t=xy+kappa,
    n=beta*p.

The signed-strip descent theorem gives

    Ahat(x,w)=z^(Delta*n) A(z,w/z^Delta) in C[x,w]

with

    Ahat in F_n.                                         (3)

Let D be the unique monic approximate p-th root of A, of t-degree beta. Define

    Dhat=z^(Delta*beta) D(z,w/z^Delta).                  (4)

The usual approximate-root coefficient recursion determines the coefficient
of w^(beta-j) in Dhat polynomially from the first j coefficients of Ahat, with
weighted coefficient degree j. Since (3) bounds the x-degree of those input
coefficients by their weights,

    Dhat in C[x,w] and Dhat in F_beta.                   (5)

No coefficient localization is used; only division by nonzero integers occurs.

## 3. Filtered quotient chain

Write

    A=D^p+R,       R=LD+E.

Define the hatted Euclidean objects by

    Rhat  =z^(Delta*n) R(z,w/z^Delta),
    Lhat  =z^(Delta*(n-beta)) L(z,w/z^Delta),
    Ehat  =z^(Delta*n) E(z,w/z^Delta).                   (6)

Equations (3),(5) give Rhat in F_n. Monic division by Dhat and (2) give

    Lhat in F_(n-beta).                                  (7)

For the p=6 quotient chain put

    Pi=(3/8)[L^2/D]_+,
    N =[L Pi/D]_+,
    Q =[L N/D]_+,
    R3=L N-DQ.

The same scaling/division argument gives

    Pihat=z^(Delta*(2n-3beta)) Pi(z,w/z^Delta)
          in F_(2n-3beta),

    Nhat =z^(Delta*(3n-5beta)) N(z,w/z^Delta)
          in F_(3n-5beta),

    Qhat =z^(Delta*(4n-7beta)) Q(z,w/z^Delta)
          in F_(4n-7beta).                               (8)

Finally

    R3hat=z^(Delta*(4n-6beta)) R3(z,w/z^Delta)
          =Lhat*Nhat-Dhat*Qhat
          in F_(4n-6beta).                               (9)

The exponents are multiples of beta because n=beta*p, so all displayed
scaling factors are integral powers of x=z^beta.

## 4. Constant coefficient support

Write

    R3(z,t)=sum_(j=0)^(beta-1) r_j(z)t^j.

Source-root invariance of R3 gives

    r_0(zeta z)=r_0(z),          zeta^beta=1,

hence

    r_0 in C(x).                                         (10)

The w^0 coefficient of (9) is

    x^(Delta*(4p-6)) r_0(x).                             (11)

Since R3hat is polynomial and belongs to F_(4n-6beta),

    x^(Delta*(4p-6))r_0(x) in C[x],
    deg_x <= 4n-6beta=beta*(4p-6).                       (12)

Equivalently the Laurent support of r_0 is contained in

    -(4p-6)Delta <= exponent_x(r_0) <= (4p-6)alpha.      (13)

Thus the remaining coefficient-field scalar carry is finite-dimensional under
actual polynomial descent.

## 5. Current p=6,beta=9 instance

For p=6 one has 4p-6=18. Therefore

    x^(18Delta) r_0(x) in C[x],
    deg_x <= 18beta.                                     (14)

At beta=9,

    supp_x(r_0) subset [-18Delta, 18alpha].              (15)

Together with `triangular-r3.md` and `tail-differential-recursion.md`, the
beta=9 degree-16 frontier is therefore controlled by:

- fixed prior quotient data Pi,N,Q;
- one complex post-scalar constant rho=T_54;
- a uniquely determined nonconstant part of R3;
- one invariant r_0 lying in the finite Laurent band (15), tied to rho by the
  constant coefficient of the forced-scalar carrier.

This does not yet force r_0 to be constant or zero.

## 6. Next use

The forced carrier itself is

    sigma t+rho=eta w+rho,

which has no x-dependence in the (x,w) chart. By contrast, the hatted
expression from which it is assembled has a priori a much larger finite
x-support. Therefore every nonconstant x-coefficient in that expression must
cancel.

A concrete next attack is to write the constant-in-w coefficient of the hatted
carrier using (8)-(12), compare its top and bottom x-powers, and combine those
conditions with the two proper-power endpoint initial systems. This is now a
finite Laurent-coefficient problem rather than an unrestricted rational
function problem.
