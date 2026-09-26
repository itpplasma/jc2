# m=7 branch-correspondence continuation

**Disposition: NARROWED.** The actual normalizer gives an exact
branch-labelled incidence relation for every B-line point, and the full line
multiplicity splits into completed affine-fibre branches plus all
vertical-missing and exceptional corrections. Roots of \(R(Q_B)\) off the
line are classified separately and have no fibre incidence. The source
specific branch set and correction values are still unevaluated, and the
complete individual cubic residual \(T_{iB}\) remains unbounded by current
data.

## Results integrated

The core branch-correspondence continuation defines, for each actual B-line
point b, the set \(\mathcal C_B(b)\) of all completed-fibre branches passing
through the same point of a common normalizer resolution, retaining multiple
components at one point. It proves
\[
\operatorname{ord}_b(P_B-x_*)=
 \sum_{(j,\gamma)\in\mathcal C_B(b)}
 I_b(\widehat B,\widehat C_{j,\gamma})+\kappa_{B,b},
\]
where \(\kappa_{B,b}\) is the full nonnegative vertical-missing and
exceptional contribution. If no completed-fibre branch passes through the
actual B point, its entire line multiplicity is recorded by \(\kappa_{B,b}\).
For a common line root \(Q_B(b)=\omega\) of R, each fibre branch labelled
there contributes \(\operatorname{ord}_\gamma R(\bar Q_j)=
\mu_\omega e_{j,\gamma}\) to the complete cubic intersection on that fibre
branch. The B-side common scheme remains exactly the reviewed
minimum-order identity; fibre ramification, B/fibre contact, and B-side
\(R(Q_B)\)-order are kept distinct.

The complementary `intersection-excess` continuation independently writes
the correction at each point and its aggregate for every B:
\[
2n\delta_B=\sum_j(\widehat B\cdot\widehat C_j)+K_B^{\rm miss+exc},
\quad K_B^{\rm miss+exc}\ge0,
\]
with every missing coefficient, exceptional valuation, and contact
multiplicity retained. It separately keeps both complete cubic ledgers
\(\delta_Bd_i=3I_{iB}+T_{iB}\) and the existing signed CAP sector. The
correction is exact but source-dependent; no numeric \(K_B^{\rm exc}\) or
improved \(T_{iB}\) bound follows from the inputs.

## Root classes and hostile control

For every actual B, partition the roots of \(R(Q_B)\) into roots on
\(P_B=x_*\) and roots off it. Only the former are in the affine-fibre
incidence relation. The reviewed equation-level degree-4k family has fixed
\(R(Y)=Y^2+1/27\), \(P_{B_k}=t^{2k}\),
\(Q_{B_k}=t^{3k}+t^k\), and \(\delta_{B_k}=k\); all \(6k\) roots of
\(R(Q_{B_k})\) are off-line, and the B-line/common scheme is empty. This
proves that the common-frame equations and finite-cover data do not assign
all R-roots to the affine fibre. The family is not an actual Keller pair or
normalizer prime, so it does not refute the actual-source correspondence.

The source data still do not enumerate \(\mathcal C_B(b)\), decide which
vertical or exceptional components meet each b, or determine their numeric
contributions. The root class split and exact formula therefore give a
source-valid correspondence certificate shape, not a computed census for an
unconstructed hypothetical source. The 4k family also leaves individual
off-line cubic zeros possible with growing total degree; it cannot assign
them to actual \(T_{iB}\).

## Remaining gap and reopening condition

The first missing input is the same-source common-resolution incidence table
for every actual B, every B-line point, every completed fibre branch, every
vertical-missing divisor, and every exceptional component. Its entries must
include target value, normalizer point, branch label, fibre ramification,
B/fibre contact order, divisor coefficient, and local contribution. A
separate estimate must control every retained, missing, and exceptional
component in both cubic pullbacks away from and along the common line scheme,
preserving every signed \(a_B\). Until then, the package is narrowed: no
actual-source counterexample, uniform \(T_{iB}\) bound, m=9 result,
unrestricted row-8c conclusion, or JC2 conclusion follows.

**Consumer:** `ROW8C_GEOM_CONSUMPTION` / `NORMALIZER_DIVISOR_BRIDGE` m=7.
**Inputs, dates, and exact hashes:** `freeze-20260924.json`. This is a new
dated synthesis; previous package results, reviews, and freezes are untouched.
