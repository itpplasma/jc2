# Pinned evidence figures and visual inspection record

**Purpose:** inspect dense actual repository evidence and exact computations
for overlooked dependencies, scope mismatches or candidate mathematical
patterns. **Result:** no new mathematical signal. The patterns retained
below were checked against source text or exact arithmetic and were already
explicit in those sources. They justify no additional case census.

## Reproduction and provenance

Run `timeout 120 python3 research/coord-20260924/strategy-round/synthesis/plots/build_plots.py`
from the repository root. The script uses pinned copies in `sources/`,
preserves the original node IDs/status strings and emits PNG, zoomable SVG,
grayscale PNG and preview PNG. `plot-inputs.json` contains exact input hashes;
the synthesis `input-freeze.json` records the independent-response and later
review freezes. Base at construction: `de4c2a107186eeec260021c83740fa3a409a2290`.
The graph has no pending-result overlay: later research packets are not
silently inserted into its authoritative records.
Figure statuses are snapshots at rendering time. Subsequent T01/T03/G01
reviews are pinned in the synthesis's late addendum and used in the current
strategy drafts. In particular, figure 03's original “unreviewed” caption
records its rendering boundary; T01 now has a scoped pass. Its numbers and
remaining source-valuation gap did not change.

The T06 data are the actual stdout of an unchanged, local bounded replay,
not values evaluated from the theorem's claimed formula. Replay receipt:
`sources/T06-oracle-replay-receipt.json`; exit 0 in 4.25 seconds.
The script/source output and paper-arithmetic data are identified separately
in [data-inventory.md](data-inventory.md). There are no random points,
simulated data, smoothing, interpolated cases or omitted negative runs.

## Figure specifications and limitations

| Figure / purpose and message | Sources and plotted quantities | Layout, scale and encoding | Limitation / acceptance condition |
|---|---|---|---|
| `01-full-proof-dependencies`: inspect all recorded dependencies | Pinned `docs/proof-graph.yaml`; 1,186 nodes and 1,762 internal dependency edges; zero unresolved ID references | Square scatter matrix: column is dependency, row dependent; both indexes ordered by lane then ID. Dark squares encode edges. Seven numbered status tracks appear on each axis; lane boundaries are thin rules. No metric distance is implied | No proof-closure or success-rate inference. All raw labels/statuses are in `node-index.csv`, all edges in `dependencies.csv`; SVG permits zoom. Seven track positions make status legible without color |
| `02-blocker-evidence-controls`: compare exact scopes at live interfaces | Curated source relations from S04–S20 and pinned UFC/NF/T01/T03/T05 text/reviews. `blocker-source-relations.csv` is the full encoded extract | Rows are named blockers, columns source IDs. Letters I/C/H/G/? distinguish reviewed structural input, narrower consumer, adverse control, unproved interface and unreviewed checkpoint. Gray blank means unencoded relation. No numeric normalization | This is a manually curated index, not independent evidence or a score. A C cell means a narrower reviewed consumer, not closure of its broad row. Later NF/T05 passes are reflected; T01 remains a checkpoint |
| `03-r4-strata-and-poles`: inspect the entire labelled pole simplex and node alternatives | S12 scope plus T01 SHA `6d43d4c5a6720c7cf584cc3edea7ccaf1655350d00921f7b174e3989f678b51b`. Exact positive ordered tuples summing to 11; five source-derived cross-ratio alternatives | Eight facets fix m3, axes m1,m2 are integer pole orders; text and cividis color encode m4. Bottom bars split five node occurrences into balanced finite fibres and remaining occurrences; hatch distinguishes tails/remaining occurrences | All 120 ordered tuples, no quotient by unproved symmetries. T01 equations are not independently promoted. Every tuple has the same differential divisor degree; no coefficient bound or realizability follows |
| `04-frontier-dependency-detail`: make dense-map records readable | Same graph; four named current/alternative frontier roots and their direct dependencies, with full raw statuses | Four labelled tables, no quantitative axes. Text carries the complete status, color is redundant | This is a direct-edge slice, not complete dependency closure. An OPEN root can have reviewed descendants. New untracked packets are outside this graph snapshot |
| `05-exact-cas-calibrations`: inspect actual symbolic measurements | T06 oracle SHA `93417529f5fbecda479e6092d6417ae63bcad39ff84c10230035ff8721b7992c`; result SHA `703ace79353c78a66095138cd4cef1000f53a08b4085be1f776af8e3b732ef01`; replay stdout SHA `1121f4a02a55432c1ecf62e920eb68e41d4841a436a5b5ac5fd7675e119b1e09` | Left: executed N=1,2,5 versus exact t-adic orders, circle/cross with direct values; M0/M1 coincide and are explicitly one series. Right: before/after whole-support width and capacity for `x²y⁴+y` and its degree-six shear; origin included as in the oracle, integer linear scales | Three executed exponents only, no interpolation. The support polynomial is not a split Keller source. Width grows while capacity can change; these are controls already stated in T06, not a new invariant or stabilizer classification |
| `06-t02-hodge-and-ramification`: inspect the surviving componentwise ledger | T02 result SHA `bf8493395a693627db5a00831d1f3ea87a3b1a14c4955b0757b53af430336c8a`; review SHA `716b7a78638556b79ee4f2023b0787bf34ea93c087dc54308aa26e1d60175d28`; `t02-component-counts.json` stores exact integers | Separate panels: genus-one component ramification contributions 8+3+9=20; relative dualizing multidegrees (1,−1) versus (0,0); relative dv zero/pole totals 13=13. Integer linear axes, bar labels and hatching | This is reviewed one-fibre paper arithmetic, not numerical samples, a principal-divisor assertion, or a source family. The tail's negative degree explains a permissible Hodge zero; it does not provide an original-plane lift |

## Palette, rendering and checks

Categorical colors are drawn from the Okabe–Ito palette (blue, orange,
vermillion, sky blue and reddish purple) with gray/black/white. No red/green
opposition is used. Sequential pole order uses cividis. Meaning is also
carried by numbered tracks, letters, direct values, full status text,
marker shape or hatching. Grayscale conversions are saved for every figure.
No color-vision simulation was available; the safe palette and redundant
encodings are the explicit fallback.

The full-resolution graph is intentionally much denser than a normal
presentation figure; searchable extracts and SVG zoom carry exact labels.
The initial version's footer/legend collision was repaired. Status bands
were replaced by seven labelled positional tracks, and the frontier detail
panel was added. Later row-index overlap was repaired by placing the row
index on the outside status-track axis. The R4 legend was moved off data.

## Inspection and source checks

- Dense graph clusters follow the chosen categorical ordering. **No signal**
  of proof distance, missing theorem or likely success can be inferred.
- The evidence matrix makes source-interface gaps visible. The matching
  source statements S07/S10/S12/S16, T01/T03/T05 and the source projection
  already state them. **Process-level confirmation only**, with no new
  mathematical evidence from the hand-coded cells.
- R4 pole facets form the expected integer simplex. Independent composition
  count `binomial(10,3)=120` matches; every tuple has `13-15=-2` for the
  differential divisor. The cross-ratio counts were checked against T01's
  boundary-preimage count. **No new obstruction** and no reason for 120
  coefficient-capped jobs. The coefficient valuation gap is unchanged.
  A later reread of T01 confirms a bounded stratification lead: degree two
  with local degree one over infinity spends all five distinct finite node
  values, while local degree two leaves one node occurrence uncounted by
  the stable conic. G11 now starts with the saturated first stratum. The
  fact comes from T01's exact statement, not visual density; no source
  exclusion or new numerical theorem is inferred.
- CAS points match the recorded exact orders and capacity control. Three
  samples do not discover a universal growth law; that law has a separate
  reviewed algebraic proof. **No new signal** from sparse interpolation.
- T02's balanced ramification and zero/pole counts agree with the scoped
  review, while the tail permits the known Hodge zero. **No source-lifting
  clue** is inferred from the matching bars.

Color and grayscale renderings were inspected by the synthesis author;
the coordinator independently inspected all six and their grayscale versions. The final figures
retain prominent scope caveats. The strategy changes come from the pinned
mathematical/source records, not from apparent visual density.
