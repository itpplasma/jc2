# Universal one-active monomial `C_0` classification

12 September 2026. AUTHOR PROOF with exact replay; original unrestricted plane
JC2 remains OPEN.

## Statement

Let `p>=2`, `beta>=2`, let `D=t^beta`, and use one reduced active digit

    C_0=c(z)t^a,       0<=a<beta,
    A=D^p+C_0.

Allow an arbitrary finite retained Magnus expression

    S=sum_q a_q A^(q/p),

and call a column effective when `q/p` is not an integer. A carrier-producing
column need not itself have `q>p`, since the expansion index can create the
negative row. Assume the canonical
negative tail has

    R_1=...=R_(p-1)=0,
    R_p=sigma(z)t+rho(z),

with a nonzero source-attached carrier `sigma=eta*z`, `eta!=0`. Then this
one-active monomial mechanism is impossible over `C(z)`.

For a term with binomial index `m>=1`, the canonical row and residue are

    j_(m,q)=p*m-q-floor(a*m/beta),
    res_m=a*m mod beta.                              (1)

If a carrier occurs in `R_p`, its residue is one. If `a>1`, then
`a*m mod beta=1` implies

    floor(a*m/beta)-floor(a*(m-1)/beta)=1,            (2)

so the same column has its predecessor in `R_1`. For an effective column both
binomial coefficients are nonzero. If `c` is nonconstant, distinct powers of
`c(z)` are linearly independent over `C`; hence the `R_1` identity cannot
cancel that predecessor. If `c` is constant, the carrier cannot equal `eta*z`.
Thus a source-attached carrier forces `a=1`.

For `a=1`, a positive carrier term in a column has

    m=beta*H+1,       q=H*(beta*p-1),                (3)

with `H>=1`. (Columns with `p|H` are polynomial/no-carrier columns.) Therefore
the complete multi-column carrier has the form

    sigma(z)=G(c(z)),
    G(X)=sum_H b_H X^(beta*H+1),                       (4)

where the sum is finite and every nonzero term has degree at least `beta+1`.
If `G(c(z))=eta*z` is nonzero, both `G` and `c` are nonconstant rational maps
on `P^1`. Their degrees multiply, so

    1=deg(eta*z)=deg(G)*deg(c)>=beta+1,

which is impossible. Hence arbitrary multi-column cancellation does not
rescue this one-active monomial family.

## Proof details and strata

For fixed `m` and row `j`, the column index is uniquely

    q=p*m-floor(a*m/beta)-j.

When `c` is nonconstant, a finite identity in `C(z)` involving distinct powers
of `c(z)` is a polynomial identity in an indeterminate `X`; this justifies
separating the `c^(m-1)` predecessor from other columns. For `a>1`, write
`r=a*(m-1) mod beta`. The carrier congruence gives `r=beta+1-a`, hence
`r+a=beta+1`, proving (2). A polynomial column has `q/p` integral. For a
putative carrier, (1) gives `q/p=m-1-floor(a*m/beta)/p<m`, so its binomial
coefficient vanishes; it is retained as the separate no-carrier stratum.

For `a=1`, the carrier congruence gives `m=beta*H+1`. Its predecessor has
zero floor increment, and `j_(m,q)=p` gives (3). The carrier polynomial (4)
includes every effective retained column; zero coefficients and cancellations
inside `G` are not saturated away. If `G=0`, this is precisely the separate
zero-carrier stratum and does not satisfy the required `sigma!=0` hypothesis.

No endpoint, post-scalar tail, Keller pair, moving `D`, several active digits,
independent Laurent monomials, or original-plane descent is used here.

Replay: `check_one_active_c0_all_q_classification.py`.
