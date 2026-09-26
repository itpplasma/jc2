# Corrected endpoint test leaves an all-row feasibility gap

26 September 2026. Consumer `W16_INTEGRALITY`. This is a same-pair scoped
narrowing on the saturated linear-C endpoint profile. It supplies no
all-row exclusion or full-array solution. The invalid `z=0` cut is withdrawn
in the sibling `continuation-luna-support-cut-20260926/result.md`.

## Actual coefficient and exact finite system

Keep one unchanged finite pair `P,Q in I=C[t,st,s^2*t,c]`, `c=s+s^3*t`,
with the reviewed strict `q_chart=1` profile, `p=dh`, `q=dk`,
`w=d(hk-h-k)+2`, coprime `h,k>=2`, the prescribed top coefficients, and
`kappa=J(P,Q) in C*`. Use the reciprocal arrays

```text
P=t^p A(s,zeta), Q=t^q B(s,zeta), W=Q^h-lambda*P^k=t^w G(s,zeta),
zeta=t^(-1),
A=sum_(i=0)^p A_i zeta^i, B=sum_(i=0)^q B_i zeta^i,
G=sum_(i=0)^w G_i zeta^i.
```

Thus in ordinary powers `W=sum_(i=0)^w G_i(s)t^(w-i)` and the actual
coefficient at the lower endpoint is
`z1 := W_t(s,0)=G_(w-1)(s)`, not zero by support. The complete exact power
rows are

```text
B^h-lambda*A^k = zeta^D G,       D=dhk-w,
```

coefficient by coefficient, including all zero coefficients below `D` and
all prescribed coefficients through termination. The complete Jacobian rows
are `J_m` from the exact-system result; with the full support imposed, the
reviewed `q=1` compression is equivalently

```text
C0=a0'*b1-a1*b0'=kappa != 0,
C1=2*a0'*b2+a1'*b1-a1*b1'-2*a2*b0=0,
```

where `P=sum a_i t^i`, `Q=sum b_i t^i`. Every literal `H^P_j,H^Q_j`
membership row remains imposed on these same coefficients. The reverse/high
endpoint follows by the chain rule and adds no independent Jacobian row.

At the bottom let `f=a0`, `g=b0`, `u=a1`, `v=b1`,
`r=g^h-lambda*f^k`. The first ordinary coefficient and nonzero-J endpoint
give, for the same pair,

```text
z1=h*g^(h-1)*v-lambda*k*f^(k-1)*u,
f'*z1-u*r'=h*kappa*g^(h-1),
g'*z1-v*r'=lambda*k*kappa*f^(k-1).
```

Equivalently, `r'` divides the two corrected numerators
`f'*z1-h*kappa*g^(h-1)` and `g'*z1-lambda*k*kappa*f^(k-1)`. Membership
also gives `deg_s z1<=w+2`. These are necessary low rows; no unsupported
vanishing of `z1` is added.

## Strata and exact remaining gap

On the shared-simple-root stratum, `f,g` have their unique common simple
root `xi`, and `ord_xi(r)=m=min(h,k)`. The corrected divisibilities imply
`z1=0 mod (s-xi)^(m-1)` (only the value at `xi` when `m=2`). This does not
fix the remaining coefficients or contradict `C0,C1`.

On the coprime stratum with all roots simple, the divisibilities remain
conditions by the actual full polynomial `r'`; no factor is removable and
no contradiction follows from their degree alone. If the permitted double
root is in `r`, evaluation at `xi` forces `f'(xi),g'(xi),z1(xi)` all
nonzero, with equality of the two forced values equivalent to `r'(xi)=0`.
If the double root is in `f` (respectively `g`), the first (respectively
second) endpoint equation forces `r'(xi)!=0`. None of these conditions
excludes its stratum.

The exact first open implication is therefore the elimination or solution of
the remaining coefficients in `R`, every `J_m`, every `H^P_j,H^Q_j`, and
both endpoint equations, with `z1=G_(w-1)` tied to the same `R` array. The
strongest falsifier of an asserted all-array exclusion would be one exact
finite pair meeting every such row, the prescribed actual top degree, all
literal source memberships, and `kappa!=0`. The strongest current falsifier
of automatic endpoint lifting is the degree-16 same-pair control below; it
does not falsify the all-array exclusion because its support degree is wrong.
An all-strata proof that the full finite system is empty would settle the
opposite direction. Prefix survivors and formal tails decide neither.

The independent endpoint verifier still reports the nonzero-J endpoint pair
has `deg_t W=16` where `w=5`, and separately reports a full-support control
with `kappa=0`. These distinct controls falsify automatic lifting from
endpoint jets and membership; they do not join into an admissible pair.
Command: `timeout 120s python3
research/jobs/W16_REFILL/d1-obstruction-operator/reverse-endpoint-operator/astra-xhigh-20260926T013522Z/verify_endpoint.py`.

Scope is only the named saturated same-source profile. No q>1 transfer,
chart-admission conclusion, literal target-ring integrality, W16 closure, or
JC2 conclusion follows. A decisive future claim requires fresh independent
Luna review frozen to the exact inputs.
