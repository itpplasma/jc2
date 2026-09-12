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

## 4. Hatted signed-strip linearization

The preceding relation is an unscaled coefficient-field calculation. It must
not be inserted into one `x`-row of the hatted signed-strip recursion, because
each Magnus column has its own source delay. Put

    L=d*Delta/c,

and let

    S_c={3c} union {ell in I_c : a_ell != 0},
    a_(3c)=1.

At the endpoint define the formal positive Magnus expression before
polynomial-part projection by

    Shat=sum_(ell in S_c) a_ell x^((3c-ell)L)
          Ahat^(ell/(2c)).

With `Ahat_0=K^(2c)` and a dual-number normal slice

    Ahat=K^(2c)+epsilon*x^s*C_s(w),
    epsilon^2=0,

its exact linearization is

    delta Shat
      =epsilon*x^s*C_s/(2c)
       *sum_(ell in S_c) ell*a_ell
          x^((3c-ell)L) K^(ell-2c).                      (9)

Equivalently, with `P(Y)=sum_(ell in S_c) a_ell Y^ell`,

    delta Shat
      =epsilon*x^(s+(3c-1)L)*C_s
         /(2c*K^(2c-1)) * P'(K/x^L).                    (10)

The argument `K/x^L` is essential. Coefficientwise, the `ell`-mode occurs in
the distinct row

    n=s+(3c-ell)L

and contributes

    [x^n]delta Shat_ell
      =ell*a_ell*K^(ell-2c)*C_s/(2c).                   (11)

For a general normal expansion `Ahat=K^(2c)+sum_(j>=1)x^j C_j`, the linear
contribution at row `n` is the delayed convolution

    L_n=(1/(2c))*sum_(ell in S_c, n>=(3c-ell)L)
        ell*a_ell*K^(ell-2c)*C_(n-(3c-ell)L).             (12)

After root-tangent terms are removed, the actual early-tail equation has the
form

    (L_n+N_n+T_n)_-=0,                                   (13)

where `N_n` consists of nonlinear binomial terms from lower normal slices and
`T_n` consists of canonical-tail/carry contributions. The negative Laurent
projection is taken in `w`. Neither term may be dropped without a separate
order theorem. In particular, (7) is not a single hatted-row identity.

There is an exact marked-descent compatibility, but it is also non-eliminating.
Since `G=K^c` and the marked factor has `ord_(w-kappa) K=L`, assume the raw
source-descent bound

    (w-kappa)^(2cL-s) divides C_s                       (14)

for `s<=2cL`. The `ell`-mode in (11) then has marked order at least

    (ell-2c)L+(2cL-s)=ell*L-s.                          (15)

At its row `n=s+(3c-ell)L`, hatted target descent requires exactly

    3cL-n=ell*L-s.                                      (16)

Thus every delayed fixed Magnus mode saturates the marked descent bound. The
marked factor alone cannot remove a retained mode.

For `c=2`, the modes `ell=6,5,3,1` give, from one slice,

    (3/2)K^2 C_s x^s,
    (5a5/4)K C_s x^(s+L),
    (3a3/4)K^(-1) C_s x^(s+3L),
    (a1/4)K^(-3) C_s x^(s+5L).                          (17)

The last term is a genuine `K^(-3)` detector, but it appears five delay units
after the top response and can meet later slices, nonlinear terms and
canonical tails. It is not the isolated unscaled `a1*C_s/K^3` equation.

## 4.1. Exact delayed-row collision controls

The delayed convolution has a reusable hostile collision. Let `m` be any
active retained index with `1<=m<3c`, and put

    s=(3c-m)L,
    n=2s.

Take `C_s!=0` as the first nonzero normal slice (`C_j=0` for `j<s`) and set
all later slices to zero for this local control. The `m`-column linear term
occurs at row `n` and is

    (m*a_m/(2c))*K^(m-2c)*C_s.                          (18)

At the same row, the top column `a_(3c)=1` contributes its quadratic binomial
term

    binom(3/2,2)*K^(-c)*C_s^2
      =(3/8)*K^(-c)*C_s^2.                               (19)

There is no order-separation argument that removes (19): it uses the same
first slice `C_s`, and `s+(3c-m)L=2s`. For the lowest possible retained mode,
`m<2c`, both displayed terms have a negative Laurent part for a monomial
`K=w^B`; their powers are distinct because `m!=c`. If `m>=2c`, the top term
`(19)` still has a nonzero negative part.

Two exact `c=2` controls show that this is not only an order-counting issue.
Take `d=2`, `beta=3`, `Delta=L=1`, and `K=w^3+w`.

First, with

    Ahat=K^4+x^2K^2,
    Shat=Ahat^(3/2)+x^5*Ahat^(1/4)-(1/4)*x^7*Ahat^(-1/4),

the first delayed row is `x^7`. The positive detector from the `Ahat^(1/4)`
column is `1/(4K)`, while the negative column contributes `-1/(4K)`.
They cancel exactly, and the top-column terms through `x^7` are polynomial.
Thus every canonical negative row through `x^7` vanishes although
`C_2=K^2!=0` and `K^3` does not divide `C_2`.

The same exact Laurent expansion does not continue automatically: the first
uncancelled negative row is

    [x^8]Shat = (3/128)K^(-2).                         (20a)

For this `p=4,q=6,Delta=1` control the scalar row is `x^10`, so the survivor
is still pre-scalar. An additional allowed column or tail could change this
row; the statement only closes the displayed finite cancellation ansatz.

Second, with

    Ahat=K^4+x^3*(w-K),
    Shat=Ahat^(3/2)+x^3*Ahat^(3/4),

the first delayed row is `x^6`. The mode's simple-pole part is `3w/(4K)`;
the top quadratic term has negative part

    -3w/(4K)+3w^2/(8K^2).

The simple-pole row cancels, while the double-pole row remains. Earlier
negative rows vanish. These controls satisfy `deg C_s<9` and the marked
descent bound in this local chart; they are formal hatted-expression controls,
not Keller branches.

Therefore earlier normal-slice vanishing alone cannot justify triangular
isolation. A valid first-retained-mode theorem must exclude these collisions or
compute every same-row contribution, including negative columns, carries and
nonlinear forcing.

The first unsupported implication for a global closure is therefore the
triangular isolation theorem: at the first row containing the lowest retained
mode, control all other delayed slices, nonlinear terms and canonical tails,
and prove that the surviving normal coefficient still has the raw descent
bound. Without that theorem, the unscaled one-end valuation cannot be
transferred to the hatted strip or coupled across the two endpoints.

## 4.2. Formal positive Magnus chain-rule nullspace

The weighted bracket has an even larger pre-projection nullspace than the
pure-`K` lattice above. For arbitrary formal `Ahat(x,w)`, define

    Shat=sum_(ell in S_c) a_ell x^((3c-ell)L) Ahat^(ell/(2c)),
    u=2cL,  v=3cL.

For one term `T_ell=a_ell*x^r*Ahat^theta`, with
`r=(3c-ell)L` and `theta=ell/(2c)`, direct differentiation gives

    T_ell,w = theta*T_ell*Ahat_w/Ahat,
    (x*d/dx-v)T_ell
      = theta*x^r*Ahat^(theta-1)*(x*Ahat_x-u*Ahat).

Hence

    (x*Ahat_x-u*Ahat)*Shat_w
      -Ahat_w*(x*Shat_x-v*Shat) = 0                         (21)

term-by-term, for every `Ahat`, not only a pure-`K` normal slice. The exact
dual-number replay uses arbitrary Laurent `C_s(w)` in
`Ahat=K^(2c)+epsilon*x^s*C_s(w)`.

This is only a pre-polynomial-part identity. It removes the raw off-lattice
normal slice as a scalar-carrier mechanism, but says nothing about the
canonical negative projection, carry terms, other inverse sectors or the
opposite endpoint. Those are now the first live sources of a nonzero scalar.
Replay: `check_formal_magnus_chain_rule.py`.

On an actual source-descending branch, the endpoint recursion gives the sharper
decomposition

    Bhat=sum_r a_r x^((q-r)Delta) (Ahat^(r/p))_+,
    Shat=sum_r a_r x^((q-r)Delta) Ahat^(r/p),
    That=Shat-Bhat.

Thus the same weighted bracket identity yields the exact projection-defect
formula

    E(Ahat,Bhat)=-E(Ahat,That).                            (22)

This is an identity in the signed-strip Laurent field, not a claim that
`That` vanishes. It says the scalar row must be supplied by the negative-tail
projection/carry defect (and its coupling to the other inverse sectors); no
equation on the raw normal slice alone can supply it.

Writing `Ahat=sum_i A_i(w)x^i` and
`That=sum_j T_j(w)x^j`, its exact coefficient form is

    [x^n]E(Ahat,Bhat)
      =sum_(i+j=n) ((j-v)A_i' T_j-(i-u)A_i T_j').          (23)

On a normalized Keller branch this coefficient equals the prescribed scalar
at `n=u+v` and zero at the other rows. The sum is over every tail block with
the required total x-order; canonical `D`-adic carry coordinates only rewrite
`That` and do not remove any summand. In particular, (23) does not isolate
`R_p` without an additional support/order theorem.

## 5. The c=2 table

For `c=2`, the retained indices are `ell=1,3,5`, so the first nonzero
retained mode gives:

    m=1  ->  J^(3e') divides C, and C=0 if deg C<3 deg K,
    m=3  ->  J^(e')  divides C, leaving C=K L with deg L<2 deg K,
    m=5  ->  no forced J-divisibility,
    m=6  ->  no forced J-divisibility.

At the beta5 `e=2` endpoint, `e'=1`; this recovers the already recorded
`J^3/J/no-divisibility` trichotomy for `a2,a6,a10`, with the correspondence
`ell=1,3,5`.

## 6. Why this is not yet two-ended descent

Apply (6) only to the unscaled coefficient-field endpoint variations at the
zero and infinity ends. The global Magnus coefficients `a_ell` and hence the
index `m` are shared, but the deformation terms are

    C_0 and C_inf

for the corresponding local coefficient-field charts, respectively. The
hatted strip instead has the delayed convolution (12), so the endpoint
valuation gives

    J_0^((e_0/c)*max(0,2c-m)) | C_0,
    J_inf^((e_inf/c)*max(0,2c-m)) | C_inf,

when its no-cancellation hypothesis holds at both ends. It does **not** give
`J_0^... J_inf^... | C` for one common polynomial `C`, because `C_0` and
`C_inf` are different local coefficients. Identifying them would conflate
the source-coordinate charts and is not justified by the endpoint mode
lattice.

Thus (6) is a genuine unscaled first-order retained-column/tail coupling, but
the first unsupported implication for a global closure is the missing hatted
triangular isolation and transition theorem comparing the two local jets (or
a separate degree bound that kills each one). Later rows may also receive
canonical-tail poles, so (6) must not be iterated without rechecking its
no-cancellation hypothesis.

## 7. Scope

The theorem retains every zero coefficient stratum. It neither forces a
global `c`-th power nor closes the `c_*>1` branch. It supplies the exact local
input needed for a future two-ended transition/descent argument and records
why endpoint divisibility alone cannot be promoted to that argument.
