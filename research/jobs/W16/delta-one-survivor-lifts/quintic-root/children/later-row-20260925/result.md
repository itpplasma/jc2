# Extra first-correction divisibility from polynomiality of G1

25 September 2026. **Exact narrowing; no full-array verdict.** This child
extracts a consequence of the forced quintic correction that is distinct from
the reviewed `R1`, `R2`, `E2`, and first-row membership checks. It concerns
polynomiality of the same coefficient `G1` and is then compared with `R1`.

## Scope and inputs

Use only the selected carrier and branch frozen by the parent capsule: even
`d>=6`, coprime `h,k>=2`, `p=dh`, `q=dk`, `L=hk-h-k`, `w=dL+2`, and
`x=s-a`. The imported leading coefficients and forced correction are

```text
A0=alpha*x^(5p/2), G0=c0*x^(5w/2),
Z=G1/G0-(w/p)*A1/A0=-eta/(3*sigma*x^4),
alpha*c0*eta*sigma != 0.
```

All coefficients, including `A1,G1`, are polynomials in `s`, hence in `x`.
The unchanged full `R/J/H` arrays and low-`t` endpoint equations remain in
force; this argument neither drops nor solves them.

## Consequence

Solving the displayed identity for `G1` gives the exact polynomial identity

```text
G1 = (w*c0/(p*alpha))*x^(5(w-p)/2)*A1
     - (c0*eta/(3*sigma))*x^(5w/2-4).
```

The second exponent is a nonnegative integer: `w=dL+2>=8` and `d` is even.
If `w<p`, the first exponent is a negative integer, while the second summand
is already polynomial. Since `G1` is polynomial and its first scalar is
nonzero, necessarily

```text
x^(5(p-w)/2) divides A1.                    (V)
```

There is no cancellation loophole: subtracting the polynomial second summand
from `G1` leaves the first summand polynomial.

The asymmetric condition `w<p` has a simple exact classification in the
source-filtered range. Since `d>=6`,

```text
w<p  iff  d(L-h)+2<0  iff  L<h
     iff  (h-1)k<2h.
```
For coprime `h,k>=2`, this occurs exactly when `k=2` and `h` is odd, or
when `(h,k)=(2,3)`. The divisibility exponent specializes to

```text
k=2, h odd:   5(p-w)/2 = 5(d-1),
(h,k)=(2,3):  5(p-w)/2 = 5(d-2)/2.
```

Comparing with the reviewed `R1` identity,
`B1=(k*beta/(h*alpha))*x^(5d(k-h)/2)*A1`, gives a genuinely additional
restriction from (V) at least for `(h,k)=(2,3)` and `(3,2)`: `R1` forces no
`x`-divisibility for `A1` in the former and only `x^(5d/2)` in the latter,
whereas (V) gives `x^(5(d-2)/2)` and `x^(5(d-1))`, respectively. For odd
`h>=5,k=2`, the `R1` divisibility is already at least as strong as (V), so
this child adds no new restriction there.

## Boundary

This is a coefficient-polynomiality narrowing, not an exclusion. The stated
orders fit within the existing top-row degree bounds for these pairs, so the
argument alone cannot contradict literal membership. It says nothing about
whether a polynomial `A1` satisfying (V) extends through `R2`, the later
power/Jacobian rows, all `H^P_j,H^Q_j`, or the lowest-`t` endpoint equations.
In particular it gives no inference from `J=0` and no solution or obstruction
for a full pair with `kappa!=0`. No root-order audit is repeated.

## Reproducibility

The proof is the displayed factorization and integer case split; it uses no
numerical search, approximation, or external source. Frozen source and review
hashes and the result hash are in the adjacent `freeze.json`.
