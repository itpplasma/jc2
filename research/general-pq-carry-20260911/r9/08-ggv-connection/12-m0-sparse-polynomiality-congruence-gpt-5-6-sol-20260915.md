# R9-08: sparse root-free polynomiality congruence in the m=0 sector

Status: AUTHOR DERIVATION / exact equivalence to the reviewed polynomiality condition after the pole/source factorization. It is not yet an exclusion theorem.

Assume the full corrected `m=q(0)=0`, `c=0`, `b!=0` scalar hypotheses. Use the intrinsic/reviewed factorization

`q=y^k H S V`, `k>=2`,
`P=H^2S`, `T=N/P`, `D=P-2yN`,                              (1)

where S is squarefree and V retains every additional noncontact multiplicity, including repetitions at S-roots. The reviewed reconstruction gives

`A=(q^2+4by)P/(4D)`

and proves `gcd(D,yP)=1`. Hence A is polynomial exactly when

`D | q^2+4by`.                                               (2)

## Lemma 1 — sparse equivalent congruence

Since

`q^2=y^(2k) H^2 S^2 V^2=y^(2k) P S V^2`,

and `P=2yN (mod D)`, equation (2) is equivalent, modulo D, to

`D | 2y [ y^(2k) N S V^2 + 2b ]`.

Because y is a unit modulo D,

`D | y^(2k) N S V^2 +2b`.                                  (3)

Because H is also a unit modulo D and `H^2S=P=2yN (mod D)`, multiplying (3) by H^2 gives the equivalent sparse form

`D | y^(2k+1) N^2 V^2 + b H^2`.                             (4)

Conversely (4), using the same units and `P=2yN (mod D)`, reverses to (2). Thus no root, multiplicity, or saturation stratum has been lost.

Equation (4) is useful because S has disappeared from the numerator; S remains only through the degree-ell divisor `D=H^2S-2yN`.

## One simple contact

Scale the unique nonzero contact to 1, so

`H=y-1`.

Write `s=deg S` and the excess-pole index

`t=s-(2k-3)>=0`.

Origin order and infinity give

`N=y^(2k-2) M_t(y)`, `deg M_t=t`, `lc(M_t)=theta`.          (5)

The connection polynomial has degree one and therefore the residue-one divisor equation is

`(y-1)^2 S' + [(theta-s)(y-1)+delta]S`
`   = y^(2k-2) M_t(y)`.                                    (6)

The exact polynomiality test (4) is

`D | y^(6k-3) M_t(y)^2 V(y)^2 + b (y-1)^2`,                (7)

where

`D=(y-1)^2S-2y^(2k-1)M_t` and `deg D=s+2=2k-1+t`.          (8)

No reality of M_t, S, V or delta is assumed.

The reviewed full-residual degree bound gives, if `v=deg V` and `u` is the number of distinct nonzero noncontact q-roots,

`2d<=7+u+2s`, `d=k+1+s+v`, `u<=s+v`,

hence

`v<=t+2`.                                                    (9)

Thus the arbitrary one-contact sector has been compressed to two accessory polynomials whose degrees grow together:

`deg M_t=t`, `deg V<=t+2`,                                  (10)

while S is the unique monic degree-s solution of the first-order recurrence (6), whenever it exists.

### Next band v=0

For the open Laguerre next band `t=1`, `v=0`,

`M_1=gamma+theta y`, `s=2k-2`, `deg D=2k`,

and (7) becomes the especially sparse necessary condition

`D | y^(6k-3)(gamma+theta y)^2+b(y-1)^2`.                    (11)

The R8 Laguerre reduction expresses S and gamma rationally in `(theta,delta)` and the contact square relation expresses b in the same field. Thus (11) supplies an additional exact polynomiality/termination test on the same one-variable parameter; it is not encoded merely by the local contact equation `C0=0` and the first origin coefficient `O0=0` unless an explicit algebraic equivalence is proved.

## Adversarial controls

- (4) is exactly equivalent to the reviewed `D|q^2+4by`; it is not advertised as a new full residual beyond polynomiality.
- Repeated S-roots in q are retained through V; no `gcd(S,V)=1` is assumed.
- The finite-degree bound `v<=t+2` uses only the reviewed R6 inequality and does not bound t.
- No finite remainder computation is promoted to all k.

## Prediction before computation

For `t=1,v=0`, reduce the sparse numerator (11) modulo D using the Laguerre recurrence (6). Prediction: either a low-degree remainder coefficient yields a new compatibility polynomial of degree bounded independently of k, or the remainder ideal reduces algebraically to the already-known `C0,O0` conditions. The two outcomes are distinguishable and both are useful: the former gives a new attack, the latter prevents double-counting polynomiality as independent evidence.

## Persistence decision

**FOLLOW THROUGH.** Next executable step: compute the symbolic remainder pattern in the first few exact k values, record the predicted stable coefficient pattern before extrapolation, and then prove any observed recurrence from (6). If no bounded pattern survives, pivot to the all-k resultant recurrence for `C0,O0`.
