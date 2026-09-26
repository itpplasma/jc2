# Quintic-root (2,3): the first shifted coefficient slice

25 September 2026. **Exact row narrowing; no full-array verdict.** For the
reviewed quintic-root branch with even `d>=6`, this identifies the first
shifted power row and the Jacobian row at the same ordinary `t` degree. Their
coefficient support is disjoint from the reviewed high-`t` `A1` valuation
bound. The full membership equations and both endpoints remain the required
bridge; this packet neither solves that bridge nor constructs a same-array
survivor.

## Frozen scope and notation

Use the selected `q_chart=1,n=3,beta=s` carrier, with the root and carrier
coordinates kept distinct:

```text
x=s-a,
p=2d, q=3d, w=d+2, D=5d-2, C=5w/2,
A0=a_p=alpha*x^(5d), B0=b_q=beta*x^(15d/2),
G0=g_w=c0*x^C, lambda=beta^2/alpha^3,
alpha*beta*c0*eta*sigma*kappa != 0.
```

Write the same pair and its difference in ordinary `t` coefficients:

```text
P(s,t)=sum_(ell=0)^p a_ell(s)t^ell,
Q(s,t)=sum_(ell=0)^q b_ell(s)t^ell,
W=Q^2-lambda*P^3=sum_(ell=0)^w g_ell(s)t^ell.
```

The last line is the full power identity `W=t^w G(s,t^(-1))`; it includes
the already imposed vanishing of all coefficients of `W` above degree `w`.
The reviewed shifted-precut result gives
`A1=a_(p-1)=0` or
`ord_x(A1)>=5d/2+ceil(5d/6)`. No value of `a` is fixed. Membership remains
in the original coordinate `s`, so the marked root `x=0` and the carrier
point `s=0` have not been identified.

## First shifted power row and same-degree Jacobian row

Since `qh=pk=6d` and `6d-D=w`, the coefficient `R_D` is the coefficient of
`t^w` in `Q^2-lambda*P^3`. In full convolution form it is

```text
sum_(i+j=w) b_i*b_j
  - lambda*sum_(i+j+k=w) a_i*a_j*a_k
= g_w = c0*(s-a)^C.                               (R_D)
```

Ordered indices in both sums carry their ordinary convolution multiplicity.
The exact same-array Jacobian identity is
`J_(s,t)(P,W)=2 Q J_(s,t)(P,Q)=2*kappa*Q`. Its coefficient at `t^w` is

```text
sum_(i+j=w+1) (j*a_i'*g_j - i*a_i*g_j') = 2*kappa*b_w.   (E_(p-1))
```

This is precisely the normalized `E_(p-1)` row: in the shifted arrays,
`A_i=a_(p-i)`, `B_j=b_(q-j)`, and `G_j=g_(w-j)`. The corresponding
right-hand index is `B_(p-2)=b_w`. The two displayed equations are
same-pair rows, not free equations for independent `g_j`.

For every even `d>=6`, `w+1=d+3<p-1=2d-1`. Thus `R_D` uses only
`a_0,...,a_w` and `b_0,...,b_w`; `E_(p-1)` uses only
`a_0,...,a_(w+1)`, `b_w`, and `g_0,...,g_w`, with every `g_j` derived from
the same `P,Q`. In particular neither row contains `A1=a_(p-1)` directly.
The residual order of `A1` therefore gives no termwise valuation comparison
in this slice. Any obstruction must pass through the global membership
relations or other full-array rows.

## Membership and endpoint conditions retained

For all `0<=j<=p` and `r>=1`, polynomiality of the exact carrier rows is
equivalently the coefficient system

```text
sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
       [s^(2*ell+j+r)] a_ell = 0,                  (H^P_j)
```

and, for `0<=j<=q`,

```text
sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)
       [s^(2*ell+j+r)] b_ell = 0.                  (H^Q_j)
```

These are the negative-`u` coefficients of the original `H^P_j,H^Q_j`;
they couple the low coefficients in `R_D` to all higher coefficients,
including `a_(p-1)` and the fixed leading coefficient `a_p`. Since `I` is
a ring, `W` also satisfies its full membership rows. The top `W` membership
row alone only requires `deg(g_w)<=3w`; the prescribed degree
`C=5w/2` satisfies this, so that row gives no obstruction by itself.

The two lowest-`t` endpoint equations are still

```text
g_0=b_0^2-lambda*a_0^3,
a_0'*b_1-a_1*b_0'=kappa.
```

No endpoint coefficient has been discarded. The previous shifted-precut
hostile control sets the low coefficients to zero and consequently fails
`R_D` as `0=g_w`; it is not a witness. Equations `(R_D)` and
`(E_(p-1))` record the actual correction and its matching Jacobian row,
without claiming that either extends through the remaining shifted rows,
membership, or endpoints.

## Disposition

This proves a uniform support fact and an exact first shifted slice for
`(h,k)=(2,3)`: the `A1` order cut is not itself an obstruction in `R_D`,
because `A1` is absent from that row. It does **not** prove that the full
membership relations permit or forbid the low coefficients needed to solve
`(R_D)` and `(E_(p-1))`. The precise remaining implication is whether those
relations, together with the other same-array rows and both endpoints,
force a contradiction from `A1=0` or the stated higher order.

No exact full-array survivor or uniform obstruction is obtained. No claim is
made for `(3,2)`, another chart, source admission, literal integrality, or
JC2. The closest hostile control is
`children/e-row-prefix-control-20260925/result.md`: it shows why E rows alone
cannot replace the shifted power equation; the present slice retains that
equation and does not promote the control to a solution.

## Check

Run `python3 research/jobs/W16/delta-one-survivor-lifts/quintic-root/children/first-shifted-slice-20260925/verify_first_shifted_slice.py`.
The independent raw-convolution checker tests the `z`-to-`t` index mapping
for `R_D`, the matching `E_(p-1)` row, and the identity
`J(P,Q^2-lambda*P^3)=2QJ(P,Q)` on exact integer polynomial fixtures. These
checks validate coefficient bookkeeping only; the uniform support argument
is the displayed index calculation, and no full-system elimination is
claimed.
