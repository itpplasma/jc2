# R9-08 theorem: the generic integral v=2 unit branch is empty

Status: AUTHOR PROOF for the branch explicitly stated below. This is not yet the full v=2 theorem: `V1`-nonunit, collision, nonintegral-z, and degree-three defect strata remain open.

Retain checkpoint 21 and assume:

- `v=deg V=2`, `theta^2=k+1/3`, `k>=2`;
- `z=delta/theta` is integral and `z!=1 mod pi`;
- V is monic with integral coefficients at the ramified 3-adic place;
- `V0=V(0)` and `V1=V(1)` are units;
- the squarefree-regular defect case `V|K`.

Checkpoint 21 proved that these hypotheses force

`z=2 mod pi`,
`x=gamma/theta=1 mod pi`,
`Vbar(y)=(y+1)^2`,
`V0=V1=1 mod pi`.                                           (1)

We now contradict the exact origin/value equation.

## 1. Exact valuation of the Laguerre value

Put `s=2k-2` and

`Btilde(z)=s!theta^-s B(theta z)`.

The finite Laguerre coefficient product gives

`Btilde(z)=(1-z)^s mod pi`.                                 (2)

At `z=2 mod pi`, the right side is the unit `(-1)^s=1`, since s is even. Hence

`v(Btilde)=0`.                                               (3)

With `v(theta)=-1` and `v(s!)=2v_3(s!)`,

`v(B)=-s-2F`, `F=v_3(s!)`.                                  (4)

This uses no derivative or root-location theorem.

## 2. The accessory value factor is a theta-unit

The general value equation of checkpoint 20 is

`3(4k-3)delta B^3 V1^2 Q_V=2k V0^2`,                       (5)

where

`Q_V=2delta(3k-1+g)+2k-theta`,
`g=V'(1)/V1`.                                               (6)

From (1), `g=2/z=1 mod pi`. Therefore

`Q_V/theta`
` =2z(3k-1+g)+2k pi-1`
` =-1 mod pi`,                                              (7)

because `3k-1+g=0` in the characteristic-three residue field. Thus

`v(Q_V)=-1`.                                                (8)

The endpoint factors V0,V1 are units by hypothesis.

## 3. Valuation contradiction

Put

`a=v_3(4k-3)`, `c=v_3(k)`.

Taking valuations in (5) and using `v(3)=2`, `v(delta)=-1`, (8), gives

`2+2a-1+3v(B)-1=2c`,

so a full solution would require

`v(B)=2(c-a)/3`.                                            (9)

Combine (4),(9):

`3s+6F=2(a-c)`.                                             (10)

But `a<=k-1`: indeed `3^a<=4k-3<3^k` for every `k>=2`. Since `c>=0`,

`2(a-c)<=2(k-1)`,                                           (11)

whereas

`3s+6F>=3(2k-2)=6(k-1)`.                                   (12)

For `k>=2`, (11)-(12) contradict (10).

## Theorem

No full corrected next-band `v=2` solution lies in the generic integral squarefree-regular branch with `z!=1 mod pi` and V0,V1 units.        (13)

This includes all p-adic lifts of the unique residue class `z=2`, `Vbar=(y+1)^2` found in checkpoint 21.

## Remaining v=2 branches

The proof does NOT cover:

1. `z=0 mod pi` with V1 nonunit;
2. both V0 and V1 nonunits;
3. the collision disc `z=1 mod pi`;
4. `v(z)<0`;
5. degree-three defect strata where `D_J=K/lc(K)` rather than only `V|K`;
6. any branch where a nonintegral V coefficient makes the reduction of monic V require rescaling.

These are genuine branches, not exceptional points to discard.

## Persistence decision

**FOLLOW THROUGH.** Next executable step: handle the integral `z=0` boundary using the cleared contact and value equations (no division by V1), first for the squarefree-regular quadratic divisors `(y-1)^2` and `y(y-1)`. Then classify the degree-three defect reductions at z=0. If endpoint valuations determine B through the source equation, use them directly; otherwise lift the contact relation one order before invoking the Laguerre derivative recurrence.
