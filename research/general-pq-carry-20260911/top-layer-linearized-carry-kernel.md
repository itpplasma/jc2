# Universal top-layer linearized carry kernel

## Frontier packet

The terminal JC2 target remains the original unrestricted plane problem. This
note addresses only the first G0 layer: the simultaneous first variation of
the complete `D`-adic pre-scalar rows when `D` and every digit are allowed to
move. It is a symbolic family theorem, not a producer or a JC2 proof.

## Theorem

Let `p,beta>=2`, let `D_0` be monic of degree `beta`, and write

```text
A_0 = D_0^p + sum_(h=0)^(p-2) C_(0,h) D_0^h,
S = sum_(r in I) a_r A^(r/p),
```

for finite Magnus support `I` and fixed coefficients. Let

```text
Phi=(R_1,...,R_(p-1))
```

be the canonical negative-tail blocks, and suppose `Phi(u_0)=0` at the
coefficient state `u_0=(D_0,C_(0,h))`. For a first variation

```text
v=(dot D,dot C_0,...,dot C_(p-2)),
```

the associated first source layer is

```text
gr Phi(v) = pi_(1,...,p-1)( M_(A_0) dot A ),              (1)
```

where `pi_(1,...,p-1)` extracts the canonical `D_0^(-1),...,
D_0^(-(p-1))` blocks and

```text
M_(A_0) = sum_(r in I) a_r*(r/p)*A_0^(r/p-1),

dot A = (p D_0^(p-1)
          + sum_(h=1)^(p-2) h C_(0,h)D_0^(h-1))*dot D
        + sum_(h=0)^(p-2) D_0^h dot C_h.                 (2)
```

In the complete D-adic Laurent field, the explicit retained expansion is

```text
M_(A_0) = sum_(r in I) a_r*(r/p)
           sum_nu binom(r/p-1,|nu|) multinomial(|nu|;nu)
           prod_h C_(0,h)^(nu_h)
           D_0^(r-p-sum_h (p-h)nu_h).                   (3)
```

Here `nu` ranges over `N^(p-1)` and terms with zero binomial coefficient are
retained as zero strata, not divided out.

## Proof and exact kernel

The chain rule gives `dot S=M_(A_0)dot A`. Since the base state has
`R_1=...=R_(p-1)=0`, its negative tail begins in block `p`. Differentiating
any term `R_kD_0^(-k)` with `k>=p` can only change its numerator in block `k`
or move a `D_0`-variation to block `k+1`; it cannot enter blocks below `p`.
Therefore the first `p-1` blocks of `dot S` are exactly the first variation
of the canonical rows, proving (1). This argument retains all later tails.

Equivalently, with

```text
H_(>=p) = C[t] + product_(k>=p) C[t]_<beta D_0^(-k),
```

the complete top-layer kernel is

```text
ker(gr Phi) = { v : M_(A_0)dot A belongs to H_(>=p) }.   (4)
```

The first scalar carrier variation is the next-block functional

```text
kappa(v)=pi_p(M_(A_0)dot A).                             (5)
```

Thus the universal G0 producer question at this layer is precisely

```text
kappa(ker(gr Phi)) = 0,                                 (6)
```

or an endpoint/descent theorem excluding every kernel vector with
`kappa(v)!=0`. Moving `D` supplies no independent first-layer operator; it
enters only through `dot A`.

## Source-character limitation

Under `(z,t)->(zeta*z,zeta^alpha*t)` with `zeta^beta=1`, the operator preserves
the cyclic source-character decomposition. If a term `f(z)t^a` has total
character `ell`, then

```text
f(z)=z^e f_0(z^beta),   e == ell-alpha*a (mod beta).     (7)
```

In particular an invariant `t`-carrier has
`sigma(z)=z^(beta-alpha)f_0(z^beta)`. This fixes only a congruence, not the
`x=z^beta`-adic order of `f_0`. The infinite `beta=2`, `q=2p-1`,
`C_0=c(z)t`, `D=t^2` control has zero first `p-1` rows and a nonzero scalar
carrier proportional to `c(z)^3t`; taking `c(z)=z` preserves the same source
character while changing the source order. Hence source-character grading
alone cannot prove (6).

## Boundary

Equation (6) is still missing. It must be supplied by an additional
well-founded `x`-adic/Newton filtration, both endpoint constraints, affine
pole control, or original-plane descent. The statement does not cover the
nonlinear recursion after a kernel direction, and it does not identify a
formal coefficient-field state with an actual Keller pair.
