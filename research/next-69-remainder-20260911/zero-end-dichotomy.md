# Zero-end divisibility-or-degree-drop dichotomy

11 September 2026. AUTHOR PROOF under the corrected beta=9 first-five system
and signed-strip descent; independent review pending. This is a structural
endpoint lemma, not a full sector exclusion.

## Statement

Keep p=6,beta=9,s=7 and Delta=beta-alpha. Write

    b=ord_x(Pihat)

for the x-adic order of the nonzero hatted quotient polynomial Pihat. Then at
least one of the following holds:

    (A) b >= 3Delta+1;                                   (1)

or

    (B) the first nonzero x-slice of Pihat has w-degree <=3. (2)

Thus a shallow x-adic quotient is forced to lose its two highest possible
w-degrees (Pihat has global w-degree at most five).

## Proof

The hatted valid first-five relation is

    x^(7Delta)Ehat
      =A0 x^(8Delta)Lhat
       +B0 x^(4Delta)Pihat
       +C0 Nhat
       +D0 x^(13Delta),                                  (3)

with B0,C0 nonzero. The exact x=0 sixth-power argument gives

    ord_x Lhat>=1,
    ord_x Ehat>=1.                                       (4)

Hence every term in (3) except the Pihat and Nhat terms has x-order at least

    7Delta+1.                                            (5)

If (A) fails, then

    b+4Delta < 7Delta+1.                                 (6)

Consequently the x^(b+4Delta) coefficient in (3) can only come from
B0 x^(4Delta)Pihat and C0 Nhat. It follows that

    ord_x Nhat=b+4Delta                                  (7)

and the first nonzero x-slices satisfy

    C0 N_(b+4Delta)(w) = -B0 Pi_b(w).                    (8)

But globally deg_w Nhat<=3. Therefore the left side of (8) has w-degree at
most three. Since B0,C0 are nonzero constants,

    deg_w Pi_b<=3,                                       (9)

which is (B).

No genericity or noncancellation assumption is used; (6) makes the relevant
x-order isolated from every other term.

## Interpretation

The zero-end equations cannot support a generic shallow leading slice of the
five-degree quotient Pi. Either Pi moves at least 3Delta+1 powers deeper into
the x-adic filtration, or its first slice drops from possible degree five to at
most degree three.

The second alternative is naturally compatible with the Euclidean quotient
interpretation: it says the first visible quotient of Lhat^2 by the endpoint
root Dhat has lower degree than the global quotient. A future iteration can
combine this with

    Pihat=[(3/8)Lhat^2/Dhat]_+

and the marked factor

    Dhat(0,w)=(w-kappa)^Delta J(w), deg J=alpha,

to determine whether the degree drop forces extra x-divisibility of the top
coefficients of Lhat or exact composition.

No such iteration or contradiction is claimed here.
