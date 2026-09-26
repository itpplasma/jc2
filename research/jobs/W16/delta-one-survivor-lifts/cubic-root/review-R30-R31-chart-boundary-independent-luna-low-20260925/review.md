# Independent review: cubic-root R30/R31 chart boundary

**VERDICT: PASS WITH SCOPE.** The exact chart projection, signs, binomial
coefficients, and resulting lower-u coefficient band are correct on the
frozen `d=6,h=2,k=3` slice with `G2=G3=0`. No full-array survivor,
obstruction, or W16 conclusion follows.

```text
REVIEWED SCOPE: exact R30/R31 chart projection and necessary literal-ring
                coefficient band on the frozen same-array slice.
FIRST BAD BRIDGE: none within this scope.
REPLACEMENT ARGUMENT: none needed.
CONDITIONAL SUFFIX THAT SURVIVES: every full array on this slice must satisfy
                                  the displayed identities and degree bands.
NON-CLAIMS: no full-array existence/exclusion, source transfer, or JC2 result.
```

## Reviewed scope

The freeze pins base `076d0bf1797653416cadda9ff5985bb9656c5cfa`, selected
`q_chart=1,n=3,beta=s`, `p=12,q=18,w=8,D=28`, marked coordinate `a`, and
nonzero `alpha,beta,c0,kappa`, with
`lambda=beta^2/alpha^3` and `gamma=kappa*beta/(3*alpha)`. The inherited
same-array conditions include `A1=B1=0`, `G2=G3=0`, and the fixed `G0,G1`.
No `Ai` or `Bi` for `i>=4` is specialized away. The claim reviewed is only the
projection of the ordinary `W=Q^2-lambda*P^3` polynomial and its boundary
coefficient consequences.

## Reconstruction of the chart identities

Write

```text
W(s,t) = sum_(ell=0)^8 w_ell(s)*t^ell,
w_8 = c0*(s-a)^12,  w_7 = gamma*(s-a)^10,
w_6 = w_5 = 0.
```

Because `W=t^8*sum_(j=0)^8 G_j(s)*t^(-j)`, the convention is
`w_(8-j)=G_j`: in particular the zero rows `R30=R31=0` are exactly
`w6=G2=0` and `w5=G3=0`; they are not free chart coefficients. For
`s=1/u`, `t=u^3*c-u^2=u^2*(u*c-1)`, direct binomial expansion gives

```text
[c^j] W(1/u,u^3*c-u^2)
 = sum_(ell=j)^8 (-1)^(ell-j)*binom(ell,j)
       *u^(2*ell+j)*w_ell(1/u).
```

For `j=6`, only `ell=6,7,8` can contribute; `w6=0`. The `ell=7` term has
sign `-`, binomial factor `7`, and power `u^(14+6-10)=u^10`; the `ell=8`
term has sign `+`, factor `28`, and power `u^(16+6-12)=u^10`. Thus

```text
[c^6](Qhat^2-lambda*F^3)
 = u^10*(-7*gamma*(1-a*u)^10 + 28*c0*(1-a*u)^12).
```

For `j=5`, the terms have signs `+,-`, factors `21,56`, and powers
`u^(14+5-10)=u^9` and `u^(16+5-12)=u^9`, respectively. Hence

```text
[c^5](Qhat^2-lambda*F^3)
 = u^9*(21*gamma*(1-a*u)^10 - 56*c0*(1-a*u)^12).
```

Here `F=P(1/u,u^3*c-u^2)` and `Qhat=Q(1/u,u^3*c-u^2)` are the unchanged
outputs. The chart substitution gives each ordinary `t^ell` term c-degree
at most `ell`; therefore arbitrary `w0,...,w4` cannot alter either identity.
They remain whatever the same full `P,Q` make them. I independently expanded
with generic symbolic low coefficients and obtained both formulas. Mutating
`w5` by `d5` adds `d5*u^15` to `[c^5]`, and mutating `w6` by `d6` adds
`d6*u^18` to `[c^6]`, confirming the displayed signs and powers.

## Literal membership and coefficient band

The exact chart expression of each literal membership row is

```text
H^P_j(u) = sum_(ell=j)^12 (-1)^(ell-j)*binom(ell,j)
                 *u^(2*ell+j)*a_ell(1/u),
H^Q_j(u) = sum_(ell=j)^18 (-1)^(ell-j)*binom(ell,j)
                 *u^(2*ell+j)*b_ell(1/u).
```

These are precisely the coefficients of `c^j` in `F,Qhat`; requiring every
row to lie in `C[u]` gives `F,Qhat in C[u,c]`, and hence
`K=Qhat^2-lambda*F^3 in C[u,c]`. This is membership of the same pair, not a
new independent choice of chart polynomials.

The coefficient orders obtained above are valid: `[c^5]K` starts at `u^9`,
`[c^6]K` at `u^10`; direct expansion gives `[c^7]K` divisible by `u^11`
and `[c^8]K=c0*u^12*(1-a*u)^12`. All coefficients of `c` degree above
four are among these four, because `w5=w6=0` and `w_ell` for `ell<=4`
cannot contribute above degree four. Thus, for `K=sum_i k_i(c)u^i` in the
literal polynomial ring:

```text
deg_c(k_i)<=4    for 0<=i<=8,
deg_c(k_9)<=5, deg_c(k_10)<=6, deg_c(k_11)<=7,
deg_c(k_i)<=8    for i>=12.
```

In particular `deg_c(k0)<=4`, sharpening the cited lower-H bound `<=7` on
this zero-row slice. This is a necessary band only; it does not exclude the
balanced leading-term cancellations or the zero/degenerate boundary slices.

## Same-array conditions, verifier, and control

The coefficient identities follow from the same power identity
`W=Q^2-lambda*P^3` and its actual rows `G0,...,G3`; no Ai/Bi at indices
`i>=4` is removed. The chart Jacobian sign is also consistent:
`det d(s,t)/d(u,c)=-u`, so `F_u*Qhat_c-F_c*Qhat_u=-kappa*u`. That Jacobian
identity is retained as a required row but is not used to derive the two
projected power coefficients. All other power rows, Jacobian rows through
`m=20`, and literal membership rows remain coupled constraints, not claims
solved by this packet.

The frozen verifier exits successfully. A separate direct symbolic expansion
with arbitrary low `w_ell` coefficients reproduces the two identities and
the `w5/w6` mutation powers. All 17 hashes named in the freeze match; the
base commit is an ancestor of the current checkout; and the frozen patch
applies to that base and reproduces the result and verifier byte-for-byte.

The cited exact-profile hostile control has `d=2,h=2,k=3`, a different
profile, and `kappa=0`. It demonstrates that power identity plus literal
membership alone need not force a nonzero Jacobian, but it does not satisfy
the present fixed-profile, nonzero-`kappa` hypotheses and is no counterexample
to this narrowing.

## Boundary and non-claims

There is no first bad bridge within the stated projection and necessary
boundary band. The packet proves neither existence nor nonexistence of a
complete array satisfying all `R_0,...,R_36`, Jacobian, and membership rows.
It gives no source transfer, chart admission, W16 conclusion, or JC2 result.
Any inference from these low-u coefficient bands alone to a full-array
survivor or contradiction would be unsupported.
