# R9-08 theorem: the entire integral v=2 z=0 boundary is empty

Status: AUTHOR PROOF for all integral `v=2` branches with `z=delta/theta=0 mod pi` and `V|K`, including the squarefree-regular and degree-three defect placements. The collision `z=1`, nonintegral-z branch, and generic unit branch are separate; the generic unit branch was already closed in checkpoint 22.

Retain the notation of checkpoints 20-22:

`theta^2=k+1/3`, `pi=theta^-1`,
`delta=theta z`, `gamma=theta x`,
`s=2k-2`,
`R(z)=Btilde(z)/Atilde(z)`.                                  (1)

Assume

`v(z)=t>0`.                                                   (2)

Since `z!=1 mod pi`, Atilde and Btilde are units and the exact source relation gives

`x+1=zR`.                                                     (3)

Thus `x=-1 mod pi`, and checkpoint 21 gives

`Kbar=theta^-2 K =2y(y-1)^2 mod pi`.                         (4)

The leading coefficient of Kbar is a unit. Since every v=2 defect catalogue case has `V|K`, every root of the monic quadratic V is integral and we may write exactly

`Kbar=c V(y)(y-r)`,                                          (5)

where `c=2-pi` is a unit and r is the remaining cubic root. This representation covers both the mere `D_J=V` case and stronger degree-three defect cases; if the latter force an additional repeated root, it is simply recorded in r.

The only quadratic reductions of V compatible with (4) are

`Vbar=(y-1)^2`                                               (6a)

or

`Vbar=y(y-1)`.                                               (6b)

We exclude both.

## 1. An exact simplification of the source value factor

At any contact root, checkpoint 20 defined

`Q_V=2delta(3k-1+g)+2k-theta`, `g=V'(1)/V1`.               (7)

The contact equation itself gives the useful exact identity

`Q_V=2delta gamma/(gamma+theta)`.                            (8)

Indeed subtract the contact equation

`2delta(3k-2+theta/(gamma+theta)+g)=theta-2k`

from (7), leaving

`Q_V=2delta[1-theta/(gamma+theta)]`.

Using (3), on the present z=0 branch

`v(gamma)=-1`,
`v(gamma+theta)=t-1`,

so

`v(Q_V)=-1`.                                                (9)

This identity will be used below without dividing by V1.

## 2. The branch Vbar=(y-1)^2 is already contact-impossible

In (6a), V0 is a unit while V1 is nonunit. The quotient root r in (5) reduces to 0, hence `1-r` is a unit.

Because

`g=K'(1)/K(1)-1/(1-r)`,                                    (10)

one may substitute (10), together with the exact formulas

`Kbar(1)=2z^2 R`,                                           (11)
`Kbar'(1)=2z(1+R+zR)-4k zR pi`,                            (12)

into the contact equation. A direct simplification gives

`4/R +1+2z(3k-1)-2z/(1-r)-2kpi=0`.                         (13)

Modulo pi, `R=1`, while every term containing z or pi vanishes and `1-r` is a unit. Equation (13) reduces to

`4+1=2 !=0` in characteristic three.                        (14)

Contradiction. Thus (6a) has no lift for any t>0.

## 3. Local blow-up for Vbar=y(y-1)

Now take (6b). The quotient root r in (5) reduces to 1. The two roots of Kbar near 1 have the same z-scale.

First note the exact endpoint/derivative identities (11)-(12). Also

`Kbar''(1)/2=2+(2-4k)pi+O(z)`,                              (15)

whose constant term is a unit. The local Newton polygon of `Kbar(1+h)` therefore has two roots with

`v(h)=t`.                                                    (16)

Write the quotient root as

`r=1+zq`,                                                    (17)

with q a unit. Then V contains the other near-1 root and the root near zero. Consequently

`v(V1)=t`.                                                   (18)

At y=0, (5) and

`Kbar(0)=x(4k-3)pi`

give, with `a=v_3(4k-3)`,

`v(V0)=2a+1`.                                                (19)

## 4. Boundary cubic/contact mismatch has exact valuation one

Because Atilde(0) and Btilde(0) are explicit products,

`R0:=R(0)=1/(1-s pi)`, `s=2k-2`.                            (20)

Divide `Kbar(1+zq)=0` by z^2 and let z tend to the boundary. The resulting quadratic is

`F0(q)=C2 q^2+C1 q+2R0=0`,                                 (21)

where

`C2=2+(2-4k)pi`,
`C1=2(1+R0)-4kR0 pi`.                                      (22)

Equation (13), with `1-r=-zq`, has boundary equation

`G0(q)=4/R0+1+2/q-2kpi=0`.                                 (23)

Since q is a unit, (23) uniquely gives

`q0=2/T`,
`T=-4/R0-1+2kpi=-5+(10k-8)pi`.                             (24)

Substitution in (21) yields

`F0(q0)=2E/T^2`,                                            (25)

with

`E=2C2+C1T+R0 T^2`
` =[9+4(10-9k)pi+4(9k^2-20k+10)pi^2]/[1-(2k-2)pi]`.       (26)

Using `pi^2=3/(3k+1)`, the numerator is equivalently

`3(36k^2-71k+43)/(3k+1) +4(10-9k)pi`.                     (27)

The first term has even valuation at least 2. The coefficient `10-9k` is a 3-adic unit, so the second term has valuation exactly 1. Their valuation parities differ and cancellation is impossible. The denominator and T are units. Hence

`v(E)=v(F0(q0))=1`.                                        (28)

This is an exact characteristic-zero boundary mismatch, not a modular emptiness claim.

## 5. Therefore t cannot exceed one

The exact equations at nonzero z differ from their boundary forms (21),(23) by coefficients divisible by z: the only additional terms arise from `R(z)-R0`, the cubic `zq^3` term, and the explicit z terms in (13). Since Atilde(0) is a unit,

`R(z)-R0=O(z)`.                                             (29)

If `t=v(z)>1`, the actual contact equation implies

`G0(q)=O(z)` with valuation >1. Since `G0'(q)=-2/q^2` is a unit, this forces

`q-q0=O(z)`.                                                (30)

The actual cubic equation then gives

`F0(q0)=O(z)`,                                              (31)

again of valuation >1, contradicting (28). Thus any hypothetical lift of (6b) must satisfy

`t=1`.                                                      (32)

## 6. The origin equation excludes t=1

At z=0, Btilde is a unit, so as in checkpoint 22

`v(B)=-s-2F`, `F=v_3(s!)`.                                  (33)

At t=1, equations (18)-(19) give

`v(V1)=1`, `v(V0)=2a+1`,                                   (34)

and (9) gives `v(Q_V)=-1`. Put `c0=v_3(k)`. Taking valuations in the exact value equation

`3(4k-3)delta B^3 V1^2 Q_V=2k V0^2`                       (35)

gives

`3+2a-3s-6F = 2c0+4a+2`.                                  (36)

Equivalently

`1=3s+6F+2a+2c0`,                                          (37)

impossible because `s=2k-2>=2` and every term on the right is nonnegative.

Thus (6b) is also empty.

## Theorem

There is no full corrected next-band v=2 solution with integral z satisfying

`z=0 mod pi`.                                               (38)

This covers both endpoint reductions (6a),(6b) and every stronger degree-three defect placement contained in them, because the proof uses only the exact factorization `Kbar=cV(y)(y-r)` plus the endpoint/root location forced by the reduction.

## Current v=2 frontier

Combined with checkpoint 22, every integral noncollision branch with

`z mod pi in {0,2}`

is excluded. The remaining possibilities are

1. collision disc `z=1 mod pi`;
2. nonintegral `v(z)<0`.

No v=2 theorem is claimed until both are covered.

## Persistence decision

**FOLLOW THROUGH.** Next executable step: analyze `z=1+u`, `v(u)>0`. Here both scaled Laguerre polynomials vanish modulo pi to order s and the source ratio `x+1=zBtilde/Atilde` must be evaluated by the translated reversed-coefficient recurrence rather than by reduction. First determine `v(x)`, the normalized cubic Kbar, and all quadratic V reductions. If the collision reproduces the v=0 hard cluster, reuse the derivative-ratio top-derivative bound; otherwise record the new Newton edge before computation. The nonintegral-z branch remains the fallback after collision closure.
