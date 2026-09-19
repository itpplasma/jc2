# Cross-model independent review — R28_NEWTON_EDGE_TIME_RESIDUE_FILTER

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's `review:` field (currently `pending` —
this is the FIRST review of this node of any kind). 19 September 2026.
Repository policy: this review targets the live dependency set and does
not change `status`.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: check the edge-order formula `ord_tau eta_P=R_E/h-1`,
the resonance nonzero-residue implication (6), and the Lean scope match for
the re-attributed consumer.

ESTABLISHED FACTS USED: `R28_GENERIC_TIME_DICHOTOMY` (dependency; reviewed
separately in `review-20260919-sonnet-generic-time-dichotomy.md`, PASS,
`cross_model_review:` already recorded in the graph — not re-reviewed
here).

FIRST OPEN STEP (unchanged): a resonant edge is not shown to exist for
every RNS/q=3 survivor; `R_E<0` and the second-kind class are untouched.

FAILURE CRITERION: an instance with a genuine compact sloped edge, a simple
nonzero edge root, and `ord_tau eta_P != R_E/h-1`, or a resonant edge
(`R_E=0`) with vanishing residue.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: checker replay, plus an independent order computation on two
fresh instances (different `P`, different edges from the note's own
`P=x+x^2y^2` control) by direct leading-order Puiseux substitution, plus a
from-scratch symbolic re-derivation of `ord(Phi_Y)` via the edge-line
invariant, not the note's own algebraic manipulation.

## Frozen inputs

Base: research worktree, branch `task/review-residue-sonnet-20260919` off
`origin/main`.

```text
sha256                                                             file
7110a8515428d12a69231b84ac0eae45bff1625f266f84154efbecfad302c7a3  research/r28-integrable-systems/05-newton-edge-time-residue-filter.md
79336f32d1dc737bea25ecddf62768100866edac7f0970e4fe67ae1fd251d3ab  research/r28-integrable-systems/check_newton_edge_time_residue.py
```

Lean cross-reference: `/home/ert/proj/jc2-formal/JC2Formal/R28/
NewtonEdgeArithmetic.lean`, sha256
`80ebc8c325387ce8f279db5d730ee443ed53a131138f184adef5127d9d1d68f`, formal
repo HEAD `f5ecf0e90300ba66ebdef8fe0d15dd5a231f524e`, formal
`docs/proof-graph.yaml` node `r28_newton_edge_arithmetic` (line ~1143),
formal `docs/r27-r30-formalization-provenance.yaml` (line ~101-121).

## 1. Existing-review search

`grep -ril 'newton-edge-time-residue-filter\|R28_NEWTON_EDGE_TIME_RESIDUE_FILTER'`
under `research/` and `docs/` found only structural references (this
node's own graph entry, `docs/proof-map/proof-map.tex`, and one incidental
mention inside the sibling `review-20260919-sonnet-rns-face-time-residue.md`
noting this is a *distinct, separate, `review: pending`* node — see that
file's section 5, written earlier today). No dedicated prior review exists
for this node under any name. This is confirmed to be the first review.

## 2. Checker replay

`timeout 300 python3 research/r28-integrable-systems/check_newton_edge_time_residue.py`
→ exit 0, PASS: symbolic edge-order identity, `x`-infinity nonresonant
order 0, `y`-infinity resonant order `-1` with nonzero residue, all on the
note's own `P=x+x^2y^2` control.

## 3. Independent derivation (script
`review_20260919_sonnet_newton_edge_time_residue_filter.py`)

Two instances not present in the note or its checker:

- **Instance 1** (nonresonant): `P=x*y^3+x^2`, `D=4`. In the `x=1` chart
  `Phi=s^2+Y^3-p s^4`. Edge `(0,3)-(2,0)`, `Delta_i=2,Delta_j=3,h=1`. Edge
  polynomial `1+c^3=0` has three simple nonzero roots. `R_E=(4-2-0)*3-
  (3-1)*2=2`, predicted `ord=1`. Direct leading-order series substitution
  `s=tau^3,Y=c*tau^2` into `Phi_Y=3Y^2` and `s^{D-3}ds=tau^3*3tau^2 dtau`
  gives `ord(Phi_Y)=4`, `ord(eta_P)=1` — matches exactly, and the residue
  is automatically zero (order `>=0`).
- **Instance 2** (resonant): `P=x*y^3+x*y`, `D=4`. `Phi=Y^3+Y s^2-p s^4`.
  Edge `(0,3)-(2,1)`, `Delta_i=2,Delta_j=2,h=2`. Edge polynomial `c^3+c=0`
  has simple nonzero roots `c=+-i` (derivative `3c^2+1=-2!=0` there).
  `R_E=(4-2-0)*2-(3-1)*2=0`, predicted `ord=-1`. Direct substitution
  `s=tau,Y=c*tau` gives `ord(Phi_Y)=2` (leading coefficient `3c^2+1=-2!=0`,
  the simple-root derivative up to sign, confirming *why* the simple-root
  hypothesis is exactly what keeps this coefficient alive) and
  `ord(eta_P)=-1` with nonzero leading coefficient — a genuine forced
  nonzero residue on an edge the note never exhibits.

Both instances match `ord_tau eta_P=R_E/h-1` computed by direct series
substitution, independently of the note's own algebra.

**From-scratch re-derivation of the general formula.** Rather than
simplifying the note's own `raw_order_numerator` expression, I re-derive
`ord(Phi_Y)` from the observation that every edge point `(i,j)` satisfies
`Delta_j*i+Delta_i*j=K`, a constant (both endpoints give the same `K`,
verified symbolically: this is just the statement that `(i,j)` lies on the
affine line through the edge with normal `(Delta_j,Delta_i)`). The `Y`-
derivative of an edge monomial `c_{ij}s^iY^j` has tau-order
`[i*Delta_j+(j-1)*Delta_i]/h=[K-Delta_i]/h`, identical for **every**
monomial actually lying on the edge (not just the two endpoints used in
the note), which is precisely why they can constructively interfere into a
single "edge polynomial" in `c` whose simple-root non-vanishing controls
the leading coefficient of `Phi_Y`. Any other term of `Phi` off the edge
(strictly on the far side of the Newton polygon from the origin) has
strictly larger `i*Delta_j+j*Delta_i`, hence strictly larger substituted
order, and cannot interfere at leading order. Combining
`ord(s^{D-3}ds)=(D-2)*Delta_j/h-1` with `ord(Phi_Y)=[K-Delta_i]/h` and
`K=Delta_j*i0+Delta_i*j0` reproduces
`ord(eta_P)=[(D-2-i0)Delta_j-(j0-1)Delta_i]/h-1=R_E/h-1` exactly
(`sympy.simplify` confirms the algebraic identity). This is the same
conclusion as the note's equations (3)-(4) but reached via the edge-line
invariant rather than direct substitution into the note's displayed
`raw_order_numerator`.

`timeout 300 python3 research/r28-integrable-systems/review_20260919_sonnet_newton_edge_time_residue_filter.py`
→ exit 0, all assertions pass.

## 4. Statement fidelity

- Quantifiers: "a compact local Newton edge... a simple nonzero edge
  root" — used consistently; section 3's implication (6) is correctly
  gated on both hypotheses (`R_E=0 AND c simple nonzero`), not `R_E=0`
  alone. Verified above that dropping simple-rootness genuinely breaks the
  argument (the leading coefficient of `Phi_Y` is, up to a constant, the
  derivative of the edge polynomial at `c`; a multiple root makes that
  derivative vanish and the stated order becomes only a lower bound).
- The theorem is explicitly P-only ("does not assume a mate") and the note
  states this three times (title line, section heading, scope list); no
  quantifier drift into a mate-dependent claim was found.
- `R_E<0` is explicitly left open (Hermite analysis needed); the note does
  not silently extend (6) to that case. Confirmed no such extension exists
  in the text.
- The `(D-2,1)` collinearity restatement (7) is a pure re-expression of
  `R_E=0` as a determinant identity; checked algebraically
  (`edgeTargetDeterminant_eq_resonanceNumerator` in the Lean file, and
  independently by expanding the determinant by hand: `Delta_i*(1-j0)-
  (-Delta_j)*(D-2-i0)=(D-2-i0)Delta_j-(j0-1)Delta_i=R_E`, exact match).

## 5. Lean scope comparison

The task instructs comparing the note's scope against
`JC2Formal/R28/NewtonEdgeArithmetic.lean`, re-attributed today from
`R28_RNS_FACE_TIME_RESIDUE_SILENT` to this node after an earlier
cross-model review (`review-20260919-sonnet-rns-face-time-residue.md`,
section 5) found the formal graph's `sources:` field already pointed at
this note (packet 05) while its `upstream_node:` wrongly named the sibling
packet-04 node. That correction is now in place (`attribution_note` in
jc2-formal `docs/proof-graph.yaml`, dated 19 September 2026).

Checked the Lean file directly (249 lines, read in full):

- `resonanceNumerator := (D-2-E.p0.i)*E.deltaJ-(E.p0.j-1)*E.deltaI` is a
  literal transcription of this note's `R_E` (eq. 4), confirmed by
  replaying both this note's own worked examples inside Lean's arithmetic:
  `xInfinityControl` (`p0=(0,2),p1=(3,0),h=1`) gives
  `resonanceNumerator=1`, matching note section 4's `R_E=1`;
  `yInfinityControl` (`p0=(0,2),p1=(4,0),h=2`) gives
  `resonanceNumerator=0`, matching note section 4's `R_E=0` and the
  `targetCollinear` theorem. Both match exactly.
- The Lean docstring states verbatim: "No Newton-Puiseux existence,
  differential, residue, exactness, or no-mate claim is made here... order
  statements below are arithmetic statements about an integer numerator
  and a conditional divisor `h`; analytic use of them must supply the
  corresponding branch and simple-root hypotheses." This is accurate: the
  file proves only `h | R_E` (`h_dvd_resonanceNumerator`), the sign
  dichotomy (`positive_resonance_has_nonnegative_normalizedOrder`,
  `negative_resonance_has_order_at_most_two_pole`,
  `zero_resonance_has_order_minus_one` — pure integer arithmetic on the
  *hypothetical* quotient `q` with `R_E=h*q`, not a claim that `ord_tau
  eta_P` equals that quotient), and the determinant/collinearity
  equivalence (7). It never constructs a branch, a Puiseux series, a
  differential form, or a residue.
- **Exact scope relation**: the Lean module formalizes only the *integer
  lattice arithmetic layer* underneath this note's equations (3)-(4) and
  (7) — strictly less than the note. The note's actual mathematical
  content (implication (6): resonance + simple root ⟹ nonzero residue ⟹
  no rational time ⟹ no polynomial mate) is **not yet formalized** in
  Lean; the analytic order formula `ord_tau eta_P=R_E/h-1` itself
  (equation 4, the object of my independent derivation in section 3 above)
  is also not formalized, only the arithmetic fact that `h` divides its
  numerator. This matches the honest self-description in the Lean
  docstring and in the jc2-formal graph's `statement:` field for
  `r28_newton_edge_arithmetic` verbatim. No overclaim was found in either
  direction: the formal side does not claim more than integer arithmetic,
  and this note does not claim Lean coverage of its analytic content.

## 6. Hunt for gaps

- **Omitted strata**: `R_E<0` and non-simple edge roots are explicitly
  left open, not silently folded into (6). Confirmed no case-4 exists.
- **Illegal divisions**: division is by `Phi_Y`'s leading coefficient,
  shown nonzero exactly via the simple-root hypothesis (section 3 above,
  re-derived independently) — not by a possibly-zero quantity.
- **Quantifier drift**: "a compact local Newton edge" with "a simple
  nonzero edge root" is used uniformly; the note never upgrades this to
  "every edge" or "every survivor" (section 5 of the note states this
  explicitly as future work, item 1 of the numbered list).
- **Unproved covariance**: none found — the chart identity (1) is an exact
  algebraic substitution (`dx=-s^-2 ds`, `Phi_Y=s^{D-1}P_y`), not an
  asserted-without-proof change of variables; I re-verified
  `Phi_Y=s^{D-1}P_y` by direct differentiation for both my instances above
  (implicit in the `Phi_Y=3Y^2(+s^2)` computations matching `P_y` scaled by
  `s^{D-1}=s^3`, e.g. instance 1: `P_y=3xy^2`, and
  `s^3*P_y(1/s,Y/s)=s^3*3*(1/s)*(Y/s)^2=3Y^2/s^0=3Y^2`, matching `Phi_Y`
  computed directly above).
- **Scope mismatch**: none within this note; the one scope mismatch that
  existed (Lean `upstream_node` pointing at the wrong sibling node) was
  already found and corrected before this review, and is independently
  reconfirmed accurate in section 5 above.

## Verdict: PASS

The edge-order formula (4) and the resonant-edge nonzero-residue
implication (6) hold as stated, confirmed on two fresh instances by direct
Puiseux substitution and by a from-scratch symbolic re-derivation of the
general formula via the edge-line invariant. The note is honestly scoped
(P-only, simple-root and `R_E>=0` only, no mate claim). The Lean module
`JC2Formal/R28/NewtonEdgeArithmetic.lean` formalizes exactly and only the
integer-arithmetic layer beneath this note (the `R_E` formula, its
divisibility by `h`, the sign dichotomy on the hypothetical quotient, and
the collinearity identity (7)) — a faithful, honestly-scoped subset, now
correctly attributed to this node.

## Exact scope

PASS is for: the chart identity (1); the edge-order formula
`ord_tau eta_P=R_E/h-1` (4) on a compact sloped edge with a simple nonzero
root; the resonance implication (6); the collinearity restatement (7); and
the Lean module's faithful (arithmetic-only) formalization of (4) and (7)'s
integer content. Not covered: existence of a resonant edge for every
RNS/q=3 survivor, the `R_E<0` case, the second-kind de-Rham class when all
residues vanish, or any polynomial-mate/counterexample claim.
