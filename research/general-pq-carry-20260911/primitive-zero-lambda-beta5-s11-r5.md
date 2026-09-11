# Exclusion of the beta=5, g=20, s=11, deg R=5 primitive lambda=0 stratum

11 September 2026. AUTHOR PROOF; independent review pending. This combines the
beta-step top integral ladder with the finite Euclidean square equation.
Original unrestricted JC2 remains OPEN.

## 1. Setup

Keep

    N^2=H Q+R,
    [N,Q]-2H_zR_t=(8/3)J,

with

    beta=5, d=4, g=20, s=11,
    R=c t^5+c0,   c in C*.

The degree-collapse theorem gives

    deg H_z <= 3s-g-5 =8.

Therefore source-root symmetry gives

    H=t^20+p15 t^15+p10 t^10+p5 t^5
      +h8 t^8+h7 t^7+h6 t^6+h5 t^5+h4 t^4+...+h0,       (1)

where coefficients above degree eight are complex constants.  Absorb the
constant and variable t^5 contributions into the displayed h5 when convenient;
only p15,p10 and the zero rows used below matter.

Write

    N=u t^11+n10 t^10+n9 t^9+...+n0,
    u!=0,
    a=n10/u,
    b=n9/u.                                               (2)

As in the degree-10 companion calculation, the zero remainder rows
t^19,...,t^11 determine n8,...,n0 successively and

    Q=u^2(t^2+2a t+a^2+2b).                              (3)

## 2. Four homogeneous top-integral relations

Here h=8 and M=3s-g-1=12.  The beta-step integral theorem applies for
j=0,...,4.  The only congruence allowing a nonzero integration constant is

    j == 3s ==3 mod 5.

Thus j=0,1,2,4 are homogeneous.

The first top coefficients of the normalized cubic M_N^3, where M_N=N/u, are

    C0=1,
    C1=3a,
    C2=3(a^2+b),
    C4=(3/2)b^2.                                         (4)

Consequently

    **h7=3a h8,**
    **h6=3(a^2+b)h8,**
    **h4=(3/2)b^2 h8.**                                  (5)

The j=0 relation also says

    (20/3)u^3+10c h8=0,                                  (6)

so h8 is nonzero.

## 3. Euclidean zero rows and the b=0 stratum

Substitute the triangular solution for n8,...,n0 into N^2-HQ.  The zero rows
at t^10,...,t^6 determine h8,...,h4 linearly.  In particular the t^10 row is

    h8=-(b/8)K(a,b,p15,p10),                             (7)

for the explicit polynomial K obtained by monic division.

If b=0, (7) gives h8=0, contradicting (6).  Therefore

    **b!=0.**                                             (8)

After inserting the three relations (5), the t^10,...,t^6 zero rows reduce to
three polynomial equations E1=E2=E4=0.  Removing only nonzero rational factors,
one may take

    E1=
      16a^11-376a^9b+1872a^7b^2-8a^6p15
      -2604a^5b^3+44a^4bp15+966a^3b^4
      -28a^2b^2p15-63ab^5+8ap10-2ap15^2+b^3p15,         (9)

    E2=
      312a^10-4680a^8b+16380a^6b^2-96a^5p15
      -16380a^4b^3+320a^3bp15+4095a^2b^4
      -120ab^2p15-117b^5+36p10-9p15^2,                  (10)

and E4 the exact t^6 relation after (5).  E4 is linear in p10.

Solve E2 for p10; its coefficient is the nonzero integer 36.  Substituting in
E1 and E4 and eliminating p15 gives

    45 b^2 P_hom(a,b)=0,                                 (11)

where

    P_hom=
      134400a^16-944000a^14b+2282240a^12b^2
      -2353920a^10b^3+416112a^8b^4+234696a^6b^5
      -97812a^4b^6+14364a^2b^7-873b^8.                  (12)

No variable coefficient is inverted in this elimination.

## 4. First invariant is constant

By (8), put

    X=a^2/b.

Then (11) gives

    P(X)=0,                                               (13)

with

    P(X)=134400X^8-944000X^7+2282240X^6-2353920X^5
         +416112X^4+234696X^3-97812X^2+14364X-873.

Hence X is algebraic over C inside C(z), so

    X in C.

Since P(0)=-873,

    X in C*.                                             (14)

## 5. Second invariant forces a^5 constant

After the same p10 elimination, the numerator of E1 can be written

    p15 G(X)+Y F(X)=0,                                   (15)

where

    Y=a b^2,
    G(X)=120X^3-244X^2-12X+9,

and

    F(X)=-3(160X^5-1992X^4+5304X^3-3108X^2-168X+111).

The exact resultant

    Res_X(P,F)=
      995572712956897294233471123584065708649169184358400
      !=0.                                               (16)

Thus F(X)!=0 at every root of P.  Because X and p15 are constant, (15) forces

    Y in C.                                              (17)

By (8),(14), both a and b are nonzero, so Y is nonzero.  Finally

    a^5=X^2Y in C*.                                      (18)

Hence a is a nonzero complex constant.

## 6. Source-character contradiction

But the source action gives

    a(zeta z)=zeta^alpha a(z),
    zeta^5=1,
    gcd(alpha,5)=1.                                      (19)

No nonzero complex constant has this character. Contradiction.

Therefore:

**The beta=5,d=4,g=20,s=11,deg R=5 stratum is empty.**

Together with `primitive-zero-lambda-beta5-s11-r10.md`, every nonconstant
remainder in the beta=5,s=11 first-intermediate branch is now excluded.  A
t-constant R belongs to the already recorded lower-degree Keller-descent
branch.
