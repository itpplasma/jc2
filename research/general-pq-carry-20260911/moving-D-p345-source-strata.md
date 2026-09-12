# Moving-(D) source-stratum rank controls for (p=3,4,5)

12 September 2026. Exact finite coefficient-algebra evidence only. No
`PLAN.md`, proof-graph, endpoint, or status file is changed by this lane.
The unrestricted plane JC2 target remains OPEN.

## Frontier packet

**Terminal claim.** Prove original unrestricted plane JC2 over (mathbb C),
with all four polynomial inverse identities, or exhibit an exact genuine plane
Keller counterexample.

**Established.** For \(q=2p-1\), \(\beta=2\), the approximate-root carry has

\[
A=D^p+\sum_{h=0}^{p-2}C_hD^h,
\qquad
\mathcal I_p=\{-(p-1),\ldots,-1,1,\ldots,p-1,p+1,\ldots,2p-1\}.
\]

In the source chart \(x=z^2,\ w=zt\), the source-compatible bounded family
used here is

\[
D=t^2+d(x),\qquad C_h=w\,a_h(x)+b_h(x).
\]

The exact checker retains every displayed mode and performs the descending
Euclidean carry; no coefficient or zero stratum is saturated away.

**First gap.** There is no universal implication from arbitrary
source-compatible digit/endpoint data, the zero canonical rows, and the
Keller bracket to complete two-ended membership in the original plane field.

**Falsifier.** A nonzero digit state and mode vector with normalized
(a_{2p-1}=1) for which all (R_1,ldots,R_{p-1}) vanish would falsify a
universal moving-(D) rank-closure claim. Conversely, one exact full-rank
minor only proves a rank-open locus, not closure of every polynomial state.

**Forbidden inferences.** Finite rank is not an unrestricted producer
theorem; source invariance is not original-plane membership; coefficient-field
or formal carry information is not polynomial descent; endpoint parity does
not supply conductor gluing; zero-resultant and zero-coefficient strata must
remain explicit.

## Exact formulas and stratification tested

For a normalized top mode (a_{2p-1}=1), the moving-(D) p=3 compiler gives
the exact identity

\[
[z^{12}]R_1=\frac{5}{243}a_{1,1}^{4},
\]

for

\[
D=t^2+d_0+d_1z^2,\qquad
C_0=zt(a_{0,0}+a_{0,1}z^2),\qquad
C_1=zt(a_{1,0}+a_{1,1}z^2).
\]

The coefficient is independent of (d_0,d_1), all other digit parameters,
and all remaining Magnus modes. Thus the top (C_1) source coefficient is
forced to zero in this bounded p=3 source-linear family, before any endpoint
or scalar row is used. The checker recomputes this identity symbolically.

For the p=3,4,5 rational rank controls, take

\[
d(x)=1+2x+3x^2,
\qquad
C_h=w\,a_h(x)+b_h(x).
\]

The four explicit strata are:

| stratum | (a_h,b_h) degrees in (x) | interpretation |
|---|---:|---|
| quadratic | (degree \(\le2\)) | leading source-compatible coefficients present |
| linear | (degree \(\le1\)) | all \(x^2\) leading digit coefficients vanish |
| constant | (degree \(\le0\)) | all \(x\)-coefficients vanish; nonzero constant \(w\)-digits remain |
| zero | digits identically zero | retained exceptional stratum |

At one exact rational point in each stratum, the coefficient matrix of all
monomials in (R_1,ldots,R_{p-1}), against the modes in (mathcal I_p),
has the following ranks:

| (p) | quadratic | linear | constant | zero |
|---:|---:|---:|---:|---:|
| 3 | 6 | 6 | 6 | 2 |
| 4 | 9 | 9 | 9 | 3 |
| 5 | 12 | 12 | 12 | 4 |

The full-column ranks in the three nonzero strata mean that each sampled
coefficient point lies in a Zariski-open full-rank locus for its fixed finite
degree pattern. They do **not** prove that every point in that pattern has
full rank. The zero stratum has exactly the (p-1) negative-mode columns,
as expected because positive retained modes are pure powers of (D).

The carry cutoffs are (K=2p+3) and (K+2). The matrix dimensions are
reported by the checker because the extended cutoff can add coefficient rows
without changing rank. This is rank stability, not an assertion that every
individual displayed row is cutoff-independent.

## Checker output

`check_moving_D_p345_source_strata.py` reports:

```text
p=3 moving-D top layer: [z^12]R1 = 5*a11^4/243
p=3,4,5 moving-D source strata: exact rational rank replay
p=3 layer=quadratic: shape=(44, 6), rank=6; extended_shape=(44, 6), extended_rank=6
p=3 layer=linear: shape=(30, 6), rank=6; extended_shape=(30, 6), extended_rank=6
p=3 layer=constant: shape=(17, 6), rank=6; extended_shape=(17, 6), extended_rank=6
p=3 layer=zero: shape=(2, 6), rank=2; extended_shape=(2, 6), extended_rank=2
p=4 layer=quadratic: shape=(94, 9), rank=9; extended_shape=(94, 9), extended_rank=9
p=4 layer=linear: shape=(64, 9), rank=9; extended_shape=(64, 9), extended_rank=9
p=4 layer=constant: shape=(37, 9), rank=9; extended_shape=(37, 9), extended_rank=9
p=4 layer=zero: shape=(3, 9), rank=3; extended_shape=(3, 9), extended_rank=3
p=5 layer=quadratic: shape=(160, 12), rank=12; extended_shape=(160, 12), extended_rank=12
p=5 layer=linear: shape=(110, 12), rank=12; extended_shape=(110, 12), extended_rank=12
p=5 layer=constant: shape=(64, 12), rank=12; extended_shape=(64, 12), extended_rank=12
p=5 layer=zero: shape=(4, 12), rank=4; extended_shape=(4, 12), extended_rank=4
all-zero strata retained: rank=p-1 negative modes only
cutoff rank stability: K=2p+3 versus K+2
moving-D p=3,4,5 source-stratum replay: exact checks passed
```

## Scope, falsifier, and non-claims

This is an exact finite family probe for \(q=2p-1,\ \beta=2\), a quadratic
(d(x)), and four bounded digit-degree strata. It is not a family theorem
for arbitrary polynomial (d(x)) or arbitrary polynomial (a_h,b_h). The
nonzero samples give rank-open controls, not universal rank closure.

The calculation does not impose the source-root signed-strip bounds on every
hatted coefficient, both proper-power endpoint conditions, the fixed scalar
carrier, post-scalar tails, singular/zero-resultant spectral components, or
original-plane polynomial descent. It does not produce a Keller pair,
counterexample, or unrestricted JC2 proof. A genuine falsifier would be an
explicit nonzero state in the stated finite model with normalized top mode and
all zero canonical rows; no such falsifier was found at these sampled points.

The next distinct information target is a symbolic leading-degree stratifier
for arbitrary (deg d) and arbitrary source-compatible digit degrees,
followed by the endpoint/descent coupling. Further fixed-point rank samples
alone should not be promoted to that theorem.
