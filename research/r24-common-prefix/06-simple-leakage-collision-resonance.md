# R24/R27 packet 06 — simple-leakage collision resonance and Bezout budget

18 September 2026. **AUTHOR-PROOF.** Terminal verdict: **JC2 OPEN**. Companion checker: `check_simple_leakage_collision_resonance.py`.

This packet gives a uniform constraint on the first ramification-leakage order at a **simple** root of the terminal common derivative factor. It is not a new row identity. It combines the exact terminal Keller vanishing order with the birational normalization condition `C(A,B)=C(W)` and a global Bezout bound for the two divided-difference curves.

The result sharply explains why the packet-04 `(2,5)` degenerate-cusp control exists: it is the extremal `q=3` case. It also closes **all simple-root leakage** in the `(r,s)=(2,3)` terminal sector. Multiple roots of the terminal gcd and the immersed branch remain open.

## 1. Setting

Use the R24 terminal system

```text
P(t,W)=A(W)+sum_{j>=1} A_j(W)t^j,
Q(t,W)=B(W)+sum_{j>=1} B_j(W)t^j,
J_(t,W)(P,Q)=kappa t^(Delta-2)/z(t,W),
z(0,W)=alpha != 0,

deg A=r,  deg B=s,  C(A,B)=C(W).
```

Write

```text
g=gcd(A',B'),  A'=g a,  B'=g b,  gcd(a,b)=1.
```

Let `m` be the first leakage order after polynomially gauging rows `<m` to zero. Thus

```text
A_j=B_j=0  (1<=j<m),
A_m=a h,  B_m=b h,
g does not divide h.
```

Fix a **simple** root `omega` of `g` at which the leakage class is nonzero:

```text
g(omega)=0,  g'(omega)!=0,  h(omega)!=0.
```

Packet 03 gives, in the current even-`Delta` homogeneous branch,

```text
m <= (Delta-1)/2.                                      (1)
```

At least one of `a(omega),b(omega)` is nonzero. We first treat `a(omega)!=0`; the other case is symmetric after exchanging `P,Q`.

Put

```text
d=Delta-2.
```

## 2. The local fibre forces an exact collision order

Translate `omega=0` and `A(0)=0`. Since the zero of `g` is simple and `a(0)!=0`,

```text
A(W)=c W^2+O(W^3),      c!=0,
A_m(0)=a(0)h(0)!=0.                                  (2)
```

Because all lower rows have been killed,

```text
P(t,W)=c W^2+A_m(0)t^m+higher weighted terms,         (3)
```

for the weight `wt(W)=m`, `wt(t)=2`.

On a fibre `P=p`, wherever `P_t!=0`,

```text
(dQ/dW)|_(P=p)=J_(t,W)(P,Q)/P_t.                     (4)
```

Take the small fibre whose two `t=0` points are `W=epsilon` and the local conjugate `W=sigma(epsilon)`, where

```text
A(sigma(W))=A(W),   sigma(W)=-W+O(W^2).              (5)
```

To avoid fractional bookkeeping set

```text
epsilon=rho^m,  W=rho^m X,  t=rho^2 T.
```

The leading fibre equation from (3) is

```text
c X^2+A_m(0) T^m=c,                                  (6)
```

while (4) has leading scale

```text
rho^(2d-m+2) T^(d-m+1) dX.                           (7)
```

The coefficient of (7) integrated along an arc of (6) joining the two points `T=0, X=+1` and `T=0, X=-1` is nonzero. After rescaling constants it is a nonzero scalar multiple of

```text
integral_(-1)^1 (1-X^2)^((d-m+1)/m) dX,              (8)
```

with one continuous choice of the `m`th root. Condition (1) gives a nonnegative exponent, so (8) is a finite nonzero beta integral. Higher weighted terms have strictly larger `rho`-order.

Therefore

```text
ord_rho [ B(rho^m)-B(sigma(rho^m)) ] = 2d-m+2.       (9)
```

The left side is an analytic anti-invariant function of `W`. If

```text
N=ord_W [B(W)-B(sigma(W))],
```

then `N` is an odd positive integer and (9) gives

```text
m N=2d-m+2.
```

Using `d=Delta-2`,

```text
boxed:
    m | (Delta-1),
    q := (Delta-1)/m is an integer >=2,
    N=2q-1.                                          (10)
```

The divisibility is stronger than the naive condition `m | 2(Delta-1)`: oddness of the collision function removes the extra factor two.

If `a(omega)=0`, then `b(omega)!=0`. Use `Q` as the local fibre coordinate instead; the same argument gives (10) with the collision measured by `A(W)-A(sigma_B(W))`.

## 3. Birationality converts the collision order into a global budget

Define the divided differences

```text
S_A(X,Y)=(A(X)-A(Y))/(X-Y),
S_B(X,Y)=(B(X)-B(Y))/(X-Y).                           (11)
```

They have total degrees `r-1` and `s-1`. The field equality

```text
C(A,B)=C(W)                                           (12)
```

implies

```text
gcd(S_A,S_B)=1.                                      (13)
```

Indeed, a common irreducible component would give a one-dimensional family of distinct generic points `X!=Y` with the same pair `(A,B)`, contradicting generic injectivity of the normalization map. The diagonal is not a component of either divided difference.

In the case `a(omega)!=0`, `S_A=0` is smooth at `(omega,omega)` because `A''(omega)!=0`; its non-diagonal local branch is exactly `Y=sigma(X)`. Restricting `S_B` to that branch divides the collision difference by `X-sigma(X)`, so the local intersection multiplicity is

```text
I_(omega,omega)(S_A,S_B)=N-1=2(q-1).                 (14)
```

The symmetric argument applies when `b(omega)!=0`. Bezout now gives the uniform necessary condition

```text
boxed:
    2(q-1) <= (r-1)(s-1),
    q=(Delta-1)/m.                                   (15)
```

Equivalently,

```text
boxed:
    2(Delta-1) <= m [ (r-1)(s-1)+2 ].                (16)
```

This is a genuine finite collision budget, not a truncation of the terminal row system.

## 4. Strongest even-Delta sector

In the current strongest R24 sector, `Delta` is even. Hence `Delta-1` is odd. Combining (1), (10) and (15):

```text
q=(Delta-1)/m is odd,
3 <= q <= floor((r-1)(s-1)/2)+1,                    (17)
```

and `m=(Delta-1)/q`.

Thus a simple-root first leakage can occur only on a short arithmetic list of collision quotients `q`, depending only on `(r,s)`.

Important small ratios are now:

```text
(r,s)=(2,3):  no q at all; simple-root leakage impossible.
(r,s)=(2,5):  q=3 only.
(r,s)=(2,7):  q=3 only.
(r,s)=(3,4):  q=3 only.
(r,s)=(2,9):  q in {3,5}.
(r,s)=(3,5):  q in {3,5}.
```

Consequently, in the `(2,3)` sector every surviving first leakage must be supported on a **multiple** root of the terminal common derivative factor. If that factor is squarefree, there is no leakage at any row; packet 02 then reaches the immersed endpoint `g=1`.

For `(2,5)`, the packet-04 control is not an accidental small example: its `Delta=4,m=1` has

```text
q=(Delta-1)/m=3,
```

which is the unique simple-root leakage resonance allowed by (17).

## 5. Sharp terminal controls

The bound cannot be improved from terminal geometry alone. For arbitrary integers

```text
m>=1, q>=2,
```

set

```text
P=W^2+t^m,
Q=(1/m) integral_0^W (P-X^2)^(q-1) dX.              (18)
```

After substituting `P=W^2+t^m`, equation (18) is a polynomial in `(t,W)`. Direct differentiation gives

```text
J_(t,W)(P,Q)=t^(m q-1).                              (19)
```

Thus `Delta=m q+1`, the first transverse row is exactly order `m`, and `W=0` carries simple leakage. At `t=0`,

```text
A=W^2,
B=const * W^(2q-1),
C(A,B)=C(W).
```

The two divided-difference curves meet at the origin with multiplicity

```text
2q-2=(r-1)(s-1),                                    (20)
```

so (15) is sharp for every `q`. The packet-04 leading pair `A=W^2, B=W^5+W^4` has the same `q=3` intersection multiplicity four.

These are terminal controls, not original-plane Keller counterexamples. They show exactly where native RNS support must enter next.

## 6. Strategic consequence

The current primary problem should not attack an arbitrary leakage index `m` uniformly from scratch. At a simple terminal ramification root it first reduces to the finite quotient list (17).

The highest-value native continuation is therefore:

1. attack the **q=3** resonance as a family, with `m=(Delta-1)/3`, preserving the literal RNS lattice grading;
2. derive the congruence chain carrying that leakage class and prove a missing-incoming-mode / one-step-resonance obstruction, or construct a genuine indefinitely compatible q=3 native family;
3. then treat `q=5` if needed;
4. keep multiple roots of `g` as a separate higher-ramification branch rather than mixing them with the simple-root calculation.

This is a strict reduction of the unrestricted simple-root leakage search. In particular `(2,3)` no longer needs any simple-root native-chain computation.

## 7. Scope

Established here at AUTHOR-PROOF scope: the local collision-order formula (10), coprimality/Bezout budget (15), the even-`Delta` quotient filter (17), and the sharp terminal family (18)-(20).

Not established: exclusion of the q=3 native RNS resonance, treatment of multiple roots of the terminal gcd, exclusion of the immersed-node branch, a polynomial inverse, or a Keller counterexample.
