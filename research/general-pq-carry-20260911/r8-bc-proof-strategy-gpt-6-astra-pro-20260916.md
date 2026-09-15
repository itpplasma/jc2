# R8-4 proof strategy and fallback ladder

**Status:** AUTHOR STRATEGY, not a proof. This file freezes the execution order for the remaining `bc != 0` many-point problem. Every mathematical promotion remains subject to an independent referee. Branch: `worker/r8-bc-many-point-gpt-6-astra-pro-20260916`.

```text
TERMINAL CLAIM: no full corrected normalized GGV solution with bc!=0,
for every d>=4, both leading roots, both m=mu3 strata.

ESTABLISHED ON THIS BRANCH: m=0 convex-hull/collinear exclusions;
origin support band; all one-active-drop m=0 families; every two-drop
m=0 family whose drops are >=4; dense drop-1 family; an explicit complex
neighborhood including m!=0; upper-half A-field reconstruction and two
square obstructions; exact m=0 complementary-factor/Mason identity;
rational-map ramification budgets; automatic off-shell cubic
irreducibility (negative mechanism result).

FIRST GAP: general complex many-point configurations that survive every
known support, convex-hull, field-square, angular, and ramification test.
The full source residual must still be forced nonzero.

FALSIFIER: a complete normalized E=0 solution with bc!=0.

FORBIDDEN: finite-degree extrapolation; positivity of complex traces;
assuming arbitrary points can be dilated into the small coefficient
neighborhood; dividing by a free coefficient without splitting its zero
stratum; treating the off-shell divided-difference cubic as an extra
constraint; fixed b-exponent certificates.
```

## Execution ladder

The routes below are ordered by how directly they can close the terminal claim. Failure of one route produces a theorem/control that feeds the next rather than being discarded.

### Route A — Full origin-row moment functional

Goal: convert **all** low residual rows after high-row elimination into a linear functional on the inverse-root power sums of `D=A/y` (m=0) and `D=A` (m!=0), not merely the first two moments. Seek a finite Hankel/Toeplitz matrix `H_d` forced by `E_4,...,E_(2d)` whose determinant has one sign after the allowed leading-root specialization.

A1. Derive a closed Newton recurrence for the complete sequence `s_n=sum alpha_i^{-n}` from the original square, retaining q-coefficients.
A2. Eliminate q-coefficients by the already proved high-row recursion, obtaining a scalar recurrence `s_{n+r}=F_n(s_1,...,s_{n+r-1})`.
A3. Prove either strict Hankel indefiniteness incompatible with a polynomial divisor, or a rank drop forcing a bounded-support divisor already excluded.

Fallback A': if positivity fails over C, replace the trace by the bilinear residue pairing `Res_infinity(P(y)/D(y) dy)` and prove a nondegenerate Bezoutian identity. This is algebraic and phase-blind.

Success criterion: contradiction for every m=0 surrounding-origin configuration. The same algebra with `D=A` is then attempted in m!=0.

### Route B — Differential complementary-factor rigidity

For m=0, the exact identity already proved is

    8 D H = 3 y S^4 + 12 S^2 + 16,
    H = 4D' - 2(D-1)/y + 3S^2,
    S=q/y.

B1. Regard this as a first-order differential equation for D with polynomial right side and impose that D has degree `2d-1` and prescribed first two coefficients.
B2. At every simple root alpha of D, derive the exact slope law

    4 alpha D'(alpha) = -3 alpha S(alpha)^2 + 2(D(0)-1)

in normalized variables, then sum rational functions of alpha over all roots using Lagrange interpolation.
B3. Look for a weighted sum that leaves a nonzero leading coefficient depending only on d and the leading root. The unweighted trace is known to collapse to the leading equation; weights of degree >=1 are the target.

Fallback B': use the logarithmic derivative D'/D and the three-term factorization as an `abc` identity on P^1. The differential definition of H supplies zeros of H at critical points of the rational map, so Mason is combined with Riemann-Hurwitz rather than used alone.

Success criterion: squarefree many-point D impossible directly, closing the sector the multiplicity budgets cannot see.

### Route C — Coefficient-space projective compactification

Known: a quantitative complex neighborhood of the dense drop-1 point is empty, but weighted ratios are dilation invariants.

C1. Compactify the weighted coefficient space by weighted projective coordinates `[p_1:...:p_(d-2):m]`.
C2. Analyze every boundary face by the existing tropical/semigroup theorems. The uncovered faces are exactly supports containing drop 1 and enough further drops to fill the origin band.
C3. On each such chart, use the positive mixed cubic kernel of the CI lane to produce a homogeneous leading residual whose zero set is strictly smaller than the chart.
C4. Induct on support size by taking a coefficient to zero. Compactness then turns local nonvanishing neighborhoods around all boundary strata into global emptiness if the interior zero set has no closed component.

Fallback C': prove the residual map is finite/proper on weighted projective space via the exact high-row construction and use degree/intersection theory. The Hilbert/Froberg fingerprint supplies the expected projective intersection number; if all boundary points are excluded, a positive intersection number would force an interior point, so the only acceptable outcome is that the leading forms have empty intersection, equivalent to CI_d.

Success criterion: direct bridge from Route B geometry to the CI_d algebraic theorem.

### Route D — Prove CI_d and stop needing Route B

This is the strongest fallback because the controller has already proved that `CI_d` alone implies `V(I_d)={0}` and hence B16.

D1. Consume the R8 CI theorem: a growing prefix of the actual rows is a regular sequence uniformly.
D2. Extend one row at a time. On the quotient by the proved prefix, compute the ordinary initial form of the next actual row. Use the strictly positive mixed cubic kernel to show it avoids every associated prime of the prefix quotient.
D3. If a cubic initial form vanishes identically on one support stratum, pass to the first nonzero higher ordinary-degree component; the ten-generator/Fitting lanes already give exact axis and low-support annihilators to control these exceptional strata.
D4. Induct until all d-1 rows are regular. Then `CI_d` closes B16 without MR.

Fallback D': use generic flat deformation from the comparison complete intersection `L_d` to the actual prefix. Regularity is open; the task becomes excluding parameter values where the resultant/discriminant vanishes. Prove that discriminant has no zeros on the two leading-root embeddings by a degree/sign argument or by reducing it to the positive cubic kernel.

Success criterion: uniform CI_d for all d>=4, both roots. This immediately ends the present R8-4 mission as a corollary even if Route B remains geometrically open.

### Route E — Minimal-counterexample descent

Assume a terminal counterexample and choose one minimizing support size, then weighted projective height.

E1. Existing theorems force at least two active drops; if m=0, one drop is impossible and many two-drop patterns are impossible.
E2. Differentiate the high-row reconstruction with respect to a surviving coefficient. The tangent vector lies in the kernel of the Jacobian of the residual map.
E3. Show a minimal counterexample cannot have such a nontrivial tangent: either the Jacobian has full rank (isolated point, attacked by D), or tangent integration reaches a boundary point with smaller support, contradicting minimality.

Fallback E': replace analytic tangent integration by the algebraic curve-selection lemma on the projective residual variety. Any positive-dimensional component meets the boundary unless it is complete; an affine positive-dimensional complete variety is impossible. Thus all counterexamples are isolated, again reducing to the Jacobian/full-rank problem.

## Cross-route invariants to compute next

1. The first weighted trace beyond the automatic scalar trace, explicitly in terms of residual rows.
2. The associated-prime/support stratification of the currently proved regular prefix.
3. The ordinary-degree-4 response on the exceptional support strata where the cubic kernel vanishes.
4. The Jacobian determinant of the full residual map restricted to p1!=0 after weighted normalization.
5. The resultant of the differential complementary factor H with D' and with `3S^2+4`.

## What counts as completion

The mission is complete only when one of the following is proved uniformly for every d>=4, both leading roots:

- the full `bc!=0` sector is empty; or
- `CI_d` holds for the d-1 prefix rows, hence `V(I_d)={0}` and B16.

Everything else remains a scoped theorem or obstruction record. No route above is assumed to succeed; the fallback ladder is designed so each failure produces algebraic information for the next route rather than silently changing the target.
