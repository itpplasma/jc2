# JC2 and jc2-formal: full review, criticism and take

Reviewer: Claude (Fable 5.1), 19 September 2026, 08:00 to 09:00 CEST.
Scope: `~/proj/jc2-formal` at `main@fae76eb` and `~/proj/jc2` at `main@c6e6c6c6`.
Everything below was read from the repositories or executed locally in this
session. Where I state a mathematical opinion, I say so. Where I cite
literature outside the project's verified bibliography, I mark it as
unverified by me and ask that it be resolved through Crossref before use,
in line with `docs/literature.md`.

## 0. Summary

1. The Lean tree is sound at head: `bash scripts/verify.sh` passed locally
   at 08:31 with 995 axiom reports, zero proof-escape tokens, only the three
   allowed axioms. Before this run the local `verification.log` dated from
   18 September 14:13 and predated every R27 to R30 module.
2. GitHub CI has not run a single job since at least the last 40 pushes. The
   annotation says the account's payments failed or the spending limit is
   exhausted. The formal repository's "continuous" verification is therefore
   local-only and had no receipt at head until this session.
3. The formal repository lags research by one commit (note 36/37, the g7
   fingerprint). Nothing in that commit is worth porting; only the pin and
   one ledger sentence should move.
4. The research side's evidence discipline has a hole at the root of the
   q=3 chain: the 24-unit polar budget (note 13), the `[6]` and `[5,1]`
   closures and the first-band exclusion are AUTHOR-PROOF with review
   pending and their checkers are not frozen in the gate, while fifteen
   downstream leaves carry Luna reviews and frozen digests. `PLAN.md` states
   these bases are "closed with independent Luna review". The graph says
   otherwise. 39 live checker-bearing nodes are ungated.
5. The q=3 cell `(u,v;r)=(2,3;2)` is not an admissible counterexample cell:
   Heitmann's `gcd(deg P,deg Q) >= 16` excludes it, as R30 note 00 itself
   states. The last 24 hours produced about fifteen research notes and
   1,300 Lean lines of partition-by-partition arithmetic inside this
   excluded cell. Note 00's declared purpose, extracting rules that replace
   partition-by-partition calculation, is not what is being done.
6. The mathematically valuable content of the R30 programme is real but
   is being rediscovered instead of imported: the "fiber-labelled polar/delta
   budget" is the classical theory of critical values at infinity (Suzuki,
   Ha and Le, Broughton, Siersma and Tibar, Parusinski), and the "toric
   critical defect" is Bernstein and Kouchnirenko. Importing those theorems
   as interfaces would give the uniform budget the PLAN lists as target (i)
   and (ii) without another week of cell arithmetic.
7. Every q=3 closure is P-only. Briancon's polynomial (top form `x^4 y^6`,
   no critical points) shows a P-only argument cannot be uniform. The mate
   Q enters the current programme only through R28 "filters". I propose a
   concrete coupled identity (Riemann-Hurwitz for Q on each fiber component
   of P) that is uniform, exact, checkable on the q=3 laboratory today, and
   certificate-shaped for Lean.
8. Calibration at the next decidable step: uniform fiber budget from
   literature within two weeks 0.5; a P and Q coupled identity that adds a
   constraint not implied by R17 residues within a month 0.15; unrestricted
   JC2 from the present programme within three months at most 0.03.

## 1. What was checked and how

- Formal dashboard: `PLAN.md`, `docs/proof-graph.yaml` (1,154 lines),
  `docs/r27-r30-formalization-provenance.yaml` (837), `docs/module-status.md`
  (1,389), `docs/readiness.md`, `AGENTS.md`, the untracked `CLAUDE.md`.
- Research dashboard: `AGENTS.md`, `PLAN.md`, `docs/proof-graph.yaml`
  (3,941 lines, 295 nodes), `docs/route-ledger.md` tail, `docs/literature.md`,
  `docs/critical-review-20260918.md`, `docs/unorthodox-ideas.md`,
  `docs/target.md`, `scripts/frozen-checks.yaml`.
- Research notes read in full or in their statement sections: r24 note 13
  (polar budget), R30 notes 00, 22, 30, 31, 34, 36, 37 and the g7 checker.
- Executed: `python3 scripts/gate.py --fast` and `--list` in jc2 (exit 0,
  54 FROZEN, 39 UNFROZEN); the four Python steps of `scripts/verify.sh`
  and then the full `bash scripts/verify.sh` in jc2-formal (PASS);
  `gh run list` and the failed job's annotations; Zotero (no Jacobian
  items) and brain recall (no notes) for local prior knowledge.
- Cross-checks written ad hoc: every research SHA cited in the formal docs
  resolved against jc2 history; every `research/...` path in the formal
  docs tested for existence; every Lean module named in the provenance
  tested for existence; every frozen checker scanned for imports of other
  worker scripts missing from its digest list; the (formal_status,
  independent_formal_review) pairs of all formal nodes tabulated.

## 2. State of play

### 2.1 Research repository

| quantity | value |
| --- | --- |
| nodes in canonical graph | 295 |
| AUTHOR-PROOF / OPEN / INDEPENDENT-PASS / EXACT-COMPUTATION-SCOPED / PROVED | 111 / 56 / 41 / 32 / 2 |
| `review:` pending / review file / no field | 180 / 70 / 45 |
| live checker-bearing nodes not gated (UNFROZEN) | 39 of 93 |
| commits per day, 12 to 18 September | 190, 105, 311, 893, 656, 317, 338 |
| primary frontier | `R27_Q3_SUBMERSION_COUPLED`, OPEN |
| newest node | `R30_Q3_TWO_TWO_ONE_ONE_G7_FINGERPRINT`, INDEPENDENT-PASS |

The 18 September master review counted 0 PROVED HERE of 92 nodes and 31
AUTHOR-PROOF. One day later the graph has 295 nodes, 111 AUTHOR-PROOF and 2
PROVED. The ratio of unreviewed to reviewed mathematics has not improved;
the volume has tripled.

### 2.2 Formal repository

| quantity | value |
| --- | --- |
| Lean files / lines under `JC2Formal` | 170 / 48,656 |
| R27 / R28 / R29 / R30 lines | 413 / 249 / 2,035 / 3,078 |
| R30 fixed-cell `Q3*` lines vs generic infrastructure | 1,308 vs 1,770 |
| `verify.sh` at head | PASS, 995 axiom reports, about 65 s wall time |
| CI runs succeeded in the last 40 | 0 |
| consumed research SHA / actual head | `3064df58` / `c6e6c6c6` |
| nodes kernel-checked with fresh Luna review | 28 |
| kernel-checked nodes with review pending | 1 (`faithful_conditional_assembly`) |

The conditional assembly `Atlas/FullJC2FaithfulAssembly.lean` remains the
honest endpoint: coverage + U1 provider + H9 + H10 imply the Challenge. None
of the R27 to R30 modules is on the path to that endpoint yet; they are
scoped arithmetic and certificate consumers waiting for interfaces.

## 3. Technical findings, formal repository

Severity: A blocks trust or the definition of done; B is wrong or misleading
state; C is hygiene.

### F1 (A). Continuous verification does not exist

`.github/workflows/lean.yml` runs `lean-action` plus `scripts/verify.sh` on
every push. The last 40 runs all failed in three to five seconds with the
annotation "The job was not started because recent account payments have
failed or your spending limit needs to be increased". Even with billing
fixed, the workflow builds Mathlib from source on a hosted runner without
`lake exe cache get`, so it will time out. Section 9 of `CLAUDE.md`
("run the repository verification required by the current policy") is
currently satisfied only by someone's local run, and until 08:31 today no
local run at head existed in this checkout (the log had 863 reports against
992 expected and predated `VerifyR27R30.lean`).

Fix: (a) restore billing or move to a self-hosted runner; (b) add the Mathlib
cache step; (c) until CI is green, commit a verification receipt on every
integration: research SHA, formal SHA, `sha256(verification.log)`, report
count, date, host. Put it in `docs/readiness.md` or a new
`docs/verification-receipts.yaml`. The receipt is the only evidence that
the "verified snapshot" commit messages of 19 September refer to anything.

### F2 (B). Stale pins inside the live dashboard

- `PLAN.md` row `jc2-formal | main@76112215` is self-referential and stale
  by construction (head is `fae76eb`). Drop the formal-SHA row or write
  "this commit".
- `docs/proof-graph.yaml:650` says "current research head 9ca14205". The
  header and provenance say `3064df58`. Per-node prose that names "the
  current head" rots every hour. Keep the head in exactly one place
  (`repositories.paper.revision`) and let nodes carry only
  `upstream_review_commit`.
- Head is now `c6e6c6c6`; the pin should move with the next sync.

### F3 (B). Dangling research path

Six references name
`research/r30-general-polar-rules/check_q3-two-two-two_two_zero_genus_g6.py`
(`docs/proof-graph.yaml:530,613`; provenance lines 374, 391, 408, 425).
The file is `check_q3_two-two-two_two_zero_genus_g6.py` (underscore after
`q3`). A path-existence check should be part of `scripts/status.py --check`.

### F4 (B). The terminal conditional consumer has never been reviewed

`faithful_conditional_assembly` is `kernel_checked_trust_zero` with
`independent_formal_review: pending`. It is the one module that will carry
the final theorem. Schedule the fresh Luna statement-fidelity review now,
while the interface is quiet; it is the cheapest review in the repository
with the largest downstream weight.

### F5 (C). `CLAUDE.md` is an untracked full copy of `AGENTS.md`

jc2 tracks `CLAUDE.md -> AGENTS.md` as a symlink. Do the same here, or add
the file to `.gitignore` deliberately. An untracked instruction file that
silently diverges from the tracked one is a future incident.

### F6 (B). Effort allocation against the stated anticipatory rule

Of the 3,078 R30 lines, 1,308 are fixed-cell `Q3*` arithmetic for a cell
that the research repository's own note 00 declares inadmissible (section
5.1 below). The reusable part (Hermite jets, affine transport, polar Euler,
power-series chain rule, contact ideal certificates, toric determinant) is
1,770 lines and is the part that will survive a change of cell. `CLAUDE.md`
section 6 asks to "freeze interfaces around the smallest faithful missing
theorem rather than around today's implementation details". Three separate
modules (`R29/GenusDeltaBudget`, `R30/Q3TwoTwoTwoOneZeroGenusDelta`,
`R30/Q3TwoTwoTwoTwoZeroGenusDelta`, `R30/Q3TwoTwoOneOneBudget`) instantiate
the same four-line arithmetic (genus 15, corner delta 6, at most two
components, capacity 10, contact to delta by `I/2`, companion delta 2).
Fold them into one `FiberCapacity` structure with a generic theorem
`contacts -> deltas -> capacity violation`, and instantiate the cells.
That is the interface the uniform theorem will need; the cell instances are
then ten lines each.

### F7 (C). Note 36/37 needs no port

The g7 fingerprint is metadata (degree 23, term counts 993 and 1289,
denominator supports). It carries no statement a downstream theorem can
consume. Record it as "irrelevant to the formal boundary", move the pin,
and add "note 36 supplies exact cubic-jet g7 fingerprints" to the
`[2,2,1,1]` ledger row. Formalizing fingerprints would be the worst
possible use of Luna time.

### F8 (C). `first_open_cut` does not name the live research target

The formal graph's `first_open_cut` is `[rns_uniform_residual_exclusion,
r30_hermite_gap, r30_contact_capacity]` and `final_unrestricted.depends_on`
omits `r30_fiber_labeled_polar_delta_programme`, which upstream now calls
the active mathematical frontier. Add the dependency, or state why the
contact-capacity node subsumes it.

### F9 (C). `9 <= I0,I1 <= 15` is correctly not consumed

Checked: the stronger range appears only as "remains open" in the formal
docs and nowhere in Lean. Good. Keep it that way until upstream reviews it.

## 4. Technical findings, research repository

### R1 (A). The base of the q=3 chain is unreviewed and ungated

Graph fields at `c6e6c6c6`:

| node | status | review | frozen |
| --- | --- | --- | --- |
| `R27_Q3_SMALLEST_POLAR_BUDGET` (the 24) | AUTHOR-PROOF | pending | no |
| `R27_Q3_SIXFOLD_OPPOSITE_FACE_EXCLUSION` (`[6]`) | AUTHOR-PROOF | pending | no |
| `R27_Q3_FULL_FIVE_ONE_EXCLUSION` (`[5,1]`) | AUTHOR-PROOF | pending | no |
| `R27_Q3_FIRST_BAND_SUBMERSION_EXCLUSION` | AUTHOR-PROOF | pending | no |
| `R29_Q3_FOUR_TWO_EXCLUSION` (`[4,2]` umbrella) | OPEN | file | no |
| `R30_Q3_SPLIT_SIMPLE_CLOSURE`, `R30_Q3_C0_DOUBLE_P7_FILTER`, `R30_Q3_SIMPLE_AT_DOUBLE_R10` | EXACT-COMPUTATION-SCOPED | file | no |
| `R29_Q3_FOUR_ONE_ONE_FRONTIER` | EXACT-COMPUTATION-SCOPED | file | no |
| `R30_POLAR_BRANCH_EULER_IDENTITY`, `R30_SHARED_BAND_ZERO_BUDGET` | AUTHOR-PROOF | pending | no |
| fifteen `[3,*]`, `[2,2,2]`, `[2,2,1,1]` leaves | INDEPENDENT-PASS | file | yes |

`PLAN.md` item 1 status line: "`[6]`, `[5,1]`, `[4,2]`, `[4,1,1]`, `[3,3]`,
`[3,2,1]`, and `[3,1,1,1]` are closed ... with independent Luna review".
For `[6]`, `[5,1]` and the budget itself the graph says review pending. For
`[4,2]` the umbrella node is OPEN and the closure is distributed over three
scoped nodes with review files but no frozen digests. Every downstream
INDEPENDENT-PASS consumes the 24-unit budget as a hypothesis. A reviewer who
finds an error in note 13's `27` or `30` invalidates all fifteen leaves at
once. This is the single highest-leverage review in the project and it has
not been done.

Fix: one review sprint on notes 13, 14/16 (`[6]`), 17/18 (`[5,1]`) and
11/12 (first band); freeze their checkers; make the gate fail on an
UNFROZEN live node that has a checker; align the PLAN status line with
the graph. The drift check enforces the single-dashboard rule but not
PLAN-versus-graph review consistency; add that check.

### R2 (B). Frozen digests miss imported worker code

`check_q3_two-two-one-one_g7_fingerprint.py`,
`..._g5_projection.py` and `..._g5_generic_saturation.py` load
`check_q3_two-two-one-one_g5_interpolation.py` through `importlib` and
execute its `SAGE_WORKER` string. Their frozen entries digest only their
own three files. A change to the interpolation worker unfreezes the
interpolation node but leaves the three derived nodes FROZEN with a stale
PASS. Add the imported file to each derived entry's `files:` (the note-37
review already records its hash by hand, which shows the reviewer noticed).

### R3 (B). `[2,1,1,1,1]` has no node

`R27_Q3_FULL_FIVE_ONE_EXCLUSION.boundary` lists `[2,1,1,1,1]` among the
remaining partitions. No node, note or PLAN line addresses it. If the cell
is being closed as a laboratory, say so and stop; if it is being closed as
a cell, it is not closed.

### R4 (B). Dashboard date and cadence

`PLAN.md` is headed "18 September 2026" while item 1 carries a 19 September
status. Section 5 of the master review limited retargets to two per day and
made review a later pass. The later pass is now the problem: 180 nodes
pending. Velocity (about 300 to 900 commits per day) is not the measure;
the review backlog is.

### R5 (C). Note 36 is fine as stated

I checked the order-of-exactness argument: the true critical graph differs
from the cubic jet by `O(s^4)`; on the approximate graph the stationarity
residual is `O(s^4)`; the linear and quadratic corrections to the critical
value are therefore both `O(s^8)`, so the order-seven coefficient is exact;
`G = 4 Psi - s Psi_s` gives the multiplier `4 - 7 = -3`. The review's
wording repair (which legal factors are inverted) was necessary and correct.

## 5. Mathematical criticism

### 5.1 The laboratory is inside the excluded region

The normalized smallest cell is `(u,v;r)=(2,3;2)`, `P = x^4 Psi(1/x,y)`,
top form `x^4 y^6 = H^2` with `H = x^2 y^3`, so `deg H = u+v = 5` and, by
the U5 identification `deg H = gcd(deg P, deg Q)` that `docs/literature.md`
section B.0 records as checked on 17 September, `gcd = 5 < 16`. Heitmann
1990 (with the 1993 corrigendum, read in primary text per the same section)
excludes every such pair. R30 note 00 states this plainly: "a
mechanism-testing family, not itself an admissible minimal counterexample
cell". `PLAN.md` item 1 does not say it, and the 19 September work
(notes 22 to 37, seven checkers, 1,300 Lean lines) is precisely the
"partition-by-partition calculation" that note 00 says the programme
exists to replace.

Consequences.

- Closing `[2,2,1,1]` generic `S != 1`, and `[2,1,1,1,1]`, contributes
  nothing to JC2 under any evidence class. The only legitimate output of
  the cell is a rule that has been shown to hold at a second, admissible
  weight (note 00 section 4 does exactly one such test, `(u,v)=(2,19)`,
  for the selected-infinity formula).
- A stopping rule belongs in PLAN: the laboratory closes when (a) the
  uniform selected-infinity formula, (b) the uniform opposite-face formula,
  (c) the fiber-labelled capacity, and (d) the Hermite cokernel class have
  each been stated for general `(u,v;r,s)` and tested at one admissible
  weight. Further partition closures are then diary entries.
- The formal side should stop porting cell certificates beyond what is
  already merged and spend Luna time on the generic interfaces (F6).

### 5.2 P-only versus Keller

Every q=3 result is a statement about `P` alone: "no critical-point-free
source in this normalized family". Briancon's polynomial (top part
`x^4 y^6`, critical-point-free; Artal Bartolo, Cassou-Nogues, Luengo 1993
give infinite families) proves that a P-only argument cannot be uniform
without using the RNS shape, and the arbitrary-depth shadow control
(r24 note 09) proves that the RNS shape at any bounded depth is also not
enough: a fixed source has mates shadowing the reduced Keller rows to any
depth. The mate must enter through an invariant that grows with `deg Q`.
The present programme lets Q in only as "R28 mate-sensitive filters" for
survivors that do not exist yet. That is the wrong order: the mate coupling
is the theorem, the P-side budget is the bookkeeping.

### 5.3 What the fiber-labelled budget actually is

Note 31's local identity (`ord_gamma(f_c) = N_gamma` or `M n_gamma`
according to whether `c` equals the resonant value `K_gamma`) is the
statement that the polar branches with `N_gamma > M n_gamma` are exactly
the branches carrying vanishing cycles at infinity of the fiber `P = K_gamma`.
The "delta charged to the fiber carrying `K`" is the Milnor number at
infinity `lambda_K` of that fiber. The classical results are:

- Suzuki 1974 and Ha and Le 1984: for `P` in `C[x,y]`, the Euler
  characteristic of the fiber `P = c` jumps by `mu_c + lambda_c` at
  atypical values, with `lambda_c` computable from the branches at
  infinity; `chi(generic fiber) = 1 - mu - lambda` with `mu = 0` for a
  Keller `P`.
- Broughton 1988: tameness and the global Milnor fibration.
- Siersma and Tibar 1995, Parusinski 1995: isolated singularities at
  infinity, the vanishing cycles at infinity, the bifurcation set.
- Nemethi and Zaharia 1990, Kouchnirenko 1976: under Newton
  non-degeneracy the total `mu + lambda` is a Newton-polygon number.
- Bernstein 1975: the torus lattice determinant in R30 note 09
  (`N_crit = a k r + b`) is a mixed volume.

None of these is in `docs/literature.md`. Their exact hypotheses (isolated
singularities at infinity, non-degeneracy) are where the RNS shape must be
checked, and the repository's own rule "a literature theorem is not a
verified applicability" applies. But the shape of the uniform theorem the
PLAN calls target (i) and (ii) is already published, and the polar budget
`81 - 27 - 30 = 24` is a special case of it. Importing these as
`docs/literature-statements.yaml` interfaces is a two-day task and replaces
the derivation of the numbers `27`, `30`, `15`, `6`, `2` cell by cell.

### 5.4 The component bound is the weak link, and it has a uniform fix

Note 22's "at most two global components" is a fixed-cell fact. Uniform
version: for a critical-point-free `P`, every component of every fiber is a
smooth affine curve, hence non-compact, hence has at least one place at
infinity. So `#components <= #places at infinity`, and the places at
infinity of `P = c` are read off the Newton polygon (lattice lengths of the
face edges, with the corner branch structure the RNS already records). That
gives the component cap from literal Newton data, which is exactly what
note 31 says a uniform theorem must do. It also shows why the cap is `2`
in the cell: two corners, one branch each.

### 5.5 Hermite compatibility: what would count as a proof

The R30 toy models show that jets at distinct roots of a shared
finite-degree coefficient band are coupled. Note 30 is the falsifier that
matters: a legal exact germ with contacts `(6,6)` and distinct `K` values
satisfies all generic g5 equations. So "g5-only emptiness" was never a
theorem candidate, and a dimension count is not one either. What would
count: an explicit left-nullspace functional `ell` of the confluent
Vandermonde map `(native coefficients) -> (required jets at the marked
roots)` whose value on the forced jet vector is a polynomial in the packet
data that is a unit times a power of the leakage `lambda`. That statement
is uniform, and it is certificate-shaped: `ell(forced jet) = u * lambda^k`
is a polynomial identity Lean can check by `ring`. The project should aim
the CAS at computing `ell` symbolically for general band degrees, not at
saturating another g6/g7 system. If `ell` vanishes on a positive-dimensional
legal locus, that locus is the next stratum and the cell arithmetic
restarts there with a reason.

### 5.6 A coupled identity that uses Q: Riemann-Hurwitz on fibers of P

For a Keller pair, `J(P,Q) = kappa != 0` says `dQ` is nowhere zero on every
fiber `C_c = {P = c}`. So on every irreducible component `C` of `C_c`,
`Q|_C : C -> A^1` is unramified. Let `Cbar` be the normalization of the
closure, `g(C)` its genus, `d_C = deg(Q|_C)`, and `e_p` the ramification
index of `Q` at each place `p` of `Cbar` at infinity (where `Q` has a pole
or a finite limit). Riemann-Hurwitz with all ramification at infinity:

    2 g(C) - 2 = -2 d_C + sum_{p at infinity} (e_p - 1).

Everything on the right is local data at the two corners of the Newton
polygon and is fixed by the RNS face and endpoint data (`f = H_E^r`,
`g = H_E^s`, the Q-limits on split clusters that R17/R22 already prove
finite). The left side is the same genus that the fiber-labelled delta
budget bounds from the P side. Subtract the two and you get, for every
`c` and every component, a relation between the polar contacts on that
fiber and the mate's ramification at infinity on the same fiber. That is
one equation per fiber component with `deg Q` inside; it is uniform; it
does not aggregate different `K` values into one fiber; and each instance
is an exact intersection-number identity.

Falsifiers (must be run before believing it does anything):

- the Kummer controls `P = C^r`, `Q = C^s + Z/(r C^(r-1))` (rational Q, so
  the identity must be applied only to polynomial Q and the control must
  fail the polynomiality hypothesis, not the identity);
- the common-power control `P = H^3, Q = H^5` (Jacobian zero, fibers
  reducible; the identity holds trivially, which tests the component
  bookkeeping);
- Briancon's `P` with no mate (the identity does not apply; the P-side
  budget must be consistent with it);
- the q=3 shadow family of r24 note 09 with its explicit mates of growing
  degree: the identity must hold for each mate and the right side must
  grow with `s`.

First decidable step: take the closed `[3,2,1]` or `[2,2,2]` packet, attach
the literal R28 mate data (or the shadow-family mate), and compute both
sides exactly on the fibers `P = K_i`. If the P-side genus and the
Q-side genus disagree for every mate, the cell is closed by a coupled
argument for the first time. If they agree, the identity is a consistency
check and not a closer, and that is worth knowing in one afternoon.

### 5.7 The residue mechanism and the trace-residue bridge

The 18 September review identified the residue mechanism (`Q dP + kappa x
dy = dR`, one local scalar per branch at infinity) as the only mechanism
that ever closed a sector, and made the trace-residue bridge (K1) the
primary lane. Today's PLAN calls trace-residue a "supporting observable"
and the node `R27_TRACE_RESIDUE_BRIDGE` is OPEN with no note since. The
demotion happened without a REFUTED or PROVED node in between, which the
review's own rule 2 says makes it a diary entry. I would restore K1 to
co-primary. Section 5.6 is a Riemann-Hurwitz restatement of the same
exactness input; the residue at a place at infinity of `x dy` on a fiber
and the ramification of `Q` there are the two faces of one local
computation, and the trace formula of K1 sums them over the fiber.
The boundary node `R17_RESIDUE_METHOD_BOUNDARY` says the next scalar needs
native rows beyond the first face; Riemann-Hurwitz needs only `e_p`, which
the first face and the endpoint data determine. That is why I think 5.6 is
the cheaper first test.

### 5.8 Calibration at the next decidable step

| step | P | horizon | note |
| --- | --- | --- | --- |
| Base review (notes 13, 14/16, 17/18, 11/12) passes without repair | 0.75 | 3 days | the 27/30 counts are exact resultant orders; the risk is in the "no common component" and translation-covariance steps |
| Uniform fiber budget stated from Suzuki/Ha-Le/Broughton with Newton data, tested at `(2,19)` | 0.5 | 2 weeks | mostly literature import plus one exact test |
| Hermite cokernel functional `ell` computed symbolically for general band degrees and found proportional to `lambda` | 0.2 | 3 weeks | the honest crux of R30 |
| Riemann-Hurwitz coupling (5.6) gives a constraint not implied by R17 residues on the q=3 laboratory | 0.15 | 2 weeks | cheap to falsify |
| A P and Q coupled mechanism with unboundedly many independent constraints exists in the repository | 0.1 | 1 month | required for any uniform closure |
| Unrestricted JC2 from the present programme | <= 0.03 | 3 months | unchanged from the 18 September estimate; the day's work did not move it |
| Formal: generic `FiberCapacity` interface plus reviewed conditional consumer | 0.9 | 1 week | pure engineering |
| Formal: genus/delta step becomes a kernel-checked theorem rather than a hypothesis | 0.05 | 6 months | Mathlib has no curve genus, normalization delta or Riemann-Hurwitz for plane curves that I know of; check before planning |

## 6. Ledger: what to try, with falsifiers and cost

T1. Review the base (R1). Cost: one Luna day. Gives: the fifteen leaves
become conditional on reviewed hypotheses instead of unreviewed ones.

T2. Freeze all live checkers; gate fails on UNFROZEN live nodes; add
imported worker files to digests (R2). Cost: two hours. Gives: the frozen
evidence bundle means what it says.

T3. Import the critical-values-at-infinity theorems as interfaces (5.3).
Write `docs/literature-statements.yaml` entries for Suzuki 1974, Ha and Le
1984, Broughton 1988, Siersma and Tibar 1995, Nemethi and Zaharia 1990,
Kouchnirenko 1976, Bernstein 1975, with the exact hypotheses. Check
Newton non-degeneracy of the RNS family at a face; where it fails, that is
the "exceptional native strata" note 09 already flags. Cost: two days.
Gives: uniform targets (i), (ii), (v) in one statement, plus a check that
`24` is the predicted number.

T4. Uniform component cap from places at infinity (5.4). Cost: one note,
one checker computing lattice lengths of face edges. Falsifier: the
`(32,48)` near-Keller control and the nodal target pairs must satisfy the
cap.

T5. Riemann-Hurwitz coupling (5.6) on the closed q=3 packets with the
shadow-family mates. Cost: one afternoon of Sage. Falsifiers listed there.

T6. Hermite cokernel functional (5.5). Compute the confluent Vandermonde
with linked tails for general band degrees `(deg B, deg C, deg D)` as a
symbolic matrix; compute its left kernel; evaluate on the forced jet.
Falsifier: note 30's germ must lie in the zero locus of `ell` at the g5
level and leave it at g6. Cost: one week. Gives: the first uniform
statement of R30 that is certificate-shaped.

T7. Stopping rule for the laboratory (5.1). One PLAN paragraph. Cost:
zero. Gives: no more `[2,1,1,1,1]`.

T8. Restore K1 to co-primary with a bounded packet: prove the trace
identity on three controls (the review estimated 0.9 for this) and
compute the residue at one escaping branch of the `[3,2,1]` packet.

T9. Test each uniform rule at an admissible weight before promoting it.
`(u,v)=(2,19)` is the existing precedent; add `(3,13)` or `(5,11)` so
that `u+v = 16` is exercised with `u != v`.

T10. Formal: `FiberCapacity` structure and generic theorem (F6); fresh
review of `FullJC2FaithfulAssembly` (F4); verification receipts (F1);
path-existence check in `status.py` (F3); pin discipline (F2).

T11. Formal: replace genus arguments by certificate-shaped ones where the
research side can supply them. Every "no common zero on the legal locus"
claim should arrive as `1 = sum A_i E_i + B (z d - 1)`; every "delta at
least k" claim should arrive as an order-of-vanishing identity on an
explicit parametrization. Those Lean checks are `ring` and `decide`; a
genus argument is a six-month Mathlib project.

T12. Formal: prepare the conditional consumer for 5.6 now: a structure
`FiberRamificationData` (component genus, `deg Q|_C`, list of `e_p`) with
the Riemann-Hurwitz equation as a hypothesis and the P-side capacity
inequality as another, and the theorem that the two are incompatible under
stated inequalities. It is fifty lines, it costs nothing if 5.6 dies, and
it is the shape of the first coupled theorem if 5.6 lives.

## 7. Concrete plan edits, formal repository

1. `PLAN.md`: move the research pin to `c6e6c6c6`; delete the formal-SHA
   row; add the note-36 sentence to the `[2,2,1,1]` ledger row; add a
   "verification receipt" line under the release gates; add the stopping
   rule for cell ports ("no further fixed-cell certificate ports for the
   `(2,3;2)` cell; generic interfaces only").
2. `docs/proof-graph.yaml`: fix line 650; fix the six checker paths; add
   `r30_fiber_labeled_polar_delta_programme` to `final_unrestricted.depends_on`
   and to `first_open_cut`; set `faithful_conditional_assembly` review to a
   scheduled task.
3. `docs/readiness.md`: add the receipts table; state that CI is not
   running and why.
4. Track `CLAUDE.md` as a symlink.
5. Workstream B and D: fold the four genus/delta arithmetic modules into
   one interface module; add `FiberRamificationData`.

## 8. Concrete plan edits, research repository

1. Item 1 status line: replace "closed ... with independent Luna review"
   by the per-partition truth (`[6]`, `[5,1]`, budget: AUTHOR-PROOF, review
   pending; `[4,2]`: three scoped closures, umbrella OPEN; `[4,1,1]`,
   `[3,*]`, `[2,2,2]`, `[2,2,1,1]` S=1: reviewed at scope).
2. Add the laboratory statement and stopping rule from note 00 to item 1.
3. Add `[2,1,1,1,1]` to the boundary text or retire the cell.
4. Insert T1 and T2 above the g6/g7 assembly in "Exact next work".
5. Restore K1 as co-primary (T8) or record the REFUTED/PROVED node that
   justified its demotion.
6. Add the section 5.3 references to `docs/literature.md` after Crossref
   resolution, each with its "does not give" line.
7. Gate: fail on UNFROZEN live checker nodes; add PLAN-versus-graph
   review consistency to the drift check.

## 9. Literature

### 9.1 Already in `docs/literature.md` (verified there; cited here by role)

- Keller 1939; Bass, Connell, Wright 1982: problem and standard reductions.
- Heitmann 1990 with the 1993 corrigendum: `gcd(deg P, deg Q) >= 16`. This
  is what excludes the `(2,3;2)` laboratory cell (5.1).
- Lang 1991: similar Newton polygons of Jacobian pairs (the common-power
  principle behind the RNS shared face).
- Abhyankar and Moh 1973, 1975; Moh 1975, 1980, 1982, 1983: approximate
  roots, embeddings of the line, degree bounds.
- Appelgate and Onishi 1985; Guccione, Guccione, Valqui 2017; GGHV 2022:
  degree-pair exclusions; `(72,108)` and `(75,125)` frontiers.
- Oka 1983; Briancon 1985 (via Artal Bartolo, Cassou-Nogues, Luengo 1993):
  the P-only obstruction (5.2).
- Le and Weber 1994; Cassou-Nogues and Dimca 1999; Gwozdziewicz and Ploski
  2001, 2002, 2002; Artal Bartolo, Cassou-Nogues, Maugendre 2003; Teissier
  1977; Gwozdziewicz, Lenarcik, Ploski 2010; Garcia Barroso and
  Gwozdziewicz 2010: polar curves, polar invariants, discriminant at
  infinity. The Le-Weber approach is the closest published relative of 5.6.
- Jelonek 1993; Chau 1999, 2004: the non-proper set `A_f` and its line
  components (used by U2 and R17).
- Kaliman 1993; McKay and Wang 1991; Domrina and Orevkov 1998; Zoladek
  2008; Friedland 2001; Makar-Limanov 2021.

### 9.2 Additions I recommend (NOT verified by me against Crossref or the
primary text in this session; resolve each DOI and read the hypotheses
before adding to `docs/literature.md`)

- M. Suzuki, Proprietes topologiques des polynomes de deux variables
  complexes, et automorphismes algebriques de l'espace C^2, J. Math. Soc.
  Japan 26 (1974) 241-257. Euler characteristic of fibers and the jump
  formula at atypical values. Gives: the fiber-labelled budget (5.3).
  Does not give: any Keller statement.
- Ha Huy Vui, Le Dung Trang, Sur la topologie des polynomes complexes,
  Acta Math. Vietnam. 9 (1984) 21-32. Atypical values and the Milnor
  number at infinity `lambda_c` for plane polynomials. Gives: the local
  computation of `lambda` from branches at infinity, which is what note 31
  reconstructs. Does not give: the RNS-specific budget numbers.
- S. A. Broughton, Milnor numbers and the topology of polynomial
  hypersurfaces, Invent. Math. 92 (1988) 217-241. Tameness, global Milnor
  fibration, `chi = 1 - mu` for tame polynomials. Gives: the shape of a
  uniform capacity statement. Does not give: tameness of RNS sources; that
  is exactly what fails at the corners and must be handled by `lambda`.
- D. Siersma, M. Tibar, Singularities at infinity and their vanishing
  cycles, Duke Math. J. 80 (1995) 771-783. Isolated singularities at
  infinity, `chi = 1 - mu - lambda`. Gives: the uniform budget with the
  `lambda` term. Does not give: non-isolated cases, which repeated-root
  faces may produce.
- A. Parusinski, On the bifurcation set of complex polynomial with
  isolated singularities at infinity, Compositio Math. 97 (1995) 369-384.
  Bifurcation set and vanishing cycles at infinity. Same role.
- A. Nemethi, A. Zaharia, On the bifurcation set of a polynomial function
  and Newton boundary, Publ. RIMS Kyoto Univ. 26 (1990) 681-689. Newton
  non-degenerate polynomials: bifurcation set and `mu + lambda` from the
  Newton polygon. Gives: target (v) in one theorem under non-degeneracy.
  Does not give: the degenerate faces that repeated roots of `A0` create.
- A. G. Kouchnirenko, Polyedres de Newton et nombres de Milnor, Invent.
  Math. 32 (1976) 1-31. Newton number. Gives: the local and global Milnor
  number formula under non-degeneracy.
- D. N. Bernstein, The number of roots of a system of equations, Funct.
  Anal. Appl. 9 (1975) 183-185. Mixed volume. Gives: R30 note 09's torus
  lattice determinant as a theorem, not a checked formula.
- Z. Jelonek, Testing sets for properness of polynomial mappings, Math.
  Ann. 315 (1999) 1-35. Gives: finite testing of properness, relevant to
  the `A_f` lane. Does not give: a Keller exclusion.
- A. van den Essen, Polynomial Automorphisms and the Jacobian Conjecture,
  Birkhauser 2000; and van den Essen, Kuroda, Crachiola, Polynomial
  Automorphisms and the Jacobian Conjecture: New Results from the
  Beginning of the 21st Century, Birkhauser 2021. Gives: the survey of
  every known reduction and the catalogue of failed routes (idea I in
  `docs/unorthodox-ideas.md`). Does not give: a new mechanism.
- Y. Nakai, K. Baba, A generalization of Magnus' theorem, Osaka J. Math.
  14 (1977) 403-409; W. Magnus, Monatsh. Math. 59 (1955). Gives: the
  degree-structure results behind the "nondivisible" hypothesis of the
  hard core. Check that the RNS reduction cites them or Heitmann for that
  step.

### 9.3 Formalization references (check current Mathlib before planning)

- Mathlib `Polynomial`, `MvPolynomial`, `PowerSeries`, `LaurentSeries`,
  `HahnSeries`: available and used. Puiseux series: not in Mathlib as far
  as I know; the repository's ramified substitution `s = tau^n` avoids
  needing them, which is the right call.
- Resultants: Mathlib gained `Polynomial.resultant` recently; check whether
  the order-of-resultant arguments of note 13 can be stated with it.
  Otherwise keep the current pattern of explicit Bezout certificates.
- Genus, normalization, delta invariant, Riemann-Hurwitz for curves: not in
  Mathlib to my knowledge. This is why T11 matters: the research argument
  should be steered toward what Lean can check today.

## 10. My take

The project has a real mechanism (exactness of `Q dP + kappa x dy`, one
scalar per branch at infinity) that closed two sectors, and a real
bookkeeping insight (contacts must be charged to the fiber carrying their
resonant value). It also has a habit, documented by its own reviews on
17 and 18 September and repeated on 19 September, of converting each
insight into a fixed-cell grind that produces volume, not evidence: 295
nodes, 180 unreviewed, and a laboratory cell that a 1990 theorem excludes.
The formal repository has faithfully followed the grind (1,300 lines of
cell arithmetic in a day, all kernel-checked, all scoped, none on the path
to the endpoint) while the CI that is supposed to guard it has been dead
for want of a credit card.

What I would do this week, in order: review the base (T1, T2); import the
critical-values-at-infinity theorems and test the uniform budget at an
admissible weight (T3, T9); run the Riemann-Hurwitz coupling on the closed
packets with explicit mates (T5); aim the CAS at the Hermite cokernel
functional (T6); write the stopping rule (T7); and on the formal side, one
generic capacity interface plus receipts and a review of the endpoint
(T10, T12). None of this proves JC2. All of it turns the present pile of
scoped facts into a small number of uniform statements whose truth or
falsity is decidable, which is the only state from which a proof can
start. My probability that the present programme, continued as it is,
proves unrestricted JC2 in three months is at most 0.03; that number moves
only when a coupled P and Q constraint with unboundedly many independent
instances is written down, and 5.6 is the cheapest candidate I can see.
