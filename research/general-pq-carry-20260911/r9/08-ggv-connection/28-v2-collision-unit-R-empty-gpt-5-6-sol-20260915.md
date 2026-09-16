# R9-08 theorem: the v=2 collision branch with unit R is empty

Status: AUTHOR PROOF. This consumes the repaired accessory system: both the scalar source equation and the omitted root condition `K(r)=0`. No finite resultant is used.

Let

    s=2k-2,
    theta^2=k+1/3,
    pi=theta^-1,
    z=delta/theta,
    R=B/A,
    x=zR-1.

Assume the collision disc

    z=1 (mod pi)

and suppose R is a valuation unit.

## 1. The cubic root equation fixes the complete residue class

Checkpoint 27 proves that `K(r)=0` must be retained, with

    C=4/R+1+2z(3k-1)-2k*pi,
    r=(C-2z)/C.

Because R is a unit, x is integral. Mod pi the normalized cubic is

    Kbar(y)=2 y^2(y+x).

Moreover

    r=-1/x  (mod pi).

The quotient root r is nonzero, so it must equal the nonzero cubic root `-x`. Hence `x^2=1`. The choice `x=-1` would give `R=x+1=0 mod pi`, contrary to the branch hypothesis. Therefore every full solution in this branch would satisfy

    z=1,  R=2,  x=1,  r=2       (mod pi).               (1)

In particular x, R, r, 1-r, C and C-2z are all units.

## 2. The source scalar equation forces B to have positive valuation

The exact necessary scalar equation is

    3 z^3 B^3 R (C-2z)^2
      = k(4k-3) x pi^4.                                  (2)

Write

    a=v_3(4k-3),
    c=v_3(k),

with the normalized local valuation `v(3)=2`, `v(pi)=1`. Using the units in (1), equality of valuations in (2) gives

    2+3v(B)=2a+2c+4,

hence

    v(B)=2(a+c+1)/3 >0.                                  (3)

No integrality of that rational number is assumed; (3) is a necessary equality in the algebraic closure.

## 3. Laguerre differential recurrence forces v(B)<=0

Here

    B(delta)=L_s^(theta-s)(delta),
    delta=theta z.

Put

    r_j=B^(j)(delta)/B(delta),

where derivatives are with respect to delta. The Laguerre differential equation and its j-th derivatives give, for `0<=j<=s-2`,

    delta r_(j+2)
      +(theta-s+j+1-delta) r_(j+1)
      +(s-j) r_j=0.                                      (4)

After division by `delta=theta z`, the two recurrence coefficients are

    a_j=(1-z)/z +(j+1-s)pi/z,
    b_j=(s-j)pi/z.                                       (5)

Since `z=1 mod pi`,

    v(a_j)>0,
    v(b_j)>=1.                                           (6)

The contiguous derivative identity is

    delta B'/B = theta/R-(theta-s),

so

    r_1=B'/B = [1/R-1+s*pi]/z.                           (7)

By (1), `1/R=2 mod pi`; hence `r_1=1 mod pi`, so

    v(r_0)=v(r_1)=0.                                     (8)

Induction in (4)-(6) now gives

    v(r_j)>=0  for every 0<=j<=s.                        (9)

Indeed each new r_(j+2) is a sum of positive-valuation coefficients times already-integral r_j,r_(j+1).

But the leading coefficient of `L_s^(theta-s)` is `(-1)^s/s!`, so

    B^(s)(delta)=(-1)^s.

Therefore

    r_s=(-1)^s/B,
    v(r_s)=-v(B).                                        (10)

Equations (9)-(10) imply

    v(B)<=0,                                              (11)

contradicting (3).

## Theorem

There is no full corrected next-band v=2 solution in the collision disc `z=1 mod pi` with R a valuation unit.

The proof retains arbitrary algebraic collision depth `v(z-1)>0`, repeated roots of the quadratic accessory polynomial, and both complex embeddings. It uses no real-root argument, discriminant saturation, finite cutoff, or modular emptiness lift.

## Remaining v=2 collision branches

Only

    v(R)>0  or  v(R)<0

remain in the collision disc. They must be analyzed from the exact root equation before any reduction of K modulo pi that assumes integral x.

## Persistence decision

**FOLLOW THROUGH.** Treat `v(R)>0` next: then x=zR-1 is a unit congruent to -1, while C is dominated by `4/R` and r approaches 1. Insert this balance into K(r)=0 and show whether the root equation permits such a lift. Then treat `v(R)<0`, where x is nonintegral and the normalized cubic must be rescaled before reduction.
