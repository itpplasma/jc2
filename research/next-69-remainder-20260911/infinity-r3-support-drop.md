# Infinity filtration drop for the beta=9 third remainder

11 September 2026. AUTHOR PROOF combining the recorded infinity proper-power
theorem with monic approximate-root division; independent review pending. This
supplies the first upper-support improvement for the remaining scalar carry
r0. It is not a sector exclusion or unrestricted JC2 proof.

## 1. Infinity filtration

Keep p=6,q=9,beta=9 and let

    A=t^54+sum_(j=2)^54 u_j(z)t^(54-j).

The infinity theorem in
`research/scalar-tail-descent-20260910/theorems.md` defines

    delta=max_j deg_z(u_j)/j >0                           (1)

and proves that the dominant infinity symbol has the proper-power form

    A_*=G(t)^2,          deg G=27.                        (2)

The signed-strip theorem gives

    delta<=alpha.                                        (3)

Let D be the unique monic approximate sixth root of A, deg_t D=9, and write

    A=D^6+R,             deg_t R=16.                     (4)

To make the rational filtration completely algebraic, write delta=a/e in
lowest terms, pass temporarily to z=s^e, and assign t the s-weight a. For a
coefficient f(z)t^j its filtration degree is

    e deg_z f + a j.                                     (5)

Taking top associated-graded symbols commutes with addition, multiplication,
and monic Euclidean division in t.

Let D_* be the degree-nine leading symbol of D in this filtration. Equation
(4) gives

    R_*=G^2-D_*^6,       deg_t R_*<=16.                  (6)

But

    G^2-D_*^6=(G-D_*^3)(G+D_*^3).                        (7)

The second factor is monic up to leading coefficient two and has t-degree 27.
If the first factor were nonzero, the product would have t-degree at least 27,
contradicting (6). Therefore

    G=D_*^3,
    R_*=0.                                                (8)

Thus the approximate-sixth-root remainder has STRICTLY smaller infinity
filtration than its natural weight.

## 2. Strictness propagates through the Euclidean quotient chain

Write

    R=LD+E,                                               (9)

with deg L=7, deg E<9. Monic division commutes with the associated graded. Since
R_*=0, its graded quotient and remainder are both zero:

    L_*=0,
    E_*=0.                                               (10)

Now form

    Pi=(3/8)[L^2/D]_+,
    N =[L Pi/D]_+,
    Q =[L N/D]_+,
    R3=L N-DQ.                                           (11)

At each step the natural leading symbol is obtained by the same monic quotient
operation on the preceding leading symbols. Equation (10) therefore gives
successively

    Pi_*=N_*=Q_*=R3_*=0.                                 (12)

In words: the strict infinity filtration drop of R propagates all the way to
the third Euclidean remainder. No cancellation or genericity assumption is
used.

## 3. Consequence for the invariant coefficient r0

Write

    R3(z,t)=sum_(j=0)^8 r_j(z)t^j.

The natural coefficient weight of r_j in R3 is

    162-j,                                               (13)

because the signed-strip scaling already proved

    R3hat=z^(162Delta)R3(z,w/z^Delta).

Equivalently it follows directly from the quotient-chain deficits

    L:45,
    Pi:81,
    N:117,
    Q:153,
    R3:162.

Since R3_*=0, the j=0 coefficient satisfies the STRICT degree inequality

    deg_z r0 < 162 delta.                                (14)

Source-root invariance gives r0 in C(x), x=z^9. Therefore every z-degree of a
nonzero monomial in r0 is a multiple of nine. Combining (3),(14),

    deg_x^+(r0) <=18alpha-1.                             (15)

This improves the previous total-degree bound

    deg_x^+(r0)<=18alpha                                 (16)

by at least one full x-power for every admissible alpha.

More precisely,

    deg_x^+(r0) <18delta,                                (17)

so whenever delta is known more sharply than alpha the upper support improves
accordingly.

## 4. Two-sided finite Laurent band

The zero-end first-five argument gives

    ord_x r0 >= -14Delta+3.                              (18)

Thus, without assuming the shallow degree-five branch,

    supp_x(r0) subset
      [-14Delta+3, 18alpha-1].                           (19)

In a shallow degree-five branch with ord_x Lhat=a, the stronger onset theorem
gives

    ord_x r0>=3a-14Delta.                                (20)

Hence both ends now contribute strict information to the same invariant scalar
carry.

## 5. Scope and next step

The infinity argument uses the EXISTING proper-power leading-symbol theorem; it
does not infer a symmetric marked local factorization or identify the two
endpoint roots. Its content is only the associated-graded vanishing (8) and the
propagated filtration drop (12).

The improvement by one x-degree does not by itself empty the Laurent band.
The next useful step is to propagate not just vanishing of the top graded
symbol but the first nonzero graded correction through the quotient chain, and
compare it with the discrete endpoint Magnus modes. That would couple the top
coefficient of r0 to fixed Magnus data rather than only bound its support.

No terminal contradiction is asserted here.