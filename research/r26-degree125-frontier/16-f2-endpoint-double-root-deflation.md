# R26 — exact eight-depth endpoint deflation at every double root

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

Note 15 moved the surviving Family-F2 class from the exhausted zero-row staircase to the first nonzero Keller row. This note makes the first endpoint reduction. On the squarefree divisor `d` of the double roots of the quartic `r`, the first three `p` bands and the first five `q` bands vanish together with their first `w`-derivatives. Removing those bands therefore lowers the Keller endpoint from depth 36 to depth 28 **exactly at every double root**.

This is a genuine endpoint statement: the right-hand side remains the nonzero scalar `-kappa`. It is not a proof of impossibility, because the deflated tail still contains all later native bands.

## 1. Early raw divisibilities in the surviving `a=1` class

Retain

```text
r=d^2 tau,
P14=r^2 h,
P13=r s.
```

The literal raw toric coefficients satisfy

```text
p0=lambda_P (w r)^3,
p1=w^3 P14,
p2=w^3 P13.
```

Hence

```text
r^3 | p0,
r^2 | p1,
r   | p2.
```

The corrected K1--K4 formulas of note 01 give, after substituting `P14=r^2 h` and `P13=r s`,

```text
r^5 | q0,
r^4 | q1,
r^3 | q2,
r^2 | q3,
r   | q4.
```

Only these divisibilities are needed below; no far endpoint of a source band is imported.

Because `r=d^2 tau`, differentiation can remove at most one factor of `d`. Therefore for every root `alpha` of `d`,

```text
p_i(alpha)=p_i'(alpha)=0,   0<=i<3,
q_j(alpha)=q_j'(alpha)=0,   0<=j<5.
```

This is the key extra information supplied by the fact that the selected roots are **double** roots of `r`.

## 2. Deflated tail series

Define the literal tails

```text
pbar(t,w)=sum_{a>=0} p_(a+3)(w) t^a,
qbar(t,w)=sum_{b>=0} q_(b+5)(w) t^b.
```

Thus

```text
p = p0+p1 t+p2 t^2+t^3 pbar,
q = q0+q1 t+q2 t^2+q3 t^3+q4 t^4+t^5 qbar.
```

For the shifted weights `(12,20)` put

```text
Fbar
 = -12 pbar qbar_w +20 pbar_w qbar
   +t(pbar_t qbar_w-pbar_w qbar_t)
 = sum_{k>=0} Ebar_k(w)t^k.
```

Equivalently,

```text
Ebar_k
 = sum_{a+b=k} [
     (a-12) p_(a+3) q_(b+5)'
    +(20-b) p_(a+3)' q_(b+5)
   ].
```

## 3. Exact row deflation modulo the double-root divisor

The original row is

```text
E_(k+8)
 = sum_{i+j=k+8} [
     (i-15) p_i q_j'
    +(25-j) p_i' q_j
   ].
```

Every summand with `i<3` is divisible by `d`, because both `p_i` and `p_i'` are. Every summand with `j<5` is divisible by `d`, because both `q_j` and `q_j'` are. In every remaining summand write

```text
i=a+3,
j=b+5,
a+b=k.
```

Then

```text
i-15=a-12,
25-j=20-b.
```

Therefore, for every `k>=0`,

```text
boxed:
E_(k+8) == Ebar_k  (mod d).
```

This congruence is purely in the original polynomial coefficient ring; no division by `d`, `r`, or a local parameter is used.

## 4. The nonzero endpoint drops from 36 to 28

For a Keller pair,

```text
E_k=0       for k!=36,
E_36=-kappa.
```

Hence the deflated rows satisfy

```text
boxed:
Ebar_k == 0       (mod d),  k!=28,
Ebar_28 == -kappa (mod d).
```

Since `kappa` is a nonzero scalar and `d` is nonconstant, the endpoint class on the right is nonzero in `C[w]/(d)`.

Rootwise, for every double root `alpha` of `r`, this becomes the exact identity

```text
boxed:
Fbar(t,alpha)=-kappa t^28.
```

So the endpoint problem has been reduced by eight toric depths at every double root, from weights `(15,25)` / endpoint 36 to weights `(12,20)` / endpoint 28.

This is not a new Keller map in two variables: the displayed equality is a finite-root transverse identity. Its value is that it keeps the nonzero Keller scalar while discarding eight bands that provably cannot contribute at a double root.

## 5. Why this is stronger than `E_36 mod r` bookkeeping

A direct reduction of `E_36` modulo `r` mixes the useful endpoint with unnecessary early terms and their derivatives. The double-root divisor `d` is the correct first quotient because

```text
r=d^2 tau
```

makes both the early coefficients and their first derivatives vanish modulo `d`. The deflated system packages all rows simultaneously and retains the exact nonzero endpoint.

It also identifies the next obstruction sharply. A late coefficient can no longer be called a "free endpoint pivot" merely because it is invisible in the naive row modulo `d`: rows `E_33,E_34,E_35`, after division by their actual double-root orders, may already constrain its Hermite jet. Those divided Hermite constraints must be carried before any interpolation claim is made.

## 6. Next attack

The live task is now the **deflated depth-28 Hermite endpoint problem** at the roots of `d`.

1. Compute the first-value and first-derivative data of `pbar,qbar` forced by the already-established `a=1` Q17/Q16/Q15/Q13/Q12 packet.
2. Separate non-contact roots `h(alpha)!=0` from contact roots `h(alpha)=0`.
3. Carry the divided forms of original rows `E_33,E_34,E_35`; do not treat `q33` or another late band as free until those rows are quotiented by their true local powers.
4. Evaluate the exact deflated endpoint `Ebar_28(alpha)=-kappa` only after those Hermite constraints are imposed.
5. If a surviving late band has an unconstrained native one-jet, reconstruct an exact endpoint-compatible row-system control and close this local endpoint mechanism as interpolation-compatible. If not, the surviving scalar is the desired nonzero Keller obstruction.

The adjacent checker verifies the early `d`-divisibilities, their derivative divisibility, and the row-index/weight shift through endpoint depth 28.

JC2 remains **OPEN**.
