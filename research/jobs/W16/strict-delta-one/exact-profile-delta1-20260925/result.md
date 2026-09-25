# W16 fixed delta-one profile: exact first-row narrowing

25 September 2026. **No verdict on the full nonzero-J system.** This note
specializes the reviewed exact system to
`d=2, h=2, k=3, r=s^3(s-1)`, and checks a complete zero-J control for that
profile. It also solves the exact first correction and first membership rows
with an arbitrary nonzero Jacobian parameter. No full pair or impossibility
proof is obtained.

## Novelty and frozen scope

A targeted search of `research/jobs/W16/strict-delta-one`,
`research/jobs/W16/strict-delayed`, and `research/lane-depth/W16` for the
signature `d=2,h=2,k=3,delta=1,w=4,D=8,r=s^3(s-1)` found no prior
specialization of the full coefficient system to this profile. The existing
`strict-membership` result gives the general system; its ODE/control follow-up
does not use this fixed `r`. The separate strict-delayed calculation has
`delta=3,w=6,D=6` and is not used here.

The carrier is the reviewed `q_chart=1,n=3,beta=s` chart
`I=C[t,st,s^2*t,c]`, `c=s^3*t+s`. The required pair is one unchanged
`P,Q in I` with `J_(s,t)(P,Q)=kappa in C*`, top `t` coefficients
`in_t(P)=alpha*r^2*t^4`, `in_t(Q)=beta*r^3*t^6`, and
`Q^2-lambda*P^3=t^4*G`, where `lambda=beta^2/alpha^3`.
Rescale `P,Q` by their nonzero leading scalars, so the fixed coefficients
are `A_0=r^2`, `B_0=r^3`, `lambda=1`; the rescaled Jacobian is still a
nonzero constant, denoted `kappa` below. The profile arithmetic is

```text
L=hk-h-k=1,  w=dL+2=4,  D=dhk-w=8=d(h+k)-2.
```

## Full specialized system retained

Set `z=t^(-1)` and use the complete finite arrays

```text
P=t^4*A(s,z), A=sum_(i=0)^4 A_i(s)z^i,
Q=t^6*B(s,z), B=sum_(i=0)^6 B_i(s)z^i,
W=Q^2-P^3=t^4*G(s,z), G=sum_(j=0)^4 G_j(s)z^j.
```

The exact power identity is `B^2-A^3=z^8*G`. Equivalently, for every
`0<=n<=7`, `[z^n](B^2-A^3)=0`; for `0<=j<=4`,
`[z^(8+j)](B^2-A^3)=G_j`; coefficients above degree 12 vanish. This
retains all rows of (R), with no free `G_j` detached from the same `P,Q`.

The exact Jacobian identity is

```text
A_s*(4*G-z*G_z) - (4*A-z*A_z)*G_s = 2*kappa*z*B.
```

Every coefficient row is retained:

```text
E_m := sum_(i+j=m, 0<=i<=4, 0<=j<=4)
       ((4-j)*A_i'*G_j - (4-i)*A_i*G_j')
       = 2*kappa*[z^(m-1)]B,                    for every m>=0.
```

Only `m=0,...,7` can be nonzero; `m=8` is identically zero because both
factors `4-i` and `4-j` vanish, and all later rows vanish by support. The
right side uses the convention that coefficients outside `B_0,...,B_6`
are zero.

For the ordinary coefficients
`P=sum_(ell=0)^4 a_ell(s)t^ell` and
`Q=sum_(ell=0)^6 b_ell(s)t^ell`, literal membership is imposed by every row

```text
H^P_j(u)=sum_(ell=j)^4 (-1)^(ell-j)*binom(ell,j)
                    *u^(2*ell+j)*a_ell(1/u) in C[u], 0<=j<=4,
H^Q_j(u)=sum_(ell=j)^6 (-1)^(ell-j)*binom(ell,j)
                    *u^(2*ell+j)*b_ell(1/u) in C[u], 0<=j<=6.
```

These are the complete necessary and sufficient `I`-membership equations for
the same `P,Q`. `W`-membership follows from `W=Q^2-P^3` and the ring property.

## Exact first-correction compatibility

Here the ODE survivor has `S=r=s^3(s-1)`. The reviewed order-zero and
first-Jacobian rows give

```text
G_0=c0*r^2,  c0!=0,
Z=G_1/G_0-A_1/A_0=eta/s^2,  eta=-kappa/c0.
```

The top two membership rows for `P` and `W` give
`U_P=s^2*A_1-4*A_0`, `U_W=s^2*G_1-4*G_0`, each of degree at most 11.
Their exact compatibility row is

```text
A_0*U_W-G_0*U_P = s^2*A_0*G_0*Z,
equivalently U_W-c0*U_P=-kappa*r^2.
```

This first compatibility does not contradict `kappa!=0`. In fact the
following polynomial coefficients satisfy the exact power row at `z^1`,
the Jacobian rows `E_0,E_1`, the forced ODE, and the top two membership rows
for `P,Q,W`:

```text
A_1=4*r^2/s^2,  B_1=6*r^3/s^2,
G_1=(4*c0-kappa)*r^2/s^2.
```

All three are polynomials because `s^2` divides the displayed numerators.
They give `U_P=0`, `U_Q:=s^2*B_1-6*B_0=0`, and `U_W=-kappa*r^2`.
This is only a compatible first-row assignment: it has not been extended to
all rows of (R), every `E_m`, or every membership row. It is not evidence for
a polynomial pair.

## Exact control and what it does not decide

Let `X=r(s)t^2` and set

```text
P_0=X^2+1,  Q_0=X^3+(3/2)*X.
```

Then `in_t(P_0)=r^2*t^4`, `in_t(Q_0)=r^3*t^6`, and direct expansion gives
`Q_0^2-P_0^3=-(3/4)*X^2-1`, of exact `t`-degree 4. Also `X in I`: for
`a=3,4`, every membership row of `s^a*t^2` is
`(-1)^(2-j)*binom(2,j)*u^(4+j-a)`, `0<=j<=2`, a polynomial in `u`.
Therefore `P_0,Q_0 in I`; the verifier checks every row for both, and for
their derived `W_0`.

This exact control satisfies the complete power identity and literal
membership for the requested leading profile, but `J(P_0,Q_0)=0`, since both
outputs are polynomials in `X`. It is not a solution of the required
`kappa!=0` system. Moreover, for arbitrary polynomial first-order changes
`P_epsilon=P_0+epsilon*U+O(epsilon^2)`,
`Q_epsilon=Q_0+epsilon*V+O(epsilon^2)`, the first Jacobian variation is

```text
J(X, 2*X*V-(3*X^2+3/2)*U).
```

For every polynomial `T`,
`J(X,T)=r'(s)t^2*T_t-2r(s)t*T_s` is divisible by `t`. Thus this control has
no first-order polynomial perturbation whose Jacobian variation is a
nonzero constant. This is a tangent-space narrowing only; higher-order or
unrelated pairs remain open.

The exact-arithmetic verifier is `verify_profile_control.py`. It checks the
full control identity, all power and Jacobian rows for its actual value
`kappa=0`, every literal membership row, and the stated symbolic
nonzero-`kappa` first-row assignment. Its run completes in under one second.
The full nonzero-J profile system remains undecided.

## Freeze and scope boundary

- Exact base commit: `770d870f66b58c6869f3ddec12554760425113af`.
- Patch digest and file hashes: `freeze.json`.
- No proof-graph, lane-queue, `PLAN.md`, or controller state was edited.
- No commit, push, or promotion was performed.
- This is only the fixed `delta=1,w=4,D=8` profile. No unbounded-family or
  unrestricted JC2 conclusion follows.
