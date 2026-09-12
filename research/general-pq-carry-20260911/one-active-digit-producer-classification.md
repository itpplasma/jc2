# One-active-digit producer classification

12 September 2026. AUTHOR PROOF; exact bounded replay; independent review
pending. Original unrestricted JC2 remains OPEN.

This closes the one-active-digit version of the arbitrary-`p,q` producer
mechanism for a single retained Magnus column. It is a family theorem and a
negative control, not a closure of arbitrary digit states or a Keller pair.

## 1. One active digit and the canonical indices

Let

    p<q<2p,
    D=t^beta,
    A=D^p+c(z)t^aD^h,
    0<=h<=p-2,
    0<=a<beta,

and retain only the Magnus column `A^lambda`, where `lambda=q/p`. Put
`delta=p-h`. The `m`-th binomial term has canonical D-adic index

    j_m=delta*m-q-floor(a*m/beta),

and coefficient residue `a*m mod beta`. Since `delta>=2`, the sequence
`j_m` is strictly increasing. The nonintegral `lambda` makes every binomial
coefficient nonzero.

Assume the canonical tail has

    R_1=...=R_(p-1)=0,
    R_p=sigma*t+rho,
    sigma!=0.                                           (1)

The first positive index must therefore be `j_m=p` with residue one. Its
predecessor must satisfy `j_(m-1)<=0`, because every index in `1,...,p-1`
is forbidden. But

    j_(m-1)=p-delta+
      floor(a*m/beta)-floor(a*(m-1)/beta).               (2)

The increment in (2) is nonnegative and `delta<=p`; hence (2) forces
`delta=p` and zero increment. Therefore `h=0`. If `a*m mod beta=1`, zero
increment is possible only for `a=1`; then `m=beta*H+1`. The equation
`j_m=p` becomes

    q=H*(beta*p-1).                                     (3)

The range `p<q<2p` forces `H=1`, `beta=2`, and

    **q=2p-1,  h=0,  a=1,  m=3.**                       (4)

Thus the only surviving one-active-digit pattern is

    A=t^(2p)+c(z)t,
    R_p=binom((2p-1)/p,3)c(z)^3*t.                      (5)

## 2. Source-plane exclusion of the surviving line

For `beta=2`, the primitive source chart is `alpha=1`, so the global carrier
has the required source-linear form `sigma=eta*z`, `eta!=0`. Equation (5)
would imply

    c(z)^3 = const*z.                                   (6)

The original-plane hatted descent places `c(z)` in `C(z)`. Taking the
valuation at `z=0` gives `3 ord_0(c)=1`, impossible because a rational
function has integral valuation. Hence this entire one-active-digit family
is excluded globally, even before the opposite endpoint is used.

The local algebraic cover `c^3=const*z` remains a useful hostile survivor of
the weaker coefficient-field equations: it retains all later binomial tails,
has the nonzero forced carrier, and has a nonzero scalar bracket after local
tuning. It is not a source-plane branch or a Keller counterexample.

## 3. Exact replay and boundary

`check_one_active_digit_producer.py` enumerates all
`2<=beta<=40`, `2<=p<=30`, `p<q<2p`, `0<=h<=p-2`, and `0<=a<beta` states.
It finds exactly the 29 instances in (4) and checks the valuation obstruction.

The theorem assumes one active digit, `D=t^beta`, and one retained Magnus
column. It does not control multiple active digits, moving approximate roots,
coincident canonical indices, cancellation among Magnus columns, nonprimitive
endpoint modes, or the full four-identity plane descent. The first unresolved
producer bridge is to extend the exclusion to those cases while retaining all
zero strata and both endpoints.
