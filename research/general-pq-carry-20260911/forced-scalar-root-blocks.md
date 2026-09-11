# Universal forced-scalar root-block boundary

11 September 2026. AUTHOR PROOF; independent review pending. This records the exact point at which multiplication by the approximate root crosses the prescribed nonzero scalar tail. It is valid for the full D-adic remainder state and prevents the post-scalar zero-tail error that was corrected in the p=6 calibration.

## Setup

Let

    n=beta*p,       beta>=2,

and let A(z,t) be monic and depressed of t-degree n. Let D be its unique monic approximate p-th root of t-degree beta, so

    A=D^p+R,
    deg_t R < (p-1)beta.                                  (1)

Retain fixed Magnus constants and write

    S=B+S_-,
    S_-=sum_(ell>=n-1) T_ell(z)t^-ell,                    (2)

with the actual forced-scalar conditions

    T_1=...=T_(n-2)=0,
    T_(n-1)=sigma(z) !=0.                                 (3)

On an actual residual Keller branch sigma=eta z^(beta-alpha), but the first part of the theorem does not need that explicit monomial form.

## 1. D is depressed

Write

    D=t^beta+d_1 t^(beta-1)+... .

The coefficient of t^(n-1) in D^p is p d_1. By (1), R has degree at most

    (p-1)beta-1=n-beta-1<n-1,

while A is depressed. Hence

    p d_1=0,

and characteristic zero gives

    **d_1=0.**                                             (4)

Thus D^p has zero t^(n-1) coefficient.

## 2. Exactly p-1 zero root blocks

For 1<=j<=p-1,

    deg_t D^j=j beta <=(p-1)beta=n-beta<=n-2.             (5)

Every term of D^j S_- therefore has negative t-degree. Consequently

    **[D^j S_-]_+=0,          1<=j<=p-1.**                (6)

This statement is independent of the size or D-adic shape of R.

## 3. The p-th block is the forced scalar carrier

At j=p, only the terms T_(n-1)t^(1-n) and T_n t^-n can reach nonnegative degree after multiplication by D^p.

The leading monomial t^n in D^p gives

    T_(n-1)t,

while the possible constant contribution from the same T_(n-1) term is its product with the t^(n-1) coefficient of D^p, which vanishes by (4). The T_n term contributes its coefficient through the leading t^n monomial.

Therefore

    **[D^p S_-]_+ = sigma t + rho,**                      (7)

with

    **rho=T_n.**                                          (8)

No later tail can contribute because its index is >n.

## 4. On an actual branch rho is a complex constant

The post-scalar differential recursion already proved in
`tail-differential-recursion.md` gives

    T'_n=0.                                                (9)

Over C(z), the constant field is C. Hence on an actual complex branch with fixed Magnus constants,

    **rho in C.**                                         (10)

Thus the first p-1 root blocks are genuine zero equations, while the p-th root block is a degree-one polynomial whose slope is the prescribed nonzero scalar tail and whose constant term is one complex integration constant.

## 5. Genuine (72,108) consequences

For the cheapest surviving total-degree tuple

    (alpha,beta,p,q)=(4,5,8,12),
    n=40, m=60,

one has

    [D^j S_-]_+=0,       j=1,...,7,

and

    [D^8 S_-]_+=sigma t+rho,
    sigma=eta z,
    rho in C.                                              (11)

For the next tuple

    (alpha,beta,p,q)=(5,7,6,9),

one has five zero root blocks and the sixth forced-scalar carrier.

## 6. Scope

Equation (6) does NOT say that Laurent tails after T_(n-1) vanish. It says only that they cannot enter the polynomial part before the p-th multiplication by D. At and beyond the p-th block they are constrained by the differential recursion and carry equations, not set to zero.

This theorem applies to the complete D-adic remainder calculus in `full-d-adic-block-calculus.md` and should be used as the stopping boundary for every block/carry derivation.
