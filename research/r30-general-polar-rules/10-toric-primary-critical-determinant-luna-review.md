# R30 note 10 — Luna review of the sparse toric determinant candidate

19 September 2026. **INDEPENDENT-PASS, EXACT-COMPUTATION-SCOPED.** This
review freezes the candidate at base `9d98f08a77b6ecab663b18e78bf38c4a4ef6c6c6`
and candidate commit
`cfde3f5c683b313bf2e7f2ad5fe9fdf7f80314e6`. The reviewed files have SHA-256
digests

```text
09-toric-primary-critical-determinant.md
b56d3ba4aaafac5aa1b3dfd6e84dcbc036956e51a1c94260d6e02fdbc2492184

check_toric_primary_critical_determinant.py
5d8e22e2d86d7a89d7e1a467e689271b8951cee7a62f3de4e3227600007e1336
```

## Replay

The exact command

```text
python3 research/r30-general-polar-rules/check_toric_primary_critical_determinant.py
```

returned

```text
PASS R30 sparse toric primary/critical determinant theorem
case results (a,b,k,r,I_primary,N_crit): [(1, 1, 2, 2, 9, 5), (2, 1, 2, 2, 27, 9), (2, 1, 2, 3, 71, 13), (2, 1, 3, 2, 31, 13), (2, 2, 2, 2, 34, 10), (3, 1, 2, 2, 53, 13), (2, 9, 10, 2, 115, 49)]
scope: positive sparse seed and displayed normalized charts only
```

## Audit and verdict

**PASS at the stated scope; no candidate repair is required.** With
`L=a+b`, `U=X^a-s^L`, direct weighted differentiation gives

```text
F = a*r*X^(a-1)*U^(r-1) + s^(D-1)
G = r*U^(r-1)*((k+b)*X^a-k*s^L).
```

Reducing `F` modulo the monic `U` gives `s^(D-1)`, hence the first
resultant valuation is `a*(D-1)`. On every Puiseux root of the second factor
`J`, the two terms of `F` have orders
`L*(r-1)+L*(a-1)/a` and `D-1`; their difference is `r*k+b/a>0`.
Thus there is no hidden cancellation, and the product over the `a` roots
gives `L*(M-1)`. Resultant multiplicativity then yields exactly
`I_primary=M*(D-k-1)-b`. The leading coefficient of `F` is `M` and its
`X`-degree is `M-1`, so this displayed affine resultant has no `X=infinity`
root.

For the original sparse seed, the displayed derivative factors are correct.
`H=0` cannot be critical because `P_x=lambda`; `y=0` has `P_x=lambda`, and
`x=0,y!=0` has nonzero `P_y`, with `(0,0)` again having `P_x=lambda`.
Consequently all critical points are in the torus. The two binomials have
exponent matrix

```text
[[a,b], [a-1,k*r+b]],   determinant = a*k*r+b != 0.
```

For nonzero constants this torus monomial map has that many simple preimages;
the row operation used in the note is a torus operation and does not divide
by an affine coordinate. This verifies the stated affine critical count.

In the opposite chart, the factors of `Psi_y` have multiplicities
`kr-1`, `b*(r-1)`, and `b`, respectively, summing to `N-1`. The second
critical expression has order `M-1` on the first two groups. On the `W`
group its other term has order `a*N/b`, strictly larger than `M-1` because
`a,b,k>0`; hence the opposite resultant valuation is `(M-1)*(N-1)` with no
unannounced cancellation. The checker also verifies the conservation identity
and direct small binomial resultant counts.

The first remaining unsupported bridge is the one explicitly left open by the
candidate: a literal source-to-normal-form proof that every intended native
selected-infinity branch is represented by these two displayed charts,
including arbitrary coefficient-zero/Newton-polygon strata and any companion
branches. This is a scope boundary, not an error in the sparse calculation.
The note therefore does not prove a general native polar theorem, a Keller
claim, or JC2 closure. No dashboard or graph files were edited.
