# R6 obstruction on the same-array quintic-simple survivor

26 September 2026. **Exact row criterion and surviving-subfamily obstruction.**
On the fixed (d,h,k,a,b)=(4,3,2,2,5) family satisfying R0--R5 and
R18--R20, the R6 recurrence uniquely determines A6. Even allowing arbitrary
permitted B4, B5, B6 and all higher coefficients, its polynomiality
obstruction is independent of those choices: R6 has a polynomial A6 exactly
when rho divides L. A nonempty sublocus of the reviewed R0--R5/R18--R20
family has L(2) nonzero, so no member of that sublocus extends to R6.

## Fixed data and the prior same-array family

Keep d=4, h=3, k=2, a=2, b=5, x=s-2, y=s-5, and rho=x^5*y.
The marked coordinate and roots do not move. Keep

    A0=rho^6, B0=rho^4, G0=rho^3,
    J=rho*S, S monic quartic, H=rho*J,
    A1=12*rho^4*J, B1=8*rho^2*J,
    A2=36*rho^2*J^2+rho^3*L, B2=8*J^2+(2/3)*rho*L,
    Z=eta*(2*x+3)/(27*x^4), G1=6*rho*J+rho^3*Z,
    kappa=-2*eta, eta in C*,
    G2=L/2+(5*eta/27)*x*y*(2*x+3)*J+gamma*rho^2.

The exact top caps are deg(L)=14, L_14=30, and
L_13=60*H_15+1350. The prior rowwise family uses

    B3=-(4/3)*S*(12*rho*S^2-L),
    A3=(3/2)*rho^2*B3+16*J^3+4*rho*J*L,
    A4=(3/2)*rho^2*B4+6*J*B3
       +4*J^2*(6*J^2-rho*L)/rho^2+L^2/6,
    A5=(3/2)*rho^2*B5+6*J*B4.

Here deg(B4)<=16 and deg(B5)<=14. For the displayed R0--R5/R18--R20
survivor, B6=B7=0, B8=1, and

    A6=(3*B2-G0)/2, A7=(3*B3-G1)/2,
    A8=(3*B4-G2)/2, A9=sqrt(3)*B5, A10=A11=0, A12=1.

These are the same-array assignments reviewed in the preceding packet.
For the R6 calculation, B6 is released as an arbitrary polynomial of degree
at most 12, and A6 is solved from R6 instead of held at its R18 value.
Coefficients with index greater than 6 do not enter the R6 convolution and
cannot change its polynomiality.

## Exact R6 recurrence

Direct coefficient extraction gives

    R6=3*B0^2*B6+6*B0*B1*B5+6*B0*B2*B4+3*B0*B3^2
       +3*B1^2*B4+6*B1*B2*B3+B2^3
       -2*A0*A6-2*A1*A5-2*A2*A4-A3^2.

On J=rho*S, solving R6=0 over C(s) gives the unique value

    A6= -L^3/(54*rho^3)+(64/3)*L^2*S^2-20*L^2*S^2/rho^2
        -24*L*S^4/rho-3072*rho^2*S^6+3200*S^6
        +B4*(L/(2*rho)-102*S^2+96*rho^4*S^2)
        +B5*(24*rho^3*S-18*rho*S)+(3/2)*rho^2*B6.

This is the complete R6 row recurrence on the stated R0--R5 family;
no higher coefficient can enter it. At a marked root alpha, put
m=ord_alpha(rho) and l=ord_alpha(L). If l<m, the first term has order
3(l-m), strictly below the orders 2(l-m) and l-m of the other possible
poles. Its leading coefficient is nonzero, so no polynomial B4, B5, or B6
can cancel it. If rho divides L, every denominator in the formula cancels.
Therefore polynomial solvability of the R6 row is exactly rho|L.

The individual coefficient budget also requires deg(A6)<=24. This adds
the following exact condition when L=rho*T, where deg(T)=8. Set

    C=B5+4*rho*S*B4,
    W=(8/3)*S*(T^2-144*S^4)+3*rho*C.

After regrouping, all terms of A6 outside 8*rho^2*S*W have degree at most
24. Hence the full degree condition is deg(W)<=8. It is attainable for
every top-cap T: divide S*(T^2-144*S^4)=rho*Q+R with deg(R)<6, set
B4=0 and B5=-(8/9)*Q. Then W=(8/3)*R has degree below 6, and B6 remains
free within its degree budget. Thus the R6 power row alone, with its
literal A6 degree cap and all permitted B6 choices, is solvable exactly
when rho|L. Matching this R6-forced A6 to the existing R18 assignment on
that positive branch is not claimed here.

## Obstruction on an actual prior survivor

Take

    S=s^4+1, J=rho*S, H=rho^2*S,
    L=30*s^14-450*s^13+1,
    eta=1, kappa=-2, gamma=0.

Here H_15=-30, so both stated L top caps hold; L(2)=-3194879. Set
B4=B5=B6=B7=0 and use the prior A3--A5 and A6--A12 assignments above.
Exact direct convolution verifies R0--R5 and R18=G0, R19=G1, R20=G2 on
this same array, together with the corrected J1/J2 data and all stated
coefficient degree budgets.

Since ord_2(rho)=5 and L(2) is nonzero, the first term of the forced R6
value has a pole of order 15 at s=2; every other possible pole has order
at most 10, regardless of polynomial B4, B5, B6. Thus no choice of A6 or
the higher array coefficients completes R6 at this actual R0--R5/R18--R20
survivor. This obstruction already has gamma=0 and eta nonzero.

The unreviewed endpoint hint supplied with the task substitutes on this
family to give its proposed right side as G2-gamma*rho^2. If that later
endpoint identity is valid, it selects gamma=0; the displayed obstruction
already lies on that subfamily. Eta and gamma do not occur in the R6
recurrence itself.

## Remaining scope

On the branch rho|L, the R6 power row has a polynomial, degree-bounded
solution, but compatibility of its forced A6 with R18--R20 remains open.
R7 and later power rows, lower literal membership rows, and both
ordinary-t endpoints remain unchecked on that branch. This packet proves
an exact obstruction on a nonempty part of the prior survivor family; it
does not claim a full-array exclusion or survivor, profile-wide result,
source admission, W16 closure, or JC2 conclusion.

Run:

    python3 research/jobs/W16/delta-one-survivor-lifts/quintic-simple/continuation-r6-obstruction-20260926/verify_r6.py

Fresh independent review is required before integration or promotion.
