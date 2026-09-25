# Exploratory figure specifications

Reader: the JC2 controller and Luna leads choosing a source hypothesis to test.
The figures compare constraints, not progress. Every numerical envelope below is
necessary bookkeeping or a declared weakened-hypothesis control; it is never a
classification of actual Keller sources. This file was written before plotting.

All figures use Matplotlib, the Okabe–Ito palette (blue `#0072B2`, orange
`#E69F00`, vermilion `#D55E00`, purple `#CC79A7`, black), and `cividis` for
ordered values. Color is repeated by shape, line style, hatching, position or
numeric labels. No red/green encoding is used. Export PNG, SVG and PDF, plus a
grayscale PNG. Inspect actual color and grayscale outputs. If color-vision
simulation is unavailable, record that limitation and keep these redundant
encodings. No smoothing, hidden normalization or statistical uncertainty.

## 00 — Source hypotheses and consumers

Purpose: supply the small overview for the denser figures.
Message: local contact identities need global source hypotheses before the
scoped row-8c consumer can run.
Source: live `docs/proof-graph.yaml`, especially `ROW8C_CONTACT`,
`NORMALIZER_DIVISOR_BRIDGE`, `ROW8C_GEOM_CONSUMPTION`, the five reviewed m7/m9
nodes integrated at `2bbc15bc`, and `PLAN.md` scope.
Axes/units: diagram columns for exact reviewed input, missing source condition,
and conditional consumer; no quantitative axes.
Scale/normalization: none. Layout: four aligned mechanism rows and one explicit
scope footer. Labels name both the mathematical object and its consumer.
Formats: PNG/SVG/PDF and grayscale PNG.
Acceptance: the distinction between retained and missing primes is visible;
no line asserts a theorem implication from an unproved adapter; the full
row-8c and unrestricted-JC2 coverage gaps remain explicit.

## 01 — Live evidence and requirement structure

Purpose: inspect which exact claims feed the source adapters without equating
evidence edges with logical sufficiency.
Message: the graph has many evidence links, but the consumer still has named
unknown hypotheses.
Source: 76 live nodes in total: IDs starting `ROW8C` together with
`NORMALIZER_DIVISOR_BRIDGE`, as selected in `data/graph.json`; exact graph
SHA-256 in `sources.json`. Include all in-selection evidence and requirement
links and explicit unknown requirement leaves. Do not plot proof-status counts.
Axes/units: row = receiving claim, column = cited evidence/required claim;
integer node index and directly printed node suffixes. Each occupied cell is
one typed edge. Unknown requirements have their exact labels in a side panel.
Scale/normalization: linear categorical matrix; no graph centrality ranking.
Layout: dense matrix, full labels, separate small list of the consumer's
AND/OR expression. Evidence circles; requirement squares. Row/column groups
separate m7, m9, and shared/scope objects, with no status color.
Formats: PNG/SVG/PDF and grayscale PNG.
Acceptance: all labels are present in the vector export; row/column orientation
and edge meanings are explicit; the scope warning is readable at overview size.

## 02 — m9 root fibers and retained ramification

Purpose: expose how unspecified fibers retain degree and genus freedom.
Message: an index-three branch does not fix degree modulo three, and seven
forced marks do not supply a retained-prime genus ceiling.
Sources: reviewed `contact-table/result.md`,
`nonlinear-rh/continuation-20260925/result.md`, and corrected
`pencil-sections/repair-20260925/result.md`, with their independent reviews.
Axes/units: root label versus residue degree `delta=3..18`; contact units are
valuation orders. Additional panels show residual sheet units `delta-3`,
minimum genus allowed by the RH inequality `g >= r-delta+1` for `r=1..7`,
and bounded counts of positive index partitions with a distinguished index 3.
Scale/normalization: linear integers; genus clipped below at zero only as
explicitly stated. Root multiplicities are `(2,1,1)` and `(1,1,1,1)`.
Layout: four panels with direct integer labels. The root contact matrix is for
one fixed prime; the forced branch at every root is carried by an unknown
partition of actual primes, not automatically by that same prime.
Formats: PNG/SVG/PDF and grayscale PNG; exact JSON data and generator.
Acceptance: captions distinguish fixed-prime totals from seven-prime grouping;
all three degree residues appear; every finite range and nonrealization caveat
is printed. No finite count is called exhaustive over unbounded source degree.

## 03 — m7 different and incidence

Purpose: show exactly where the proposed different bound misses the residual.
Message: unramified finite zeros can carry all the off-line contact while the
different contributes zero.
Sources: corrected reviewed different/incidence packet and reviewed
`m7-offline-residual/residual-control/continuation-20260924.md`.
Axes/units: local multiplicity `m=1..12`, ramification `s=1..6`, incidence
`iota=0..floor(ms/3)`; `tau=ms-3iota`, weighted different `m(s-1)` and
incidence defect `m-3iota` are integer orders. Separate control panel uses
cover degree `k=1..24` and divisor/ramification orders for `z=t^k`.
Scale/normalization: linear and signed; include zero and negative defect.
Layout: local arithmetic heatmap/slices plus the exact target-curve family.
For that family `h0=2z^4+z^2`, `h1=2z^4+7z^2/4+1/4`; both have total
off-line zero degree `4k`. The figure assigns no actual-source `T_iB`.
Formats: PNG/SVG/PDF and grayscale PNG; exact JSON and symbolic check.
Acceptance: negative incidence defects are not concealed; poles are separate;
the curve family is visibly labeled as lacking a Keller source.

## 04 — d=0 finite-contact strata and infinity alternative

Purpose: compare the distinct fixed-fiber lower bounds with the no-contact
profile, and prevent degree double counting across normalization fibers.
Message: finite contact spends at least 7, 13 or 9 degree units, but the known
source data provide no matching upper bound and do not force finite contact.
Sources: reviewed `coincidence-contact-complement-20260925/result.md` and
`coincidence-no-crossing-20260925/result.md`, with their independent reviews.
Axes/units: categorical smooth/node/cusp contact; marked retained degree units,
additional active missing-prime unit and conditional `mu` floor. Dense panel:
contact order `m=1..18` and smooth-branch index partitions of 3. Final panel:
finite versus infinity intersection units for the exact n=1 target controls
`(4,5)`, `(2,7)`, and critical-level `(0,9)`.
Scale/normalization: linear absolute integer units; no percentages. Each
degree sum is within one fixed normalization fiber; contact counts across
different fibers do not add further `mu` floors.
Layout: four aligned panels; retained and missing contributions use distinct
hatches; the infinity-only case is visually separate from the finite strata.
Formats: PNG/SVG/PDF and grayscale PNG; exact JSON and substitution checks.
Acceptance: the `(0,9)` profile remains visibly open; smooth tangency and node
controls are target-only; every plotted floor carries its finite-contact
antecedent. No threshold is drawn as a proved ceiling.
