# Polynomial quadratic-transverse Calabi–Yau potentials are triangular and complete

9 September 2026. Independently reviewed theorem for a specified family, not unrestricted PCY2 or JC2. Input: JC2 commit `e018f9e53de7a129c73c0c983f6edb1b5443e191`, `research/bigger-picture-screen-20260909/METRIC.md`.

**Primary provenance.** [Pan–Zhang, arXiv:2504.17625v1, Sections 1–4](https://arxiv.org/html/2504.17625v1) supplies the quadratic-transverse ansatz and its coefficient equations. The polynomial argument and explicit normal form below are independently derived. The source's smooth entire discussion is not a general flatness theorem: its Theorem 4.2 forces a zero of `b_barw`, and its following paragraph retains the isolated-zero case. No stronger smooth classification or novelty claim is imported.

Independent Sol review checked the frozen proof at SHA-256
`f51671042ebe8b05d95cfe70a428ea9876bf599724d2ec176b294f9411c08974`.
Controller inspection also checked the primary source and exact scope.

## 1. Exact statement

Let `a,b,c,d∈C[w,bar w]`, with `a,d` real-valued, and let

```
φ(z,w)=a(w,bar w)|z|²+b(w,bar w)z²+bar b(w,bar w)bar z²
       +c(w,bar w)z+bar c(w,bar w)bar z+d(w,bar w).       (1)
```

Here a bar on a coefficient denotes its pointwise complex conjugate, including conjugation of its variables. Suppose the Levi matrix `g=(φ_{i,bar j})` is positive definite at every point of `C²` and `det g=δ` for a constant `δ>0`.

Then there exist a positive real constant `a0` and holomorphic polynomials `b0,p,q,k∈C[w]` such that

```
φ=|sqrt(a0) z+q(w)/sqrt(a0)|²+(δ/a0)|w|²
   +2 Re[b0(w)z²+p(w)z+k(w)].                           (2)
```

In particular the metric is flat and geodesically complete. A global polynomial developing map is

```
F(z,w)=(sqrt(a0) z+q(w)/sqrt(a0), sqrt(δ/a0) w),          (3)
```

with `det DF=sqrt(δ)`. No completeness, bounded-degree, convexity, sum-of-squares, or polynomial inverse premise is assumed.

## 2. The full coefficient equations

From (1),

```
g_11=a,
g_12=a_barw bar z+2b_barw z+c_barw,
g_22=a_wbarw |z|²+b_wbarw z²+(bar b)_wbarw bar z²
      +c_wbarw z+(bar c)_wbarw bar z+d_wbarw.
```

Positivity gives `a(w,bar w)>0` on the whole complex plane. Comparing the coefficients of `|z|²`, `z²`, `z`, and `1` in `a g_22−|g_12|²=δ` gives respectively

```
a a_wbarw−a_w a_barw=4 b_barw (bar b)_w,                (4)
a b_wbarw=2a_w b_barw,                                  (5)
a c_wbarw=a_w c_barw+2b_barw (bar c)_w,                 (6)
a d_wbarw=c_barw (bar c)_w+δ.                           (7)
```

The conjugate equations account for the other coefficients. In particular `(bar b)_w=overline{b_barw}` and `(bar c)_w=overline{c_barw}`. These are polynomial identities in the independent formal variables `w,bar w`: a polynomial vanishing for all complex `w` vanishes after the invertible real-linear substitution `w=x+iy`, `bar w=x−iy`.

## 3. Polynomiality excludes the nonflat coefficient

Equation (5) says

```
partial_w(b_barw/a²)=0.                                (8)
```

The kernel of `partial_w` in the rational-function field `C(w,bar w)` is `C(bar w)`, by the characteristic-zero one-variable rational-function derivative criterion over `C(bar w)`. Thus

```
b_barw/a²=H(bar w),      H∈C(bar w).                    (9)
```

The left side is smooth everywhere on the actual complex plane because `a>0`. If a reduced expression for `H` had a denominator root `bar w=η`, its numerator would be nonzero there, giving a pole at the actual point `w=bar η`. This is impossible. Hence `H∈C[bar w]`.

Suppose `H≠0`. Let `N=deg a` and `M=deg H`, with total degree in `w,bar w` for `a`. Substitution into (4) gives

```
a a_wbarw−a_w a_barw=4a⁴ H(bar w)overline{H(bar w)}.     (10)
```

If `N=0`, the left side is zero and the right side is nonzero. If `N≥1`, the left side has degree at most `2N−2`, whereas the nonzero right side has degree exactly `4N+2M`. The polynomial ring is a domain, so leading degrees in that product cannot cancel. Both cases contradict (10). Therefore `H=0`, `b_barw=0`, and `b=b0(w)` is holomorphic polynomial.

Equation (4) now gives `partial_w partial_barw log a=0`. Since `a>0`, `log a` is a globally smooth harmonic function. On the simply connected plane choose an entire holomorphic function `h` with `2 Re h=log a`. Then

```
|exp h|²=a≤C(1+|w|)^N.
```

Cauchy estimates make the entire function `exp h` a polynomial. It has no zero, so the fundamental theorem of algebra makes it constant. Thus `a=a0>0` is constant. No metric completeness or Liouville theorem with an unstated growth hypothesis enters this step.

## 4. Remaining coefficients and the inverse

With `a=a0` and `b_barw=0`, equation (6) gives `c_wbarw=0`. A harmonic complex polynomial is a sum of a holomorphic and an antiholomorphic polynomial, so write

```
c=p(w)+overline{q(w)}.
```

Equation (7) then reads

```
d_wbarw=(|q′(w)|²+δ)/a0.
```

Consequently `d−(|q|²+δ|w|²)/a0` is a real harmonic polynomial, hence `2 Re k(w)` for a holomorphic polynomial `k`. These identities give (2).

The final term in (2) is pluriharmonic. Therefore the metric is exactly the Euclidean pullback `g=F* g_Euc` for (3). At output `(Z,W)` the inverse is

```
w=sqrt(a0/δ) W,
z=Z/sqrt(a0)−q(sqrt(a0/δ)W)/a0.                        (11)
```

Substitution into (3) returns `(Z,W)`, and substitution of (3) into (11) returns `(z,w)`. This is a polynomial two-sided inverse for every degree of `q`. Hence `F` is a global isometry to Euclidean `C²`, which proves geodesic completeness and flatness.

## 5. Scope and first remaining obstruction

This closes the proposed nonflat search in the entire polynomial family (1), including all base degrees and all mixed coefficient polynomials. For example, an attempt to integrate a prescribed diagonal entry `g_11=1+|w|⁴` through this family cannot satisfy the remaining determinant equations: Section 3 forces that entry to be constant.

The unrestricted PCY2 hypothesis supplies no constant complex direction in which a potential, after subtracting a pluriharmonic polynomial, has degree at most two. No such reduction is proved here. Thus this result produces neither a nonflat polynomial metric nor a counterexample to PCY2 or JC2; it identifies an exact structural obstruction to this concrete construction family.
