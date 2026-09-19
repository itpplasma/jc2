# Working review: R24_TERMINAL_TRANSVERSE_RECURRENCE

Model: Claude Sonnet (claude-sonnet-5), 2026-09-19. Cross-model independent
review; the Luna Max review is recorded separately in the node's `review`
field. Policy: this file is a working review recorded per node, not the
final independent-review publication gate.

Reviewer did not author this node. Reviewed against
`docs/agent/research-workflow.md` evidence discipline and the working-note
template.

## Frozen inputs

Branch `task/review-r24-leakage-sonnet-20260919`, base commit
`487014800e3b27c5afc04bff05a3b4a8efaeba83` (origin/main).

```
sha256  e1dfdd31110482b21de01ae5b90ff6057dc5c2618ffe54e1dfd3a2c5f695dfa0  research/r24-common-prefix/02-terminal-transverse-dichotomy.md
```

No checker file is registered for this node (`files:` lists only the note);
this is a derivation-only review.

## 1. Search for existing reviews

`grep -ril` over `research/` and `docs/` for the node id, the note slug, and
"terminal-transverse" found no prior review file and no prior
`review-*-terminal-transverse*` artifact. This is the first review of this
node.

## 2. Replay

No checker exists for this node. No replay to record; recorded as
"no checker, derivation review only" per protocol.

## 3. Independent derivation

Script: `review_20260919_sonnet_terminal-transverse-recurrence.py` (this
folder). Method deliberately different from the note's own "direct
multiplication" phrasing (section 2) and from its Section-1 assertion of the
coordinate Jacobian:

- **(A)** Re-derived the coefficient recurrence
  `D_k = sum_{i+j=k+1} i(A_iB_j'-B_iA_j')` by literal Leibniz expansion of
  `P_tQ_W - P_WQ_t` for abstract symbolic rows `A_n(W), B_n(W)` (sympy
  `Function` objects, not concrete numbers), for `k=0..4`. This is a clean,
  general re-derivation, not a numeric spot check.
- **(B)** Re-derived `det d(x,y)/d(t,W) = t^(delta-2)/z` from scratch for
  `x=tz, y=t^-2/z, z=z_*(t)+t^delta W` with a fully generic symbolic
  `z_*(t)` (sympy `Function`), for `delta in {3,4,5,7}`. The note states this
  identity without displaying its derivation; the z_t-terms cancel exactly,
  confirming it.
- **(C)** Verified the classical Jacobian-of-a-composition chain rule
  `d(P,Q)/d(t,W) = [d(P,Q)/d(x,y)]|_{x(t,W),y(t,W)} . det d(x,y)/d(t,W)`
  symbolically for fully abstract `P(x,y), Q(x,y), x(t,W), y(t,W)`. This is
  the multivariable-calculus fact the note implicitly invokes to go from
  "the Keller equation is `J_xy(P,Q)=kappa`" to "`J_tW(P,Q)=kappa t^(d-2)/z`".
- **(D1)** Combined (B)+(C): confirmed the case split `D_k=0` (`k<delta-2`),
  `D_{delta-2}=kappa/alpha` using a **deliberately non-constant** `z_*(t)`
  (`alpha+c1 t+c2 t^2`), resolving a possible misreading (that the split
  requires `z_*` constant) — it does not: `D_k` for `k<delta-2` vanishes
  purely because `kappa/z(t,W)` is regular at `t=0` and gets multiplied by
  `t^{delta-2}`, regardless of `z_*`'s own higher Taylor coefficients.
- **(D2)** A fresh literal native "hard-core normal form" instance
  `P=H^r+U, Q=beta H^s+V` with `H=y^2(z-alpha), z=x^2y`, and
  `(alpha,r,s,beta,U,V,delta)=(5,2,3,4,7x,11x^2,4)` — every numeric value
  disjoint from the note's own worked examples (`alpha=1,r=2,s=5,delta=4` in
  `02`/`03`/`06`). (`delta=4` is forced by this `H` family's `y`-weight, not
  freely chosen; this is recorded honestly, not hidden.) Computed `D_k` two
  independent ways — direct differentiation of the substituted `P(t,W),Q(t,W)`
  in `t,W`, and the claimed sum formula from literally-extracted Taylor rows
  `A_n,B_n` — and confirmed agreement for `k=0..5`.

Run:
```
python3 review_20260919_sonnet_terminal-transverse-recurrence.py
```
Result: 9/9 PASS (exit 0).

## 4. Scope hunt

- **Omitted strata**: the note does not state `A'` and `B'` nonzero
  (`r,s>=1`); if both vanished, `g=gcd(0,0)` is ill-defined and the whole
  row-1 argument (Section 3, consumed by the dichotomy node) degenerates.
  Every worked instance in the repository has `r,s>=2`, so this is a
  boundary condition worth stating explicitly upstream, not a live gap in
  the current sector.
- **Quantifier drift**: none found between prose and the (non-existent)
  checker; the note's own prose is internally consistent with the recurrence
  as independently re-derived.
- **Illegal division**: none in this node; the only division
  (`c=-h_m/g`) belongs to the dichotomy node and is reviewed there.
- **Scope mismatch**: the case split (D1) is conditional on the inherited
  global hypothesis `J_xy(P,Q)=kappa` (a nonzero constant) — i.e. that
  `P,Q` are an actual (hypothetical) Keller pair. This node does not
  construct such a pair; that is the separate upstream dependency
  `R24_GLOBAL_POLYNOMIAL_APPROXIMATE_ROOT` (status checked via
  `proof_context.py`: `AUTHOR-PROOF`, not in this review's assigned scope).
  The recurrence formula itself (A) needs no such hypothesis and is
  unconditionally true for any two formal power series.

## 5. Downstream consumers

`grep depends_on docs/proof-graph.yaml`: consumed directly by
`R24_RAMIFICATION_LEAKAGE_DICHOTOMY`, and transitively (via that node) by
`R24_TERMINAL_SELF_INTERACTION_RESONANCE`,
`R24_NATIVE_DEGENERATE_CUSP_CONTROL`, `R24_ONE_STEP_RESONANCE_TRAP`,
`R24_SIMPLE_LEAKAGE_COLLISION_RESONANCE`,
`R24_MULTIPLE_ROOT_LEAKAGE_JET_FILTER`, `R24_RESONANCE_TOTAL_DEFECT_CORRECTION`,
`R24_NATIVE_ARBITRARY_DEPTH_SATURATION`, `R24_FIRST_LEAKAGE_DIVISIBILITY`
(OPEN), `R24_IMMERSED_NODE_EXCLUSION` (OPEN).

## Verdict

**PASS.** The recurrence and the coordinate-Jacobian identity underlying it
are correct, re-derived here from scratch by two independent symbolic
methods (abstract Leibniz expansion; abstract Jacobian-of-composition chain
rule) and confirmed on a fresh literal native instance disjoint from the
note's own examples. No wording repair needed for this node's own statement.

## Exact scope

Established: the algebraic identity `(T)` and its coordinate origin, as an
unconditional statement about formal power series in `t` with polynomial-in-`W`
coefficients, and as a conditional consequence (case split) of the inherited
global Keller hypothesis `J_xy(P,Q)=kappa`. Not established or re-checked
here: existence of any actual global polynomial pair realizing that
hypothesis (belongs to `R24_GLOBAL_POLYNOMIAL_APPROXIMATE_ROOT`); the degree
bounds `deg A_n<=r, deg B_n<=s` used by the sibling checker
`check_terminal_self_interaction.py` (cited from R27 packet 08, not
re-derived here).
