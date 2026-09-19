# Working review: R24_TERMINAL_SELF_INTERACTION_RESONANCE

Model: Claude Sonnet (claude-sonnet-5), 2026-09-19. Cross-model independent
review; the Luna Max review is recorded separately in the node's `review`
field. Policy: working review recorded per node, not the final independent
review publication gate.

## Frozen inputs

Branch `task/review-r24-leakage-sonnet-20260919`, base commit
`487014800e3b27c5afc04bff05a3b4a8efaeba83` (origin/main).

```
sha256  3ef78a4b44be842cbc0ac28b74fdadb71d87df72a13c6deb2d2e60ff1433b4d7  research/r24-common-prefix/03-terminal-self-interaction-and-resonance.md
sha256  26eb63805e084a7e18fda6a68a5bcfa23e4109c5c5d30eff305de0fd277e9567  research/r24-common-prefix/check_terminal_self_interaction.py
sha256  00d66670368856f13243fa2cfd1284d8708bd6cf0f1b34528e500f5ce907b6ae  docs/route-ledger.md
```

Also consulted: `docs/route-ledger.md` section
"R24/R27 leakage-resonance audit correction — 18 September 2026" (lines
490-527), which records the correction this note's own section 8 refers to.

## 1. Search for existing reviews

`grep -ril` for the node id and "terminal-self-interaction" over `research/`
and `docs/` found no prior review file. First review of this node.

## 2. Replay

```
timeout 300 python3 check_terminal_self_interaction.py
```
Result: **8/8 PASS**, exit 0 (P1, P2 inconsistency; P3 consistency, forced
leakage, and the endpoint class `15c^3=kappa/alpha`; P4 symbolic Lemma A at
`m=2`).

## 3. Independent derivation

Script: `review_20260919_sonnet_terminal-self-interaction-resonance.py`
(this folder). The checker above tests Lemma A only at `m=2` (its P4).
Independently re-derived and tested here:

- **Lemma A at `m=1,2,3`** (the checker's own coverage extended, not
  repeated): for fresh symbolic `a(W),b(W),g(W),h(W)` (low-degree, symbolic
  coefficients, none copied from the note), confirmed directly from the
  recurrence `D_k` that rows `m+1..2m-1` carry no lower forcing and that row
  `2m-1` carries exactly `m h^2 Wr(a,b)`, for all three `m` values. 6/6 PASS.
- **The corrected Theorem B split (4a)-(4c) and the 18 September
  correction**: built a concrete numeric counter-demonstration showing the
  *retracted* claim ("row `2m-1` homogeneous whenever `2m-1<=delta-2`",
  i.e. treating equality the same as strict inequality) and the *corrected*
  claim (equality is the inhomogeneous endpoint, RHS `kappa/alpha` not `0`)
  give **different verdicts** on a concrete instance: with forcing
  `F_{2m-1}=0`, `g=W^2+1`, `kappa/alpha=7/3`, the retracted test wrongly
  declares the row solvable (`0` is trivially divisible by any `g`), while
  the corrected test `[F]=[kappa/alpha] mod g` correctly declares it
  obstructed. This shows the 18 September correction is substantive, not a
  wording change.
- **Parity scope claim**: verified directly, for every even
  `delta in {4,...,12}` and `m=1..5`, that `2m-1` (always odd) never equals
  `delta-2` (always even) — confirming the note's claim that endpoint
  resonance is impossible in the strongest even-`delta` R24 sector, so
  `(4b)` (not `(4c)`) is the only live branch there.

Run:
```
python3 review_20260919_sonnet_terminal-self-interaction-resonance.py
```
Result: 9/9 PASS (exit 0).

## 4. Scope hunt

- **Omitted strata**: Lemma A's proof (both the note's and this review's)
  implicitly assumes `m>=1` and rows `1..m-1` genuinely gauged to zero; the
  case `m=0` (leakage already at row 0, i.e. `A_0,B_0` themselves not
  matching the assumed normal form) is outside the setup by construction
  (row 0 is the fixed leading term `A,B`), consistent with the note.
- **Quantifier drift**: none found; `(4a)-(4c)` in the note's displayed text
  matches exactly what the recurrence forces (checked directly: `D_{2m-1}=0`
  for `2m-1<delta-2`, `D_{delta-2}=kappa/alpha` at equality — no drift
  between "row is homogeneous" prose and the actual algebraic content).
- **Unproved covariance / classification**: Corollary C explicitly stops at
  "higher-degeneracy common critical point, not a complete analytic
  singularity classification" and Corollary D is explicitly scoped to
  `gcd(g,Wr(a,b))=1`. Both boundary statements match the proof-graph
  `boundary:` field and are not overclaimed in the note's own prose.
- **Illegal division**: none found in the reviewed statements; the
  operator-theoretic content (`ker L`, `coker L = C[W]/(g)`) is a quotient
  construction, not a division, and is not exercised further here (it
  underlies `check_terminal_self_interaction.py`'s Gröbner-basis solve,
  which is a different, already-replayed, computational route).
- The instances P1-P3 in the checker are all `delta=4` (even); the
  odd-`delta` endpoint-resonant branch `(4c)` has **no** exact checker
  instance anywhere in this packet — the note states this itself
  ("checker instances all have `delta=4` and are unaffected"). This is a
  real, explicitly acknowledged coverage gap for the odd-`delta` branch,
  not a defect in what is claimed.

## 5. Downstream consumers

`grep depends_on docs/proof-graph.yaml`: consumed by
`R24_NATIVE_DEGENERATE_CUSP_CONTROL`, `R24_ONE_STEP_RESONANCE_TRAP`,
`R24_SIMPLE_LEAKAGE_COLLISION_RESONANCE`,
`R24_MULTIPLE_ROOT_LEAKAGE_JET_FILTER`,
`R24_RESONANCE_TOTAL_DEFECT_CORRECTION`, and transitively
`R24_FIRST_LEAKAGE_DIVISIBILITY` (OPEN).

## Verdict

**PASS.** Lemma A, the corrected Theorem B split, and the even-`delta`
parity scope restriction all replay and independently re-derive correctly.
The 18 September correction is confirmed substantive by an explicit
disagreeing-verdict construction. No wording repair needed beyond what the
note's own section 8 already records.

## Exact scope

Established: sections 1-3 (operator, Lemma A, corrected Theorem B),
Corollaries C-D at their stated restricted scopes (simple root, homogeneous
case, even-`delta`/`gcd(g,Wr)=1`), and the three `delta=4` exact instances.
Not established: any statement in native `x,y` coordinates; a complete
analytic classification of the higher-degeneracy critical point; the
odd-`delta` endpoint-resonant branch beyond the abstract congruence
`(4c)` (no exact instance exists for it); `g=1` in general.
