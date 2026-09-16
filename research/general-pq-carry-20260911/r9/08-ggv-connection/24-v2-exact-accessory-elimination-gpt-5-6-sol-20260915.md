# R9-08: exact elimination of the quadratic accessory polynomial in v=2

Status: AUTHOR DERIVATION / exact reduction. This applies to EVERY next-band `v=2` defect placement because each catalogue case has `V|K`. It does not yet prove the resulting scalar equation has no root.

Retain

`theta^2=k+1/3`, `s=2k-2`,
`delta=theta z`, `gamma=theta x`, `pi=theta^-1`,
`A=A(delta)`, `B=B(delta)`, `R=B/A`.                         (1)

The exact source relation is

`x+1=zR`, hence `x=zR-1`.                                   (2)

The full residual cubic K has leading coefficient

`c=theta(2theta-1)`,

and every v=2 catalogue case satisfies `V|K`. Since V is monic quadratic, write

`K(y)=c V(y)(y-r)`                                          (3)

for the remaining cubic root r. This is valid whether `D_J=V` only or the stronger degree-three defect forces r to repeat one of V's roots. The structural units give

`r!=0,1`, `V(0)V(1)!=0`.                                   (4)

No root is assumed simple.

## 1. Contact equation solves the quotient root r

The normalized endpoint identities, obtained directly from the exact cubic after using (2), are

`Kbar(1):=theta^-2 K(1)=2z^2 R`,                            (5)

`Kbar'(1)=2z(1+R+zR)-4k zR pi`.                            (6)

Therefore

`K'(1)/K(1)`
` =[1+R+zR-2kRpi]/(zR)`.                                  (7)

From (3),

`g:=V'(1)/V(1)=K'(1)/K(1)-1/(1-r)`.                       (8)

Insert (7)-(8) into the exact general contact equation

`2delta(3k-2+theta/(gamma+theta)+g)=theta-2k`,             (9)

and use `theta/(gamma+theta)=1/(zR)`. After division by theta and collection, one obtains the exact identity

`4/R+1+2z(3k-1)-2z/(1-r)-2kpi=0`.                         (10)

Define

`C(z):=4/R+1+2z(3k-1)-2kpi`.                              (11)

Then

`1-r=2z/C`,
`r=(C-2z)/C.                                               (12)

All denominators in (12) are structural units on an actual solution: z is nonzero because delta is the nonzero contact coefficient; `1-r` is nonzero by V(1)K(1)!=0.

## 2. Exact endpoint values of V

Normalize the cubic by

`Kbar=theta^-2 K`, whose leading coefficient is

`cbar=2-pi`.                                               (13)

At zero,

`Kbar(0)=x(4k-3)pi`.                                      (14)

Equations (3),(5),(13)-(14) give

`V0:=V(0)= -x(4k-3)pi/(cbar r)`,                           (15)

`V1:=V(1)= 2z^2 R/[cbar(1-r)]`.                            (16)

These formulas retain endpoint nonunit strata automatically; no reduction modulo pi or division by the residue of V0,V1 has been used.

## 3. The source value factor also loses V

Checkpoint 23 proved directly from the contact equation that

`Q_V:=2delta(3k-1+g)+2k-theta`
`   =2delta gamma/(gamma+theta)`.                          (17)

Using (1)-(2),

`Q_V=2theta x/R`.                                          (18)

Thus the exact general value/origin equation

`3(4k-3)delta B^3 V1^2 Q_V=2k V0^2`                       (19)

contains V only through the endpoint factors (15)-(16).

## 4. Complete elimination of V and r

Substitute (15),(16),(18) into (19). Cancel the nonzero factors `cbar^2`, one factor `4k-3`, and one factor x (`gamma!=0`). Using `theta^2=pi^-2`, one obtains

`12 z^5 B^3 R * r^2/(1-r)^2`
` = k(4k-3) x pi^4`.                                     (20)

Now use (12):

`r^2/(1-r)^2=(C-2z)^2/(4z^2)`.                            (21)

Since `x=zR-1`, every full v=2 solution must satisfy the SINGLE scalar equation

`3 z^3 B^3 R [C-2z]^2`
` = k(4k-3)(zR-1) pi^4`,                                  (22)

where

`C-2z=4/R+1+2z(3k-2)-2kpi`.                              (23)

Equivalently, with no negative powers of R,

`3 z^3 B^4 [4+R+2z(3k-2)R-2kpi R]^2`
` = k(4k-3)(zR-1) pi^4 A R?`                              (24)

Equation (22) is the preferred rational form because R=B/A is defined and nonzero on the actual Laguerre chart. When clearing denominators later, A,B and the structural units must be retained explicitly; no boundary root may be introduced silently.

[Note: (24) is only a mnemonic for clearing; downstream proofs will re-clear directly from (22) rather than use the displayed shorthand if a polynomial identity is required.]

## 5. Coverage

The reduction (22) does NOT distinguish:

- squarefree regular V;
- a double new V-root;
- one V-root repeated at an S-root;
- p-adic endpoint-nonunit branches.

All are covered because the only property used was the exact divisibility `V|K` and monicity/degree two. Repeated roots merely make r coincide with a V-root in (3), which does not affect the algebra.

Thus the remaining v=2 problem is now entirely one-variable: prove that the Laguerre ratio R at `delta=theta z` cannot satisfy (22), together with the structural units

`z A B (zR-1) !=0`.                                        (25)

Checkpoints 22 and 23 already prove (22) has no full-solution root on the integral residue classes z=2 and z=0 respectively, but (22) now gives a route that also covers collision and nonintegral branches without separate V catalogues.

## 6. Prediction before analyzing the remaining z branches

At the collision `z=1+w`, both scaled Laguerre polynomials have the translated Newton structure already proved in checkpoint 17. Equation (22) predicts a direct valuation contradiction because its left side contains `B^3 R`, while the right side has the fixed factor `pi^4` and only the source factor `zR-1`.

At `v(z)<0`, the monic leading terms give `R=B/A ->1` and the highest-z term in `C-2z` is `2z(3k-2)`. Prediction: degree/valuation balance in (22) is inconsistent with `s=2k-2`, providing a one-line nonintegral exclusion.

Both predictions are falsifiable and will be checked algebraically before any finite computation.

## Adversarial control

The accessory elimination uses division by x, z, r, `1-r`, A, B and the cubic leading coefficient. All are explicit structural units on a full next-band solution:

- x=gamma/theta nonzero because gamma!=0;
- z=delta/theta nonzero because delta!=0;
- r!=0 from K(0)!=0 and V0!=0;
- r!=1 from K(1)!=0 and V1!=0;
- A,B nonzero by the Laguerre monicity/source units;
- `2theta-1!=0` by infinity.

No reduction modulo pi is used to justify these divisions.

## Persistence decision

**FOLLOW THROUGH on the scalar equation (22).** Next executable step: first exclude `v(z)<0` by leading valuation, then handle the collision disc `z=1 mod pi` using the translated Laguerre hull/derivative recurrence. If both close, v=2 is finished without any finite resultant or separate defect enumeration.
