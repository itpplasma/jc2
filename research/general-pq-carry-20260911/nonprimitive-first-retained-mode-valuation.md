# First retained-mode valuation at a common-power endpoint

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This gives the exact first-order divisibility forced by the lowest retained
positive Magnus column. It is a one-end theorem, and its two-ended limitation
is part of the result: the two local deformation coefficients are not the same
polynomial and cannot be multiplied into a global divisibility claim.

## 1. Setup

Let

    p=2d, q=3d,

and suppose the two proper-power endpoint mode lattices have common divisor

    c=c_* >= 2.

At one endpoint write the maximal common root as

    G=J^e,       e=c e',

where `J` is not a proper power. The globally eligible positive indices are
`r=(d/c)ell`. After removing the `r=d` and `r=2d` target directions, the
positive endpoint part can be written with

    Y=A^(1/(2c)),
    P(Y)=Y^(3c)+sum_(ell in I_c) a_ell Y^ell,

where

    I_c={1,...,3c-1} minus {c,2c},
    a_ell=a_(d*ell/c).

The top coefficient is one. The coefficient `a_c` is the removed
`A^(1/2)` direction and `a_(2c)` is the removed `A` direction; all other
`a_ell` are retained, including zero strata.

At the endpoint,

    A_0=G^2=J^(2e),
    K:=Y_0=J^(e'),

so `A_0=K^(2c)`. Let a local coefficient-field deformation be

    A=A_0+epsilon C+O(epsilon^2).

The endpoint root is chosen in the formal extension with `Y=K+O(epsilon)`.
Assume that, at the first endpoint row under consideration, all
composition-tangent corrections have been absorbed into the root jet and no
canonical negative-tail term has a pole at `J` capable of cancelling the pole
of the positive variation.

## 2. Exact valuation calculation

The relation `A=Y^(2c)` gives

    Y=K+epsilon*C/(2c*K^(2c-1))+O(epsilon^2).             (1)

Let

    m=min({3c} union {ell in I_c : a_ell != 0}).           (2)

Then

    P'(K)=3c*K^(3c-1)
          +sum_(ell in I_c) ell*a_ell*K^(ell-1)

has exact `J`-order

    ord_J P'(K)=e'(m-1),                                (3)

because the term with the smallest exponent of `K` is unique. The first
variation of the positive part is therefore

    delta P = C P'(K)/(2c*K^(2c-1)).                    (4)

Since `ord_J K=e'`, its order is

    ord_J(delta P)=ord_J(C)-e'(2c-m).                    (5)

Under the no-cancellation hypothesis, polynomiality of this endpoint row
requires

    **J^(e'*max(0,2c-m)) divides C.**                    (6)

This is an exact local UFD/DVR statement. It uses no squarefreeness or
genericity.

There is an equivalent form that retains the whole active positive polynomial,
not only its lowest mode. Put `a_(3c)=1` and

    S_c={3c} union {ell in I_c : a_ell != 0}.

For `m=min S_c`, factor the derivative exactly as

    P'(K)=J^(e'(m-1)) U_m(J),

where

    U_m(J)=m*a_m+sum_(ell in S_c, ell>m) ell*a_ell J^(e'(ell-m)).

Thus `U_m(J)` is congruent to the nonzero constant `m*a_m` modulo `J`, so
`gcd(J,U_m)=1` in the coefficient UFD. The full first-order condition is
therefore

    **J^(e'(2c-1)) divides C P'(J^(e'))**                 (7)

if and only if (6) holds. Equation (7) is the retained-polynomial derivative
relation: it keeps every nonzero column and every zero stratum, while its UFD
factorization recovers the lowest-mode valuation. It is still conditional on
the stated absence of a canonical-tail pole cancelling this row.

If `C` is the reduced normal coefficient after the canonical `2c`-th-root
tangent normalization, the usual approximate-root bound is

    deg_t C < (2c-1) deg_t K.                            (8)

Consequently the `m=1` stratum is stronger than (6): it has
`K^(2c-1)|C`, hence `C=0`. This kills the first normalized normal jet at that
endpoint, but only at that jet and endpoint.

## 4. The c=2 table

For `c=2`, the retained indices are `ell=1,3,5`, so the first nonzero
retained mode gives:

    m=1  ->  J^(3e') divides C, and C=0 if deg C<3 deg K,
    m=3  ->  J^(e')  divides C, leaving C=K L with deg L<2 deg K,
    m=5  ->  no forced J-divisibility,
    m=6  ->  no forced J-divisibility.

At the beta5 `e=2` endpoint, `e'=1`; this recovers the already recorded
`J^3/J/no-divisibility` trichotomy for `a2,a6,a10`, with the correspondence
`ell=1,3,5`.

## 5. Why this is not yet two-ended descent

Apply (6) at the zero and infinity endpoints. The global Magnus coefficients
`a_ell` and hence the index `m` are shared, but the deformation terms are

    C_0 and C_inf

for the first relevant local deformation coefficients of `A_hat` in the zero
and infinity coefficient-field charts, respectively. The endpoint theorem
gives

    J_0^((e_0/c)*max(0,2c-m)) | C_0,
    J_inf^((e_inf/c)*max(0,2c-m)) | C_inf,

when its no-cancellation hypothesis holds at both ends. It does **not** give
`J_0^... J_inf^... | C` for one common polynomial `C`, because `C_0` and
`C_inf` are different local coefficients. Identifying them would conflate
the source-coordinate charts and is not justified by the endpoint mode
lattice.

Thus (6) is a genuine first-order retained-column/tail coupling, but the
first unsupported implication for a global closure is the missing transition
theorem comparing these two local jets (or a separate degree bound that kills
each one). Later rows may also receive canonical-tail poles, so (6) must not
be iterated without rechecking its no-cancellation hypothesis.

## 6. Scope

The theorem retains every zero coefficient stratum. It neither forces a
global `c`-th power nor closes the `c_*>1` branch. It supplies the exact local
input needed for a future two-ended transition/descent argument and records
why endpoint divisibility alone cannot be promoted to that argument.
