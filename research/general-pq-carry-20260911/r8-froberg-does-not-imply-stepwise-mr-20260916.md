# R8-2 hostile control: the final Froberg series does not imply stepwise MR

**Hypotheses and status.** Work over ANY characteristic-zero field in
S=K[u,v,c] with weights (1,2,4). The polynomials below are explicit
ALGEBRAIC CONTROLS, NOT the actual GGV residual rows. AUTHOR PROOF of a
counterexample to the general implication 'CI plus the final Froberg
series implies every successive multiplication has maximal rank'.
The control has EXACTLY the d4 generator degrees 8,9,10,11,12. It is
not a counterexample to MR_4 for the actual rows, which the companion
R8 note proves, nor to B16 or JC2.

## 1. The five forms

Set

    f_8  = c^2,
    f_9  = u^9,
    f_10 = v^5,
    f_11 = c*u*(u^2+v)^3,
    f_12 = u^4*v^4+c*u^8.                                (1)

The first three are a monomial complete intersection. Its quotient
A has length 90, socle weight 20, and exactly the CI Hilbert function
for degrees 8,9,10 and weights 1,2,4.

**Theorem (AUTHOR PROOF).** The quotient by ALL five forms has Hilbert
function

    1,1,2,2,4,4,6,6,8,7,8,6,6,3,2                       (2)

in weights 0,...,14 and is zero above 14. Thus it has length 66 and
EXACTLY the requested d4 Froberg positive truncation. Nevertheless
multiplication f_11:A_4 -> A_15 has rank 3, whereas both spaces have
dimension 4. It does not have maximal rank.

## 2. Proof of the failed first map and all its graded ranks

Put B=K[u,v]/(u^9,v^5) and h=u*(u^2+v)^3. Then

    A = B direct-sum cB,    c^2=0,
    f_11=ch,
    A/(f_11) = B direct-sum c(B/(h)).                     (3)

The factor B is a weighted complete intersection of socle weight 16.
Multiplication h:B_4 -> B_11 has the matrix

    [3 1 0]
    [3 3 1]
    [1 3 3]                                               (4)

in source basis (v^2,u^2 v,u^4) and target basis
(u^3 v^4,u^5 v^3,u^7 v^2). Its determinant is 10.
Since there are no relations below weight 9, multiplication by
u^(4-i) embeds B_i into B_4 for i<=4. Thus h is injective in
all those weights. The CI pairing gives the transposed maps in
source weights 9-i, proving surjectivity in all remaining weights.
The total dimension of hB is

    1+1+2+2+3+3+2+2+1+1 = 18.                            (5)

Hence A/(f_11) has length 72, not the maximal-rank value 70.
In weight 15 the matrix for f_11 is (4) with a zero column for c
and a zero row for the B summand. It has rank 3. In particular
c is a nonzero element of A_4 killed by f_11. CI does not prevent
this failure.

For completeness the Hilbert function of A/(f_11) in weights
0,...,16 is

    1,1,2,2,4,4,6,6,8,7,8,6,7,4,4,1,1.                  (6)

It is zero above weight 16. Formula (3), or the ranks just proved,
gives every entry without a Groebner basis.

## 3. The final row repairs the excess

The two components at weights 15 and 16 in (6) are the B components,
spanned by u^7 v^4 and u^8 v^4. Multiplying f_12 by u^3 and u^4
respectively hits those two generators. Thus the last row removes
both components that witnessed the failed first-row rank.

In source weight 2, its two images are

    v*f_12 = c*u^8*v,
    u^2*f_12 = u^6*v^4.                                 (7)

They belong to different direct summands in (3). The second is
nonzero. To check the first, hB_3 is spanned by

    3u^8 v+3u^6 v^2+u^4 v^3,
    u^8 v+3u^6 v^2+3u^4 v^3+u^2 v^4.

The monomial u^8 v is not in this span: the coefficient of u^2 v^4
would force the second multiplier to be zero, and the coefficient
of u^4 v^3 then forces the first multiplier to be zero. This proves
injectivity in source weight 2. Multiplication by powers of u
propagates it to source weights 0 and 1.

By (6), targets above 16 are zero. Thus the ranks of multiplication
by f_12 in source weights 0,1,2,3,4 are respectively 1,1,2,1,1,
and all later target ranks are zero. Its total image dimension is 6.
The final length is 72-6=66 and the Hilbert function is precisely (2).
This proves the theorem, including every weight.

## 4. Consequences for the R8 contract

Even with CI and the EXACT d4 weights and generator degrees, the
final Hilbert equality is strictly weaker than every-weight
stepwise maximal rank. An argument using only those data cannot
establish MR for the actual GGV rows. It must use additional facts
about their coefficients or about every prefix.

The first-defect theorem in `r8-weighted-first-defect-20260916.md`
is consistent with this example. The final series agrees with its
Euler expression in all surviving weights <=14. All prefixes are
indeed injective in that target-weight window. The first failure
of f_11 occurs at target weight 15, outside that window, and the
last generator repairs it.

This is also a control against proving Hilbert equality from only
an upper bound on the final socle weight: a cutoff is a support
statement, not a coefficient-by-coefficient rank statement.

The checker uses exact rational linear algebra in the monomial CI
basis (u^a v^b c^j, a<9,b<5,j<2), computed from (1). The actual GGV
certificate is checked separately from the original E; these controls
are never substituted for the actual residuals.
