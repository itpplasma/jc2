# R9-08 repair: v=2 accessory elimination must retain K(r)=0

Status: REPAIR / exact coverage correction to checkpoint 24. Checkpoint 24's scalar equation remains a valid **necessary** consequence of every full v=2 solution, and all exclusions proved from it remain valid. Its sentence that the remaining v=2 problem was "entirely one-variable" was incomplete because one additional one-variable equation was omitted.

Retain the exact factorization required by `V|K`:

    K(y)=c V(y)(y-r),
    c=theta(2theta-1),                                    (1)

with V monic quadratic. Checkpoint 24 used (1) at y=0 and y=1 and used the contact equation to obtain

    C=4/R+1+2z(3k-1)-2k*pi,
    r=(C-2z)/C,                                           (2)

where

    z=delta/theta,
    R=B/A,
    x=gamma/theta=zR-1.                                  (3)

It then eliminated V(0), V(1) and r from the origin equation, obtaining the necessary scalar equation

    3 z^3 B^3 R [C-2z]^2
      = k(4k-3)(zR-1) pi^4.                              (4)

## Missing condition

Equations (2)-(4) do **not** by themselves reconstruct a polynomial quotient V. The number r in (2) must also be the third root of K:

    K(r)=0.                                               (5)

Equivalently, using the normalized cubic from checkpoint 21,

    Kbar(y)=theta^-2 K(y)
      =(2-pi)y^3
       +[2z+2x-2+pi(-3x-4k+2)]y^2
       +[2x(z-1)+pi(-4kx+6x+4k-1)]y
       +x(4k-3)pi,

with x=zR-1, every full v=2 solution satisfies the second scalar equation

    Kbar((C-2z)/C)=0.                                    (6)

No denominator in (6) is zero on a full solution: C=2z/(1-r) and z(1-r) are structural units.

After multiplying by C^3, (6) is a polynomial/rational identity in the single Laguerre parameter z over Q(theta), just as (4) is. The pair (4),(6), not (4) alone, is the exact accessory-free necessary system.

## Why this matters

The collision roots recorded in checkpoint 26 are roots of (4) only. They are not candidate full solutions until they also satisfy (6), global polynomiality, and the remaining reconstruction units. Therefore checkpoint 26 is a falsifier of the scalar-only route, not evidence for a GGV solution.

The previous exclusions remain sound:

- checkpoint 25: if (4) has no nonintegral-z root satisfying the necessary valuation balance, adding (6) cannot restore one;
- checkpoints 22-23: their direct branch analyses used the cubic divisor/contact data before checkpoint 24 and do not depend on sufficiency of (4).

## Immediate collision reduction modulo pi

This repair already sharpens the collision disc. Suppose z=1 mod pi and R is a unit. Then x=zR-1 is integral. Mod pi,

    Kbar(y)=2 y^2(y+x).

From (2),

    r = 1/(1-R) = -1/x      (mod pi).

Because r is a root of Kbar and r is a unit on this branch, it must equal -x. Hence

    x^2=1.                                                (7)

If x=-1 then R=x+1=0 mod pi, contradicting the unit-R hypothesis. Therefore

    x=1,   R=2,   r=2       (mod pi).                    (8)

Thus the unit-R collision branch has one residue class, rather than the unrestricted collision roots of (4).

Branches with v(R)>0 or v(R)<0 remain to be treated separately; no division by their reductions is made here.

## Persistence decision

**FOLLOW THROUGH WITH THE REPAIRED PAIR (4),(6).** First classify the collision disc by v(R). On the unit branch use (8) and lift the pair one order. On nonunit R branches use dominant balance in (6) before invoking polynomiality. Only after the exact root equation survives should the sparse D-divisibility test be spent.
