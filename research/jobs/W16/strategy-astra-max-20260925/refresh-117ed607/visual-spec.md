# q2 residual map specification

**Purpose and message.** Show the exact degree regimes left by the reviewed
q2 weight-divisibility theorem. The residual set is an infinite subdiagonal
region plus the even diagonal; a finite plotting window is not a finite
classification or a measure of source coverage.

**Scope.** One unchanged source pair, conditional on an actual admitted
chart `x=w^2`, `c=w^3*y+w^2`, hence `q=2,e=1,beta=w^2`, and the reviewed
terminal source profile `p=dh`, `s=dk`, `gcd(h,k)=1`, `h,k>=2`.
Write `R=deg rho`. No additional beta terms, other charts, or chart-admission
claim are represented.

**Data and exact filters.** Enumerate integer `3<=d<=48`, `0<=R<=72`.
Classify every pair using integer arithmetic. The plotted source filters are
exactly `gcd(d,R)>=3` and `2R<=3d`. These are necessary conditions, not
an exhaustive admission test. The reviewed exclusion is `R>d`, or `R=d`
with odd `d`; it holds for every permitted pair `h,k`. Other profiles are
labelled only as not excluded by this theorem. Record both filter flags,
the gcd, and the theorem category in the table.

**Axes and scale.** Horizontal: `d=gcd(deg_y P,deg_y Q)`, in integer degree
units. Vertical: `R=deg_x rho`, in integer degree units. Both axes are linear;
no normalization, smoothing, interpolation, or density estimate is used.
Boundary guides are `R=3d/2`, `R=d`, and `R=d/2`. The last follows from
the displayed leading weight `nu_h=h(2R-d)` and marks where that weight
ceases to be positive; it is a diagnostic guide, not a new exclusion.

**Layout and labels.** One lattice panel and a separate explanatory margin.
The margin carries the theorem, filters, boundary meanings, and source scope.
Every category has a distinct marker and text label. Omitted integer pairs
outside the top bound lie in a hatched region; failures of the gcd filter
below that bound are faint dots. Residual circles, residual even-diagonal
squares, and exclusion crosses remain distinct in grayscale.

**Color and formats.** Use Okabe–Ito blue `#0072B2`, orange `#E69F00`,
black, and neutral grays, with redundant shapes and boundary line styles.
This documented color-safe palette is already used and sourced in the
existing visual audit. Save one 6000-by-4200 PNG, its grayscale rendering,
and an SVG, with a reproducible Python script, CSV table, and JSON metadata.
No other plot from the existing package is reproduced.

**Acceptance.** Compare the plotted classifications to the theorem's exact
integer predicates; independently check the extrema and representative
excluded and residual cells. Open the actual color and grayscale PNGs and
inspect labels, scope text, axes, boundary styles, and marker distinctions.
Record any visual strategy clue with its algebraic basis and a decisive next
test. Clustering from the gcd filter supplies no independent source theorem.
