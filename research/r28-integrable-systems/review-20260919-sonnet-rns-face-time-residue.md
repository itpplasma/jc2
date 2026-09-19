# Cross-model independent review — R28_RNS_FACE_TIME_RESIDUE_SILENT

19 September 2026. Model: **Claude Sonnet 5**. Cross-model independent review
by Claude Sonnet; the Luna Max review is recorded separately in the node's
`review:` field. Repository policy (2026-09-19): reviews target the live
dependency set; this is a working review, not the final publication-gate
review. Does not touch `status`.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: check `ord_t eta_P = delta-2 >= 2` on split nonzero R24
face-root branches, and compare with the Lean module named in the task.

ESTABLISHED FACTS USED: `R28_GENERIC_TIME_DICHOTOMY` and
`R24_GLOBAL_POLYNOMIAL_APPROXIMATE_ROOT` (both reviewed separately here,
PASS); `R24_HOSTILE_REVIEW_SIMPLE_CLUSTER`/`PREPARAMETER` (already
INDEPENDENT-PASS, consumed but not re-reviewed).

FIRST OPEN STEP (unchanged): residues at other infinity places and the
second-kind de-Rham class remain uncomputed.

FAILURE CRITERION: a concrete instance in the stated sector with
`ord_t eta_P < delta-2`, or a nonzero residue at a face root.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: checker replay, a general (non-special-case) resultant proof
of the note's separability claim, and direct numerical continuation of an
actual algebraic branch — three independent methods, none matching the
note's own symbolic order-counting argument.

## Frozen inputs

Base: research worktree commit `487014800e3b27c5afc04bff05a3b4a8efaeba83`.

```text
sha256                                                             file
a0cd806c7cd104b17dd9757df1e61c4ce3b160df94eb27b464d8604c0590be5  research/r28-integrable-systems/04-rns-face-time-residue.md
17e393430fc6b81f39581d9f60140f8c8f3462a5a7f92b2697dc61cb911f936  research/r28-integrable-systems/check_rns_face_time_residue.py
```

Lean cross-reference: `/home/ert/proj/jc2-formal/JC2Formal/R28/
NewtonEdgeArithmetic.lean`, sha256
`80ebc8c325387ce8f279db5d730ee443ed53a131138f184adef5127d9d1d68f`,
formal repo HEAD `af18c88f8b8a7bb05d6c5d549e5b8d2f29eebf40`, formal
`docs/proof-graph.yaml` lines ~1082/1099-1103, formal
`docs/r27-r30-formalization-provenance.yaml` lines 120-122. Also read
(for context, not reviewed here): research
`research/r28-integrable-systems/05-newton-edge-time-residue-filter.md`,
and research `docs/proof-graph.yaml` node `R28_NEWTON_EDGE_TIME_RESIDUE_
FILTER` (a distinct, separate `review: pending` node — see section 5).

## 1. Existing-review search

`grep -ril rns-face-time-residue` under `research/` and `docs/` found only
structural references (`docs/proof-graph.yaml`, `docs/proof-map/
proof-map.tex`). No prior review for this node.

## 2. Checker replay

`timeout 300 python3 research/r28-integrable-systems/check_rns_face_time_
residue.py` — **exit 0, PASS, 19 assertions**: toric-chart Jacobian
`1/(t^2 z)`, the symbolic order identity `r*delta-2-delta*(r-1)=delta-2`,
the live-sector minimum `delta=2(d+1)>=4`, and separability of `X^r-c*p`
for `r=2..8` via nonzero discriminant.

## 3. Independent derivation

**(a) General separability, beyond the checker's special case.** The
checker only tests separability for `Phi_p = X^r - c*p` (all lower
coefficients zero). The note's actual claim (section 1) is for the general
centered local factor `Phi_p(xi)=xi^r+A_2 xi^{r-2}+...+A_r-c*p` with
arbitrary `A_2,...,A_r`. I proved this **in full symbolic generality**:
`Phi_p'` (the `xi`-derivative) does not depend on `p` at all, so
`Disc(Phi_p) = +-Res(Phi_p,Phi_p')/lc = lc(Phi_p')^{...} * prod_i
Phi_p(beta_i)` over the `r-1` roots `beta_i` of the fixed polynomial
`Phi_p'`, and each factor `Phi_p(beta_i)` is **linear and nonconstant in
`p`** (coefficient `-c != 0`). Hence `Disc(Phi_p)`, as a polynomial in `p`,
has exact degree `r-1` with nonzero leading coefficient — genuinely
nonzero, for **arbitrary** `A_2,...,A_r`, not only the checker's `A_i=0`
case. Verified computationally with symbolic `A_2..A_r` for `r=2..5`
(script `review_20260919_sonnet_rns_face_time_residue.py`, function
`general_disc` section): exit 0, all degree/leading-coefficient
assertions hold.

**(b) Direct numerical branch continuation (independent of the note's
valuation-counting argument).** I built a concrete R24 instance,
`u=2,v=3,r=2` (`delta=4`, face root `alpha=1`), via the same construction
style as `check_global_prefix.py`'s own models but computed independently:
`P = K^2+K+x`, `K=x^2y^3-y^2+y+xy`. Rather than manipulating symbolic
orders, I **numerically tracked the actual algebraic branch** `z(t)`
solving `P(tz,t^{-2}/z)=p` (`p=3`) by Newton continuation from `t=0.075`
down to `t~1.2e-5` at 120-digit precision, computed `eta_P=-dx/P_y` along
the branch via implicit differentiation (`dz/dt=-F_t/F_z`), and evaluated
`eta(t)/t^2`. The ratio converges cleanly to a finite nonzero constant
(`~0.27735`), confirming `ord_t eta_P = delta-2 = 2` **exactly** — not
smaller (would diverge) and not larger (would tend to 0). This is a
genuinely different method (live numerical continuation of an actual
branch, not formal order-counting) reaching the note's claimed order.
An initial naive attempt fixing `z=alpha` exactly and letting `t->0`
diverges (`P(t,t^{-2}) ~ t^{-4}`) — expected, since `alpha` alone is only
the leading term and the branch requires the full common-prefix
correction; finding the correct root by bracket-scanning first, then
continuing, was necessary and is recorded in the script.

Run: `python3 research/r28-integrable-systems/review_20260919_sonnet_rns_
face_time_residue.py` — exit 0.

## 4. Statement fidelity

The note's boxed results (7)-(10) match `docs/proof-graph.yaml`'s
statement and result fields verbatim: `ord_t eta_P=delta-2>=2` on split
nonzero simple R24 face roots, hence zero residue there, with the boundary
correctly limited to this specific observable (not all infinity places,
not the second-kind class).

## 5. Lean scope comparison (the substantive finding)

The task names `JC2Formal/R28/NewtonEdgeArithmetic.lean` as "consumed by"
this node. Reading the formal repository's own bookkeeping precisely:

- `docs/proof-graph.yaml` (jc2-formal) node `r28_newton_edge_arithmetic`
  sets `upstream_node: R28_RNS_FACE_TIME_RESIDUE_SILENT` (this node), but
  its `sources:` field points to **`research/r28-integrable-systems/
  05-newton-edge-time-residue-filter.md`** and
  `check_newton_edge_time_residue.py` — i.e. **packet 05**, not packet 04
  (this node's own note/checker).
- The research repository's own `docs/proof-graph.yaml` records packet 05
  as a **separate, distinct node**, `R28_NEWTON_EDGE_TIME_RESIDUE_FILTER`
  (`review: pending`, `depends_on: [R28_GENERIC_TIME_DICHOTOMY]` — not on
  this node), with its own statement generalizing packet 04's specific
  toric-chart formula `ord_t eta_P=delta-2` to a general Newton edge via
  `R_E=(D-2-i0)*Delta_j-(j0-1)*Delta_i` in a **different chart**
  (`Phi(s,Y)=s^D(P(1/s,Y/s)-p)`, the standard degree-`D` projective
  compactification, not the weighted `(u,v)`-toric R24 chart this node
  uses). I confirmed by inspection of packet 05 (section 2, eq. 4) that
  the Lean file's `resonanceNumerator` definition
  (`(D-2-E.p0.i)*E.deltaJ-(E.p0.j-1)*E.deltaI`) is a literal, faithful
  transcription of packet 05's `R_E` formula — **not** of anything this
  node (packet 04) states.
- The Lean file itself (lines 1-19, its own docstring) is honest about
  being pure integer/lattice arithmetic: "No Newton-Puiseux existence,
  differential, residue, exactness, or no-mate claim is made here...
  analytic use of them must supply the corresponding branch and
  simple-root hypotheses." It proves only divisibility/sign-dichotomy/
  determinant-collinearity facts about an abstract `NewtonEdge` structure,
  never the actual order-of-vanishing claim of either packet 04 or
  packet 05.

**Conclusion on scope**: this node (`R28_RNS_FACE_TIME_RESIDUE_SILENT`,
packet 04) is **not formalized by** `NewtonEdgeArithmetic.lean` at all —
neither its specific toric-chart computation nor its face-root-branch
setup appears anywhere in the Lean file. The formal repository's
`upstream_node` pointer names this node, but the actual formalized content
(`sources:`) is the separate, not-yet-independently-reviewed
`R28_NEWTON_EDGE_TIME_RESIDUE_FILTER` (packet 05), reduced further to pure
arithmetic. This is a **scope-mismatch in the formal repository's
provenance labeling**, not an error in this research node: the `upstream_
node` field should more accurately read `R28_NEWTON_EDGE_TIME_RESIDUE_
FILTER`, or the formal repository's provenance table should note that it
treats packet 04 and packet 05 as one continuous "R28 filters" lineage
(which the research `r28_filters` conditional-support node in the formal
graph does do explicitly, at line ~1072, citing this node by name — so the
mismatch is specifically in the `r28_newton_edge_arithmetic` sub-node's
`upstream_node`, not in the higher-level `r28_filters` node). I have not
edited any Lean file or the formal repository's YAML, per this task's
scope (research repository only); this finding is reported for the
formalization team to correct the attribution or add
`R28_NEWTON_EDGE_TIME_RESIDUE_FILTER` as the more precise upstream link.

Neither packet 04 nor packet 05's actual analytic content (order/residue
claims) is Lean-formalized at present; only the surrounding integer
arithmetic is. This node is therefore **strictly stronger** than what the
Lean module encodes — the Lean module could not, by itself, replace or
verify this node's claim.

## 6. Hunt for gaps

- **Omitted strata**: none found; section 4 of the note explicitly leaves
  open other infinity places and the second-kind class, and does not
  overclaim residue vanishing beyond the face-root cluster.
- **Illegal divisions**: none in the order computation (division is by
  `F_z`, shown nonzero to the stated order via the branch-separation
  input, not by a possibly-zero quantity).
- **Quantifier drift**: "every nonzero simple root" is used consistently
  throughout; no silent restriction to "some" root.
- **Scope mismatch**: found and reported precisely above (Lean provenance
  attribution, not a mathematical error in this node).

## Verdict: PASS

The face-root residue-vanishing claim holds as stated, is honestly scoped,
and is independently confirmed by three different methods (general
resultant argument, direct numerical branch continuation, and checker
replay). The named Lean module does not formalize this node's content; it
formalizes a related but distinct node's (packet 05's) pure arithmetic
layer, and the formal repository's `upstream_node` attribution for that
Lean module should be corrected to name that node instead.

## Exact scope

PASS is for: `ord_t eta_P = delta-2 >= 2` and hence zero residue, on every
split branch above a nonzero simple R24 face root in the stated `(1,2)`
maximal-span squarefree even-`u` sector. Not covered: residues at other
infinity places, the second-kind class, exactness of `eta_P`, or any claim
about `R28_NEWTON_EDGE_TIME_RESIDUE_FILTER`'s own (separate, unreviewed)
general-edge statement.
