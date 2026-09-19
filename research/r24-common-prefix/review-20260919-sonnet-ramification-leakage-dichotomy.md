# Working review: R24_RAMIFICATION_LEAKAGE_DICHOTOMY

Model: Claude Sonnet (claude-sonnet-5), 2026-09-19. Cross-model independent
review; the Luna Max review is recorded separately in the node's `review`
field. Policy: working review recorded per node, not the final independent
review publication gate.

## Frozen inputs

Branch `task/review-r24-leakage-sonnet-20260919`, base commit
`487014800e3b27c5afc04bff05a3b4a8efaeba83` (origin/main).

```
sha256  e1dfdd31110482b21de01ae5b90ff6057dc5c2618ffe54e1dfd3a2c5f695dfa0  research/r24-common-prefix/02-terminal-transverse-dichotomy.md
```

No checker file is registered for this node; derivation review only. This
node depends on `R24_TERMINAL_TRANSVERSE_RECURRENCE`, reviewed separately in
`review-20260919-sonnet-terminal-transverse-recurrence.md` (PASS); the
recurrence and coordinate identities are taken as established there.

## 1. Search for existing reviews

`grep -ril` for the node id, "ramification-leakage-dichotomy", and
"terminal-transverse-dichotomy" over `research/` and `docs/` found nothing.
First review of this node.

## 2. Replay

No checker exists. Recorded as no-checker / derivation-only.

## 3. Independent derivation

Script: `review_20260919_sonnet_ramification-leakage-dichotomy.py` (this
folder). Re-derives sections 3-5 of the note from `C[W]` unique
factorization directly, not from the note's own "Hence unique factorization
... gives" paragraph:

- **(E1)** The UFD step: `D_{m-1}=0` reduces to `A_m b = B_m a`; with
  `gcd(a,b)=1` this forces `a | A_m` and `A_m/a = B_m/b =: h_m`. Tested on 8
  random coprime `(a,b)` pairs with random `h`, plus a negative control
  where the row relation is deliberately broken (confirms the criterion is
  a genuine two-way test, not a tautology that always reports "consistent").
- **(E2)** The removability criterion. Re-read the note's own notation
  carefully: `c_1(tilde W)` in `W = tilde W + c_1(tilde W) t + ...` is a
  **function** of `W`, not a constant. Killing row `m` exactly means solving
  `h_m + g.c(W) = 0` for a polynomial `c(W)`, which has a solution
  (`c=-h_m/g`) iff `g | h_m`. Verified directly by division on two concrete
  rows (`h_m=3`: not divisible, not removable; `h_m=5W`: divisible,
  `c=-5` kills the row exactly).
- **(E3)** The immersed-endpoint step: a nonconstant `g` cannot divide a
  nonzero constant (`kappa/((delta-1)alpha)`). Checked by polynomial
  division for `deg g in {1,2,3}` (all give nonzero remainder) versus
  `deg g=0` (a unit, divides exactly) — confirms `g=1` is forced once all
  lower rows are tangent.
- **(E4)** A concrete fresh two-row instance realizing Branch L in the
  abstract row algebra (`g=W, a=1, b=W+2`; row 1 `h_1=2W` tangent/removable,
  row 2 `h_2=5` leaks) — none of these numbers appear in the note.

Run:
```
python3 review_20260919_sonnet_ramification-leakage-dichotomy.py
```
Result: 10/10 PASS (exit 0).

## 4. Scope hunt

- **Omitted strata**: as flagged in the recurrence review, `A'=B'=0`
  (both `A,B` constant) is not explicitly excluded; `gcd(0,0)` is
  conventionally `0`, which would make the whole row-1 factorization
  argument vacuous rather than false. Not a live issue in the sector used
  (`r,s>=2` in every instance seen), but not stated as a hypothesis either.
- **Illegal division**: the division `c_1=-h_1/g` (and `c_m=-h_m/g`) is
  legal exactly when `g|h_m`, which is precisely the branch condition — no
  hidden division by a possibly-vanishing quantity; this was the one place
  worth stressing and (E2) confirms it is handled correctly (the criterion
  is checked before the division, not after).
- **Unproved covariance**: `g=gcd(A',B')` is defined only up to a unit
  constant; the note's final `g=1` (rather than "`g` is a nonzero constant")
  silently uses the standard monic-normalization convention. This is
  harmless (E3 confirms nonconstant `g` cannot divide a nonzero constant
  regardless of normalization) but is not spelled out in the note.
- **Scope mismatch**: Section 5 of the note correctly and explicitly states
  that the immersed endpoint (`g=1`) does **not** exclude nodal
  self-intersecting normalizations — this boundary statement matches the
  proof-graph `boundary:` field verbatim and is not overclaimed.
- The note's own "Branch L" is only shown realizable in the **abstract** row
  algebra (E4); realizing it with actual original-plane polynomial
  Keller-approximating data is explicitly still open
  (`R24_FIRST_LEAKAGE_DIVISIBILITY`, status `OPEN`) — the note does not
  claim otherwise.

## 5. Downstream consumers

`grep depends_on docs/proof-graph.yaml`: consumed by
`R24_TERMINAL_SELF_INTERACTION_RESONANCE`, `R24_FIRST_LEAKAGE_DIVISIBILITY`
(OPEN), `R24_IMMERSED_NODE_EXCLUSION` (OPEN).

## Verdict

**PASS.** The dichotomy (Branch L vs Branch I) and the immersed-endpoint
Bezout identity follow correctly from `C[W]` unique factorization and
elementary degree counting, exactly as the note claims. No wording repair
needed.

## Exact scope

Established: the algebraic dichotomy and the boxed identity `(4)` given the
recurrence `(T)` (reviewed separately) and the standing hypothesis that
`A',B'` are not both identically zero. Not established: that Branch L is
realizable by genuine original-plane polynomial data (open,
`R24_FIRST_LEAKAGE_DIVISIBILITY`); exclusion of immersed self-intersecting
normalizations (open, `R24_IMMERSED_NODE_EXCLUSION`).
