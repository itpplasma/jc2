# Independent Luna review: first numerical cell in the common TD/T chart

Review date: 2026-09-23.

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** Under the exact original-plane common
TD/T chart contract stated in the proof, the first surviving numerical cell is
`d=22`, with `deg_u(P,Q)=(22,33)`, ordinary degrees `(88,132)`, and normalized
standard predecessor corner `(11,33)`. This proves no chart-admission theorem
for arbitrary Keller pairs and does not solve JC2.

## Frozen inputs

- Base commit: `befbc3aac6b6c1ccfa55e8e5772ade5ef53c0ab3`.
- Candidate patch SHA-256: `037e609239176f8d32bd99329eded851a4cd973c8286b72c5ab66e4cb14e47c2`.
- `proof.md` SHA-256: `fcec9565af4e4de24c08b0fe952ae3ea9d8ce3d9b74bdd924349c6d57df40c37`.
- The cited source PDFs and prior review inputs match the digests recorded in
  the candidate's `freeze.json`.

## Reviewed scope and reconstruction

The same original polynomial frame carries the reviewed chart formulas
`d=2g`, `deg_u Q=3g`, `deg(P,Q)=(2G,3G)`, and `16<=G<=4g+1`. The target-shear
argument is valid: a shear in `P` can lower the other output's u-degree only
when `2g` divides `3g`, which it does not. The nonminimal normalization and
u-degree transport reviews supply a standard `(2,3)` pair with corners
`2(a,b),3(a,b)`, `G0=a+b<=G`, and inverse source coordinates of total degrees
`M,N>=1` and u-degrees `p,q`. In the original frame,

`G=aM+bN`, `g=ap+bq`.

When both u-weights are positive, `g>=a+b=G0`; with one zero, the automorphism
Jacobian forces the degree-zero coordinate to be affine in `f` and the other
to be affine in `u`, giving `g=a` or `g=b` without top-column cancellation.
These are the only cases. In the finite range `d<=22`, `g<=11`, whereas all
raw ratio-2:3 corners have `G0>=25`. Therefore both positive u-weights are
impossible, and `g` must equal a coordinate of a listed corner.

I independently checked the raw ratio-2:3 rows in the pinned GGHV17 Section 6
tables, retaining output exchanges and all rows through `G0=45`:

| `G0` | Corners |
|---:|---|
| 25 | `(5,20)` |
| 28 | `(7,21)` |
| 32 | `(8,24)` |
| 33 | `(9,24)` |
| 36 | `(8,28)`, `(9,27)` |
| 40 | `(8,32)` |
| 42 | `(7,35)`, `(12,30)` |
| 44 | `(11,33)` |
| 45 | `(9,36)`, `(12,33)` |

The family table contributes sums 25, 28, 32, and 33; the complete-chain
tables contribute the remaining listed entries. There is no other ratio-2:3
entry at these sums. Since `G0<=G<=4g+1`, the only numerical rows are:

| `g` | `d` | admitted corner(s) and `G` |
|---:|---:|---|
| 7 | 14 | `(7,21)`, `G=28` |
| 8 | 16 | `(8,24)`, `G=32` |
| 9 | 18 | `(9,24)`, `G=33`; `(9,27)`, `G=36` |
| 11 | 22 | `(11,33)`, `G=44` |

For each admitted row, `G=aM+bN` and the chart budget `G<=4g+1` forces
`M=N=1`: raising either coordinate degree above one adds at least the smaller
corner coordinate, which exceeds the slack. Thus `G=G0` in these rows by a
proved transport inequality.

The potentially sensitive omitted-looking rows are actually retained and
settled arithmetically. At `G0=25`, the only corner coordinates that could
equal some `g<=11` are 5 and 20; `g=5` has budget `G<=21<25`, and `g=20` is
outside the range. No case-75 elimination or H5 premise is used. The sum-40
corner `(8,32)` would require `g=8`, 32, or 40; at `g=8` its sum 40 exceeds
the chart budget 33, and the others are outside range. At sum 45, neither
corner can meet the budget for its possible coordinate `g=9` or 11. These
checks do not assert those rows impossible outside this chart range.

## Lower-cell source exclusions

- **`d=14`, `G0=28`, corner `(7,21)`: pass.** The actual standard predecessor
  is the smallest F9 member used in GGHV22 Section 3. Its stated chain has
  major contribution `IM=4` and minor contribution `Im=5`, violating the
  cited Moh inequality `IM>=Im`. This use is at the actual F9 standard-pair
  scope; no generic or global-minimum upgrade is needed.
- **`d=16`, `G0=32`, corner `(8,24)`: pass.** GGHV17 Proposition 6.1 expressly
  rules out the F22 `(2,3)` standard-pair case. Its final corner condition
  reduces to `1=5(k-m)/k` or `1=5(k-n)/k` for `k=1,2,3,4` and `{m,n}={2,3}`;
  none holds. The proposition itself supplies the transformations and
  standard-pair scope.
- **`d=18`, `G0=33`, corner `(9,24)`: pass.** GGHV22 Proposition 4.2 starts
  with this standard case and reduces it to the three displayed Laurent
  polygon cases. Their vertices are nonnegative, so they are polynomial.
  Their paired endpoints are exactly those required in GGHV22 Theorem 5.1
  (with bracket `x`, hence allowed `x+g(y)` for `g=0`), which excludes them.
  This is the row-specific route and makes no use of Proposition 4.1's
  distinct `(9,27)` entrance or the disputed case-75 route.
- **`d=18`, `G0=36`, corner `(9,27)`: pass at the exact chart scope.** The
  chart gives this original pair u-degrees `(18,27)` and ordinary degrees
  `(72,108)`. The repaired G3 and G1' producers and fresh review establish
  the full corner and edge hypotheses in this same original polynomial
  frame, so the GGHV22 Proposition 4.1 / Corollary 5.7 exclusion applies.
  This does not exclude arbitrary degree-`(72,108)` pairs or rely merely on
  their degrees.

The other even `d<22` values have no admitted raw corner under the exact chart
budget, and `d<8` is removed by `g>=4`. This completes the finite lower-cell
coverage. H5-std/case 75, the broad G36-or-G>=42 filter, G40 elimination, and
global minimality are not dependencies.

## Scope boundary

The raw census is imported from the printed complete standard-pair tables;
the review checks its filtering and the relevant rows, not the source authors'
full enumeration algorithm. The lower exclusions import the cited primary
theorems at their scoped hypotheses. The remaining `(88,132)` corner `(11,33)`
is neither excluded nor constructed. Arbitrary chart production and
unrestricted JC2 remain open. No defect was found in the frozen composition.
