# Two cubic roots: fixed first jet has no polynomial J2 extension

25 September 2026. Exact narrowing for the fixed first-layer assignment at
`d=4,h=2,k=5,a=2,b=5`, retaining the original marked coordinate `s`. Allow
arbitrary polynomial `A2` and `G2`. The exact `J2` row has no polynomial `G2`,
so this first jet cannot extend, even before imposing `R2` or membership on
those second coefficients. This does not exclude another first-layer choice,
other parameters, or the profile uniformly.

Set `R=(s-2)^3(s-5)^3`, `A0=R^4`, `B0=R^10`, `G0=R^7`, and
`Q_A=floor(R^4/s^2)`. The frozen first correction is

```text
A1=8 Q_A,  B1=20 R^6 Q_A,
Z=-4 eta*(s-7/2)/(9(s-2)^2(s-5)^2),
G1=G0*Z+(7/4)R^3*A1,  kappa=-4 eta, eta!=0.
```
The exact `J1` formula gives the stated nonzero `kappa`. The correctly
indexed `J2` row is

```text
12 A0' G2 - 8 A0 G2'
 + 13 A1' G1 - 7 A1 G1'
 + 14 A2' G0 - 6 A2 G0' = 2 kappa B1.
```

Put `V=G2/R^6`. Since `A0=R^4`, its first two terms are exactly
`-8 R^10 V'`. Consequently a polynomial `G2` would require

```text
V' = (13 A1'G1 - 7 A1G1' + 14 A2'G0 - 6 A2G0' - 2 kappa B1)/(8 R^10).
```
At either marked ODE root `r=2,5`, `Q_A(r)` is nonzero (respectively
`3950000000000` and `1640000000000`). Thus `A1(r)!=0`. The term
`(7/4)R^3A1` is the leading local term of `G1`, of order 9; `G0 Z` has
order 19. It follows that `13 A1'G1-7 A1G1'` has order exactly 8 at both
roots. The other numerator terms cannot cancel it: for every polynomial
`A2`, `14 A2'G0-6 A2G0'` has order at least 20, and `B1` has order 18.
As `R^10` has order 30, the displayed right side has a pole of order 22.

But polynomial `G2` makes `V=G2/R^6` a rational function with poles of order
at most 18 at each root; its derivative can have poles of order at most 19.
This contradicts the required order-22 pole. Therefore no polynomial `G2`
solves this `J2` row for any polynomial `A2` for the frozen first jet. The
argument does not rely on a zero-J control, root translation, or truncation of
an infinite coefficient series: it is an exact local-order obstruction to a
necessary row of the finite same-array system.

**Scope boundary:** this is one first-layer assignment at one admissible
profile and marked pair of roots. A different `A1,G1` compatible with `R1/J1`
may avoid the obstruction. No uniform profile exclusion or full-system/source
claim is established.

## Provenance and review handoff

Base commit: `c8d7a6242c18bb60aed82d528b612e6ab1519f2f`. Inputs are the frozen
two-cubic first-row and R2 continuations plus the reviewed A2=0 membership
failure under this capsule. `verify_j2_obstruction.py` checks the exact J1
normalization and nonzero order-8 coefficients at both roots. Fresh independent
Luna review is required before any promotion.
