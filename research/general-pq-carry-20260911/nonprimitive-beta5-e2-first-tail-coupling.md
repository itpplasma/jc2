# First retained-column/tail coupling at a nonprimitive beta5 endpoint

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This is the first direct coupling between all retained positive fractional
columns and the pre-scalar negative-tail vanishing in the beta5 `e=2` branch.
It keeps every coefficient-zero stratum.

## 1. Retained positive part

At the endpoint write `A0=G^2=J^4` and

    A=J^4+epsilon C+O(epsilon^2).                        (1)

After valid polynomial target normalizations, the full retained positive part
is

    P(A)=A^(3/2)+a10 A^(5/4)+a6 A^(3/4)+a2 A^(1/4).    (2)

The `A^(3/2)` variation is polynomial in `J`. The other three first variations
sum to

    C[(5/4)a10 J+(3/4)a6 J^-1+(1/4)a2 J^-3]
      =(C/4J^3)(5a10J^4+3a6J^2+a2).                    (3)

Before the forced boundary block, the canonical negative tail has no term
that can absorb a negative `J`-power. Therefore

    **J^3 | C(5a10J^4+3a6J^2+a2).**                    (4)

## 2. Exhaustive zero-stratum trichotomy

At a root of `J`, the parenthesis in (4) has valuation zero, two, or four
according to its first nonzero retained constant. Hence exactly:

    a2!=0:             J^3|C;
    a2=0, a6!=0:       J|C;
    a2=a6=0, a10!=0:  no J-divisibility at first order;
    a2=a6=a10=0:       the square-core lane.             (5)

No stratum is saturated away. The `a2!=0` case suggests fourth-root Hensel
lifting, but (4) alone does not prove it: higher A-jets can cancel binomial
poles and must be retained. The next exact target is a finite recursive test
of whether the zero-tail rows force `A=X^4` through scalar order.
