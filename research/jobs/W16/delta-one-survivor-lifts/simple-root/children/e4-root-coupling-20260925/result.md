# Simple-root next Taylor cut after E2/E3

25 September 2026.

**Disposition: scoped narrowing.** In the reviewed resonant simple-root case
`h=2,k=3`, `d=2m>=6`, the exact same-array `R1,R2,E2,E3` rows imply

```text
ord_a(A2) >= 2,
```

and, for every `m>=4`,

```text
ord_a(A1) >= m+2 or A1=0.
```

The `m=3` branch with `ord_a(A1)=4` is not settled here. These are necessary
conditions only; the full `R/J/H` array remains open.

## Setup and exact power-row consequences

Retain the selected `q_chart=1,n=3,beta=s` carrier, the fixed marked
coordinate `s`, one unchanged pair, and `kappa!=0`. Put `x=s-a` only for
local Taylor orders. Use the reviewed constants

```text
A0=alpha*x^(2m), B0=beta*x^(3m), G0=gamma*x^(m+1),
p=4m, w=2m+2, D=10m-2,
```

with `alpha,beta,gamma!=0` and `m>=3`. The reviewed cut gives
`v=ord_a(A1)>=m+1` or `A1=0`, and `A2(a)=0`. Since `1,2,3<D`, the exact
same-array power rows give

```text
B1 = (3/2)*(B0/A0)*A1,
B2 = (3/2)*(B0/A0)*A2 + (3/8)*(B0/A0^2)*A1^2,
B3 = (3/2)*(B0/A0)*A3
     + (3/4)*(B0/A0^2)*A1*A2 - (1/16)*(B0/A0^3)*A1^3.
```

These follow by expanding `B/B0=(A/A0)^(3/2)` through order three in the
formal variable `z`; the constant term is one because
`B0^2=lambda*A0^3`. In particular,

```text
ord(B1)>=2m+1, ord(B2)>=m+1, ord(B3)>=2.
```
The first-row Jacobian identity gives

```text
G1 = G0*((m+1)/(2m))*A1/A0 + (eta/sigma)*G0,
```
so `ord(G1)>=2` (including `A1=0`).

## E2 forces a second zero of A2

Write `A2=c*x+O(x^2)`. In the exact row

```text
(w-2)A0'G2-p*A0*G2'
+(w-1)A1'G1-(p-1)A1*G1'
+w*A2'G0-(p-2)A2*G0' = 2*kappa*B1,
```
the coefficient of `x^(m+1)` receives a contribution only from the last
two terms. The `A0,G2` terms start at order `2m-1>=m+2`; the `A1,G1`
terms start at `m+2`; and the right side starts at `2m+1`. Thus

```text
0 = gamma*c*(w-(p-2)*(m+1)) = 4*gamma*c*(1-m^2).
```
As `m>=3`, `c=0`, proving `ord_a(A2)>=2`.

This also audits the proposed E4-at-the-root test. Its only possibly
nonzero left term is `(w-2)*A2'(a)*G2(a)`, while `B3(a)=0`; but E2 already
gives `A2'(a)=0`. Hence E4 at `s=a` is bookkeeping and supplies no
`G2(a)` branch split. This calculation does not determine whether `G2(a)`
vanishes.

## E2/E3 exclude `v=m+1` for m>=4

Suppose `v=m+1` and write

```text
A1=c1*x^(m+1)+O(x^(m+2)), c1!=0,
G1=g2*x^2+O(x^3), g2=gamma*(m+1)*c1/(2*m*alpha)!=0.
```
For `m>=4`, the `A0,G2` part of E2 starts at order `2m-1>m+2`, and the
right side starts at `2m+1>m+2`. Write `A2=c2*x^2+O(x^3)`, using
`ord(A2)>=2`. The coefficient of `x^(m+2)` in E2 is

```text
gamma*c2*(2*w-(p-2)*(m+1))
 + c1*g2*((w-1)*(m+1)-2*(p-1)) = 0.
```
Substitution of `p=4m,w=2m+2` yields

```text
c2 = (m-1)*c1*g2/(2*(m+1)*gamma)
   = (m-1)*c1^2/(4*m*alpha) != 0.
```
Now evaluate E3 at Taylor order `x^3`. For `m>=4`, all terms except the
`(A2,G1)` pair have order at least `m>=4` (the `(A0,G3)` pair starts at
`2m-1`), and the right side `2*kappa*B2` has order at least `m+1`. The
coefficient at `x^3` is therefore

```text
2*c2*g2*((w-1)-(p-2)) = 2*c2*g2*(3-2*m),
```
which is nonzero, a contradiction. Thus `v=m+1` is impossible for `m>=4`;
combined with the reviewed cut, `v>=m+2` or `A1=0` for every even `d>=8`.

For `m=3`, the `A0,G2` term can enter E2 at the same order `x^5` used to
determine `c2`, and the other E3 terms can enter at `x^3`. This packet
makes no claim about the surviving `d=6, v=4` case.

## First remaining gap and review handoff

The new consequences use only exact same-pair power and Jacobian rows; no
membership row was used, and no finite prefix is represented as a complete
array. The marked coordinate remains `s`. A fresh reviewer should audit the
Taylor coefficients in the E2 `x^(m+1),x^(m+2)` rows and E3 `x^3` row,
including the exceptional `m=3` boundary. The remaining question is whether
later rows or literal `H^P_j,H^Q_j` eliminate the `d=6,v=4` branch and the
`d>=8` branches with `v>=m+2` or `A1=0`; no full-array obstruction or
compatible nonzero-J array is established.
