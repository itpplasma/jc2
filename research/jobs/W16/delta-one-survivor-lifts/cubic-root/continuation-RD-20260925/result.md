# Cubic-root continuation at the first forced power rows

25 September 2026. **Exact same-array equations; no full-array verdict.** This
continues the reviewed cubic-root prefix to the first nonzero coefficients of
the finite power identity. The calculation keeps the inherited nonzero
`kappa`, all coefficient endpoints, and the full literal membership system.

## Frozen scope

Use the reviewed selected carrier `q_chart=1,n=3,beta=s`, one unchanged
`P,Q in I=C[t,st,s^2*t,c]`, `c=s^3*t+s`, and the cubic-root profile
`S=sigma*(s-a)^3`. Put `x=s-a`. Specialize to the smallest source-relevant
tuple `d=6,h=2,k=3`; this is a fixed finite-array continuation, not a
uniform-in-`d,h,k` claim. Then

```text
p=12, q=18, L=1, w=8, D=28, D+w=36=kp=hq.
A_0=alpha*x^18, B_0=beta*x^27, G_0=c0*x^12,
lambda=beta^2/alpha^3, alpha*beta*c0 != 0.
```

Keep the reviewed first-jet assignment `A_1=B_1=0` and
`G_1=G_0*Z`, where `Z=-eta/(sigma*x^2)` and
`eta=-sigma*kappa*beta/(3*alpha*c0)`. Thus

```text
G_1 = (kappa*beta/(3*alpha))*x^10 != 0.
```

The reviewed prefix also set `A_2=B_2=G_2=A_3=B_3=G_3=0` to satisfy the
displayed R2/J2/R3/J3 equations. The power rows below spell out the extra
conditions required before those `G_2,G_3` values belong to the same finite
arrays.

## All power rows at and after D

Write the complete arrays, with their actual endpoints,

```text
A(z)=sum_(i=0)^12 A_i*z^i,  B(z)=sum_(i=0)^18 B_i*z^i,
G(z)=sum_(j=0)^8 G_j*z^j.
```

For every `0<=j<=8`, the exact row at `z^(D+j)` is

```text
sum_(r_1+...+r_h=w-j, 0<=r_v<=q)
    product_v B_(q-r_v)                         (ordered h-tuples)
- lambda * sum_(u_1+...+u_k=w-j, 0<=u_v<=p)
    product_v A_(p-u_v)                         (ordered k-tuples)
= G_j.                                                   (R_(D+j))
```

This follows by measuring each index from the full endpoint: the largest
possible power index in either `B^h` or `A^k` is `hq=kp=D+w`. It ties every
`G_j` to the same complete `A,B`; none is an independent Jacobian correction.
Rows below `D` still require `[z^m](B^h-lambda*A^k)=0` for every
`0<=m<28`.

Here are the first four forced rows expanded for this fixed tuple. The verifier
extracts them directly from the full polynomials `B^2-lambda*A^3`.

```text
R_28:
  2 B_10 B_18 + 2 B_11 B_17 + 2 B_12 B_16 + 2 B_13 B_15 + B_14^2
  - lambda * (3 A_4 A_12^2 + 6 A_5 A_11 A_12
              + 6 A_6 A_10 A_12 + 3 A_6 A_11^2
              + 6 A_7 A_9 A_12 + 6 A_7 A_10 A_11
              + 3 A_8^2 A_12 + 6 A_8 A_9 A_11
              + 3 A_8 A_10^2 + 3 A_9^2 A_10)
  = c0*x^12.

R_29:
  2 B_11 B_18 + 2 B_12 B_17 + 2 B_13 B_16 + 2 B_14 B_15
  - lambda * (3 A_5 A_12^2 + 6 A_6 A_11 A_12
              + 6 A_7 A_10 A_12 + 3 A_7 A_11^2
              + 6 A_8 A_9 A_12 + 6 A_8 A_10 A_11
              + 3 A_9^2 A_11 + 3 A_9 A_10^2)
  = (kappa*beta/(3*alpha))*x^10.

R_30:
  2 B_12 B_18 + 2 B_13 B_17 + 2 B_14 B_16 + B_15^2
  - lambda * (3 A_6 A_12^2 + 6 A_7 A_11 A_12
              + 6 A_8 A_10 A_12 + 3 A_8 A_11^2
              + 3 A_9^2 A_12 + 6 A_9 A_10 A_11 + A_10^3)
  = G_2.

R_31:
  2 B_13 B_18 + 2 B_14 B_17 + 2 B_15 B_16
  - lambda * (3 A_7 A_12^2 + 6 A_8 A_11 A_12
              + 6 A_9 A_10 A_12 + 3 A_9 A_11^2
              + 3 A_10^2 A_11)
  = G_3.
```

Consequently the inherited choice `G_2=G_3=0` requires the left sides of
`R_30` and `R_31` to vanish on these very same low-t coefficients. The
previous R2/J2/R3/J3 row assignment alone does not check that condition. Rows
`R_32` through `R_36` similarly determine `G_4` through `G_8` by the general
endpoint formula.

## Membership and Jacobian rows remain coupled

Since `A_i=a_(12-i)` and `B_i=b_(18-i)`, the four displayed rows use only
`a_0,...,a_8` and `b_0,...,b_8` (in particular R29 uses `a_0,...,a_7` and
`b_0,...,b_7`). These coefficients remain subject to the literal rows

```text
H^P_j(u)=sum_(ell=j)^12 (-1)^(ell-j)*binom(ell,j)*u^(2*ell+j)*a_ell(1/u),
H^Q_j(u)=sum_(ell=j)^18 (-1)^(ell-j)*binom(ell,j)*u^(2*ell+j)*b_ell(1/u),
```

being in `C[u]` for **every** `0<=j<=12` and `0<=j<=18`. In particular,
`H^P_0,...,H^P_8` and `H^Q_0,...,H^Q_8` must be coupled to these rows;
the previously checked top four rows do not settle them. The exact Jacobian
rows `J_m` also remain imposed for this same array; in this tuple their
left-hand side is supported through `m=p+w=20`. No coefficient of `G` may be
chosen independently of `R_28,...,R_36`.

## Check and boundary

`verify_rd.py` uses exact symbolic polynomial expansion to compare the four
displayed expressions with direct coefficient extraction. It also checks the
endpoint-deficit formula and a deliberately mutated R29 expression. This
certifies the row formulas only; it does not solve their polynomial equations
or evaluate membership.

The next same-array problem is now explicit: solve or eliminate `R_0,...,R_36`
with the nonzero values of `G_0,G_1`, the inherited `G_2=G_3=0` choice (or a
revised choice satisfying J2/J3), every Jacobian row, and every literal
membership row. No nonzero-`kappa` full array or obstruction follows from
this continuation. The zero-J exact-power control remains only a hostile
control: its complete power and membership identities have `kappa=0` and do
not meet the forced nonzero `G_1` above.

## Provenance

The exact base commit, all input hashes, the verifier hash, and a digest of
this uncommitted worktree patch are recorded in `freeze.json`. The closest
reviewed zero-J control is
`research/jobs/W16/strict-delta-one/exact-profile-delta1-20260925/result.md`;
it has a different fixed profile and is cited only for the logical limit that
exact power and membership rows alone do not supply nonzero Jacobian forcing.
