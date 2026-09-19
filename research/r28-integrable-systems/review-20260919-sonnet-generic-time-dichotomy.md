# Cross-model independent review — R28_GENERIC_TIME_DICHOTOMY

19 September 2026. Model: **Claude Sonnet 5**. Cross-model independent review
by Claude Sonnet; the Luna Max review is recorded separately in the node's
`review:` field. Repository policy (2026-09-19): reviews target the live
dependency set; this is a working review, not the final publication-gate
review. Does not touch `status`.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: check the canonical relative differential `eta_P` and the
two-stage polynomial-mate dichotomy (eq. 7).

ESTABLISHED FACTS USED: the note's own checker replay; a fresh negative-
control instance (cubic analogue of the note's example).

FIRST OPEN STEP (unchanged): exactness of `eta_P` and vanishing of the
vertical polar class are unknown for a general RNS survivor.

FAILURE CRITERION: a nonsingular primitive submersion where `[eta_P]=0` and
`p(P)=0` but no polynomial mate exists, or vice versa; or an error in the
`eta_P = -dx/P_y = dy/P_x` identity itself.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: checker replay plus an independent fresh instance (different
exponent from the note's own control).

## Frozen inputs

Base: research worktree commit `487014800e3b27c5afc04bff05a3b4a8efaeba83`.

```text
sha256                                                             file
f55bc69adb8e63cf0d01af48db40852a3215172ae5ee375d25bf6198c276461  research/r28-integrable-systems/03-generic-time-dichotomy.md
fc0a2981d61542ca8ec8478a1d4c96808f747dbab593290e9aabc10d6472875  research/r28-integrable-systems/check_generic_time_dichotomy.py
```

Lean cross-reference: `/home/ert/proj/jc2-formal/JC2Formal/R28/
NewtonEdgeArithmetic.lean`, sha256
`80ebc8c325387ce8f279db5d730ee443ed53a131138f184adef5127d9d1d68f`,
formal repo HEAD `af18c88f8b8a7bb05d6c5d549e5b8d2f29eebf40`.

## 1. Existing-review search

`grep -ril generic-time-dichotomy` under `research/` and `docs/` found only
`docs/proof-graph.yaml` and `docs/proof-map/proof-map.tex` (structural
references, not reviews). No prior review for this node.

## 2. Checker replay

`timeout 300 python3 research/r28-integrable-systems/check_generic_time_
dichotomy.py` — **exit 0, PASS, 13 assertions**: exact gradient/Groebner
nonsingularity witness for `P=x+x^2y^2`, `J(P,xy)=x`, the branch identity
`delta(z)=c-z^2`, and the two nonzero residues `+-1/(2 sqrt(c))` summing to
zero, plus a trivial coordinate positive control `P=x`.

## 3. Independent derivation

The note's negative control (section 4) uses `P = x + x^2*y^2`, `z = xy`,
giving `eta_P = dz/(c-z^2)` (a rational differential with 2 simple poles).
I built a **structurally different, independently chosen** control:
`P = x + x^3*y^3` (cubic instead of quadratic), `Z = xy`. Direct
computation gives `J(P,Z) = x` exactly (own `jac()` implementation, same
cancellation pattern as the note's quadratic case but for a different
exponent), and on the fibre `P=c`: `x = c - Z^3`, so
`eta_P = dZ/(c - Z^3)` — a differential with **3** simple poles at the
cube roots of `c`, not 2. Script:
`review_20260919_sonnet_generic_time_dichotomy.py` (same folder).

I independently confirmed via SymPy's `groebner`/`residue`:
- `<P_x,P_y> = (1)`: `P` is a nonsingular submersion (own witness, not the
  note's own Groebner computation reused).
- All 3 residues at the cube roots of `c-Z^3=0` are individually nonzero,
  and sum to exactly 0 (matching the general residue theorem, an
  independent sanity check the note's own 2-pole example also satisfies).

Since not every residue vanishes, `eta_P` is not rationally exact by (4),
so `P=x+x^3y^3` has **no rational Hamiltonian time** either — a fresh
instance of the phenomenon in section 4, run at exit 0.

This also gives independent evidence that the "Stage A is genuinely
nontrivial" phenomenon (section 4's title) is not an artifact of the
specific quadratic exponent chosen in the note, but persists across the
family `P = x + x^a*y^a` (`a >= 2`, the general cancellation
`(1+a*x^{a-1}y^a)*x - a*x^a*y^{a-1}*y = x` holds for any `a`) — a mild
generalization beyond the note's stated scope, reported here as an
adjacent finding, not as new node content.

## 4. Lean scope comparison

`docs/r27-r30-formalization-provenance.yaml` (jc2-formal) attributes
`JC2Formal.R28.NewtonEdgeArithmetic` line 88-94 to `R28_GENERIC_TIME_
DICHOTOMY` only via `research_node_equation_section` citing `eta_P=-dx/P_y
=dy/P_x`. Reading the Lean file's docstring (lines 1-19) and its actual
content: it defines `SourceExponent`, `LocalChartExponent`,
`sourceToLocal`, and a `NewtonEdge` structure with a `resonanceNumerator`
and sign-dichotomy theorems (`positive_resonance_has_nonnegative_
normalizedOrder`, etc.) — **pure integer/lattice arithmetic**. It never
defines or mentions `eta_P`, a differential, a residue, or the identity
`eta_P=-dx/P_y=dy/P_x` anywhere in its ~230 lines. The provenance file's
citation of the `eta_P` equation is a **pointer to the mathematical
motivation**, not to formalized content — the Lean file itself is
explicitly and correctly scoped as *strictly weaker* than this research
node: it supplies only the arithmetic scaffolding a later, unformalized,
analytic bridge would need. The docstring says so directly: "No
Newton-Puiseux existence, differential, residue, exactness, or no-mate
claim is made here." This is consistent, not a misrepresentation — but the
provenance table's citation of `R28_GENERIC_TIME_DICHOTOMY`'s *equation*
without formalizing any of it is worth flagging as a precise scope
boundary for whoever next extends this Lean file with the actual analytic
content.

## 5. Hunt for gaps

- **Quantifiers**: uniqueness of `eta_P` (eq. 2) requires `trdeg_K L=1` and
  `ker(delta:L->L)=K`, both explicitly stated as hypotheses, not derived
  for free.
- **Illegal divisions**: none; the `L`-linear isomorphism `Omega^1_{L/K}->L`
  is via contraction, a standard construction, not a division by a
  possibly-vanishing quantity.
- **Omitted strata**: the boundary correctly leaves open exactness/second-
  kind classes for a general RNS survivor; section 5's "first P-only
  infinity filter" is explicitly marked as only the first layer.
- **Forbidden inferences** (section 0 of the note) are respected in my
  independent example too: I did not infer diagonal polar data from a
  vanishing residue sum, nor infer exactness from vanishing residues.

No omitted stratum, illegal division, or quantifier drift found.

## Verdict: PASS

The canonical differential, its uniqueness, the two-stage dichotomy (7),
and the explicit no-rational-time control generalize correctly beyond the
note's single example. The dependent Lean module is faithfully scoped as
pure arithmetic and does not overstate or misstate this node's content.

## Exact scope

PASS is for: existence/uniqueness of `eta_P` under the stated constant-field
hypothesis (1), the rational-time equivalence (4), and the two-stage
criterion (7) for a polynomial submersion. Not covered: exactness of
`eta_P` for a general RNS survivor, an RNS residue formula, or a Keller
counterexample (all explicitly left open by the node itself).
