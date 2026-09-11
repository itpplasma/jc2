# CORRECTION: the sixth polynomial part carries the forced scalar

11 September 2026. This note records the first failed inference in the recent
`next-69-remainder-20260911` continuation and preserves the valid prefix.
Original unrestricted JC2 remains OPEN.

## 1. Forced-tail convention

For p=6 and deg(D)=beta, the scoped target is

    T_1=...=T_(6 beta-2)=0,
    T_(6 beta-1)=sigma != 0,                              (1)

where

    S_- = sum_(ell>=1) T_ell t^-ell.

The first five polynomial parts are indeed zero because j beta <= 5 beta <=
6 beta-2:

    [D^j S_-]_+=0,              1<=j<=5.                 (2)

This is the range used by the predecessor packets and is unaffected.

At j=6 the situation changes. Since D is monic of degree beta, D^6 is monic
of degree 6 beta. Therefore

    P6 := [D^6 S_-]_+ = sigma t + rho                    (3)

for some rho in the coefficient field. In particular

    deg P6=1,       [t]P6=sigma !=0.                     (4)

The previous `proof.md` called this the "sixth zero polynomial part" and set
it equal to zero. That is the FIRST FAILED INFERENCE.

At the next level write

    P7 := [D^7 S_-]_+.

If N6=D^6 S_- - P6 is the negative part, then

    P7=D P6+W6,      W6=[D N6]_+,      deg W6<beta.       (5)

There is no reason for W6 to vanish or to have degree <=s-1.

## 2. Corrected form of the displayed block equations

Keep all notation from `proof.md`:

    X1=[LJ/D]_+, Y1=[EH/D]_+, Z7=[R7/D]_+,
    X2=[LK4/D]_+, Y2=[EJ/D]_+, Z8=[R8/D]_+.

The block calculation preceding equation (10) is valid and gives

    [D^6 S_-]_+
      =-Omega D-(LH+E Pi+X1+Y1)/18+Z7.

Hence the correct sixth relation is

    18 Omega D+LH+E Pi+X1+Y1-18 Z7 = -18 P6,             (6)

not zero. Its right side is a nonconstant linear polynomial with

    [t](right side)=-18 sigma !=0.                        (7)

Likewise the block calculation preceding equation (11) gives the correct
seventh relation

    18 Omega D^2 +(LH+E Pi)D+LJ+EH+X2+Y2
       -18R7-18Z8 = -18 P7.                              (8)

Subtracting D times (6) from (8) yields

    r_LJ+r_EH+X2+Y2-18r_7-18Z8 = -18 W6,                (9)

where W6 is defined by (5) and has only the generic bound deg W6<beta.

Thus equation (9) does NOT imply

    deg rem_D(LJ+EH-18R7) <= s-1.

The claimed extra tail-forced degree drop in `degree-drop.md` is RETRACTED.

## 3. What survives

The following mathematics is unaffected:

1. the first five quotient/carry equations, since they use only zero tails in
   the range (2);
2. the universal block compiler, generating function, differential chain and
   mixed ladder operator;
3. the exact identities F_p=-(L/p)F_1 and the Euclidean quotient/Hankel
   relations;
4. the p=6 cubic block reductions for F7,F8,F9 in `proof.md`;
5. the algebraic description

       E=A L+B Pi+C N+D0,
       H=alpha Pi+beta1 N+gamma Q

   in the stated 3 beta/4<s<4 beta/5 range, and the fact that the next quotient
   Q is nonzero there;
6. the Euclidean definitions R1,R2,R3 and the identity expressing J linearly
   in R3, PROVIDED these are used only after the valid first-five prefix.

What does not survive is promotion of the j=6 and j=7 polynomial parts to zero
or the derived claim that R3 is subject to the stated s-1 degree drop.

## 4. Correct frontier

For (beta,s)=(9,7), equivalently deg R=16, the sixth block relation should now
be viewed as a FORCED-SCALAR CARRIER:

    E6:=18 Omega D+LH+E Pi+X1+Y1-18Z7

satisfies

    deg E6=1,        [t]E6=-18 sigma !=0.                (10)

The Euclidean/Hankel identity

    [Pi^2/D]_+=(3/8)Q

still explains cancellation of the high quotient-level part. It does NOT
justify setting the surviving linear remainder E6 to zero. The next positive
proof task is therefore to compute or constrain this linear remainder using
fixed Magnus constants and source-root descent, or to derive a different
remainder identity that does not cross the forced-scalar order.

This correction is stronger research discipline, not a setback to the
universal p,q identities. It prevents a false degree-drop lemma from becoming a
new name for the unresolved hard core.
