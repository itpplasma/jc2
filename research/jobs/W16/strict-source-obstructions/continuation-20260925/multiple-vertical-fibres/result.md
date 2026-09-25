# Joint coefficient divisibility at multiple vertical fibres

## Claim and scope

Fix the selected strict coefficient carrier

```text
I=C[s,t] intersect C[u,c],  u=s^(-1),  c=s^3*t+s,
P,Q in I,  J_(s,t)(P,Q)=kappa in C*,
p=d*h, q=d*k, h,k>=2, gcd(h,k)=1,
[t^p]P=alpha*r(s)^h, [t^q]Q=beta*r(s)^k,
W=Q^h-lambda*P^k, lambda=beta^h/alpha^k,
w=deg_t(W)>=d*(hk-h-k)+2.
```

Use the reviewed strict-Wronskian content theorem. Its squarefree content
roots are exactly the fibres where one output vanishes identically. Let

```text
V_P={a in C : P(a,t)=0},     V_Q={a in C : Q(a,t)=0},
Pi_P(s)=product_(a in V_P)(s-a),
Pi_Q(s)=product_(a in V_Q)(s-a),  Pi=Pi_P*Pi_Q.
```

The two sets are disjoint by `kappa!=0`, and `Pi` is the monic content
polynomial from that theorem; empty products are `1`. Write
`P=sum_(j=0)^p P_j(s)t^j`, `Q=sum_(j=0)^q Q_j(s)t^j`, and
`W=sum_(j=0)^w W_j(s)t^j`.

**Theorem.** For the same pair, every coefficient index obeys

```text
Pi_P^2 * Pi_Q | P_j,       Pi_P * Pi_Q^2 | Q_j       (2<=j),
Pi_P^2 | P_1,             Pi_Q^2 | Q_1,
Pi_P | P_0,               Pi_Q | Q_0,
Pi_P | (P_0'*Q_1-kappa),  Pi_Q | (Q_0'*P_1+kappa).
```

For the exact power difference, `Pi_P | W_j` for every `j>h`, and
`Pi_Q | W_j` for every `j>k`; hence `Pi | W_j` whenever
`j>max(h,k)`. At roots the remaining coefficients are fixed by

```text
W_j(a)=binom(h,j)*c_a^j*e_a^(h-j)  (a in V_P, 0<=j<=h),
W_j(b)=-lambda*binom(k,j)*c_b^j*e_b^(k-j)  (b in V_Q, 0<=j<=k),
```

where `Q(a,t)=c_a*t+e_a`, `P(b,t)=c_b*t+e_b`, and `c_a,c_b` are nonzero.
Out-of-range coefficient rows are zero. Also the reviewed identity
`gamma^d=C*r^w` makes the top coefficient `gamma` vanish at every content
root, so a nonempty `V_P` forces `w>h` and a nonempty `V_Q` forces `w>k`.
Thus the constraint couples all content roots through divisors in `C[s]`,
not through separately chosen local expansions.

## Proof

At `a in V_P`, `P_t(a,t)=0`. The exact Jacobian gives
`P_s(a,t)*Q_t(a,t)=kappa`; both factors must be nonzero constants in
`C[t]`. Write `Q_t(a,t)=c_a`, so `Q(a,t)=c_a*t+e_a` and
`P_s(a,t)=kappa/c_a`. Comparing powers of `t` gives

```text
P_j(a)=0 for all j;   P_j'(a)=0 for j>=1;   P_0'(a)=kappa/c_a,
Q_j(a)=0 for j>=2;   Q_1(a)=c_a;             Q_0(a)=e_a.
```

At `b in V_Q`, the Jacobian instead gives
`-P_t(b,t)*Q_s(b,t)=kappa`. Hence `P_t(b,t)=c_b` and
`Q_s(b,t)=-kappa/c_b`, with `P(b,t)=c_b*t+e_b`. Coefficient comparison
gives

```text
Q_j(b)=0 for all j;   Q_j'(b)=0 for j>=1;   Q_0'(b)=-kappa/c_b,
P_j(b)=0 for j>=2;   P_1(b)=c_b;             P_0(b)=e_b.
```

These value and derivative conditions give the displayed `Pi_P,Pi_Q`
divisibilities. The two residue identities follow by evaluating
`P_0'*Q_1-kappa` on `V_P` and `Q_0'*P_1+kappa` on `V_Q`. Evaluating
`W=Q^h-lambda*P^k` on the same fibres gives the stated exact coefficient
values and the high-degree divisibilities.

Membership supplies a degree budget for every row. If
`F=sum_(j=0)^M f_j(s)t^j` lies in `I`, then in `C[u,c]` it has a unique
expression `F=sum_(r=0)^M H_r(u)c^r`, `H_r in C[u]`: its `c`-degree equals
its `t`-degree because `c=s^3*t+s` has nonzero leading `t` coefficient.
Expanding gives

```text
f_j(s)=sum_(r=j)^M binom(r,j)*s^(r+2*j)*H_r(1/s),
```

so `deg_s(f_j)<=M+2*j`. In particular
`deg_s(P_j)<=p+2*j`, `deg_s(Q_j)<=q+2*j`, and
`deg_s(W_j)<=w+2*j`. For `j>=2`, each nonzero coefficient gives its own
numerical constraint:

```text
2*|V_P|+|V_Q| <= p+2*j,
|V_P|+2*|V_Q| <= q+2*j.
```

No nonvanishing is assumed for a subleading coefficient. The leading rows
`P_p=alpha*r^h`, `Q_q=beta*r^k` are nonzero, so the corresponding bounds at
`j=p,q` always apply.

The reviewed content theorem also gives, for each `a in V_P union V_Q`,
`ord_a(r)*(epsilon+1)>=2*d`, where
`epsilon=w-d*(hk-h-k)-1>=1`. Summing over these distinct roots and using
`deg_s(r)<=3*d` yields the global multiplicity budget

```text
sum_(a in V_P union V_Q) ord_a(r) <= 3*d,
|V_P union V_Q| <= floor(3*(epsilon+1)/2).
```

## Closest control, first gap, and non-claims

The reviewed vertical-content result is the closest control: it excludes
both-zero and both-nonzero content fibres but explicitly leaves the
one-output-zero fibres above. Its exact root specializations are the local
input here; the present product divisibilities add a joint same-pair
constraint across all roots. The proof uses no inference from an Xi zero to a
critical point.

The first gap is to combine these product divisibilities, residue identities,
all power/Jacobian rows, and all literal membership rows into an incompatibility
or a full nonzero-`kappa` coefficient-array construction. When `Pi=1` (the
no-content case), the divisibility conditions are vacuous and provide no
information. No Xi zero is treated as a critical point. No exact strict pair,
chart admission, q-chart transfer, literal-ring integrality, or JC2 conclusion
is established.
