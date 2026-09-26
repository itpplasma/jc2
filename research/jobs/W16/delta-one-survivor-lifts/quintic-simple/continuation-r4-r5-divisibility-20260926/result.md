# Same-array R4/R5 narrowing after corrected J2

26 September 2026. **Exact row narrowing; full array open.** On the fixed
(d,h,k,a,b)=(4,3,2,2,5) corrected-J2 and top-cap locus, the next power row
R4 is polynomially solvable exactly when (s-2)^3(s-5) divides J.
After this narrowing, R5 has an exact rootwise solvability criterion.
Some R4 survivors fail R5 for every choice of the still-free coefficient
B3, while a nonempty sublocus solves R0 through R5 and retains the reviewed
R18/R19/R20 assignments. No full array or pair is claimed.

## Fixed full-gate locus and preserved data

Keep the selected q_chart=1,n=3,beta=s carrier and the original marked
coordinate s; the roots stay at 2 and 5. Put

    x=s-2, y=s-5, rho=x^5*y,
    (p,q,w,D)=(12,8,6,18), lambda=1,
    A0=rho^6, B0=rho^4, G0=rho^3.

The reviewed full-A1 corrected-J2 family is

    H=rho*J, J monic degree 10,
    A1=12*rho^4*J, B1=8*rho^2*J,
    K=12*J^2+rho*L,
    A2=36*rho^2*J^2+rho^3*L, B2=8*J^2+(2/3)*rho*L,
    Z=eta*(2*x+3)/(27*x^4), G1=6*rho*J+rho^3*Z,
    kappa=-2*eta, eta in C*.

The same top caps remain imposed:

    deg(L)=14, L_14=30, L_13=60*H_15+1350.

All lower coefficients of L, the monic degree-10 parameter J before the
new row restrictions, and the corrected-J2 integration constant gamma in

    G2=L/2+(5*eta/27)*x*y*(2*x+3)*J+gamma*rho^2

are retained. In particular, eta and kappa stay nonzero and linked by
kappa=-2*eta. The reviewed P/Q top-cap rows use the already fixed data
through A2,B2,G2; the later assignments below leave those rows unchanged.

The corrected-J2 value of G2 couples to R20 on the whole pre-R4 gate locus.
In the same coefficient arrays, the reversed R20 convolution is

    R20=3*B8^2*B4+6*B8*B7*B5+3*B8*B6^2+3*B7^2*B6
        -2*A12*A8-2*A11*A9-A10^2.

Taking B8=A12=1, B4=B5=B6=B7=0, A8=-G2/2, and
A9=A10=A11=0 gives R20=G2 for every J,L,eta,gamma above. The reviewed
continuation packet also solves R3 and aligns R18/R19 on that same array.
The calculations below add the next omitted power rows; G2 remains the
corrected-J2 polynomial, not an independent variable.

## Exact R4 condition

Use R_m=[z^m](B^3-A^2). The R3 row uniquely gives

    A3=(3/2)*rho^2*B3+16*J^3+4*rho*J*L

for any polynomial B3. Direct coefficient extraction at the next row gives

    R4=3*B0^2*B4+6*B0*B1*B3+3*B0*B2^2+3*B1^2*B2
       -2*A0*A4-2*A1*A3-A2^2.

Solving this equation for A4 over C(s) yields

    A4=(3/2)*rho^2*B4+6*J*B3
       +4*J^2*(6*J^2-rho*L)/rho^2+L^2/6.

The first two terms and L^2/6 are polynomial for every polynomial B3,B4.
Thus a polynomial A4 exists exactly when

    rho^2 divides J^2*(6*J^2-rho*L).

At s=2, write r=ord_2(J). If r<=2, the two terms in
6*J^2-rho*L have orders 2r<=4 and at least 5, so the numerator has
order 4r<10. If r>=3, that numerator has order at least
2r+5>=11. At s=5, if J(5)!=0, the numerator has order zero; if
(s-5)|J, it has order at least three. Consequently the exact condition is

    (s-2)^3*(s-5) divides J.

This criterion is independent of B3,B4 and of the lower coefficients of
L. When it holds, the displayed recurrence gives the unique polynomial
A4; with deg(B3)<=18 and deg(B4)<=16, it has deg(A4)<=28, within the
literal coefficient budget.

## Exact R5 criterion and a further cut

After substituting the R3 and R4 recurrences, direct extraction of R5 gives

    M=12*J^2-rho*L,
    A5=(3/2)*rho^2*B5+6*J*B4
       -M*(4*J*M+3*rho^2*B3)/(6*rho^4).

For a fixed gate point satisfying R4, let m=ord_alpha(rho),
r=ord_alpha(J), and mu=ord_alpha(M), at alpha=2,5. A polynomial B3
can make A5 polynomial exactly when

    r+mu >= 2*m at alpha=2 and alpha=5.

If r+mu<2m, the term 4*J*M has strictly smaller order than
rho^2*B3; hence the numerator of the fraction has order
r+2*mu<4m, so no choice of B3 can remove the pole. Conversely, when
r+mu>=2m, J*M/rho^2 is regular at the marked root. Choose the local jet
of B3 to agree with -4*J*M/(3*rho^2) modulo the root parameter to power
max(0,2m-mu). The two local conditions combine by CRT. Their total modulus
degree is at most 10+2=12, so a representative of degree below 12 exists
and meets the deg(B3)<=18 budget. This makes the R5 fraction polynomial.

There are R4 survivors that fail this R5 criterion. For example, take

    J=(s-2)^3*(s-5)*s^6,
    H=rho*J,
    L=30*s^14+(60*H_15+1350)*s^13+1.

Then J is monic of degree 10 and passes R4. Exact orders are
ord_2(J)=3, ord_2(M)=5, so 3+5<10; every polynomial B3 leaves an
R5 pole. This is a pointwise obstruction within the top-cap locus, not an
obstruction to the whole family.

## Nonempty same-array R0--R5, R18--R20 sublocus

The cut still leaves a nonempty family with all indicated parameters free:
choose J=rho*S with S any monic quartic. Keep any top-cap-compatible L,
any eta in C*, and any gamma in C. Write M=12*J^2-rho*L, and choose arbitrary B4,B5
within their coefficient degree budgets. Set

    B3=-(4/3)*S*(12*rho*S^2-L),  B6=B7=0, B8=1,
    A3=(3/2)*rho^2*B3+16*J^3+4*rho*J*L,
    A4=(3/2)*rho^2*B4+6*J*B3
       +4*J^2*(6*J^2-rho*L)/rho^2+L^2/6,
    A5=(3/2)*rho^2*B5+6*J*B4,
    A6=(3*B2-G0)/2, A7=(3*B3-G1)/2,
    A8=(3*B4-G2)/2, A9=sqrt(3)*B5, A10=A11=0, A12=1.

Here 4*J*M+3*rho^2*B3=0, so the R5 fraction vanishes. The displayed
assignments give R3=R4=R5=0 and, by direct high-row convolution,
R18=G0, R19=G1, R20=G2. R0,R1,R2, the exact J1 forcing, and the corrected
J2 equation are unchanged; no later Jacobian coefficient row is asserted.
The choices stay within the literal individual degree budgets
deg(A_i)<=36-2i and deg(B_j)<=24-2j; the reviewed P/Q top caps are
unchanged. This is a rowwise family with the same marked roots, same
nonzero J1 constant, and same-array R20 coupling.

## First unresolved bridge and scope

For this surviving sublocus, the first unchecked power row is R6. The rows
R6 through R17 have not been solved or excluded. The lower literal membership
rows and both ordinary-t endpoint conditions are also unchecked. The result
does not claim a full coefficient array, a full pair, source admission,
profile-wide survival or exclusion, W16 closure, or a JC2 conclusion.

Run the exact verifier:

    python3 research/jobs/W16/delta-one-survivor-lifts/quintic-simple/continuation-r4-r5-divisibility-20260926/verify_r45.py

The verifier independently expands the convolution rows on formal
coefficients, tests exact polynomial divisibility and pole examples, and
checks an exact same-array fixture through R5 and R18--R20 together with its
corrected J1/J2 and top-cap data. Fresh independent review is required before
integration or promotion.
