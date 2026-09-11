# Early remainder forces extra marked root multiplicity

11 September 2026. AUTHOR PROOF using original descent and the current small
remainder degree; independent review pending. This sharpens the zero-end case
split for beta=9. It is not a sector exclusion or unrestricted JC2 proof.

## 1. Setup

Keep p=6,beta=9,s=7 and u=w-kappa. At x=0 write

    H(w)=Dhat(0,w)=u^Delta J(u),                          (1)

where J is monic of degree alpha=9-Delta. Original descent proves the displayed
factor but does not in general say it is exact.

Assume in this note that the marked multiplicity is EXACT:

    J(0)!=0.                                             (2)

Write

    Dhat=H+sum_(r>=1)D_r(w)x^r,
    Rhat=Ahat-Dhat^6=sum_(r>=0)R_r(w)x^r,
    deg_w R_r<=16.                                       (3)

Original descent gives for every r<6Delta

    u^(6Delta-r) divides A_r(w),                          (4)

where A_r=[x^r]Ahat.

Let a be the first nonzero remainder order:

    R_0=...=R_(a-1)=0,
    R_a!=0.                                              (5)

## 2. Root slices below the first remainder

Assume r<min(a,Delta). Then

    u^(Delta-r) divides D_r.                             (6)

Proof is by induction on r. Since R_r=0,

    A_r=[x^r]Dhat^6.

The coefficient of x^r in Dhat^6 has the form

    6H^5 D_r+P_r(D_1,...,D_(r-1)),                       (7)

where every monomial of P_r is a product of six root slices whose x-indices
sum to r. By induction, replacing D_i by its factor u^(Delta-i) shows

    u^(6Delta-r) divides P_r.                            (8)

The same power divides A_r by (4), hence it divides H^5D_r. Under the exact
multiplicity hypothesis (2), H^5=u^(5Delta)J^5 with J^5 a unit at u=0.
Therefore

    u^(Delta-r) divides D_r,

proving (6).

## 3. The first remainder cannot occur early when Delta>=4

Assume

    Delta>=4,
    a<Delta.                                             (9)

The same decomposition at r=a is

    A_a=6H^5D_a+P_a+R_a,                                (10)

and the already proved lower-root divisibilities give

    u^(6Delta-a) divides P_a.                            (11)

Suppose for contradiction that

    h:=ord_u D_a <Delta-a.                               (12)

Then the first term in 6H^5D_a has exact lowest u-order

    5Delta+h <6Delta-a,                                  (13)

with nonzero coefficient because J(0)!=0. Neither A_a nor P_a has a term at
that u-order, by (4),(11). Equation (10) would therefore require R_a to contain
and cancel that monomial.

But

    5Delta+h >=5Delta>16,                                (14)

whereas deg_w R_a<=16. A polynomial of w-degree at most sixteen cannot contain
a nonzero u-monomial of exponent greater than sixteen. Contradiction.

Hence

    u^(Delta-a) divides D_a.                             (15)

Equations (7),(11) then show that the whole coefficient [x^a]Dhat^6 is
divisible by u^(6Delta-a). Subtracting it from A_a gives

    u^(6Delta-a) divides R_a.                            (16)

Under (9),

    6Delta-a>5Delta>=20>16.                              (17)

Together with deg R_a<=16 this forces R_a=0, contradicting (5).

**Theorem.** If Delta>=4 and H has exact marked multiplicity Delta, then

    ord_x Rhat>=Delta.                                   (18)

By monic division the same lower bound holds for Lhat and Ehat.

## 4. Contrapositive: every early branch has extra endpoint multiplicity

For Delta>=4, if

    ord_x Rhat<Delta,                                    (19)

then hypothesis (2) is impossible. Therefore

    ord_u H>=Delta+1.                                    (20)

This turns the early-remnant alternatives from the preceding endpoint notes
into a root-multiplicity degeneration.

For the beta=9 admissible steep slopes:

* Delta=8: any first remainder before x^8 forces ord_u H=9, hence H=u^9;
* Delta=7: any first remainder before x^7 forces ord_u H>=8;
* Delta=5: any first remainder before x^5 forces ord_u H>=6;
* Delta=4: any first remainder before x^4 forces ord_u H>=5.

The Delta=1,2 cases are not covered by the degree-sixteen argument because
5Delta need not exceed sixteen.

## 5. Interaction with the shallow slice classification

The previously isolated shallow branches now have an additional necessary
condition. For example:

* Delta=7,a=4 with R_4=c u^14 can occur only if H has u-multiplicity 8 or 9;
* Delta=4,a=3 with R_3=u^12K, deg K<=2, can occur only if H has
  u-multiplicity at least 5.

Thus these finite-dimensional branches lie on a strictly smaller marked root
stratum than the generic endpoint locus.

## 6. Next use

Extra multiplicity reduces the degree of the residual factor J in
H=u^Delta J and can be combined with depression of H and the fixed endpoint
Magnus modes. In the extreme Delta=8 case, ord_u H=9 forces H=u^9; since H is
depressed as a polynomial in w this also forces kappa=0.

No contradiction from the remaining higher-multiplicity strata is asserted
here.