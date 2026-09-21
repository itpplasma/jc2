# Controls for the all-template (3,7) obstruction

21 September 2026. AUTHOR controls; independent review pending.

## 1. Genuine cyclic-quotient germ control

Let

    Y = Spec C[U,V,W]/(UW-V^2)

and define

    P = W^2 + V,
    Q = W^3 + (3/2) V W + (3/8) U.

On the double cover U=s^2, V=st, W=t^2 this is invariant under
(s,t)->(-s,-t).  Eliminating the source variables gives the monic relation

    W^4 - 6 P W^2 + 8 Q W - 3 P^2 = 0.

Thus the descended map is finite of degree four.  The quotient order is
H=2; the missing-axis ramification index is e=3; the retained defect is one.
The retained open is C* x C, not A^2.  Hence quotient caps genuinely occur,
but this control is not a Keller counterexample.

## 2. Fixed-cusp family

For

    P=t^2+s^(2k),
    Q=t^3+(3/2)s^(2k)t,

the exact Jacobian calculation gives missing index e=4k, local surface degree
N=6k and retained defect r=2k.  The retained branches have normalization
degree k.  This verifies that no fixed-Milnor defect bound is being smuggled
into the proof.

## 3. Negative logical control

Integrality of the local degree together with the cap equation is only a
numerical necessary condition.  It does not by itself construct a finite
normal source germ with the required actual missing axis, nor identify the
finite-tail quotient order with an externally chosen filling order.

The theorem therefore states C1--C5 explicitly and does not infer them from
the arithmetic.

## 4. Scope

The scripts in this packet check exact polynomial identities, divisibility,
finite branch lists, symbolic template equations and the final determinants.
They do not certify source forcing, topology, the normal-circle/cap
identification, or unrestricted JC2.
