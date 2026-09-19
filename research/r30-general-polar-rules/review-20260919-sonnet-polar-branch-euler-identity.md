# Working review — R30_POLAR_BRANCH_EULER_IDENTITY

**Model:** Claude Sonnet (Sonnet 5, `claude-sonnet-5`). Cross-model
independent review by Claude Sonnet; the Luna Max review is recorded
separately in the node's `review:` field. Policy: this is a working review
under the repository owner's 2026-09-19 decision that reviews target only the
live dependency set; recorded in the node's `cross_model_review:` field. It
is not the final independent/publication-gate review.

## Frozen inputs

- Base commit: `487014800e3b27c5afc04bff05a3b4a8efaeba83` (origin/main,
  "Promote reviewed q3 normalization and completeness").
- Reviewed files and SHA-256:

```text
research/r30-general-polar-rules/00-general-polar-rules-and-falsification-programme.md
  33255d3f1bbe27dfc29535577b6f05db5e61dc2ea621af17bea079817e1f574b
research/r30-general-polar-rules/check_general_polar_rules.py
  2959ac48d78d26ed10ba488da1961db96b1d83eaa7d3d1627d2528db7a7eee59
```

## 1. Existing-review search

`grep -ril` for the node id and for `general-polar-rules`/`polar-branch-euler`
under `research/` and `docs/` finds no prior review file for this node. It is
mentioned once, as "review: pending", in
`docs/reviews/fable-review-db989-20260919.md:229`. This is the first working
review of this node.

## 2. Replay

```text
$ timeout 300 python3 research/r30-general-polar-rules/check_general_polar_rules.py
PASS R30 general polar rules
audit witnesses: 7=4+3, 9=4+5
first-band checks: 36
full-family primary samples: [(2, 27), (2, 27), (3, 71), (3, 71), (4, 135)]
toric seeds: [...]
Euler checks: 12
```

Result: **PASS**, real time ≈1.8 s.

## 3. Independent derivation

Script: `review_20260919_sonnet_polar-branch-euler-identity.py` (same
folder), deterministic, seed 20260919, no network.

Method, deliberately different from the note's checker (which only replays
two fixed fourfold witnesses via resultant valuation and checks an abstract
made-up series for the resonance coefficient): build genuine branches by
substitution and confirm the literal identity

    G(s(tau),v(tau)) == M*phi(tau) - (tau/n)*phi'(tau),  phi=Psi(s(tau),v(tau))

directly (not assumed), plus the two first-band rules via an
order-of-restriction argument (a curve that is regular at the origin has a
unique smooth local branch, and the local intersection number of the pencil
equals the order of vanishing of the other curve restricted to that branch —
an elementary alternative to resultant elimination).

- **Part A** (16 instances, n=1,2,3,4): exact closed-form branches
  `F = v^n - c*s` built by construction (`Psi = v^(n+1)/(n+1) - c*s*v + h(s)`
  for random rational `c`, random `h(s)`, random integer `M`), so `v(tau)=tau`,
  `s(tau)=tau^n/c` is exact with **no truncation**. The substitution identity
  and the vanishing of the coefficient at `tau^(M n)` both confirmed exactly.
- **Part B** (6 of 8 random attempts; the other 2 hit a degenerate leading
  coefficient and were skipped, not miscounted as passes): fully random
  `Psi(s,v)` with no imposed structure, unramified branch (n=1) obtained by
  an independently coded Newton coefficient recursion (own bug found and
  fixed during development: an early version used `sympy.Integer(v0)` on a
  rational root, silently truncating it — a reminder that this class of bug
  is exactly what independent re-implementation is for). Confirmed to
  truncation order 8.
- **Part C** (35 instances, M in {2..6}, h in {2..5}): first-band rules
  `B(0)!=0,h>=2 => I=h-1` and `B(0)=0,B'(0)!=0,h>=3 => I=h`, computed via the
  order-of-restriction method with an independently coded local solver
  (`newton_s_of_v`), not via resultant valuation.

Full replay:

```text
$ timeout 300 python3 research/r30-general-polar-rules/review_20260919_sonnet_polar-branch-euler-identity.py
Part A (exact ramified branches, closed form): identity confirmed on 16 instances, n in {1,2,3,4}
Part B (random Psi, Newton-solved unramified branch): confirmed on 6 random instances out of 8 attempts
Part C (order-of-restriction, own Newton solver): first-band rules confirmed on 35 instances
ALL PASS: review_20260919_sonnet_polar-branch-euler-identity
```

No counterexample found. The identity and both first-band rules hold on
every instance tried, including exact (non-truncated) ramified branches with
n up to 4, which the note's own checker never exercises (its checker only
tests the abstract resonance coefficient on a made-up series and the two
concrete fourfold witnesses, both unramified in the relevant charts).

## 4. Hunt for omitted strata / illegal division / quantifier drift

- **Illegal division**: `G|branch = M*phi - (tau/n)*phi'` divides by `n`;
  the note's prose statement silently assumes `n>=1` (a genuine branch has
  positive ramification index). This is not a hidden division-by-zero in
  the mathematics — `n=0` cannot occur for an actual irreducible branch not
  contained in `s=0` — but it is worth flagging that the informal note
  statement never states `n>=1` explicitly, whereas the Lean formalization
  (see §5) is deliberately division-free and covers `n=0` as a degenerate
  no-op case rather than by hypothesis. No repair needed; the note's
  physical setup (`s=tau^n` parametrizing an actual branch) makes `n>=1`
  implicit, and this working review confirms n>=1 is what is meant.
- **Quantifier drift**: the note's "for finite intersection... every
  normalized branch must be counted exactly once" (branch-completeness) is
  stated as a requirement/caveat, not proved in this note; it is honestly
  scoped as boundary text ("Elementary local identity only; it does not
  prove a fourfold bound or any JC2 sector closure"). No drift found between
  this prose and the checker: the checker's `audit_witness` explicitly
  verifies branch-completeness only for the two displayed fourfold witnesses
  by using two named charts, and does not claim this generalizes — matching
  the note's own scope language.
- **Omitted strata**: none found in the checked identity itself. The
  companion review of R30_SHARED_BAND_ZERO_BUDGET (this folder) finds the
  genuinely omitted stratum (repeated roots needing higher-order data), but
  that is explicitly out of scope for this node's statement.

## 5. Lean consumer scope comparison

`docs/r27-r30-formalization-provenance.yaml` (in `../jc2-formal`) lists
`R30_POLAR_BRANCH_EULER_IDENTITY` consumed by
`JC2Formal/R30/PolarEuler.lean` and `JC2Formal/R30/PolarEulerPowerSeries.lean`
(theorems `branch_euler_mul`, `branch_euler_div`, `branch_euler_coeff`,
`branch_euler_resonant_coeff`, plus power-series substitution/chain-rule
helpers). Direct inspection of `JC2Formal/R30/PolarEuler.lean` confirms:

- `branch_euler_mul` proves the **division-free multiplied** identity
  `n * G|branch = n*M*Ψ|branch - X * d/dX(Ψ|branch)` for an **arbitrary**
  branch polynomial `v : Polynomial K`, under the explicit hypothesis
  `FVanishing n v Ψ` (i.e. `F` vanishes after substitution) — this is
  exactly the algebraic content independently confirmed in Part A/B above,
  stated conditionally on branch existence rather than deriving it.
  No `sorry`/`axiom` present in the three files (`grep` confirms).
- The Lean docstring for `branch_euler_coeff` states explicitly "no
  contact-order or branch-completeness assertion is included here", and the
  provenance file's own `independent_formal_review_status` records "no
  Puiseux existence/completeness or branch-complete theorem" — i.e. the Lean
  scope is a strict subset of the note's own honest boundary language, not
  an expansion of it. **No scope drift found**: Lean formalizes exactly the
  algebraic identity given a branch, matching this working review's Part A/B,
  and does not claim existence of Puiseux branches for a general polynomial
  or the branch-complete accounting, matching the note's stated boundary.

## Verdict

**PASS.** No wording repair needed. The Euler identity `G|branch = M*phi -
(tau/n)*phi'` and the two first-band rules replay correctly and are
independently reproduced by a genuinely different method (order-of-restriction
plus exact closed-form ramified branches) on fresh random instances. Scope
exactly as stated: elementary local identity, no fourfold bound, no JC2
sector closure, no branch-completeness proof. Lean consumer scope matches
(if anything, more conservative than the note).

Exact scope of this PASS: the identity holds for any branch on which `F`
genuinely vanishes (existence of such a branch for a specific `Psi` is a
separate, unaddressed obligation in both the note and the Lean module).
