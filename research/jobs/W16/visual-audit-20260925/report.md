# JC2 visual audit

25 September 2026. Advisory discovery artifact; no proof status or scheduling authority is changed.

## Visual specification

**Purpose.** Compare the repository's declared proof dependencies, recorded scoped results, queue changes, and exact computation outcomes. Test whether recent activity changes the universal source implications or mainly supplies restricted consumers and controls.

**Message being tested.** “The bottleneck is now concentrated at a small set of original-source compatibility implications.” This is a hypothesis to test against the plots. Node counts, colors, and queue sizes will not encode proof progress, success probability, or difficulty.

**Sources and filters.** Freeze the current committed graph, target, PLAN, all queue files, and the last 24 first-parent commits touching graph/queue state. Retain raw snapshot bytes and exact commit/SHA-256 identities. Add separately labelled reviewed worktree continuations, including the q>1 character-only no-go. Parse the three existing W16 `runs.json` records and the exact 50-variable/177-generator quotient; do not execute those solver inputs. Inspect local HPC directories only, recording file hashes and mtimes. Remote manifests and README counts are not raw run records and cannot establish current runtime state. Every extracted table records its source and field.

**Figures, axes and units.**

1. A deliberately dense proof-relation matrix: rows are declared claims/routes/operators, columns are their referenced prerequisites, and marks distinguish Boolean requirements, candidate-route links, evidence references, and research relevance. The ordering is structural and alphabetical, not a ranking. Labels retain exact identifiers and separate unresolved text gates. Matrix indices are nominal, with no distance interpretation.
2. A compact companion: candidate route expressions and their first declared requirements, alongside status histories for named universal/sector consumers. AND/OR structure and route scope are shown explicitly. This is a dependency view, not a certified complete proof tree.
3. A history plot: chronological commit snapshots on a categorical horizontal axis; counts of graph records and queue states on linear vertical axes; exact state transitions in a node-by-snapshot panel. Counts are repository records. Additions, deletions, edits, and promotions are distinguished; missing records are not failures.
4. A CAS plot: recorded variables versus generators for exact quotient presentations, and a run-by-run display of declared time caps or observed termination times in seconds. Timeout markers denote censored runs with no verdict; they are not completed runtimes. Saturated and unsaturated systems are separate series.
5. If exact quotient parsing succeeds, a dense equation/variable support matrix: generator number versus original variable order, with maximum monomial exponent in each variable. Its companion summarizes actual row support and target support, without interpreting sparsity as solvability. Frozen collector summaries permit summary-count plots; they do not supply raw run trajectories.

**Specification addendum before supplemental rendering.** Add a compact four-row support view (union of all generator supports, gamma, kappa, F; original variable order; binary presence symbols), alongside the independently checked free-coordinate criterion. Add a nominal table figure for six fresh, independently reviewed worktree results, retaining their scopes, result mtimes, base commits and hash prefixes. These additions use the same color/grayscale formats and do not add graph nodes or quantitative progress encodings.

**Layout and formats.** Use standalone PNGs with reproducible Matplotlib sources and CSV/JSON tables. Dense figures use at least 6,000 pixels on their long edge; companion figures retain readable labels at ordinary display size. Produce a grayscale rendering of every figure. Full resolution is intentional for dense views; the compact companion supplies the overview.

**Color and redundant encodings.** Use selected Okabe–Ito colors: blue `#0072B2`, orange `#E69F00`, purple `#CC79A7`, sky blue `#56B4E9`, black and gray. Shapes, hatching, line styles, text, and position repeat every categorical distinction. Use `cividis` only for ordered numerical exponents, with a labelled color bar. No red/green signaling. The palette and redundant-coding practice follow [Okabe and Ito's Color Universal Design guide](https://jfly.uni-koeln.de/color/) (read 25 September 2026).

**Acceptance checks.** Reconcile plotted totals to extracted rows; retain exact source versions; expose unknown/missing data; never assign a mathematical verdict to timeout or finite-field survival. Inspect every color and grayscale PNG at overview scale and inspect dense labels in enlarged regions. Check titles, units, legends, clipping, and matrix ordering. Record a visible observation and its cheapest falsification test. A mathematical clue must be tested with exact source equations; a no-clue outcome is acceptable.

## Source availability

The committed graph/queue base is **`7e1db32b30944d129a72fed76bbfc66fb66c661d`**. The 24 stored snapshots run from `d8e6952f4591741faedeaf6854de2a6246be9545` to that base, with commit times 25 September 2026, 06:29:32–13:24:49 CEST. Spacing on the history axis is categorical, not elapsed time. The initial capture occurred at 11:38:16 UTC; six named followups were then frozen separately. The [source manifest](source-manifest.json) records 467 exact source files, commit identities, byte counts, SHA-256 hashes and local file mtimes. For historical Git bytes, `committed_at` supplies the historical timestamp; the local mtime describes the working path at capture.

The first local inventory found 32 non-cache files under `hpc-algebra` and 23 under `hpc-generation`: code, manifests, task tables and README snapshots, with no raw JSON/JSONL run output. The controller subsequently supplied four local collector summaries. This audit read those files only. The summaries support the displayed totals and last reported states; they do not supply complete run trajectories or current remote state after collection.

| Frozen summary | Local mtime, UTC | SHA-256 prefix |
| --- | --- | --- |
| [HPC algebra](hpc-algebra-live-summary.txt) | 11:34:24 | `ea8de7569f63` |
| [acluster FF](acluster-ff-live-summary.txt) | 11:35:18 | `24abc94a6a8b` |
| [scluster FF](scluster-ff-live-summary.txt) | 11:35:17 | `c919534e0e2e` |
| [scluster CH1](scluster-ch1-live-summary.txt) | 11:35:16 | `3b591f02b20e` |

Full hashes and subsecond mtimes are in the manifest. A local mtime is not a discovery timestamp. Collector code was inspected but never executed here. No remote host, collector or active cluster job was contacted or altered.

## Findings

### Tested mathematical clue

The [dense support matrix](figures/equation-support.png) reveals one entirely empty generator column, `b0_0`, which reappears in gamma and F. The [compact support view](figures/support-companion.png) makes this visible without reading 177 rows. Exact rational extraction gives gamma 206 monomials in 40 variables, kappa 8 monomials in 9 variables, and F 1,567 monomials in 41 variables. These are expression counts, not estimates of computational difficulty.

The permitted fresh Luna child checked all 177 generators and the exact identities. Its [criterion and proof](clue-free-coordinate/result.md), [source freeze](clue-free-coordinate/freeze.json) and [checker](clue-free-coordinate/check_exact.py) are retained. The visual lead replayed the checker, independently checked gamma's coefficient with the plotting parser, and checked the coefficient-ideal argument.

Put \(x=b0\_0\), \(A=\mathbb Q[\text{the other 49 variables}]\), and let \(J\subset A\) be generated by the 177 rows. Then

\[
I=JA[x],\qquad \gamma=2x+\gamma_0,\qquad \kappa\in A,
\qquad F=\gamma\kappa.
\]

For every \(m\ge1\),

\[
F^m\in I\quad\Longleftrightarrow\quad\kappa^m\in J.
\]

The coefficient of \(x^m\) in \(F^m\) is \(2^m\kappa^m\); the rational unit 2 proves necessity, and ideal closure proves sufficiency. A support heatmap alone would not supply this unit premise or a nonmembership conclusion. **Whether any power of kappa lies in J remains unresolved.** The existing exponent-11 transfer applies only after such membership is certified; it would then give the corresponding power in the original 296-row ideal.

The nine variables are `a1_0, a1_3, a2_5, b1_0, b1_3, b2_5, b3_7, b4_9, b5_11`. All other 49 variables lie in one generator-incidence component. Their connectedness blocks an inference that the nine-variable support is already an independent equation block.

**Cheapest completed falsification test:** search every exact generator for x and check the x-coefficient of gamma. This would break the proposed criterion if an omitted generator used x or the claimed coefficient were not a unit. Both checks passed. The next distinct algebraic test is an exact, traceable contraction \(J\cap\mathbb Q[\operatorname{supp}(\kappa)]\), or a direct row certificate for one \(\kappa^m\). Deleting the other 40 variables or testing only a selected block does not compute that contraction. No new full-ring Groebner search was launched.

### Patterns and falsification tests

| Visible pattern | Exact interpretation | Cheapest falsification or next check |
| --- | --- | --- |
| [History](figures/history.png): W16 scoped PASS records rise 8→44; two W16 OPEN rows remain flat. | The graph grows 141→191 records, including 50 additions after the baseline. There are 35 content edits and no recorded status changes in this window. `W16_INTEGRALITY` and `W16_SCOPE_ASSEMBLY` stay OPEN in all 24 snapshots. | Inspect the raw node records at every stored commit, especially edited parent statements. This check confirms the literal status claim; it cannot establish that source mathematics made no progress. |
| [Proof matrix](figures/proof-matrix.png): a large evidence-reference block sits below a much smaller Boolean core. | 245 displayed objects and 524 typed relations: 443 evidence references, 65 Boolean requirements, 10 candidate-route links, 6 research-relevance links. The objects include 14 unresolved text gates and 7 external references. | Reclassify any mistakenly typed edge from the original YAML. To claim a small complete bottleneck, first certify route coverage and all omitted implications; the matrix does not supply that theorem. |
| [Queue/history](figures/history.png): W16 queue count jumps 53→81 at `c28e7063`. | This is capsule creation and dispatch bookkeeping. `done`, `blocked`, `narrowed` and `retired` are queue states, not mathematical statuses. | Compare exact job IDs and state fields before and after the commit. The 28-record increase is reproducible and supplies no proof-progress measure. |
| [CAS records](figures/cas-runs.png): carriers shrink while every run ends without a verdict. | Ten attempts: nine timeout records show a 120-second cap, and one records termination at 127 seconds after its intended 120-second cap. Neither a basis nor a power-membership verdict was produced. The unsaturated 50/177 carrier is a nilpotent quotient with conditional transfer. | Inspect the frozen run records and any referenced certificate output. No certificate is recorded. A focused kappa identity would add information beyond another capped basis attempt. |
| [Fresh results](figures/fresh-results.png): six reviewed source-side packages retain explicit restrictions. | Two narrow coefficient compatibility; three rule out a proposed shortcut; one is a selected-block countercontrol. None discharges full exact-J/source compatibility. | Check each scope against its independent review, particularly whether all coefficient rows and one unchanged source pair are retained. The [catalog](data/followup-catalog.csv) links the exact frozen results and reviews. |
| [Cluster summaries](figures/cluster-snapshots.png): C reaches shallower reported layers as k grows, while declared final depth grows. | This is a single censored GF(p)/conditional snapshot. It shows which computations are unfinished; it does not compare intrinsic difficulty or prove characteristic-zero exclusion. | Compare two runs at the same layer, prime and budget using raw logs. Those matched trajectories are unavailable here. |
| The same plot shows eight CH1 flags, all with `cleanB=0`, but only three with `cleanA=0`. | The collector flags `complete AND (cleanA=0 OR (nofold AND cleanB=0))`. Five flags therefore retain clean-A chambers. | Inspect the frozen `hpc-generation/collect.py` predicate. Completed: the disjunctive filter explains the pattern; no new chamber theorem follows. |

The FF summaries contain 9,369 acluster and 9,970 scluster records. Their two replay-confirmed abstract node-rule seeds have `(n,s,mu,D)=(5,6,6,1)` and `(8,9,9,2)`. Both explicitly have `in_class=False`. The CH1 summary contains 1,000 records. These counts concern abstract actions, curves or finite-field systems; none is an actual characteristic-zero polynomial Keller source. Even an abstract `in_class=True` value would not by itself construct such a source.

### Strategy implication

The plots support **“scoped records accumulate while the declared universal source obligations remain open.”** They do not establish that a small, complete set of compatibility implications now suffices for unrestricted JC2. Route coverage, unknown gates and external references prevent that stronger reading. The source-side coefficient narrowings also show why “the producer is static” is too strong as a mathematical statement: its recorded status is static, while its constraints have been sharpened.

The closest earlier controls retain their limits. The all-chart intersection identifies the ordinary normalization A; under the admitted nonempty missing-boundary hypothesis, A is strictly contained in S, and source finiteness stays open. Here `x=t^(-L)` has its pole at the **missing** boundary `t=0`; the reciprocal `1/x` has its pole at the **retained** source divisor `x=0`. The separate delta-one computation supplies a full zero-J control and only initial rows for nonzero kappa. Neither changes the fixed-profile CAS timeout into a source exclusion.

Keep source compatibility as the main direction. The useful change within the fixed-profile computation is to target kappa in the 49-variable ideal, with a certificate that survives the documented transfer. This is more specific than repeating a Groebner timeout, a selected nilpotence block, a deck-character test or trace cancellation. It is still one fixed-profile task, not a universal W16 reduction.

For the controller's next review, the only proposed queue/doc change is to add this exact criterion and its remaining certificate requirement to the existing fixed-profile nilpotence capsule, followed by a separately scoped contraction/identity test if warranted. No graph, queue, PLAN, target, status or prior was edited. The six fresh packages remain dated reviewed evidence with their existing scopes.

## Outputs and visual inspection

Every complete color and grayscale output was opened and inspected. The dense matrix and support figures were also inspected through [lossless pixel crops](inspection/manifest.json), which retain the original pixel boxes and source hashes. The controller separately reported inspection of the high-resolution proof, history, support, CAS and cluster views and confirmed the literal status interpretation. The [compact frontier](figures/frontier-companion.png) and [support companion](figures/support-companion.png) remain readable without dense-figure zoom.

| Figure | Color | Grayscale | Pixels |
| --- | --- | --- | --- |
| Full proof/evidence relation matrix | [PNG](figures/proof-matrix.png) | [PNG](figures/proof-matrix-gray.png) | 9,280 × 9,280 |
| Frontier and candidate-route companion | [PNG](figures/frontier-companion.png) | [PNG](figures/frontier-companion-gray.png) | 4,180 × 2,640 |
| Graph, queue and W16 node history | [PNG](figures/history.png) | [PNG](figures/history-gray.png) | 6,300 × 6,000 |
| Exact CAS carriers and censored run records | [PNG](figures/cas-runs.png) | [PNG](figures/cas-runs-gray.png) | 5,000 × 2,500 |
| Exact equation/variable support | [PNG](figures/equation-support.png) | [PNG](figures/equation-support-gray.png) | 7,130 × 8,370 |
| Frozen cluster summaries | [PNG](figures/cluster-snapshots.png) | [PNG](figures/cluster-snapshots-gray.png) | 6,750 × 4,860 |
| Free-coordinate criterion companion | [PNG](figures/support-companion.png) | [PNG](figures/support-companion-gray.png) | 4,560 × 2,400 |
| Six fresh scoped results | [PNG](figures/fresh-results.png) | [PNG](figures/fresh-results-gray.png) | 5,500 × 3,000 |

Inspection found and repaired three defects: overlapping labels at CAS points 51/178 and 53/180; a grayscale map that initially confused exponent one with absence; and an automatic symlog range that displayed negative chamber counts. Final support grayscale uses three distinct nonwhite shades for exponents 1–3 and reserves white for absence. Final legends, labels, units, hatching and marker differences were checked. Dense overview labels intentionally require enlargement; no axis distance in the proof matrix measures mathematical distance. Color-vision simulation was not used; the documented palette and redundant encodings were used throughout.

## Reproduction and acceptance

Run from this directory, using the frozen sources already supplied:

```bash
python3 extract_data.py
python3 freeze_followups.py
timeout 120s python3 equation_support.py
timeout 120s python3 clue-free-coordinate/check_exact.py
timeout 120s python3 render_plots.py
python3 render_inspection.py
timeout 120s python3 check_package.py
```

The default extraction reads `raw/` and the manifest. `--capture` is deliberately omitted: it would take a new snapshot. No command above executes a source collector, remote command or Groebner basis. The renderer also accepts `--only NAME` for each of the eight named figures.

The exact [tables](data/), [source manifest](source-manifest.json), [render manifest](render-manifest.json), [checks](data/package-checks.json), [clue-check output](data/clue-check-output.txt), [extraction script](extract_data.py) and [plot source](render_plots.py) are retained. The checks reconcile all 467 source hashes, all 24 raw graph states, typed graph counts, the ten no-verdict CAS records, collector totals, the exact unit coefficient, the child certificate and all 16 complete PNG hashes/dimensions. Package versions are recorded in `data/package-checks.json`. The complete evidence and output set is pinned by `package-freeze.json`.

`python3 freeze_package.py` verifies that final file set and its uncommitted patch digest. Its `--capture` option was used once to create the freeze; it is omitted when reviewing the existing package.

This package is advisory and uncommitted. It yields a tested algebraic criterion and a precise remaining membership question. It yields no new source, no full-system verdict and no JC2 status promotion.
