# Universal one-active `C_0=c(z)t` classification

12 September 2026. AUTHOR PROOF with exact replay; original unrestricted plane
JC2 remains OPEN.

## Statement

Let `p>=2`, `beta>=2`, let `D=t^beta`, and consider the single active digit

    A=D^p+c(z)t

and one effective Magnus column `a_q A^(q/p)` with `q>p`, normalized by
`a_q!=0`. Assume the canonical negative tail has

    R_1=...=R_(p-1)=0,
    R_p=sigma(z)t+rho(z),

with a nonzero `t` carrier. The `m`-th binomial term has canonical index and
residue

    j_m=p*m-q-floor(m/beta),
    res_m=m mod beta.                              (1)

The index sequence is strictly increasing. Since all binomial coefficients
are nonzero when `q/p` is nonintegral, the first positive term must be the
forced `p`-th row and must have residue one. Its predecessor is forbidden, so

    j_m=p,  res_m=1,  j_(m-1)<=0.                    (2)

Writing `m=beta*H+1`, the last inequality forces the floor increment at `m`
to be zero, and (1) gives

    **q=H*(beta*p-1),       m=beta*H+1.**              (3)

Here `H>=1`; if `q` is an effective column, `p` does not divide `H`.

The forced carrier is exactly

    sigma(z)=a_q*binom(q/p,m)*c(z)^m.                  (4)

An actual source-attached carrier has `sigma=eta*z` with `eta!=0`. Taking the
valuation at `z=0` in (4) would give

    m*ord_0(c)=1,                                     (5)

which is impossible because `ord_0(c)` is integral and `m=beta*H+1>=3`.
Therefore this entire single-column, one-active `C_0=c(z)t` mechanism is
closed for arbitrary `p,beta,q`; its coefficient-field version is only a
hostile formal survivor and not a source-plane producer.

## Proof of the index rule

The `m`-th term is

    a_q*binom(q/p,m)c(z)^m t^m D^(q-p*m).

Write `t^m=t^(m mod beta)D^floor(m/beta)`. This gives (1). The increment of
`j_m` is at least `p-1>0`, so there is a unique first positive index. If its
index is `p`, then

    j_(m-1)=floor(m/beta)-floor((m-1)/beta),

and hence it must be zero. Together with `m mod beta=1`, this is exactly
`m=beta H+1`, and substitution yields (3). No saturation or zero stratum is
used; `c=0` is the separate no-carrier stratum.

## Scope and non-claims

This is a family theorem for one monomial digit, `D=t^beta`, and one effective
Magnus column. It does not close a polynomial `C_0(t,z)` with several t
monomials, moving or source-dependent `D`, multiple active digits, non-common
Laurent characters, endpoint coupling, or original-plane descent. It supplies
the missing C0 monomial closure after the common-`U` positive-degree theorem,
not an unrestricted G0 producer theorem.

Replay: `check_one_active_c0_all_q_classification.py`.
