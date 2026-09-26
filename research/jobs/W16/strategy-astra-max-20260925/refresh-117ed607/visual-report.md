# Visual inspection and mathematical scope

25 September 2026. Advisory supplement at base
`117ed60745402fe6964669866bd2287c9da192d9`; no proof status is assigned by a
plot. The existing visual audit was read before the new map was implemented.

## Existing PNGs inspected

The following files under `research/jobs/W16/visual-audit-20260925/` were
opened as images, rather than inferred from their source or captions:

| PNG | Visible observation | Exact interpretation and limit |
| --- | --- | --- |
| `figures/proof-matrix.png` | The large lower evidence-reference block is distinct from the smaller Boolean requirement block. | Edge types matter. This layout does not certify exhaustive route coverage or a small complete set of mathematical blockers. Dense identifiers require enlargement; the companion and current graph supply the readable scope. |
| `figures/frontier-companion.png` | W16 retains the conjunction of integrality and scope assembly; named source obligations remain marked open in its stored history. | The figure is a historical snapshot at `7e1db32b`, not current main. Its flat status rows do not imply that source constraints have remained unchanged. |
| `figures/equation-support.png` | The marked `b0_0` column is empty across all generator rows and appears again in the targets. | This is a real clue, once exact parsing and the unit coefficient are checked; sparsity alone is not a nilpotence theorem. |
| `figures/support-companion.png` | The missing generator entry and the presence of `b0_0` in gamma and F are legible without matrix zoom. Kappa uses fewer variables. | The checked criterion is `F^m in I iff kappa^m in J`, since `gamma=2*b0_0+gamma0`. The other variables remain coupled; their removal would not compute an ideal contraction. |
| `inspection/support-targets-gray.png` | The blank generator column and target entries remain visible in grayscale. | The absence/presence distinction is independent of hue. |
| `figures/cas-runs.png` | Smaller quotient presentations coexist with capped runs carrying no verdict. | Those arrows are censored computation records, not solve times or evidence that kappa is or is not nilpotent. |
| `figures/cluster-snapshots.png` | The reported C depth stays below its declared terminal depth as the parameter changes; the abstract seeds and CH1 flags have explicit qualifications. | These are unmatched finite-field/abstract snapshots. No characteristic-zero source, difficulty law, or source exclusion follows from the shapes. |

The free-coordinate result and its independent review were read. They make
the support clue exact. The subsequent `kappa-radical-test/result.md` was
also read: the contraction timed out, the constant-coefficient row span
supplies no active-only polynomial, and no exact nonzero-kappa point or
power-membership certificate was obtained. The visual clue has not answered
that remaining question. No CAS search or remote collector was rerun here.

## Supplemental map

The [color map](q2-residual-map.png) and [grayscale map](q2-residual-map-gray.png)
are 6000 by 4200 pixels; the [SVG](q2-residual-map.svg) is scalable. The
[script](render_q2_residual.py), [exact CSV](q2-residual-table.csv),
[render metadata](render-metadata.json), and [pre-implementation specification](visual-spec.md)
are adjacent. There is one new figure, in two viewing modes.

The map uses only the independently reviewed `q2-weight-degree-family`
theorem and its stated source filters. It plots integer `3<=d<=48`,
`0<=R<=72`, with `gcd(d,R)>=3` and `2R<=3d`. It neither applies all known
Keller degree bounds nor asserts that a residual lattice point is realized.
The theorem itself has no degree cap. The parameter pairs `h,k` are not
sampled: its exclusions hold for every coprime `h,k>=2`.

Both actual PNGs were opened and inspected after rendering. Labels, the
three line styles, exclusion crosses, residual circles, even-diagonal
squares, and out-of-filter hatching are readable without hue. The legend
and scope text sit outside the data; no overlap or clipping was observed.
Grayscale uses a fresh rendering of the same data with luminance colors.
No color-vision simulation was used; the documented Okabe–Ito colors and
redundant markers meet the specified alternative. The warning about the
semibold font fallback had no visual effect: the rendered title is bold and
fits. No image-generation or raster-editing model was used.

Hand-derived representative checks include the excluded cells `(3,3)` and
`(6,9)`, residual cells `(4,4)`, `(6,3)`, `(9,6)`, `(3,0)`, the gcd failure
`(5,4)`, and the top-bound failure `(6,10)`. These validate classification
and rendering against the reviewed predicates, rather than re-prove the
theorem through enumeration.

## Clue and decisive follow-up

The map visibly separates an even diagonal from the full subdiagonal.
There is an exact algebraic reason to treat them differently. At `R=d`
and even `d`, each terminal leading weight has `nu=D`, so the reviewed
root multiplicities use its entire degree budget:

```text
C_nu(z) = nonzero_constant * (z^2-1)^(D/2).
```

The corresponding source weight part is a power of
`B=X^2Y^2-X`. At `R<=d/2`, the leading monomial's weight
`h*(2R-d)` is nonpositive, so this particular leading-weight test supplies
no positive-weight divisibility condition. Other weight parts can still
have positive weights. No whole-polynomial support bound follows from that
guide.

This is a real structural split, but the map does not establish that the
even diagonal is easy or that the residual wedge contains sources. The
visible arithmetic rays are consequences of the gcd filter. Their spacing
does not identify a new source family.

The bounded child's proposed full intersection identifies the exact pure
q2 profile with the existing B2 carrier; that adapter remains subject to
fresh review. Its old mixed-support and exact-volume controls therefore
matter before another q2 residual search. The next distinct source-scope
test in the strategy memo concerns the unremovable higher tail
`beta=w^2+lambda*w^4`, not extrapolation from the plotted lattice.
