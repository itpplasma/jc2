# Cubic-root R30/R31 chart boundary

25 September 2026. **Exact boundary narrowing; no survivor or obstruction.**
This projects the inherited `G2=G3=0` choice into the fixed chart while
keeping the full coefficient arrays coupled. It does not solve the remaining
same-array system.

## Frozen slice

Use the selected `q_chart=1,n=3,beta=s` carrier, fixed
`d=6,h=2,k=3`, `p=12,q=18,w=8,D=28`, marked coordinate `x=s-a`,
`lambda=beta^2/alpha^3`, and nonzero `alpha,beta,c0,kappa`. Keep the inherited
`A1=B1=0`, `G2=G3=0` slice and its free `C2` formulas exactly as in
`continuation-G23-zero-jet-20260925/result.md`. No `A_i` or `B_i` with
`i>=4` is set to zero or otherwise specialized. All actual endpoints
`A_0..A_12`, `B_0..B_18`, `G_0..G_8`, the same-array power rows, all
Jacobian rows through `m=20`, and the literal membership conditions remain
coupled.

## Exact chart form of R30 and R31

Write the same `W=Q^2-lambda*P^3` in ordinary `t` coefficients:

```text
W=sum_(ell=0)^8 w_ell(s)*t^ell,
w_8=c0*(s-a)^12,  w_7=gamma*(s-a)^10,
w_6=w_5=0,  gamma=kappa*beta/(3*alpha).
```

Here `w_8,w_7,w_6,w_5` are exactly `G_0,G_1,G_2,G_3`, respectively, in
`W=t^8*sum_j G_j(s)t^(-j)`. Thus `w_6=w_5=0` is the same-array
`R30=R31=0` condition after the already-fixed `R28,R29`; it does not free
any coefficient of `W` from `Q^2-lambda*P^3`.

Apply the exact chart substitution `s=1/u`, `t=u^3*c-u^2`. For every
`0<=j<=8`,

```text
[c^j] W(1/u,u^3*c-u^2)
 = sum_(ell=j)^8 (-1)^(ell-j)*binom(ell,j)
       *u^(2*ell+j)*w_ell(1/u).
```

Since terms with `ell<=4` cannot contribute to `c^5` or `c^6`, the two
zero rows give the following exact identities on the unchanged chart pair
`F=P(1/u,u^3*c-u^2)`, `Qhat=Q(1/u,u^3*c-u^2)`:

```text
[c^6](Qhat^2-lambda*F^3)
  = u^10*(-7*gamma*(1-a*u)^10 + 28*c0*(1-a*u)^12),
[c^5](Qhat^2-lambda*F^3)
  = u^9*(21*gamma*(1-a*u)^10 - 56*c0*(1-a*u)^12).
```

These identities retain every high `A_i/B_i` fiber variable through `F`
and `Qhat`. They are exact polynomial equations, not a truncation or a
choice of independent chart coefficients. The verifier compares both sides
with direct substitution of the same ordinary `W`; deliberate nonzero
mutations of `w_6` and `w_5` are detected.

## Boundary consequences and remaining system

Set `K=Qhat^2-lambda*F^3=sum_i k_i(c)*u^i`. Complete literal membership
places this same `K` in `C[u,c]`. The displayed identities show that its
`c^8,c^7,c^6,c^5` coefficients vanish at `u=0` to orders at least
`12,11,10,9`, respectively. Since the remaining `w_ell` have `ell<=4`,
the exact coefficient band is

```text
deg_c(k_i)<=4 for 0<=i<=8,
deg_c(k_9)<=5, deg_c(k_10)<=6, deg_c(k_11)<=7,
deg_c(k_i)<=8 for i>=12.
```

In particular, the reviewed lower-H boundary condition
`deg_c(k_0)<=7` sharpens to `deg_c(k_0)<=4` on this zero-row slice. This
forces any nonzero `f_0,g_0` with `k_0=g_0^2-lambda*f_0^3` to cancel their
top terms whenever `max(3*deg(f_0),2*deg(g_0))>4`; it does not by itself
exclude the balanced higher-degree cases. The reviewed `k_0=0` factorization
and Jacobian divisibility argument still leave its linear-`phi` and
degenerate `f_0=g_0=0` slices open.

The exact chart Jacobian remains
`F_u*Qhat_c-F_c*Qhat_u=-kappa*u`, and the endpoint coefficients remain
`[c^12]F=alpha*u^18*(1-a*u)^18`,
`[c^18]Qhat=beta*u^27*(1-a*u)^27`, and
`[c^8]K=c0*u^12*(1-a*u)^12`. The lower `u`-coefficient band is only a
necessary boundary condition. I have not eliminated the high `A_i/B_i`
variables against `R_0..R_31`, the remaining Jacobian rows, and all literal
membership rows; neither nonemptiness nor emptiness of that system follows.

## Controls and scope

The exact-profile zero-J control at `d=2,h=2,k=3` has a different fixed
profile and `kappa=0`; it does not meet this slice's nonzero chart-Jacobian
equation. Its verifier was rerun only as a hostile logical control. The
R28--R31, G2/G3, and lower-H boundary verifiers also pass. No timed-out
Gröbner attempt is used as evidence, and no Gröbner elimination was run here.

This continuation gives a new exact projection of `R30/R31` and a stricter
boundary degree band. It proves no exact survivor family, no certified
obstruction, no source transfer, and no W16 conclusion. Fresh independent
review is required before any promotion.
