# Gwozdziewicz one-line consumer for the simple-root delta-one profile

**Disposition: exact exclusion of the nonresonant root-fibre branch; resonant branch remains open.** This is a theorem-consumer adapter, not a proof of the full simple-root profile.

## Fixed source and theorem

Use the unchanged selected carrier from the simple-root packet:

```text
S = C[s,t],  T = C[u,c],  u=1/s,  c=s^3*t+s,
I = S intersect T,  P,Q in I,  J_(s,t)(P,Q)=kappa in C*.
```

Thus `X=Spec(S)` is the actual affine source plane and the coordinates `s,t` are its source coordinates. The local PDF `literature/gwozdziewicz-1993-injectivity-one-line-v1.pdf` states Theorem 1.1: over an algebraically closed field of characteristic zero, a polynomial map from the affine plane with nonzero constant Jacobian that is injective on one actual source affine line is a polynomial automorphism. The paper’s proof uses Abhyankar–Moh straightening and its Lemma 2.3. This matches `GWOZDZIEWICZ93-INJECTIVE-LINE` in `docs/literature-statements.yaml`.

If this theorem makes `(P,Q)` an automorphism, then `S=C[P,Q]`. Since `P,Q in I subset T`, this would imply `s in T=C[u,c]`, contrary to the selected chart embedding (`s=1/u` has a pole at `u=0`). This is the same literal-chart consumer used in the reviewed one-bottom-zero application. The line theorem itself is applied before that consumer.

## Nonresonant branch closes

Let `L_a=V(s-a) subset Spec(S)`. This is an actual affine source line, parameterized by `t`; it is not a chart-boundary divisor. The simple-root packet proves that neither output vanishes identically on this fibre and defines finite positive `r_A=ord_z A(a,z)`, `r_B=ord_z B(a,z)`. If `k*r_A != h*r_B`, its exact Wronskian calculation gives

```text
deg_t P(a,t)=p-r_A,  deg_t Q(a,t)=q-r_B,
(p-r_A)+(q-r_B)=1.
```

Both degrees are nonnegative integers, hence one is 1 and the other 0. The degree-one restriction has nonzero slope. Therefore

```text
t |-> (P(a,t),Q(a,t))
```
is injective. Gwozdziewicz Theorem 1.1 makes the unchanged `(P,Q)` an automorphism, contradicting `S=C[P,Q] subset T` and `s notin T`. This excludes exactly the nonresonant alternative of the reviewed simple-root profile under its stated selected-carrier and actual-source hypotheses.

## Resonant branch is not closed by this consumer

In the resonant case `k*r_A=h*r_B`, the packet gives `r_A=h*n`, `r_B=k*n`, `1<=n<=d-1`. Put `N=d-n`. Then

```text
deg_t P(a,t)=h*N >= h,
deg_t Q(a,t)=k*N >= k.
```

The one-line theorem still applies if one proves that this polynomial parametrization is injective, but these degrees and `gcd(h,k)=1` alone do not do so. For example, for any integers `H,K>=2`, the degree-matched line polynomials

```text
f(t)=(t^2-1)*t^(H-2),
g(t)=(t^2-1)*t^(K-2)
```
have degrees `H,K` and collide at `t=1,-1`. Taking `H=h*N`, `K=k*N` demonstrates the precise failure of a degree-only injectivity inference. This is only a line-level collision control; it is not asserted to satisfy the restricted power identity, the full `R_n/E_n` arrays, or literal membership.

The other obvious source line `V(t)` is genuinely an affine line too, but the simple-root packet gives no injectivity for its restriction. The exact constant-Jacobian coefficient at `t=0` is only

```text
a_0'(s)*b_1(s) - a_1(s)*b_0'(s) = kappa.
```
This row alone permits a noninjective line restriction. For instance, set

```text
a_0=s^2-1, b_0=s^3-s, a_1=kappa, b_1=3*kappa*s/2.
```
Then `a_0'(s)b_1(s)-a_1(s)b_0'(s)=kappa`, while `(a_0,b_0)` sends both `s=1` and `s=-1` to `(0,0)`. This is an `E_0`-only control, not a full Keller pair and not claimed to satisfy the high-degree profile or all `H_j` rows.

## Exact remaining test

A valid continuation must use the same resonant pair and prove that its restriction to `V(s-a)` or `V(t)` is injective from more than the degree data / `E_0` row, or else derive a distinct contradiction from the complete same-pair `R_n`, `E_n`, and `H_j` system. No such derivation is supplied here. In particular, this packet does not close the resonant profile, the full delta-one branch, W16, or JC2.

## Sources and provenance

- Simple-root full-array narrowing: `research/jobs/W16/delta-one-survivor-lifts/simple-root/result.md`.
- Primary source: Gwozdziewicz, *Injectivity on one line*, arXiv:alg-geom/9305008v1, Theorem 1.1 and proof, pp. 1–2; local copy `literature/gwozdziewicz-1993-injectivity-one-line-v1.pdf`.
- Project statement: `docs/literature-statements.yaml`, `GWOZDZIEWICZ93-INJECTIVE-LINE`.
