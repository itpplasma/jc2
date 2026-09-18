# R24/R27 packet 09 — q=3 arbitrary-depth native shadow and the submersion pivot

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** Terminal verdict: **JC2 OPEN**. Companion checker: `check_q3_arbitrary_depth_shadow.py`.

This packet performs the missing logical specialization of packets 07-08 to the live `q=3` leakage problem. The conclusion is a route correction, not a Keller construction: **a fixed leaking source can shadow the literal native Keller equations to arbitrarily large terminal depth as the mate rectangle grows.** The source is nevertheless globally impossible for a Keller pair because it has affine critical points. Thus a bounded-depth terminal/native `q=3` closer that does not use the Keller-component submersion condition cannot be uniform in the mate degree.

## 1. Specialize the arbitrary-depth family to q=3

Put

```text
z=x^2 y,
H=y^2(z-1),
P=H^r+lambda x,
r>=2, lambda!=0.
```

This is the packet-07 family with `k=2`, hence

```text
(u,v)=(2,3),  Delta=4.
```

Let

```text
F(z)=z^2(z-1),
c_j=(-1)^j binom(3j+1,j),
M_j=4j+2,
s_j=j+1+r M_j=(4r+1)j+2r+1.
```

For `p,h` define

```text
T_j(p,h)
 = c_j/lambda^(M_j+1)
   sum_(ell=0)^M_j (-1)^ell binom(M_j,ell)
   p^(M_j-ell) h^(j+r ell+1)/(j+r ell+1),
```

and set

```text
Q_N=sum_(j=0)^N T_j(P,H).
```

Packet 07 proves by exact differentiation that

```text
J(P,Q_N)=F'(z) sum_(j=0)^N c_j F(z)^j.                 (1)
```

The coefficients `c_j` are the Taylor coefficients of the derivative of the local inverse of `F` at `z=1`. Therefore

```text
ord_(z=1)(J(P,Q_N)-1)=N+1,                            (2)
```

and the first coefficient is exactly `-c_(N+1)`.

## 2. This is literal native RNS data, not only a terminal control

The source `P` lies in the literal rectangle

```text
[0,2r] x [0,3r]
```

with northeast corner coming from `H^r`. Each monomial of `T_j(P,H)` lies in

```text
[0,2s_j] x [0,3s_j].                                  (3)
```

Indeed a term `P^(M_j-ell) H^(j+r ell+1)` has maximal source exponents

```text
2r(M_j-ell)+2(j+r ell+1)=2s_j,
3r(M_j-ell)+3(j+r ell+1)=3s_j.
```

The northeast coefficient of `T_j` is nonzero, and `s_j` is strictly increasing. Hence `Q_N` has literal mate rectangle

```text
[0,2s_N] x [0,3s_N]                                   (4)
```

with nonzero northeast coefficient and common leading face `H^s_N` up to a nonzero scalar.

Moreover

```text
s_N == N+1 (mod r),
gcd(r,s_N)=gcd(r,N+1).                                 (5)
```

There are therefore infinitely many `N` for which the face exponents are coprime; for example every `N` divisible by `r` gives `gcd(r,s_N)=1`.

## 3. The first leakage is exactly the live q=3 passport

Use the terminal chart

```text
x=t z,
y=t^-2 z^-1,
z=1+t^4 W.
```

Then

```text
H=W/(1+t^4 W)^2,
P=W^r/(1+t^4 W)^(2r)+lambda t(1+t^4 W).
```

Thus

```text
A(W)=W^r,
A_1(W)=lambda.
```

At `W=0`,

```text
g=gcd(A',B') has the packet-07 factor W^(r-1),
e=r-1,
ell=ord_0 h=0,
m=1.
```

Since `Delta=4`,

```text
q=(Delta-1)/m=3.                                      (6)
```

So this is not merely an arbitrary leakage control: it lies on the primary `q=3`, `ell=0` passport for every `r>=2`.

Multiplying (2) by the exact chart determinant gives the terminal statement

```text
J_(t,W)(P,Q_N)-t^2/z
 = -c_(N+1) W^(N+1) t^(4(N+2)-2)+higher order.        (7)
```

Consequently all terminal Keller rows below

```text
k=4N+6                                                (8)
```

are satisfied. The source `P` is fixed while `N`, the mate degree `s_N`, and the agreement depth tend to infinity.

This is the exact negative control demanded by the current `q=3` programme: no contradiction at a depth bounded only by the fixed source, `Delta`, `r`, the local leakage algebra, or any fixed finite collection of terminal rows can be a uniform closer. A valid last-row theorem may still depend on the actual finite mate degree `s`; this packet does **not** refute such a degree-dependent theorem.

## 4. Why the family is not a counterexample: the obstruction is global and P-only

The same fixed source fails the most basic Keller-component condition: it has affine critical points.

Write

```text
G(z)=2(z-1)+z=3z-2.
```

At a critical point away from `H=0`, `P_y=0` forces

```text
z=2/3.
```

Choose any nonzero `X` satisfying

```text
lambda X^(4r+1)=4r(-4/27)^r                           (9)
```

and put

```text
y=2/(3X^2).
```

Then direct differentiation gives

```text
P_x=P_y=0.                                            (10)
```

Equation (9) always has a complex solution. This is the `d=1,k=2` specialization of packet 08's exact critical algebra

```text
C[x,y]/(P_x,P_y)
 ~= C[z,X]/(3z-2, lambda X^(4r+1)-4r[z^2(z-1)]^r),   (11)
```

which is nonzero of dimension `4r+1`.

Thus every member of the shadow family is ruled out before asking for a mate. The important point is *where* it is ruled out: the obstruction sits at `3z-2=0`, disjoint from the face root `z=1` whose terminal equations can be shadowed to arbitrary depth.

## 5. Frontier correction

The current pure native-chain tactic must therefore be split into two claims.

1. A theorem whose obstruction depth is allowed to grow with the actual mate degree `s` remains logically possible. It must be genuinely last-row/native and survive the family above at every finite `N`.
2. A bounded-depth or finite-local-algebra `q=3` contradiction is closed as a uniform strategy. Arbitrarily deep literal native shadows already exist for one fixed source.

The higher-leverage next question is global and P-only:

> **Can a literal RNS source with a surviving `q=3`, `ell in {0,1}` leakage passport satisfy the Keller-component submersion condition `(P_x,P_y)=C[x,y]`?**

If no, `q=3` closes at every mate degree in one step. If yes, the required hostile control is a **critical-point-free q=3 leaking source**. Such a control should then be tested with R28's canonical generic-time differential

```text
eta_P=-dx/P_y=dy/P_x
```

and its vertical polar class, rather than by extending another finite terminal staircase.

This is a better discriminator than the current bounded-row search because the exact saturation family fails precisely in the missing global hypothesis.

## 6. Scope

Established here at **AUTHOR-PROOF** scope, using packet 07's already proved identity and an explicit support calculation:

- the `k=2` family is exactly `q=3`, `ell=0`;
- it has literal RNS source and mate rectangles with `s_N=(4r+1)N+2r+1`;
- infinitely many members have `gcd(r,s_N)=1`;
- one fixed source shadows the terminal Keller system through arbitrarily large depth as `s_N` grows;
- the same source has the explicit nonzero critical algebra (11).

The companion checker directly replays (1), rectangle membership, corner nonvanishing, (5), the terminal first leakage, and the critical-point equations in representative exact cases. It reports 39 assertions PASS.

Not established: a degree-dependent last-row theorem, exclusion of every `q=3` source, existence of a critical-point-free q=3 control, exactness/nonexactness of `eta_P` for an arbitrary q=3 survivor, a polynomial inverse, or a Keller counterexample.
