# Actual first-negative-order theorem

11 September 2026. AUTHOR PROOF; independent review pending. This strengthens
the earlier distinct-D-order criterion by locating the first genuinely
negative t-power, not merely the first negative power of D. Original
unrestricted JC2 remains OPEN.

## 1. General theorem

Let

    A=D^p+R,

with D monic of degree beta>=2, 0<delta=deg R<p*beta, and leading coefficient
rho of R. Put

    g=p*beta-delta>0.

For an effective normalized Magnus numerator r (columns with p|r are
polynomial and omitted), define

    j_r=0                                      if r<0,
    j_r=floor(r*beta/g)+1                     if r>0,

and

    e_r=-r*beta                               if r<0,
    e_r=j_r*g-r*beta                          if r>0.      (1)

Then e_r is exactly the first negative t-order in the column A^(r/p).
For r<0 its coefficient is 1. For r>0 its coefficient is

    binom(r/p,j_r)*rho^j_r !=0.                           (2)

Consequently, if all effective e_r are pairwise distinct and lie in
1,...,p*beta-2, the selected rows e_r form a triangular full-column matrix.
No normalized tail relation with fixed leading Magnus coefficient can exist.
Over the universal coefficient ring, the adjugate gives the corresponding
power-of-rho membership in the selected tail ideal.

### Proof

For r>0,

    A^(r/p)=D^r sum_(j>=0) binom(r/p,j)(R/D^p)^j.

The leading t-degree of the j-th term is

    r*beta-j*(p*beta-delta)=r*beta-j*g.                  (3)

By definition of j_r, this degree is nonnegative for j<j_r and strictly
negative for j=j_r. The first negative order is therefore e_r in (1), with
leading coefficient (2). Because r/p is not a nonnegative integer for an
effective positive column, the binomial coefficient does not vanish.
Later terms decrease their leading degree by the positive amount g.

For r<0, the j=0 term D^r begins with t^(r beta), so its first negative order
is -r beta with coefficient one. Sorting columns by distinct e_r makes the
matrix triangular: a column vanishes on every selected row before its first
negative order and has nonzero entry on its own first row. This proves the
claim.

The older `distinct-orders.md` formula j_r=ceil(r/p) is recovered only in the
range where that D-negative term is already t-negative. Formula (1) is the
actual all-remainder version.

## 2. Arithmetic form of collisions

For positive r, e_r is the least positive representative of -r beta modulo g,
with residue zero represented by g. Let

    d0=gcd(beta,g)=gcd(beta,delta).

Thus two positive columns can collide only if

    g/d0 divides r-s.                                    (4)

A positive column r can collide with a negative column -k, 1<=k<=p-1,
only if

    g/d0 divides r+k.                                    (5)

These divisibility conditions are necessary and make the collision arithmetic
finite in the small numerator range. Negative-negative rows are automatically
distinct.

## 3. Immediate 6,9 consequences

For p=6,q=9,beta=9,delta=16 one has g=38. The effective first rows are

    2,4,9,11,13,18,20,27,29,31,33,36,45,

all distinct and inside 1,...,52. Therefore the entire all-coefficient
remainder family

    beta=9, deg R=16

is excluded at scalar-tail level. No source descent is needed.

For p=6,q=9,beta=11,delta=20 one has g=46. The first rows are

    2,4,11,13,15,22,24,33,35,37,39,44,55,

all distinct and inside 1,...,64. Hence

    beta=11, deg R=20

is likewise excluded at scalar-tail level.

More strongly, throughout the complete approximate-sixth-root range
1<=delta<=54 at beta=11, every delta not divisible by 11 has distinct first
orders. Indeed then gcd(11,g)=1. A positive-positive collision would force
g|(r-s), impossible because g>=12 while |r-s|<=8. A positive-negative
collision would force g|(r+k), with r+k<=14. Only g=12,13,14 could remain;
the equality would then require j_r=11, whereas
floor(11r/g)+1<=9 for r<=9. Thus no collision occurs.

So at beta=11 the only first-order collision degrees in the full approximate
root range are

    delta=11,22,33,44.                                   (6)

Combining this theorem with the existing carry/descent work through delta=19,
the next genuinely unresolved beta=11 remainder degree is now 22, not 20.

## 4. 8,12 consequence and what the completed search was telling us

For p=8,q=12,beta=13 the approximate-root remainder satisfies delta<7beta,
so 1<=delta<=90. If 13 does not divide delta, then gcd(13,g)=1 and g>=14.
Positive-positive collisions would require g|(r-s) with |r-s|<=11, impossible.
For a positive-negative collision one needs g|(r+k), where r<=12,k<=7, so
r+k<=19. If g>=20 this is impossible. For 14<=g<=19 equality would force
j_r=13, but floor(13r/g)+1<=12. Therefore no collision occurs.

Hence the actual first-order theorem excludes EVERY all-coefficient
p=8,q=12,beta=13 remainder degree except

    delta=13,26,39,52,65,78.                              (7)

The twenty completed exact affine-line searches had delta<beta and were
already covered by the earlier low-degree corollary. Their real strategic
value was therefore to point toward a mechanism that is much broader than
those slices: after using the actual t-orders, 84 of the 90 possible positive
remainder degrees in the complete approximate-root range are excluded by one
triangular theorem.

This is an all-coefficient normalized-tail result. It does not by itself
exclude the six collision degrees (7), impose original polynomial descent,
or prove JC2.

## 5. Remaining 6,9 collision set after combining mechanisms

At beta=9 the generalized first-order criterion fails at

    9,15,18,21,24,27,30,33,36,39,42,44.

The existing carry/descent packets already cover every remainder degree through
15. Thus the remaining beta=9 collision degrees are

    18,21,24,27,30,33,36,39,42,44.                       (8)

At beta=11 the corresponding unresolved set after the existing work is only

    22,33,44.                                             (9)

This is a substantial reduction of the p=6,q=9 campaign but not a universal
solution: collision degrees require a different mechanism, and other beta and
other p,q sectors remain.

## 6. Evidence and scope

The accompanying checker computes j_r,e_r directly, verifies triangular
rows for the two newly closed campaign families, checks the complete beta=11
and p=8,q=12,beta=13 collision classifications, and preserves known collision
controls. The finite arithmetic replay is supporting evidence; the general
statement is the proof from (3).

No historical novelty is claimed. No finite-field search count is used as
proof, no abstract scalar survivor is called a Keller branch, and the
survivor-first descent guardrail remains binding on the collision strata.
