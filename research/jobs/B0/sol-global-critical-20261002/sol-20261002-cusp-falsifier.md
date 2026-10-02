# Scoped obstruction to the separated multicusp falsifier

Status: exact scoped no-go; no single-critical-value multicusp control
constructed. Controller promotion and fresh independent review remain required
for any decisive use. This is about a single polynomial on smooth affine
`C^2`, not a Keller pair or a source adapter.

Frozen review input supplied with the task: base
`d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`, worktree-patch SHA256
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
This worker adds only this evidence file; the supplied digest does not claim
to hash the subsequently added file.

## 1. Exact family and complete affine critical locus

Work over `C`, variables `(x,y)`, with `beta != 0`, coprime integers
`1 < r < s`, and a squarefree polynomial `h(x)` of degree `n > 1`.
The symbol `n` counts cusps and does not denote a Keller sheet degree.
Set

```
U(x,y) = y^r - beta^r h(x)^s.
U_y = r y^(r-1).
U_x = -beta^r s h(x)^(s-1) h'(x).
```

Consequently the complete affine critical set consists of:

* `(a,0)` for every root `a` of `h`, with value `0`;
* `(c,0)` for every root `c` of `h'`, with value
  `-beta^r h(c)^s != 0`.

There are no other affine critical points. Squarefreeness gives
`gcd(h,h')=1`, and `deg h'=n-1>0` ensures the second set is nonempty.
Thus this entire family fails the required unique affine critical value.

At a root `a` of `h`, the exact analytic coordinates `u=h(x)`, `v=y`
give `U=v^r-beta^r u^s`. Each of the `n` zero-fibre singularities is
the requested identical unibranch cusp, with Milnor number
`(r-1)(s-1)` and conductor `(r-1)(s-1)`.

If `m_c=ord_c h'`, then
`h(x)^s-h(c)^s` has order `m_c+1` at `c`. Taking an analytic root
of its nonzero unit gives the exact germ

```
U-U(c,0) = v^r - u^(m_c+1)
```

after a nonzero rescaling of `u`. Its Milnor number is
`(r-1)m_c`, and it has `gcd(r,m_c+1)` analytic branches.
Different such points may share one nonzero critical value; that does not
remove the nonzero value.

## 2. The obstruction survives polynomial leading coefficients and shifts

Let

```
V(x,y) = a(x) (y-q(x))^r - b(x),
```

where `a,q,b` are polynomials, `r>1`, and `b` is nonconstant. At every
point `(c,q(c))` with `b'(c)=0`, both partial derivatives of `V` vanish
and the critical value is `-b(c)`. This holds even if `a(c)=0`.

If `b` has `k>1` distinct roots, write
`b=A product_i (x-a_i)^(e_i)` with `A!=0`. Then

```
b' = A product_i (x-a_i)^(e_i-1) R(x),
R(x) = sum_i e_i product_(j!=i) (x-a_j).
```

The polynomial `R` has degree `k-1` and
`R(a_i)=e_i product_(j!=i)(a_i-a_j) != 0`.
It therefore has a root `c` outside the zero set of `b`, yielding the
nonzero affine critical value `-b(c)`.

Hence every member of this larger shifted separated class with at least
two distinct roots of `b` has a nonzero affine critical value. Merely
varying the polynomial coefficient of the transverse power, or shifting
its centre, cannot repair the multicusp construction. The statement does
not cover arbitrary mixed polynomials or rational division constructions.

## 3. Honest infinity data for the constant-coefficient family

Return to `U=y^r-beta^r h^s`, and write `d=ns`,
`delta=gcd(r,d)=gcd(r,n)`. For every finite value `t`, each branch of
the normalization at infinity has the following convergent uniformizing
description, with parameter `z`:

```
x = z^(-r/delta),
y = z^(-d/delta) w(z,t),
w(z,t)^r = beta^r H(z)^s + t z^(dr/delta),
H(z) = z^(nr/delta) h(z^(-r/delta)).
```

Here `H(0)` is the leading coefficient of `h` and is nonzero. Each
choice of `w(0,t)^r=beta^r H(0)^s` gives a unique holomorphic solution
by the implicit function theorem, since `r w(0,t)^(r-1)!=0`.
The finite root-of-unity identifications of the ramified parameter join
these `r` choices into exactly `delta` ends. They are independent of
`t`, and the same construction works uniformly near any given finite
`t_0`.

This describes all ends: bounded `x` on a bounded-value fibre forces
bounded `y`. The local charts give simultaneous smooth normalization
near all infinity sections, with the sections transverse to the fibre
parameter. Restricting to punctured charts gives local trivializations
of the polynomial outside a compact set. Thus

```
B_infinity(U) = empty set.
lambda_t = 0 for every finite t.
B(U) = {0} union {-beta^r h(c)^s : h'(c)=0}.
```

In particular the extra values cannot be reassigned to infinity or
discarded by a fibrewise affine-singularity census.

For a generic `t`, the polynomial `beta^r h^s+t` has `d` simple roots.
The degree-`r` projection of its compact normalized curve to `P^1_x`
has `d` finite fully ramified points and `delta` points at infinity.
Riemann--Hurwitz gives

```
2g_generic = (r-1)(d-1) - (delta-1),
chi(F_generic) = 1 - (r-1)(d-1).
```

For `t=0`, its affine normalization is exactly

```
zeta^r = h(x),    y=beta zeta^s.
```

The inverse parameter is rational by Bezout for `r,s`; normalization
adds precisely the cusp parameters. The zero fibre is irreducible,
because the valuation of `h^s` at every root of `h` is `s`, coprime
to `r`. Its `n` cusps are unibranch, so normalization is a homeomorphism
on the affine curve. The same infinity count is `delta`, and therefore

```
2g_zero_normalization = (r-1)(n-1) - (delta-1),
chi(F_0) = 1 - (r-1)(n-1),
chi(F_0)-chi(F_generic) = n(r-1)(s-1).
```

The full affine Milnor total is

```
n(r-1)(s-1) + sum_(h'(c)=0) (r-1)m_c
 = (r-1)(ns-1),
```

because `sum m_c=n-1`. This independently matches
`1-chi(F_generic)` and the chart calculation's zero infinity defect.

## 4. Exact controls and remaining block

Positive one-cusp control: `h=x` has only the affine critical value
`0`, one `(r,s)` cusp, and no infinity bifurcation.

Negative multicusp control: `h=x^n-1`, `n>1`, has exactly the two
affine critical values

```
0, -beta^r (-1)^s.
```

There are `n` requested cusps over `0`, and one additional critical
point `(0,0)` of type `(r,n)` over the second value, with Milnor number
`(r-1)(n-1)`. Infinity remains regular at both values and everywhere
else. This control is exact for arbitrary `n>1`.

Deliberately mutated control: replacing the squarefree `h` by `x^n`
gives `y^r-beta^r x^(ns)` with only one affine critical point and value,
but does not give `n` cusps. It is one singular point, with
`gcd(r,n)` branches and changed local exponents. Thus dropping
squarefreeness evades the obstruction by destroying the required census.

The requested general falsifier remains unconstructed. The precise
established block is the forced nonzero critical value for every shifted
separated transverse-power construction with more than one distinct
zero of its constant term. Arbitrary mixed plane polynomials are not
excluded. No conclusion about actual Keller `P,Q` follows.

Local literature was checked first; no relevant matching primary source
was present. The proofs above use explicit differentiation, analytic
uniformization, and Riemann--Hurwitz; they do not rely on a searched
classification theorem or a finite computational cutoff.
