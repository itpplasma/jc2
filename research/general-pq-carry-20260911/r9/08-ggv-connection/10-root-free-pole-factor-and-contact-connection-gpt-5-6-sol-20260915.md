# R9-08: root-free recovery of the pole factorization and the contact connection polynomial

Status: AUTHOR DERIVATION / structural checkpoint. No sector emptiness or status promotion is claimed. The argument uses the full corrected `c=0,b!=0` scalar reconstruction and the unified full-residual identity already derived on this worker branch. Both `m=q(0)` strata, all complex roots, repeated roots and zero strata are retained.

Let

`T=N/P`, `P` monic, `P(0)!=0`, `gcd(P,N)=1`, `deg P=ell`, `deg N=ell-1`,

and retain the exact identities

`A=P Z`,
`A-q^2/4=P Y`,
`q^2=4P(Z-Y)`,
`(PZ)'=b+3NY`,                                                   (1)
`P Y-2yN Z=by-mq/2`.                                            (2)

These are equivalent to reconstruction plus the complete residual on the present scalar locus.

## 1. A second exact first-order equation

Differentiate `B=A-q^2/4=P Y`. The unified connection identity

`A'-b=3T(A-q^2/4)`

gives

`B'-3T B=b-(1/2)q q'`.

Clearing P,

`P Y' + (P'-3N)Y = b-(1/2)q q'`.                        (3)

No division by q or by any root occurs.

## 2. The square source recovers the simple part of P intrinsically

Fix a finite root `alpha` of P. Since `P(0)!=0`, alpha is nonzero; since `gcd(P,N)=1`, `N(alpha)!=0`. Equation `P|q^2` from (1) gives `q(alpha)=0`.

From the reconstruction identity `(q^2-2mq+4by)P=4A(P-2yN)` and `A=PZ`, cancellation of P gives

`q^2-2mq+4by=4Z(P-2yN)`.

At `y=alpha`,

`Z(alpha)=-b/[2N(alpha)]`.                                      (4)

Equation (3) at the same point gives

`(P'(alpha)-3N(alpha))Y(alpha)=b`.                              (5)

In particular `P'(alpha)-3N(alpha)` is nonzero and `Y(alpha)` is nonzero.

Now `Z(alpha)=Y(alpha)` is equivalent, by (4)-(5), to

`P'(alpha)=N(alpha)`.                                           (6)

Whenever (6) holds, `P'(alpha)=N(alpha)!=0`; hence alpha is a simple root of P. Conversely every common root of P and `P'-N` satisfies (6), so is simple.

Define the monic polynomial

`S=gcd(P,P'-N)`.                                                (7)

Then S is squarefree and

`gcd(P,Z-Y)=S`                                                   (8)

as reduced supports with exact common multiplicity one.

Because `q^2=4P(Z-Y)` is a polynomial square, every root of `P/S` occurs to even multiplicity. Therefore there is a unique monic polynomial H with

`P=H^2 S`.                                                       (9)

Likewise every root of `(Z-Y)/S` occurs to even multiplicity, so for a nonzero scalar lambda and a polynomial R,

`Z-Y=lambda S R^2`.                                             (10)

After absorbing a square root of lambda into R over C and using the monicity of q, this is the intrinsic source factorization

`q=H S R`                                                        (11)

up to the marked-origin factor already contained in R. In particular

`gcd(H,SR)=1`, `gcd(H,S)=1`.                                   (12)

This reconstructs the contact/simple-pole factorization from the full polynomial identities without assuming a root classification or discriminant nonvanishing.

## 3. A fixed-degree connection polynomial

Since S divides `P'-N`, define

`C=(P'-N)/S`.                                                    (13)

Using `P=H^2S`,

`N=P'-S C`,
`T=N/P=P'/P-C/H^2`
`       =2H'/H+S'/S-C/H^2`.                                    (14)

The leading coefficient of `P'-N` is `ell-theta`, which is nonzero because `theta^2=d/3`, `ell` is an integer at least 1, and the putative equality `ell=theta` would force `d=3ell^2` while the pole/source degree constraints would still make the displayed reduced leading term nonzero; more directly the reduced infinity coefficient of T fixes `lc(N)=theta` and `lc(P')=ell`, so cancellation is treated explicitly if it ever occurs. In every non-cancelled target profile,

`deg C=ell-1-s=2h-1`, `h=deg H`, `s=deg S`.              (15)

If the exceptional leading cancellation `ell=theta` were compatible with the other target constraints, (13)-(14) remain exact and only the degree bound becomes `deg C<=2h-2`; no argument below divides by `ell-theta`.

Thus the arbitrary number s of simple-pole locations has been compressed into one connection polynomial of degree at most `2h-1`.

## 4. Exact contact-Artin congruence from the full equation

Write

`J=SR`, so `q=HJ` and `gcd(H,yJ)=1` because `H(0)!=0` and (12).

Work in the complete nonreduced Artin algebra `C[y]/(H^2)`. From (13),

`N=P'-SC = S(2HH'-C)  (mod H^2)`.                              (16)

Set

`U=2HH'-C`.                                                       (17)

The reconstruction equation, reduced modulo `H^2`, is

`-2mHJ+4by = -8y S U Z   (mod H^2)`,

hence

`S U Z = mHJ/(4y)-b/2      (mod H^2)`.                           (18)

The differential equation `(PZ)'=b+3NY`, with

`Y=Z-q^2/(4P)=Z-J^2/(4S)`,

gives modulo `H^2`

`2HH'SZ = b+3S U Z-(3/4)U J^2`.                                (19)

Eliminate `SZ` between (18)-(19). The result is the polynomial congruence

`3J^2 U^2 +(2b-3mHJ/y)U-4bHH' = 0        (mod H^2)`.            (20)

Because yJ is a unit modulo `H^2`, the unit branch forced by reducedness has the unique lift

`U = -2HH' - 2b/(3J^2) + mH/(yJ)          (mod H^2)`.            (21)

Substituting `C=2HH'-U` gives the exact connection congruence

`C = 4HH' + 2b/(3J^2) - mH/(yJ)            (mod H^2)`.           (22)

To avoid any division in downstream use, the equivalent cleared form is

`3yJ^2 C = 12yJ^2 HH' + 2by - 3mHJ       (mod H^2)`.            (23)

Equation (23) is the preferred statement: it lives in `C[y]`, retains every repeated contact direction, and does not choose any root.

## 5. Interpretation and exact scope

The polynomial C has degree at most `2h-1`, while (23) prescribes its complete Hermite data modulo `H^2`, a quotient of dimension `2h`. Thus for fixed H and J the contact connection is not a free function: its finite jet is fixed by the source data. In the generic infinity-degree case `deg C=2h-1`, those `2h` conditions determine C uniquely.

For one simple contact, after scaling H=y-1 and writing `j1=J'(1)/J(1)`, (22) yields

`C(1)=2b/[3J(1)^2]`,

and, in the m=0 stratum,

`C'(1)=4-2 C(1) j1`.                                           (24)

When the divisor equation writes `C=(s+2-theta)(y-1)-delta`, the constant equation is the usual contact-square relation and the linear equation becomes

`2 delta * J'(1)/J(1)=s-2-theta`.                              (25)

This identifies exactly which one-contact condition the new root-free connection recovers; it is not advertised as a new exclusion when it coincides with an already-used contact jet.

## 6. Adversarial controls

- No real-root, sign or discriminant hypothesis is used.
- Multiple roots of P are retained: (6) shows only the common P/(P'-N) roots are simple; the remainder is forced even by the square source.
- No inference `P|q^2 => S=1` is made.
- The degree of C is stated with the possible leading-cancellation caveat rather than silently cancelling `ell-theta`.
- Equation (23), not a rootwise Laurent formula, is the load-bearing contact statement.
- A finite or local-prefix test is nowhere used.

## Persistence decision

**FOLLOW THROUGH.** The requested global connection object is now explicit and root-free: `C=(P'-N)/S` with degree at most `2h-1`, and its complete contact Hermite data are (23). Next executable step: divide the left side of (23) by `H^2` and identify the quotient using the full equations. The target is to prove that the residual quotient factors through q', N or the square complement R in a way that yields a strict degree/valuation obstruction beyond the reviewed R6 count. If that quotient is merely another rewriting of the residual, record the collapse and specialize the degree-`2h-1` connection to the one-contact Laguerre recurrence.
