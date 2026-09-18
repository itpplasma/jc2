# R27-A — trace/residue bridge and a finite trace detector

18 September 2026. **OPEN — controller derivation awaiting independent review.** Terminal verdict: **JC2 OPEN**.

This packet executes Step 1 of the R27-A lane. It proves the global residue identity on a compactified normalized fibre, makes the puncture contributions explicit, and adds one useful strengthening: for a generically finite non-finite map of geometric degree `N`, some coordinate-power trace among

```text
Tr(x^k), Tr(y^k), 1 <= k <= N,
```

must have a finite pole. Thus a hypothetical Keller counterexample cannot hide all finite escaping branches by cancellation in every trace. The common-power control `P=H^3,Q=H^5` is corrected below: it is not an oracle for the trace identity because it is non-dominant, so the field trace used here is not defined. It is instead a domain-of-applicability guard.

No claim about the RNS survivor beyond this bridge is made in this packet.

## 1. Algebraic setup

Let

```text
F=(P,Q): A^2 -> A^2,
A = C[P,Q] ~= C[c,d],
B = C[x,y],
K = Frac(A),
L = Frac(B).
```

Assume `F` is dominant and generically finite, of geometric degree

```text
N=[L:K].
```

For a Keller map this hypothesis is automatic: `J(P,Q)=kappa != 0` implies algebraic independence of `P,Q`, hence dominance and finite field degree.

For `f in B`, write

```text
Tr(f)=Tr_{L/K}(f) in K.
```

For generic `c`, let `C_c={P=c}` and let `X_c` be the disjoint union of the smooth projective normalizations of the irreducible components of the projective closure of `C_c`. The affine fibre embeds as an open subset of `X_c`; its complement is the finite puncture set `S_c`.

Because `F` is generically finite, for generic `(c,d)` the affine solutions of

```text
P=c, Q=d
```

are reduced and their number is `N`. Hence the field trace specializes to the ordinary sum over those points:

```text
Tr(f)(c,d) = sum_{p in F^{-1}(c,d)} f(p).          (1)
```

For a Keller map every finite point is automatically reduced because `dP wedge dQ` never vanishes.

## 2. Global trace/residue identity

On `X_c` consider the meromorphic differential

```text
omega_f(d) = f dQ/(Q-d).                         (2)
```

At an affine point `p` with `Q(p)=d`, genericity makes `Q-d` a local parameter up to a unit, so

```text
Res_p omega_f(d) = f(p).                         (3)
```

The residue theorem on each projective normalized component and then summation over the components gives

```text
0 = sum_{p in F^{-1}(c,d)} f(p)
    + sum_{gamma in S_c} Res_gamma omega_f(d).
```

Combining with `(1)` yields the exact identity

```text
boxed:
Tr(f)(c,d)
 = - sum_{gamma in S_c} Res_gamma( f dQ/(Q-d) ).  (4)
```

Partition the punctures into

```text
S_inf(c) = {gamma: Q -> infinity},
S_fin(c) = {gamma: Q -> b_gamma(c) in C}.
```

Then `(4)` is precisely

```text
boxed:
Tr(f)(c,d)
 = -sum_{gamma in S_inf(c)} Res_gamma(f dQ/(Q-d))
   -sum_{gamma in S_fin(c)} Res_gamma(f dQ/(Q-d)). (5)
```

This is the bridge stated in `PLAN.md`.

## 3. Exact local shape of the two puncture contributions

Let `t` be a uniformizer at a puncture and suppose `f` has pole order `A>=0` there.

### 3.1 `Q -> infinity`

If

```text
Q=t^(-e) u(t), e>=1, u(0)!=0,
```

then

```text
f dQ/(Q-d)
 = sum_{j>=0} d^j f dQ/Q^(j+1).                 (6)
```

The `j`-th term can contribute a residue only when `e j <= A`. Therefore

```text
boxed:
Res_gamma(f dQ/(Q-d)) is a polynomial in d
of degree <= floor(A/e).                        (7)
```

These punctures cannot create a finite pole in the target variable `d`.

### 3.2 `Q -> b_gamma(c)` finite

If

```text
Q-b = t^e u(t), e>=1, u(0)!=0,
```

then

```text
1/(Q-d)
 = -sum_{j>=0} (Q-b)^j /(d-b)^(j+1).           (8)
```

Hence

```text
Res_gamma(f dQ/(Q-d))
 = -sum_{j>=0} Res_gamma(f (Q-b)^j dQ)/(d-b)^(j+1). (9)
```

The `j`-th numerator can contribute only when `e(j+1)<=A`. Thus

```text
boxed:
Res_gamma(f dQ/(Q-d)) has a pole at d=b_gamma(c)
of order <= floor(A/e).                         (10)
```

In particular it vanishes identically when `A<e`.

Equations `(7)` and `(10)` are the precise coefficient-count interface needed by Step 2: for `f=x^k` or `y^k`, `A` scales linearly with `k`, while `e` is the local vanishing/pole order of `Q`.

## 4. Finite trace detector for non-properness

The trace bridge becomes genuinely useful only if one knows that some polynomial `f` must detect non-properness. There is a finite detector.

### Proposition

For a dominant generically finite polynomial map `F=(P,Q)` of degree `N`, the following are equivalent:

1. `B=C[x,y]` is finite over `A=C[P,Q]`;
2. `Tr(f) in A` for every `f in B`;
3. the `2N` traces

   ```text
   Tr(x^k), Tr(y^k), 1<=k<=N,
   ```

   all belong to `A`.

### Proof

`(1) => (2)`: if `B/A` is finite, every `f in B` is integral over `A`. Its field trace is integral over `A` and lies in `K=Frac(A)`. Since `A=C[c,d]` is integrally closed,

```text
Tr(f) in A.
```

`(2) => (3)` is immediate.

For `(3) => (1)`, consider multiplication by `x` on the `N`-dimensional `K`-vector space `L`. Its characteristic polynomial is

```text
chi_x(T)=T^N-e_1 T^(N-1)+...+(-1)^N e_N in K[T].
```

The power sums of its eigenvalues are exactly

```text
p_k=Tr(x^k), 1<=k<=N.
```

Newton's identities express every `e_j` as a polynomial over `Q` in `p_1,...,p_j`. Since the ground field has characteristic zero and the assumed `p_k` lie in `A`, all coefficients of `chi_x` lie in `A`. Cayley-Hamilton gives

```text
chi_x(x)=0,
```

so `x` is integral over `A`. The same argument with `y` shows that `y` is integral over `A`. But

```text
B=A[x,y],
```

hence `B` is finite over `A`. QED.

### Corollary: a counterexample must expose a trace pole

If a generically finite `F` is not finite, then for some

```text
z in {x,y}, 1<=k<=N,
```

we have

```text
Tr(z^k) notin C[P,Q].                           (11)
```

Away from the non-proper set `A_F`, `F` is finite, so every such trace is regular there. Therefore `(11)` has a finite divisor pole supported on `A_F`.

Fix a generic `c` meeting that component transversely. By `(7)`, the `Q->infinity` punctures contribute only a polynomial in `d`. Consequently the finite pole must come from the second sum in `(5)`:

```text
boxed:
for some z in {x,y}, 1<=k<=N,
the sum over Q->b_gamma(c) is non-polynomial and cannot cancel identically. (12)
```

This is stronger than merely writing the trace identity: it guarantees a detecting coordinate power with exponent bounded by the geometric degree.

For a Keller map, finite morphism would already be the proper case. Thus any hypothetical Keller counterexample must satisfy `(12)`.

## 5. Controls

The checker `check_trace_residue_bridge.py` uses a direct fibre oracle independent of the puncture-residue calculation.

### 5.1 Automorphism control

```text
P=x+y^3, Q=y.
```

On `P=c`, use `y=z`, so `x=c-z^3`, `Q=z`. There is one puncture, `z=infinity`, and

```text
Tr(x)=c-d^3=-Res_infinity((c-z^3) dz/(z-d)),
Tr(y)=d      =-Res_infinity(z dz/(z-d)).
```

No finite escape term occurs.

### 5.2 Non-Keller nonproper control

```text
P=xy, Q=x.
```

For `c!=0`, use `x=z`, `y=c/z`. The punctures are `z=0` with finite escape value `Q->0` and `z=infinity` with `Q->infinity`. For `f=y`,

```text
Tr(y)=c/d,
Res_(z=0)(c dz/(z(z-d)))=-c/d,
Res_infinity(...)=0.
```

Thus the entire target pole is exactly the finite-escape residue.

### 5.3 Common-power guard

```text
P=H^3, Q=H^5
```

satisfies

```text
Q^3-P^5=0,
```

so `P,Q` are algebraically dependent and `C(x,y)/C(P,Q)` is not a finite field extension. The trace in `(1)` is therefore not defined. This control does **not** have to satisfy `(5)`; rather it checks that no closer silently applies the trace bridge outside dominance/generic finiteness. Any later step that uses `kappa` must state where `J(P,Q)!=0` enters.

## 6. Interface with Chau's non-proper-set theorem

For a Keller map with

```text
deg P=K r, deg Q=K s, gcd(r,s)=1,
```

Chau's Theorem 1 states that every irreducible component of `A_F`, if nonempty, has a polynomial parametrization whose coordinate degrees are `(m r,m s)`, and Corollary 2 gives one point at infinity. Thus a generic vertical slice `P=c` sees the finite escape values `b_gamma(c)` as algebraic branches of those components.

The next R27-A calculation is now sharply specified:

1. choose the detector family `f=x^k` and `y^k`, `1<=k<=N`, rather than arbitrary `f`;
2. at an RNS split multiple-face cluster, compute `(A_gamma(z),e_gamma,b_gamma(c))` from the existing R17/R20 branch expansion;
3. form the finite sum `(9)` and compare its `c`-dependence with the `(m r,m s)` target parametrization;
4. seek an inequality between the number/order of forced principal-part coefficients and the genuinely free branch coefficients.

A negative outcome is also decisive: if all coefficients in `(9)` are functions only of the already-known R17 face/residue data, then R27-A collapses to `R17_RESIDUE_METHOD_BOUNDARY` and must be retired rather than expanded.

## 7. Scope

What is established here, pending independent review:

- the exact trace/residue identity `(5)` for dominant generically finite maps;
- exact polynomial/principal-part bounds `(7)` and `(10)`;
- the finite `2N` coordinate-power trace detector;
- the correction that the common-power control lies outside the trace bridge's hypotheses.

What is **not** established:

- a new restriction on the RNS survivor;
- a contradiction with Chau's degree ratio;
- finiteness/properness of a Keller map;
- a proof or counterexample to JC2.
