# Updated interpretation of the q2 residual map

25 September 2026. This updates the interpretation of the previously
inspected figures; no new plot is needed. The original 6000-by-4200
[color PNG](../q2-residual-map.png), [grayscale PNG](../q2-residual-map-gray.png),
[source](../render_q2_residual.py), and [table](../q2-residual-table.csv) retain
their exact bytes. The earlier [inspection record](../visual-report.md)
documents the actual PNG views and checks.

## The plotted theorem remains exact

The chart is exactly `q=2,e=1,beta=w^2`. The displayed lattice applies
`gcd(d,R)>=3` and `2R<=3d`; crosses indicate the reviewed exclusions
`R>d`, or `R=d` with odd d. Circles and squares mean only that this theorem
has not excluded those profiles. These filters are not all known source
constraints and are not an admission test.

The even diagonal still uses the full leading-weight multiplicity bound.
At `R<=d/2`, the leading monomial's weight remains nonpositive, while other
weight parts can be positive. These are exact structural observations;
the shape and arithmetic rays give no proof of source existence or
difficulty.

## New controls sharpen the limit of the visual clue

The independently reviewed residual construction satisfies every membership
row and the top two Jacobian rows at every residual arithmetic profile.
Thus an even-diagonal focus or another first-subleading degree bound cannot
alone settle the residual. The new equation constrains first corrections
and identifies a pure-power rho exception, but the complete nonzero-J
system remains open. No point on the map changes category because of this
control.

The now-reviewed source/B2 isomorphism identifies the pure chart with the
existing arbitrary mixed-pair problem and its known controls. Its exact
Poisson brackets are useful for applying named exclusions, not evidence
that every residual pair belongs to those excluded classes.

## The quartic tail is a different source profile

For `beta=w^2+lambda*w^4`, `lambda!=0`, the independently reviewed
intersection is `C[F,FY,FY^2]`. Restriction to the actual source curve
`F=0` is constant, forcing the Jacobian to vanish there. The principal-ideal
wording in the original result/review needs the separately requested
correction: the restriction kernel is `I intersect F*C[X,Y]`, not `(F)I`.
The geometric exclusion remains sound; integration awaits correction review.

This all-degree exclusion belongs to a different beta profile. It must not
be added as more crosses to the pure-beta degree map. The real new strategy
clue is the change of the full intersection when the tail coefficient
becomes nonzero: B2 at zero, a source-curve contraction ring otherwise.
The proposed higher-tail classification in the new strategy memo tests
that mechanism beyond quartic degree; it is unreviewed and is not plotted.

The prior support-matrix clue retains its exact scope: the checked free
coordinate gives an equivalence for kappa-power membership, not a membership
verdict. Historical proof-matrix patterns, CAS timeouts, and cluster trends
remain descriptive evidence rather than source exclusions.
