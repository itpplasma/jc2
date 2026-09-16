# R9-07 actual-source difference-of-squares factor identity

Status: AUTHOR PROOF of an exact algebraic identity in the FULL corrected equation. This is a new characteristic-zero attack surface; it is not yet a source-fibre exclusion.

## Setup

Use the corrected scalar equation in the collision-free notation

    m=q(0),
    b=A'(0),
    c=[y^2]A,

and impose the actual source representative

    c=-3b,
    mu1=mb,
    mu0=-b^2.                                              (1)

Thus

    E=6(A-q^2/4+m q/4-b y/6)^2
      -4yAA'
      -6(m q/4-b y/6)^2
      +b y q^2
      -3mb y^2 q
      -6b^2 y^3.                                          (2)

The full corrected equation is `E=0`.

Define

    F=4A-q^2,
    R=mq-2by,
    G=F+2R=4A-q^2+2mq-4by.                               (3)

## Theorem 1: exact completed-square identity

One has the polynomial identity

    3(F+R)^2 - 8E
      =32yA(A'-b)+3R^2+24b y^2(mq+2by).                  (4)

### Proof

Multiply the square in (2) by `8`. Since

    A-q^2/4+m q/4-b y/6
      =(3F+3mq-2by)/12,

its contribution is

    48(A-q^2/4+m q/4-b y/6)^2
      =(3F+3mq-2by)^2/3.                                 (5)

Likewise

    48(mq/4-by/6)^2=(3mq-2by)^2/3.                       (6)

Expanding the difference of (5)-(6), collecting the explicit source terms in (2), and regrouping `F=4A-q^2` gives exactly (4). Equivalently, a direct expansion of the difference between the two sides cancels coefficientwise in the polynomial ring `Z[1/3][A,A',q,m,b,y]`. No differential equation other than the definition of `A'` enters the algebraic completion. QED.

For a FULL solution `E=0`, subtracting `3R^2` from (4) and using

    (F+R)^2-R^2=F(F+2R)=FG

produces the source-specific factor equation

    3 F G
      =8y [4A(A'-b)+3b y(mq+2by)].                       (7)

Thus every actual-source solution satisfies

    3(4A-q^2)(4A-q^2+2mq-4by)
      =8y[4A(A'-b)+3b y(mq+2by)].                         (8)

No root classification, localization, or relaxed equation is used.

## 2. Marked-origin structure

The corrected marked jets are

    q=m+O(y^2),
    A=-m^2/4+b y-3b y^2+O(y^3).                           (9)

Hence

    F(0)=-2m^2.                                           (10)

For `m!=0`, the second factor has exact marked order

    G=-12b y^2+O(y^3),                                    (11)

because the constant and linear terms cancel while `b!=0` on the actual source. Therefore

    K=G/y^2                                                (12)

is a polynomial with

    K(0)=-12b!=0.                                         (13)

Equation (7) becomes, without any singular quotient,

    3y F K
      =8 [4A(A'-b)+3b y(mq+2by)].                         (14)

The bracket on the right is automatically divisible by `y`; (14) is the exact quotient identity.

For `m=0`, both factors have positive origin order and the identity degenerates to the already separated zero-source geometry. Therefore (11)-(14) are principally a nonzero-source tool.

## 3. Root equations with no hidden zero-q case

Let `alpha!=0` be a root of `F`. Then

    4A(alpha)=q(alpha)^2.                                  (15)

At such a root `q(alpha)` cannot vanish. Indeed, if `q(alpha)=0`, then `A(alpha)=0`, and (7) reduces to

    0=24b^2 alpha^2(2b alpha)=48b^3 alpha^3,

which is impossible because `b,alpha!=0`.

Consequently every nonzero `F`-root satisfies the legitimate rational root equation

    q(alpha)^2 (A'(alpha)-b)
      +3b alpha(m q(alpha)+2b alpha)=0.                   (16)

No division was used to obtain (16); the nonvanishing of `q(alpha)` merely permits later normalization if useful.

Similarly, a nonzero root `beta` of `G` satisfies

    4A(beta)=q(beta)^2-2m q(beta)+4b beta,                 (17)

and the same right-hand bracket in (7) vanishes there. These two root sets are coupled because

    G-F=2mq-4by                                            (18)

has degree only `d`, while each of `F,G` has degree `2d` generically.

## 4. Immediate gcd consequence

If `alpha` is a common nonzero root of `F` and `G`, then (18) gives

    m q(alpha)=2b alpha.                                  (19)

Substituting this into (16) and using (15) gives

    q(alpha)^2(A'(alpha)-b)+12b^2 alpha^2=0.              (20)

Together with `q(alpha)=2b alpha/m` this becomes

    A'(alpha)-b=-3m^2,                                    (21)

for `m!=0`.

Thus common roots are not discarded: they are an explicit contact stratum satisfying (15),(19),(21). A proof that `gcd(F,G)=1` would need to exclude this stratum; it is not assumed here.

## 5. Why this is potentially useful

The pair `(F,G)` has three special features simultaneously:

1. both have top degree `2d`, but their difference has degree only `d`;
2. `F` is nonzero at the marked origin while `G/y^2` is a marked unit when `m!=0`;
3. their product is controlled by one first-order differential bracket through (7).

This is closer to a polynomial `abc`/Stieltjes configuration than the raw square equation. In particular, a resultant or subresultant of `F,G` can be rewritten through the much lower-degree polynomial `mq-2by`, while the derivative condition (16) constrains every `F` root.

What is NOT proved is coprimality, squarefreeness, or a degree contradiction. Root counting without the derivative condition would be insufficient.

## PERSISTENCE DECISION

FOLLOW THROUGH on the characteristic-zero factor pair. Next executable step: eliminate `A` and `A'` from (15)-(16) to obtain a denominator-free congruence modulo `F`, then combine it with `G-F=2(mq-2by)` to derive a subresultant/resultant identity of degree at most `d`. If the congruence collapses to the original square, record the tautology and pivot to the finite-module source norm rather than duplicate it.
