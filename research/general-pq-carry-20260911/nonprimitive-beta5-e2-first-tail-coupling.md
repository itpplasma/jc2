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

No stratum is saturated away. In the `a2!=0` case there is a completed-local
pre-scalar regularity lemma, provided the zero-tail condition is imposed at
each pre-scalar row. It remains local and does not control the scalar carrier.

## 3. Completed-local regularity when `a2!=0`

Let `pi` be an irreducible factor of `J`, let `O=C[w]_(pi)`, and write the
formal fourth root in the fraction-field power-series ring as

    Y=J+sum_(k>=1) epsilon^k y_k.                         (6)

Put `P(Y)=Y^6+a10 Y^5+a6 Y^3+a2 Y`. The pre-scalar zero-tail equations say
that every coefficient of `P(Y)` before the scalar row belongs to `O`.
Moreover,

    P'(J)=6J^5+5a10J^4+3a6J^2+a2 == a2 (mod pi),

so `P'(J)` is a unit when `a2!=0`. If `y_1,...,y_(k-1)` are in `O`, the
coefficient of `epsilon^k` has the form

    P'(J)y_k + Phi_k(y_1,...,y_(k-1)),                   (7)

with `Phi_k` in `O`. Its left side is in `O`, hence the unit equation forces
`y_k` into `O`. Induction proves regularity of every pre-scalar fourth-root
jet at every root of `J`.

At scalar order the tail is allowed to carry an affine obstruction, so the
induction stops there. This is completed-local regularity only; it is not a
global fourth-power descent.

## 4. Second local jet in the remaining strata

The first-order `a6` and `a10` alternatives can be sharpened if the same local
row remains before the forced scalar at the next deformation order. Write

    A=J^4+epsilon C_1+epsilon^2 C_2+O(epsilon^3).

For

    P(A)=A^(3/2)+a10 A^(5/4)+a6 A^(3/4)+a2 A^(1/4),

the first two coefficients are exactly

    [epsilon]P(A)
      =C_1(6J^5+5a10J^4+3a6J^2+a2)/(4J^3),

    [epsilon^2]P(A)
      =C_2(6J^5+5a10J^4+3a6J^2+a2)/(4J^3)
       +C_1^2(12J+5a10-3a6/J^2-3a2/J^4)/(32J^3).       (8)

In the `a6`-first stratum, (5) gives `C_1=J L`. The unique most singular
term in the second coefficient is then

    -3a6 L^2/(32J^3).

The linear `C_2` term and the `a10` and top-mode quadratic terms have at most a
simple pole. Since `a6!=0`, regularity therefore forces

    **J^3 | L^2,        L=C_1/J,**                      (9)

at every irreducible factor of `J`.

In the `a10`-only stratum, the first coefficient imposes no divisibility, but
the second coefficient has leading pole

    5a10 C_1^2/(32J^3).

Thus the next exact condition is

    **J^3 | C_1^2.**                                    (10)

For reference, after writing `C_1=J^2L` in (10), the unique third-order pole
has coefficient

    5a10 L(8C_2-L^2)/(128J),

so a further pre-scalar row would impose

    **J | L(8C_2-L^2).**                                 (11)

These are local UFD/DVR conditions and retain the zero strata. They require
that the indicated second or third deformation order still precede the scalar
boundary and that no canonical negative-tail pole cancels the displayed
local pole. They do not identify the zero and infinity jets or provide global
fourth-power descent.

The exact symbolic replay is
`check_nonprimitive_beta5_e2_second_tail.py`.
