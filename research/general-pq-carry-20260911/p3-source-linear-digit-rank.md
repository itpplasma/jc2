# p=3 source-linear digit rank control

12 September 2026. Exact finite-family evidence; no unrestricted JC2
conclusion.

## Statement and scope

Use the p=3, q=5, beta=2 carry convention with

    D=t^2+1,
    C_0=zt(u+v z^2),
    C_1=zt(r+s z^2),

where

    u=a_00, v=a_01, r=a_10, s=a_11,

and `x=z^2`, `w=zt`. Thus this is exactly the source-compatible family
`C_h=zt(a_h0+a_h1*x)` for h=0,1.

Retain the effective modes

    I=(-2,-1,1,2,4,5)

with mode coefficients

    (m_-2,m_-1,m_1,m_2,m_4,m_5),

and normalize `m_5=1`. Let `R_1,R_2` be the first two canonical remainders
after the exact descending Euclidean carry by `D`, applied to the sum of
the six generalized-binomial mode expansions of

    A=D^3+C_1D+C_0.

The exact solution set of the polynomial identities `R_1=R_2=0` in this
finite model is

    u=v=r=s=0,  m_-1=m_-2=0,

with `m_1,m_2,m_4` arbitrary and `m_5=1`.

In particular, there is no nonzero source-compatible digit parameter locus
supporting `R_1=R_2=0` with normalized top mode.

## Triangular coefficient proof

The constant coefficients isolate the negative modes:

    [1]R_1=m_-1,
    [1]R_2=m_-2.                                  (1)

The following coefficients are exact identities in
`Q[u,v,r,s,m_1,m_2,m_4]`:

    [z^12]R_1 = 5s^4/243,

    [tz]R_1 = (m_1 r+2m_2u)/3,
    [tz]R_2 = m_1u/3,

    [tz^3]R_1
      = (27m_1s+54m_2v-4m_4r^3+5r^3-15r^2u)/81,

    [tz^3]R_2
      = (27m_1v+4m_4r^3-12m_4r^2u+15r^2u-15ru^2)/81. (2)

Here `[monomial]` denotes the coefficient of that monomial in the
canonical remainder; the omitted `t`-degree is always less than two.

From `[z^12]R_1=0`, `s=0`. If `m_1 != 0`, the two `[tz]` equations give
`u=r=0`, and `[tz^3]R_2=0` then gives `v=0`. Hence a nonzero digit state
forces `m_1=0`.

After setting `m_1=s=0`, two more exact coefficients are

    [tz^5]R_1 = -5r^2v/27,
    [tz^7]R_2 = -5rv^2/27.                           (3)

If `r != 0`, (3) gives `v=0`; then the exact specialization of the first
remainder gives

    [z^4]R_1 = 5r^4/243,                              (4)

which is impossible. Therefore `r=0`.

With `m_1=s=r=0`, the remaining two pairs are

    [z^6]R_1 = v^2(2m_4-5)/9,
    [z^6]R_2 = -2m_4v^2/9,

    [z^2]R_1 = u^2(2m_4-5)/9,
    [z^2]R_2 = -2m_4u^2/9.                            (5)

If `v != 0`, the first pair forces both `m_4=0` and `2m_4-5=0`, a
contradiction. Thus `v=0`; the second pair similarly gives `u=0`.
This proves the stated parameter classification, including all zero strata.

Conversely, when `u=v=r=s=0`, `A=D^3`. The positive retained modes are
pure powers of `D` and have zero canonical remainders. The only constant
terms are the two negative-mode terms in (1), so `m_-1=m_-2=0` is also
sufficient at the `R_1,R_2` level.

## Exact checks

`check_p3_source_linear_digit_rank.py` recomputes the generalized-binomial
raw blocks symbolically, performs the Euclidean carry, verifies every
identity (1)--(5), checks the same proof coefficients after extending the
raw carry from K=12 to K=13, and checks the all-zero converse. It reports:

    p=3 source-linear digit rank: exact coefficient replay passed
    exceptional nonzero parameter locus: none
    retained exceptional stratum: all-zero digits; m_1,m_2,m_4 remain free
    raw root-block cutoff stability: 12 == 13 on all proof coefficients

The raw compiler has an elementary finite-degree bound for these displayed
coefficients: a monomial with `n=i+j` digit factors has t-degree `n`, while
carrying from block `k=2i+3j-mode` to block `ell` requires `n >= 2(k-ell)`.
For the retained modes and `ell=1,2`, this implies `n<=4`, hence no proof
coefficient has z-degree above 12. This explains the finite cutoff used by
the checker; it is not an infinite-tail claim about unrelated rows.

An independent exact numeric replay with raw carry through K=20 gave,
for eight integer parameter tuples spanning the zero and mixed strata,
augmented rank 4 versus rank 3 for the columns `(m_1,m_2,m_4)` and the
normalized top column. This is a sanity oracle only, not the proof of the
universal statement.

## Falsifier and non-claims

A falsifier would be an explicit nonzero quadruple `(u,v,r,s)` and a mode
vector with `m_5=1` for which every coefficient of both `R_1` and `R_2`
vanishes. The exact coefficient chain rules this out in the stated family.

This is only a p=3 pre-scalar coefficient-family result. It is not a source
root/Keller-sheet construction, does not impose the remaining scalar or
post-scalar rows, does not prove two-ended regularity, and does not establish
original-plane polynomial descent. The all-zero digit stratum is explicitly
retained rather than saturated away. Therefore this result is not an
unrestricted JC2 proof or counterexample.
