# Primitive canonical retained-prefix primary formula

19 September 2026. **AUTHOR-PROOF / EXACT-COMPUTATION-SCOPED.** Companion
checker: `check_primitive_retained_prefix_general.py`. This is a P-only local
statement. It does not supply a source/Keller bridge, a translated-prefix
theorem, or a JC2 conclusion. No PLAN or proof-graph edit is made.

## The literal kernel

Let `a,b,k` be positive, `r>=2`, and assume

```text
gcd(a,b)=1,  M=a*r,  N=(k+b)*r,  D=M+N.
```

Use the rectangle `0<=i<=M`, `0<=j<=N`, the sparse member

```text
P_*=y^(k*r)*(x^a*y^b-1)^r+x,
```

and write `P=P_*+Delta`. Define the exact canonical jet map

```text
T(R)(t,w)=R(t^b,t^(-a)+t^(a*(k-1))*w).
```

The canonical retained kernel `K` is the set of rectangle-supported `Delta`
whose coefficient of `t^e*w^h` vanishes for every `e<=b`. No condition is
imposed on translated-prefix charts. The theorem below uses only this
literal coefficient kernel and characteristic zero.

## Main formula

For every `Delta in K`, the degree-`D` homogenization

```text
Phi(X,sigma)=sigma^D*P(X/sigma,1/sigma)
```

has primary polar forms

```text
F=Phi_X,
G=D*Phi-sigma*Phi_sigma-X*Phi_X.
```

Their resultant is nonzero and satisfies

```text
ord_sigma Res_X(F,G) = M*(D-k-1)-b.                 (T)
```

With the displayed resultant convention, its first nonzero coefficient is

```text
(-1)^(M^2-1) * r^(M-1) * M^a * b^(a*(r-1)) * k^(a-1). (L)
```

The top rectangle coefficient stays one, so `deg_X(F)=M-1` and
`deg_X(G)=M` are automatic. Formula (T) is therefore a uniform primitive
canonical-kernel result, not merely a generic-sample observation.

## Kernel rows as moment conditions

For a fixed lattice weight `e=bi-aj`, all rectangle points on that line have
the form

```text
(i,j)=(i0+a*l,j0+b*l),
```

because `gcd(a,b)=1`. There are at most `r+1` such points since
`0<=i<=ar`. For a kernel vector with coefficients `c_l`, the row with index
`(e+akh,h)` says

```text
sum_l c_l*binomial(j0+b*l,h)=0,
```

whenever `e+akh<=b`. The left side is a degree-`h` polynomial moment in `l`.
The moments for `h=0,...,H` are equivalent to vanishing derivatives at one
of

```text
B_e(z)=sum_l c_l*z^l,
```

so

```text
B_e(z) is divisible by (z-1)^(H+1),
H=floor((b-e)/(a*k)).                              (1)
```

There is a small finite-line qualification in this shorthand. If a weight
line has `ell` lattice points, then its `j`-coordinates increase by `b`, so
`j_max >= ell-1`. If `H >= ell-1`, the rows `h=0,...,ell-1` form a full-rank
binomial Vandermonde matrix and kill that whole line. Thus every nonzero line
has `H < ell-1 <= j_max`; for such a line all rows through `H` genuinely occur,
and (1) is valid. In particular `e <= b-a*k*r` gives `H >= r >= ell-1`, so
those lines vanish. This handles nominal high moments whose binomial entries
would otherwise be absent on a short line.

In the weighted projective chart

```text
sigma=t^a,  X=t^(a+b)*U,  S=U^a-1,
```

the sparse part becomes

```text
Phi(t^a,t^(a+b)U)=t^L*(S^r+t^E*U+Delta_hat),
L=a*r*(a+b),  E=a*k*r+b.                            (2)
```

A `Delta` group of weight `e` contributes `t^(a*k*r+e)*S^m` times a regular
factor, where `m=H+1` for `e<=b`. If `e<=b-a*k*r`, then `H>=r`; the `r+1`
moment equations and the at-most-`r+1` line points kill that group entirely.
For every surviving group, `1<=m<=r` and

```text
(a*k*r+e)*r > E*(r-m).                               (3)
```

For `e>b`, its exponent is at least `E+1`. Thus every deformation point lies
strictly above the lower Newton edge joining `(m,n)=(r,0)` to `(0,E)` in the
`(S,t)` polygon. This is the finite weighted certificate that replaces a
genericity assertion.

## Critical resultant recurrence

Set

```text
f=S^r+t^E*U+Delta_hat,
g0=a*r*k*f-t*f_t+b*U*f_U.
```

Direct differentiation of `Phi(t^a,t^(a+b)U)` gives

```text
Phi_X=t^(L-a-b)*f_U,
G=t^L/a*g0.                                         (4)
```

At `t=0`, `f_U=a*r*U^(a-1)*S^(r-1)`. Its `M-1` roots split into an
`a-1`-root cluster at `U=0` and `a*(r-1)` roots over `S=0`.

The points certified by (3) give the following Newton recurrence. If a
critical branch over `S=0` has `lambda=ord_t(S)>0`, then `lambda<E/r` would
make the base term of `f_U` the unique lowest term: for every deformation
point `(m,n)`,

```text
n+(m-1)*lambda > (r-1)*lambda.
```

Hence `lambda>=E/r`. At such a branch, every deformation contribution to
`f` has order strictly greater than `E`, and the base term `S^r` cannot have
order `E` because equality would again leave the base derivative uncancelled.
Therefore

```text
f=t^E*U+O(t^(E+epsilon)),
g0=(a*r*k-E)t^E*U+O(t^(E+epsilon))
  =-b*t^E*U+O(t^(E+epsilon)).                        (5)
```

The `U=0` cluster sees `f(0,0)=(-1)^r`, so `g0` is a unit there. Consequently

```text
ord_t Res_U(f_U,g0)=a*(r-1)*E.                       (6)
```

This is a finite-local resultant recurrence: the `a*(r-1)` face critical
branches each contribute exactly `E`; the remaining `a-1` branches contribute
zero.

## Conversion to the projective resultant

The variable scaling `X=t^(a+b)U` and (4), with degrees `M-1` and `M`, give

```text
Res_X(F,G)(t^a)
 = a^(-(M-1)) * t^((a+b)*M*(M-1))
   * Res_U(f_U,g0).                                  (7)
```

The factor `a^(-(M-1))` is a nonzero unit. Using (6), dividing the `t`
valuation by `a`, and simplifying yields

```text
I = (a+b)*M*(M-1)/a + (r-1)*(a*k*r+b)
  = M*(D-k-1)-b.
```

The leading coefficient in (L) is the sparse initial resultant coefficient:
the deformation points are strictly above the critical Newton edge, so they
cannot alter it. Factoring the sparse polars gives the magnitude

```text
r^(M-1)*M^a*b^(a*(r-1))*k^(a-1),
```

and the displayed resultant convention contributes sign `(-1)^(M^2-1)`.

## Exact controls and boundary

The independent checker uses dense full-kernel members at fresh choices

```text
(1,1,1,2), (1,1,2,3), (2,1,2,5), (3,1,2,3), (1,2,2,3),
```

including the `k=1` boundary and the `a*k<=b` case. It verifies the moment/divisibility certificate,
the order in (T), and the coefficient in (L). It also recomputes the complete
symbolic six-parameter `(1,1,2,2)` cell. The earlier nonprimitive `(2,2,2,2)`
falsifier remains outside the theorem and shows why the gcd hypothesis is
essential.

The result is a canonical P-only theorem for the literal kernel. It does not
identify a source/Keller image, does not cover translated prefixes, does not
assert the opposite polar contribution, and does not make a JC2 claim.

Replay:

```text
python3 research/r30-general-polar-rules/check_primitive_retained_prefix_general.py
```
