# H10: exact two-ended differential-Laurent normal form

**AUTHOR PROOF; independent review pending. Full H10 A/B remains OPEN.**
GPT-5.6 Sol, 15 September 2026.
Branch: `worker/r7-h10-endpoint-finite-systems-gpt-6-astra-pro-20260915`.

## Working packet

TERMINAL CLAIM: exclude the complete marked two-endpoint system on A/B.
ESTABLISHED HERE: an exact one-spectral-variable normal form over the
one-variable algebraic cover C(z)/C(s), including both extreme coefficients,
and the first sourced formal remainder at BOTH ends.
FIRST GAP: show that the two formal source remainders cannot be joined by one
finite Laurent polynomial G with all intermediate marked coefficients.
FALSIFIER: a marked monomial outside the stated Y interval, a wrong endpoint
coefficient, or a rational polar source primitive missed by the local divisor
analysis.
FORBIDDEN: first source solvability implies a finite completion; a formal
fractional power is a global rational function; the cover degree 5/7 is a
Keller-map degree.
CHECK: `check_r7_h10_two_ended_laurent.py` rebuilds the transformations,
extreme coefficients and both polar primitives directly.

## 1. A separated algebraic base

Use the canonical functions of the companion note

    X=H(z)T^3,               Y=R(z)/(H(z)T),
    s=X Y^3=R(z)^3/H(z)^2.                                (1)

Then

    T=R/(H Y),
    K=C(z,T)=C(z,Y),         K0=C(X,Y)=C(s,Y).             (2)

The relation

    s=D(z)/(z-1)^L                                             (3)

has degree L=5 on A and L=7 on B. Hence C(z)/C(s) has that prime degree.
The primitive identity gives

    s'(z)=C_R R(z)^2/H(z)^2.                              (4)

Indeed s=1/q and q'=-C_R H^2/R^4.

Substituting T=R/(HY) into the literal primary chart gives

    x=z^2 (R/H)^6 Y^-6 + z^2 (R/H)^5 Y^-5,
    y=A(z)Y^3,             A(z)=H^3/(zR^3).              (5)

Directly

    J_(s,Y)(x,y)=1/(C_R Y^3).                            (6)

Thus for ANY two rational functions F,G in the plane field

    J_(x,y)(F,G)=kappa
 iff
    J_(s,Y)(F,G)=(kappa/C_R) Y^-3.                       (7)

This is an equality of the complete rational functions, not a window
approximation.

## 2. The marked polynomial lattice has two exact common-power ends

Let P_h be any size-h member of the literal H5 marked polynomial space, with
both full faces and finite angular form H^h. Write it through (5) as a finite
Laurent polynomial in Y over C(z).

**Theorem 1.** It has the exact form

    P_h = s^h Y^(-3h)
          + sum_(r=-3h+1)^(9h-1) p_(h,r)(z) Y^r
          + b(z)^h Y^(9h),                               (8)

where every p_(h,r) is rational in z and

    b(z)=e0^3 A(z)^3,             e0=-4 c^3 !=0.          (9)

Here c is the shared polar parameter of the marked H5 problem. Both endpoint
coefficients in (8) are nonzero; no condition is placed on the intermediate
coefficients beyond the original marked polynomial lattice.

*Proof, lower end.* The reviewed finite mark says

    T^(-3h) P_h(z,T)=H(z)^h+O(T^-1)

at T=infinity. Since T=(R/H)Y^-1,

    P_h=(R/H)^(3h) H^h Y^(-3h)+higher Y powers
       =s^h Y^(-3h)+higher powers.

Polynomiality of the normalized finite series gives no power below -3h.

*Proof, upper end.* A monomial x^i y^j contributes only Y powers

    -6i+3j,...,-5i+3j.

The H5 support inequality 2j-3i<=6h gives

    -5i+3j <= 9h-i/2 <= 9h.

Equality at 9h forces i=0,j=3h. Thus y^(3h) is the unique monomial producing
the largest Y power. The complete polar face fixes its coefficient to
`e0^(3h)`. Equation (5) then gives the last term

    e0^(3h) A^(3h) Y^(9h)=(e0^3 A^3)^h Y^(9h).

This proves (8)-(9) with every other coefficient stratum retained. QED.

Consequently an A/B Keller pair becomes

    F=s^m Y^-3m+...+b^m Y^9m,
    G=s^n Y^-3n+...+b^n Y^9n,                            (10)

with the SAME s,b and the exact source (7).

## 3. Formal source remainder lemma

Let K1 be a characteristic-zero differential field with derivation d/ds.
Suppose finite Laurent polynomials F,G in K1[Y,Y^-1] satisfy

    J_(s,Y)(F,G)=k Y^-3,          k!=0,                  (11)

and at Y=infinity

    F=b^m Y^(9m)+lower,
    G=b^n Y^(9n)+lower,           b!=0.                  (12)

No relation between the lower coefficients is assumed.

**Lemma 2.** After finitely many exact formal subtractions of commuting
fractional powers of F, the first noncommuting remainder has leading term

    c(s) Y^(-9m-2),                                      (13)

and with

    Q=b^m c                                                (14)

one necessarily has

    9 Q_s+2(b_s/b)Q=-k/m.                                (15)

All coefficients in this construction stay in K1.

*Proof.* Work in K1((Y^-1)). If the current remainder has highest term
cY^r and 9m+r-1>-3, its bracket with the top term of F must vanish. Hence

    r b_s c-9b c_s=0.                                    (16)

Whenever such a rational coefficient occurs, it is the leading coefficient
of the formal commuting power `F^(r/(9m))`; subtract that complete binomial
series, whose bracket with F is identically zero. This raises the remainder
order. Only finitely many integer r occur before the source order. The
remainder cannot vanish because (11) is nonzero. At the first source order

    9m+r-1=-3,

so r=-9m-2. Lower terms of F contribute smaller Y exponents. Comparing the
Y^-3 coefficient gives

    m b^(m-1)[(-9m-2)b_s c-9bc_s]=k.

Substitute Q=b^m c and rearrange to obtain (15). QED.

The same argument at Y=0, using the lower common base X=sY^-3, gives the
universal first source remainder

    (k/m) s^(1-m) Y^(3m-2)                               (17)

up to the sign convention of (11). Thus both ends have a forced sourced
remainder; neither can be deleted as an optional coefficient stratum.

## 4. The opposite-end primitive exists on BOTH remaining families

For the actual H10 coefficient field K1=C(z), derivation d/ds means
`(s')^-1 d/dz`. Constants in e0 do not affect b'/b. Put

    a0=H^3/(zR^3),              b=e0^3 a0^3.              (18)

Equation (15) is equivalent to

    9 Q'+2(b'/b)Q=K s',          K in C*.                 (19)

The following rational functions solve it with nonzero constants.

On A, with gamma=(5-a)/3,

    Q_A=z(z-gamma)^2/(z-1)^6,
    K_A=3(2a-7)/10.                                      (20)

The quadratic relation 2a^2-5a+5=0 makes K_A a unit for BOTH conjugate
labels.

On B, with q2=z^2-7z/3+14/9,

    Q_B=z q2^2/(z-1)^8,
    K_B=-27/14.                                          (21)

Direct differentiation gives (19) exactly. Hence the first sourced equation
at the polar end is soluble on both A and B. This is a negative result against
trying to close H10 with one additional polar row.

There is nevertheless rigidity behind (20)-(21). At z=0, z=1, the roots of
R not shared by H, and infinity, the divisor of any rational solution of (19)
is forced up to the resonant homogeneous choices. The extremal resonances
select precisely (20)-(21). A nonzero rational solution of the homogeneous
equation would be proportional to b^(-2/9); this is impossible in C(z)
because ord_0(b)=-3 is not divisible by 9/gcd(2,9)=9. Therefore the rational
inhomogeneous solution, when it exists, is unique for its K. The checker
verifies both equations rather than using this divisor reconstruction as an
oracle.

## 5. What is left after this reduction

Equations (8), (10), (11) are now a compact exact statement of H10:

> over the fixed prime cover C(z)/C(s) of degree 5 or 7, decide whether two
> finite Laurent polynomials with lower powers (-3m,-3n), upper powers
> (9m,9n), the two displayed common-power endpoint coefficients, and the
> intermediate coefficients coming from ONE descended polynomial lattice can
> have bracket kY^-3.

The first source recursion is soluble at both ends. Therefore a terminal
proof must use **finite termination and gluing of the intermediate
coefficients**, equivalently more than one sourced/compatibility row. This is
exactly consistent with the explicit full-marked contact lifts, which satisfy
both source scalars but fail later homogeneous window rows.

A useful next target is to construct the unique formal mate modulo C[[F]]
at each end and prove that their transition has a nonzero coefficient beyond
the finite interval [-3n,9n]. Such a coefficient would be an intrinsic,
pivot-free source-cokernel obstruction.

## First gap

Prove nontermination/gluing failure of the unique two-ended formal mate in
(10)-(11), uniformly on A and B. The first source primitive by itself does not
suffice; (20)-(21) explicitly prove this.

## Controls

The exact rational canonical Darboux pair survives. Zero-source common powers
survive. Algebraic local source germs survive. The full-marked contact lifts
survive all equations preceding their homogeneous-window failures. No theorem
here identifies a formal fractional power with a global rational function or
drops negative Laurent modes.
