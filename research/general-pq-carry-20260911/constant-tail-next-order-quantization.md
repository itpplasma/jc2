# Next-order quantization after the constant-tail resonance

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This continues `primitive-zero-lambda-constant-tail-resonance.md`. Once the exceptional leading remainder

    a=4delta,  r_0 in C*

occurs, the next nonzero remainder order is not arbitrary. The square equation and scalar-bracket ordering reduce the branch to at most three arithmetic next-jet types.

## 1. Setup

Keep a primitive lambda=0 signed-strip square core with

    delta=d*(beta-alpha),
    scalar bracket order=5delta.

Assume

    Rhat=c*x^(4delta)+x^b r_b(w)+higher,                  (1)

where

    c in C*,
    b>4delta                                             (2)

is the first order after `4delta` whose coefficient is nonzero. If there is no such finite b, interpret `b=infinity` until the scalar order.

Put

    rho=ord_x Nhat.

The previous constant-tail theorem gives

    **rho>4delta/3.**                                    (3)

## 2. The square equation gives rho<=2delta

Suppose first

    2rho>4delta.                                         (4)

At order `4delta`, `Nhat^2` has no contribution while the square equation

    Nhat^2=Hhat Qhat+Rhat

would require

    G q_0 + c=0,                                         (5)

where G=Hhat(0,w) is monic of positive degree and q_0 is the leading polynomial coefficient of Qhat. No polynomial q_0 can satisfy (5), since a nonconstant polynomial cannot divide a nonzero scalar.

Therefore

    **rho<=2delta.**                                     (6)

Together with (3):

    **4delta/3<rho<=2delta.**                            (7)

If `2rho<4delta`, the leading square equation is `n^2=Gq` and the first N,Q bracket order is `3rho`. If `2rho=4delta`, the N,Q bracket begins no earlier than `6delta`, so it lies beyond the scalar order.

## 3. A later H,R jet cannot occur alone

At order `4delta`, the H,R leading coefficient vanishes because the leading remainder coefficient c is constant and the factor `4delta-a` is zero.

By minimality of b in (1), there are no intermediate remainder coefficients. The cross term between the leading scalar remainder and an Hhat correction also vanishes for the same resonance factor `4delta-a=0`.

Hence the first later H,R contribution, at order b, has coefficient

    -delta G r_b' +(4delta-b)G' r_b.                     (8)

Since `b>4delta`, equation (8) cannot vanish identically for nonzero polynomial r_b: it would make a product of positive powers of G and r_b constant. Thus the first later H,R jet cannot be uniquely sub-scalar.

## 4. Case rho<5delta/3

Assume

    rho<5delta/3.                                        (9)

Then by (7), `2rho<4delta`, so Qhat starts at order `2rho` and the N,Q bracket starts at

    3rho<5delta.                                         (10)

If `b<3rho`, the H,R jet at b is uniquely leading below scalar order, impossible by Section 3.

If `b>3rho`, the N,Q bracket at `3rho` is uniquely leading. The primitive UFD/logarithmic theorem excludes this.

Therefore necessarily

    **b=3rho.**                                          (11)

So the first later remainder jet must balance the first N,Q bracket exactly.

## 5. Case rho>5delta/3

Assume

    rho>5delta/3.                                        (12)

The N,Q bracket cannot contribute before scalar order `5delta`. If `b<5delta`, the H,R contribution at b is uniquely sub-scalar and impossible. If `b>5delta` (including no later remainder before scalar), no bracket contributes at the prescribed scalar order, contradiction.

Thus

    **b=5delta.**                                        (13)

The first nonconstant remainder jet itself must carry the scalar-level H,R contribution.

## 6. Scalar equality

If

    3rho=5delta,                                         (14)

then the N,Q bracket already reaches the scalar order. The first later remainder order only satisfies

    b>=5delta;                                           (15)

it may equal the scalar order and balance there, or occur later while N,Q supplies the scalar. This is the unique equality resonance.

## 7. Universal constant-tail next-jet classification

Every primitive constant-tail endpoint therefore satisfies exactly one of:

1. `4delta/3<rho<5delta/3` and

       **b=3rho;**

2. `3rho=5delta` and

       **b>=5delta;**

3. `5delta/3<rho<=2delta` and

       **b=5delta.**

There is no open-ended sequence of possible first next-remainder orders.

## 8. Live beta5 consequence

For beta5,s14,

    delta=4,
    a=16.

The integer range (7) is

    rho in {6,7,8}.

Since `20/3` is not integral, the equality case is absent. Therefore the complete arithmetic list is

    **(rho,b)=(6,18),(7,20),(8,20).**                    (16)

In particular the rho=6 constant-tail branch meets the same x-order 18 at which the separate balance resonance `a=18,rho=6` occurs. The rho=7,8 branches first acquire nonconstant remainder data exactly at the scalar order 20.

## 9. Scope

The theorem quantizes the first next jet; it does not exclude the three beta5 types in (16). At scalar order a bracket coefficient equals the prescribed nonzero constant rather than vanishing, so the scalar-level equations must be retained exactly.

The next universal target is to combine (16) with the Newton/infinity endpoint trichotomy or the spectral Kummer class, rather than continue arbitrary higher x-jets.
