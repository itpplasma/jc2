# [3,1], even d >= 4: first-row compatibility after sign repair

Continuation dated 25 September 2026. This addendum preserves
`result.md` as the original packet. It corrects the sign in its ODE-31 display
and records a low-row compatibility assignment. It does not provide a full
array or an all-d conclusion.

## Sign correction

Keep `x=s-a`, `Delta=b-a`, and
`S=sigma*x^3*(x-Delta)`. For `Z=C/x^2`, direct differentiation gives

```text
2*S*Z' + S'*Z = sigma*Delta*C.
```

Thus the unique rational solution of `2*S*Z'+S'*Z=eta` is

```text
Z=+eta/(sigma*Delta*x^2),
```

not the negative sign printed in the earlier residual packet. In particular
`a=0,b=1,sigma=1` gives the reviewed survivor `Z=eta/s^2`. The original
packet is left intact; this formula supersedes its ODE-31 sign.

## Exact compatibility of M1, R2, J2 and the top three H rows

Retain the normalized source data

```text
rho=gamma*S^(d/2), A0=rho^h, B0=rho^k,
G0=delta*rho^L*S, p=dh, q=dk, w=dL+2,
```

where `gamma,delta != 0`, `d` is even and at least four, and
`L=hk-h-k`. Put

```text
A1=B1=0, G1=G0*Z,
A2=B2=G2=0.
```

These are polynomials: `G1=delta*rho^L*S*
eta/(sigma*Delta*x^2)` is polynomial since `S/x^2=sigma*x*(x-Delta)`. The
first common-power row `R1` holds, and the forced `J1` holds by the corrected
ODE. The exact residuals for M1 are

```text
U_P=s^2*A1-p*A0=-p*A0,
U_Q=s^2*B1-q*B0=-q*B0,
U_W=s^2*G1-w*G0,
A0*U_W-(w/p)*G0*U_P=s^2*A0*G0*Z.
```

For R2, all terms vanish because `A1=B1=A2=B2=0`. For J2, every term
vanishes because `A1=A2=B1=G2=0`. So this exact nonzero-`kappa` first-row
assignment is compatible with M1, R2, J2; it does not claim any later R/J row.

It also passes the top three literal membership rows for each displayed
array. For P the rows `j=p,p-1,p-2` involve respectively `A0`, `U_P`, and
`A2,A1,A0`; with `A1=A2=0` their only potentially nonzero `j=p-2` term is
`binom(p,2)*u^(3p-2)*A0(1/u)`. Since `deg(A0)=2p`, this is polynomial
(`2p<=3p-2`, as `p>=8`). The analogous Q rows are polynomial because
`deg(B0)=2q` and `q>=8`. For W, the three rows use `G0`, `U_W`, and
`G2,G1,G0`; their terms are polynomial since
`deg(G0)=2dL+4`, `deg(G1)=2dL+2`, while `w=dL+2` and `L>=1`. These checks
are only the top three rows. They do not establish the lower `H_j` rows for
any whole polynomial pair.

This proves that the [3,1] double pole alone creates no contradiction when
combined with M1, R2, J2, and the top three endpoint membership rows. The
choice is a finite prefix, not a counterexample: in the full power relation
`G1` is determined at order `D+1`, and here `D>=18`; no completion has been
given to that or any later coefficient.

## First coefficient still free

Even after the above compatible choice, the next low rows leave
`A3(s),B3(s),G3(s)` to be determined. Since `3<D`, R3 is the vanishing
power coefficient and reduces, for `A1=B1=A2=B2=0`, to

```text
h*B0^(h-1)*B3 - k*A0^(k-1)*A3 = 0.
```

The J3 row reduces to

```text
(w-3)*A0'*G3 - p*A0*G3'
+ w*A3'*G0 - (p-3)*A3*G0' = 0.
```

These constrain the three new polynomials but do not determine them from
M1/R2/J2. The top `j=p-3,q-3,w-3` membership rows also involve these new
coefficients and add polynomiality conditions; no deduction from them that
forces a contradiction is known here. More decisively, the far endpoint row
still couples bottom coefficients `A_p,G_(w-1),G_w`, and no relation from
the low prefix fixes them. The first open task is therefore polynomial
solvability of R3/J3 and the next H rows together with the delayed full power
rows and the terminal J/power equations, all on the same arrays.

## Scope

No full-array control or contradiction is established. The calculation is
conditional on the reviewed `q_chart=1` carrier and [3,1] source-profile
hypotheses, and applies only to even `d>=4`. It proves no source admission,
other-chart transfer, or unrestricted JC2 statement.
