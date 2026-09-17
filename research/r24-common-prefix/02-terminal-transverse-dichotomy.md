# R24 terminal transverse jet and ramification dichotomy

17 September 2026. Base: `0c7d696850953145592478ba3fffdc44460a294f`. Terminal verdict: **OPEN**. New statements below are **AUTHOR-PROOF** unless explicitly inherited from the reviewed R24 inputs.

## 1. Setup at the first parameter scale

Work in the strongest surviving R24 sector: primitive signed normal `(1,2)`, `mu=1`, maximal-span squarefree face, even `u`, and one simple nonzero face root `alpha`. The R24 globalization supplies the common prefix and an actual original-ring polynomial approximate root through the required pre-parameter orders. At the first scale where the fibre parameter can split the degree-`r` cluster set

```math
z=z_*(t)+t^\delta W,\qquad \delta=2v-u\ge3.
```

Write the resulting polynomial-in-`W` jet expansions

```math
P(t,W)=A(W)+\sum_{n\ge1}A_n(W)t^n,
\qquad
Q(t,W)=B(W)+\sum_{n\ge1}B_n(W)t^n.
```

The reviewed terminal normalization gives

```math
\deg A=r,\qquad \deg B=s,\qquad \mathbf C(A,B)=\mathbf C(W).
```

Because

```math
\det \frac{\partial(x,y)}{\partial(t,W)}=\frac{t^{\delta-2}}{z},
```

the Keller equation is

```math
J_{t,W}(P,Q)=\frac{\kappa}{z(t,W)}t^{\delta-2}.
```

Since `z(0,W)=alpha`, its first nonzero coefficient is the nonzero constant `kappa/alpha`.

## 2. Exact transverse coefficient recurrence

Put `A_0=A`, `B_0=B`. Direct multiplication gives the coefficient of `t^k` in the transformed Jacobian:

```math
D_k(W)=\sum_{i+j=k+1} i\big(A_i B_j'-B_i A_j'\big).
```

Therefore

```math
D_k=0\quad(0\le k<\delta-2),
\qquad
D_{\delta-2}=\frac{\kappa}{\alpha}.                 \tag{T}
```

This is the literal finite terminal system. No tangent quotient, gcd assumption, or source-coordinate change has been used.

## 3. The first lower row exposes the precise ramification defect

Let

```math
g=\gcd(A',B'),\qquad A'=ga,\qquad B'=gb,
\qquad \gcd(a,b)=1.
```

The first equation `D_0=0` is

```math
A_1B'-B_1A'=0.
```

Hence unique factorization in `C[W]` gives a polynomial `h_1(W)` with

```math
A_1=a h_1,\qquad B_1=b h_1.                         \tag{1}
```

This is stronger and more precise than saying that the first correction is tangent. It is tangent to the **primitive derivative direction** `(a,b)`, not necessarily to the actual derivative `(A',B')=g(a,b)`.

A polynomial reparametrization

```math
W=\widetilde W+c_1(\widetilde W)t+O(t^2)
```

kills `(A_1,B_1)` exactly iff

```math
g\mid h_1,
```

in which case one may take `c_1=-h_1/g`. If `g` does not divide `h_1`, the correction cannot be removed by a polynomial tangent reparametrization. This is the first **ramification leakage**.

Thus the previously vague warning about dividing by `gcd(A',B')` has an exact algebraic form.

## 4. Inductive normal form and the dichotomy

Suppose polynomial tangent reparametrizations have killed rows `1,...,m-1`, where `1\le m\le\delta-2`. Then the coefficient `D_{m-1}=0` reduces to

```math
m\big(A_mB'-B_mA'\big)=0.
```

Exactly as above there is a polynomial `h_m` such that

```math
A_m=a h_m,\qquad B_m=b h_m.                         \tag{2}
```

The row can be removed by a polynomial reparametrization at order `t^m` iff `g|h_m`.

Consequently exactly one of the following occurs before the Keller endpoint.

### Branch L — ramification leakage

For a first `m\le\delta-2`,

```math
A_m=a h_m,\quad B_m=b h_m,\quad g\nmid h_m.
```

This is a genuine, finite, lower-order obstruction to tangent normalization. It can occur only when `g` is nonconstant, i.e. when the terminal polynomial normalization has a common critical point. The next positive-proof task in this branch is therefore sharply defined: use native RNS support, the global polynomial approximate root, and/or the scalar-Faber restrictions to prove `g|h_m` for every pre-endpoint row. A counterexample search should instead try to realize a leakage row while preserving the full original-plane polynomial Keller equations.

### Branch I — all lower rows are polynomially tangent

If `g|h_m` for every `m\le\delta-2`, kill all rows through `delta-2` successively. In the normalized jet, equation `(T)` becomes

```math
(\delta-1)\big(A_{\delta-1}B'-B_{\delta-1}A'\big)
   =\frac{\kappa}{\alpha}.                          \tag{3}
```

The left side is divisible by `g`. Since the right side is a nonzero constant,

```math
\boxed{g=1.}
```

Thus the terminal normalization is immersed, and `(3)` is the exact polynomial Bezout relation

```math
\boxed{
A_{\delta-1}B'-B_{\delta-1}A'
 =\frac{\kappa}{(\delta-1)\alpha}.
}                                                    \tag{4}
```

Once `g=1`, the lower tangent quotient is retrospectively harmless: every relation of the form `A_mB'-B_mA'=0` has a polynomial tangent scalar.

## 5. What this proves and what it does not

The terminal problem is now split into two algebraically disjoint mechanisms.

1. **Leakage:** a nonconstant common derivative factor `g` survives because some primitive-tangent scalar `h_m` is not divisible by `g` before order `delta-1`.
2. **Immersed endpoint:** all leakage is absent, forcing `g=1` and the constant Bezout identity `(4)`.

The second branch excludes cusp-type ramification but does **not** exclude an immersed self-intersecting normalization. For example, coprime derivatives are compatible with polynomial parametrizations having nodal collisions. Hence `(4)` alone is not terminal JC2 closure.

The important gain is that the next consumer no longer has to attack arbitrary terminal jets. It must do one of only two things:

- prove native support forces `g|h_m` at every lower row and then combine the immersed Bezout endpoint with a node/self-intersection exclusion; or
- construct an exact original polynomial Keller survivor realizing a leakage row.

## 6. Highest-value immediate continuation

The best next calculation is the **first-leakage divisibility theorem**.

Work with the R24 global approximate root `H_+` and pull the first nonzero lower terminal correction back to the native rectangle. At a zero `omega` of `g`, equation `(2)` says the correction points in the primitive direction `(a(omega),b(omega))`. Prove that original-plane polynomiality plus the R24 support interval makes the scalar `h_m` vanish to at least `ord_omega(g)`; equivalently `g|h_m`.

This is preferable to another unconstrained row march: failure produces an explicit local algebraic template for a counterexample, while success removes all ramified terminal normalizations and leaves only the sharply isolated immersed-node problem.

No claim is made here that the leakage divisibility theorem is already proved. The terminal verdict remains **OPEN**.