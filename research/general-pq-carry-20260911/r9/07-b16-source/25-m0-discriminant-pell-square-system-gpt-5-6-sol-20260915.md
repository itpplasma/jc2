# R9-07 `m0=0` fixed-source discriminant/Pell/square system

Status: AUTHOR PROOF of an exact equivalent reformulation of the FULL zero-source actual-source equation. It is not yet an exclusion theorem.

This checkpoint uses the actual representative

    m0=0,
    b=xi^2!=0,
    c=[y^2]A=-3b,                                         (1)

with `q(0)=q'(0)=0`, `A(0)=0`, `A'(0)=b`.

## 1. Regard the full equation as a quadratic in `R=q^2`

The corrected full equation is

    6(A-R/4-by/6)^2
      -4yAA' -b^2y^2/6 +byR -6b^2y^3=0.                 (2)

After expansion and multiplication by `8/3`, (2) is

    R^2+(-8A+4by)R
      +16A^2-(16/3)byA-(32/3)yAA'-16b^2y^3=0.            (3)

Its discriminant is

    Delta=(16/3)y[8A(A'-b)+3b^2y(1+4y)].                 (4)

Because `R=q^2` is an actual polynomial root, the quadratic identity itself gives

    (2q^2-8A+4by)^2=Delta.                                (5)

No square root has been introduced: (5) is a direct consequence of (3).

## 2. Normalize by the marked unit and expose the canonical cover

Put

    U=A/(by),
    W=q^2/(by).                                           (6)

Then

    U(0)=1,
    U'(0)=-3,
    W=y^3 C(y)^2,                                         (7)

where the ACTUAL source square root `b=xi^2` allows the polynomial

    C=q/(xi y^2),
    deg C=d-2.                                             (8)

Define

    L=(W-4U+2)/2.                                         (9)

Cancelling the common factor `b^2 y^2` in (5) gives the exact differential Pell identity

    3(L^2-z^2)=8U(U-1+yU'),                               (10)

where

    z^2=1+4y.                                             (11)

The degrees in `y` are

    deg U=deg L=p=2d-1,
    deg C=d-2.                                             (12)

At the marked origin

    L(0)=-1.                                              (13)

## 3. Remove the two fixed branch factors

On the quadratic cover `y=(z^2-1)/4`, define

    M(z)=(L(y(z))+z)/(z-1).                               (14)

This is a polynomial: at `z=1`, `L(0)+1=0`. Its conjugate satisfies

    M(-z)=-(L-z)/(z+1).                                   (15)

Hence

    (L+z)(L-z)=-4y M(z)M(-z).                             (16)

Also define the polynomial Euler derivative

    V=(U-1+yU')/y.                                        (17)

Substituting (16)-(17) in (10) and cancelling the polynomial factor `4y` gives

    2U V+3M(z)M(-z)=0.                                    (18)

This is an exact norm/Pell equation with no root or squarefreeness assumptions.

The marked values are

    U(+/-1)=1,
    V(+/-1)=-6,
    M(1)=4,
    M(-1)=1,                                              (19)

and indeed `2(1)(-6)+3(4)(1)=0`.

The conjugation relation is linear:

    (z-1)M(z)+(z+1)M(-z)=2z.                              (20)

It follows directly from (14)-(15) and will be retained rather than treating the two sheet factors as independent.

## 4. The `q`-square becomes a fixed cubic-times-square condition

From (9),(14),

    W/2
      =2U-(1+z)+(z-1)M(z).                               (21)

But by (7),

    W/2=(y^3/2)C^2
       =((z^2-1)^3/128) C(y(z))^2.                        (22)

Therefore the FULL fixed-source system is equivalently constrained by

    2U-(1+z)+(z-1)M(z)
       =((z^2-1)^3/128) C(y(z))^2.                        (23)

The right side has exactly the fixed branch divisor

    3[z=1]+3[z=-1]

plus an even square divisor. No genericity is hidden: repeated roots of `C` remain repeated.

Conversely, given polynomial `U,C,M` with the degree/parity/marked data above satisfying (17)-(18),(20),(23), set

    A=byU,
    q=xi y^2 C,

and recover `L` from `(z-1)M-z`. Equations (21)-(23) recover (9), while (18) recovers (10), hence the quadratic identity (3). Thus this is a reformulation of the full zero-source equation, not merely a necessary norm test.

## 5. Root allocation without dropping common strata

Let `zeta` be a root of the even polynomial `U`; the endpoints are not roots because `U(+/-1)=1`. Equation (18) gives

    M(zeta)M(-zeta)=0.                                    (24)

There are two branches, including multiplicities.

If `M(zeta)=0`, then (23) gives

    ((zeta^2-1)^3/128)C(zeta)^2=-(1+zeta),

hence

    (zeta-1)^3(zeta+1)^2 C(zeta)^2=-128.                 (25)

If `M(-zeta)=0`, use the conjugate form of (23) to get

    (zeta-1)^2(zeta+1)^3 C(zeta)^2=128.                  (26)

Thus no root of `U` can occur at a zero of `C`, and every `U` root is assigned to one of two explicit nonbranch square-value equations. A root belonging to both branches would force both `M(zeta)=M(-zeta)=0`; by (20) this implies `zeta=0`, which must be retained as a separate possible collision rather than discarded.

Equations (25)-(26) are necessary pointwise consequences only; they do not yet prove that either branch is empty.

## 6. Why this is sharper than the earlier norm alone

The earlier fixed-source cover gave a factorization of `D*T`. Here:

- `V` is not an independent complementary polynomial; it is the explicit Euler derivative `(U-1+yU')/y`;
- the sheet factors satisfy the linear conjugation law (20);
- the missing `q` information is exactly the rigid square equation (23), whose branch divisor is fixed to multiplicity three at both endpoints.

So the remaining problem is a differential Pell equation with a prescribed square divisor, not an arbitrary norm factorization.

## PERSISTENCE DECISION

FOLLOW THROUGH. Next executable step: use (18),(20),(23) to derive the differentiated root equations at a simple `U` root and sum them via logarithmic derivatives. The target is a global Stieltjes/Bethe identity whose endpoint contribution is fixed by the cubic divisor in (23). Repeated `U` roots and the possible `zeta=0` two-sheet collision will be handled separately, not excluded by division.
