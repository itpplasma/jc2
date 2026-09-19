Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# Cross-model review of R30_Q3_SPLIT_SIMPLE_CLOSURE

19 September 2026. Base: worktree `task/review-fourfold-sonnet-20260919` from
`origin/main`. Scope: node `R30_Q3_SPLIT_SIMPLE_CLOSURE`
(`docs/proof-graph.yaml`), status `EXACT-COMPUTATION-SCOPED`, review
`research/r30-general-polar-rules/06-four-two-split-simple-closure-luna-review.md`.
`[4,2]` allocation `(1,1)` (split-simple: quadratic band `B0` has a simple
zero at each of the fourfold and the double root).

## Frozen inputs (sha256)

```
c34691dcc354111ba500679df83c1943023ea03a7c615b134d01726b2bdd3a76  01-four-two-allocation-ledger.md
4dbb219fbf024e3b3fe2e3deca28ab69c5f31380e86922f7b271199d71b5c02b  05-four-two-split-simple-closure.md
873295e757b663cb3c4e63d2cea6b23a099a7d4d1b06f374bda6501d16633b9c  06-four-two-split-simple-closure-luna-review.md
4cd2e96c592f4e11e55a6677844990fdc856457ae6af9270bdb7f129081e7872  check_four_two_split_simple_closure.py
be3d33e3ff6aabea0e11e2e7df79aade218ba48275a675505038812a578d27db  review_20260919_sonnet_split_simple_closure.py
```
(paths relative to `research/r30-general-polar-rules/`)

The note (`05-...md`) and checker (`check_four_two_split_simple_closure.py`)
hashes above are **byte-identical** to the "candidate note/checker hashes"
the Luna review itself records (`4dbb219f...`, `4cd2e96c...`): no drift.

## Reading the existing Luna review first

`06-four-two-split-simple-closure-luna-review.md` gives **INDEPENDENT-PASS
WITH EXPLICIT SCOPE**: reran both this checker and the inherited note-03
checker (both exit 0); confirmed the `H=0` branch is excluded by the
inherited unit-ideal certificate; confirmed only `T` and powers of `H` are
cleared as denominators on `H!=0`; confirmed the reconstructed resultants
`U,V,W` match direct specialized resultants at out-of-sample points (a
different form of internal cross-check than mine, verifying the
interpolation itself rather than the final gcd); records the exact degrees
`546/578/571` and the `gcd_Q[T](U,V,W)=T^32` certificate; and explicitly
notes the argument is **one-directional** (no equivalence/genericity claim
needed): any legal common zero forces `T=0`, contradicting `T!=0`.

This node uses **no msolve call at all** — unlike its `(2,0)` and `(0,1)`
siblings, its emptiness argument is a plain resultant/gcd elimination, so
the independent-verification strategy here is necessarily different in
kind (no msolve-contract question arises).

## Replay

- `check_four_two_split_simple_closure.py` (`timeout 300`, run directly as
  the official checker, not only imported): exit 0, output matches the
  note's degrees/valuations `U=(546,32)`, `V=(578,37)`, `W=(571,40)`, and
  `gcd(U,V,W)=T^32`.

## Independent derivation

`review_20260919_sonnet_split_simple_closure.py` (exit 0, `OVERALL: PASS`)
independently confirms the decisive gcd claim by a method that is NOT
another call to `sympy.gcd` (which is what the checker itself uses):

1. Extracted the checker's own reconstructed `U, V, W` (`runpy.run_path`;
   legitimate reuse of the shared resultant construction, which is itself
   already cross-checked against out-of-sample points per the Luna review —
   what is independently checked here is the *gcd conclusion*, not the
   construction).
2. **Exact polynomial division**: confirmed `T^32` divides each of `U, V, W`
   with zero remainder (a direct, elementary arithmetic fact, not a gcd
   computation).
3. **Evaluation at `T=0`**: computed the three quotients `U/T^32, V/T^32,
   W/T^32` and evaluated each at `T=0`. If all three vanished there, `T`
   would divide every quotient and `T^33` would divide all of `U,V,W`,
   contradicting `gcd=T^32`. Found `U/T^32(0)` is a specific nonzero
   571-digit integer (not all zero) — so `T^33` does **not** divide all
   three, proving `gcd(U,V,W)` is **exactly** `T^32`, by division and
   evaluation alone, without calling any gcd algorithm.
4. **Independent CAS engine cross-check**: separately computed
   `gcd(gcd(U,V),W)` in **Singular** (a different Groebner/gcd
   implementation from sympy's), normalized it monic, and asked Singular
   itself whether it equals `T^32` exactly (`gm-T^32==0`, avoiding text
   parsing of Singular's non-caret monomial display in this build, e.g. it
   prints `T^32` as the bare token `T32`): **confirmed `1` (true)**.

Both the division/evaluation argument (independent of any gcd algorithm) and
the Singular cross-check (a different gcd algorithm/engine) agree with the
note's `sympy.gcd`-based result.

## Consistency and scope checks

- The one-directional logical structure ("any legal common zero forces
  `T=0`, contradicting `T!=0`") is exactly what the division+evaluation
  argument reproduces: no equivalence or genericity assumption is needed,
  matching both notes' explicit disclaimers.
- `boundary:` correctly states this closes only allocation `(1,1)`, not
  `(2,0)`, `(0,1)`, `[4,1,1]`, other passports, or JC2 — consistent with my
  reading of the algebra (this uses a disjoint local family from the other
  two `[4,2]` nodes, sharing only the packet-13 source normalization).

## Verdict

**PASS.** The decisive `gcd(U,V,W)=T^32` claim is confirmed by two
independent routes — an elementary division/evaluation argument that needs
no gcd algorithm at all, and a second CAS engine (Singular) — neither of
which repeats the note's own `sympy.gcd` call.

## Comparison with the Luna review

Agreement on the verdict, scope, and the one-directional logical structure.
The Luna review's own independent contribution was verifying the
resultant *construction* (out-of-sample interpolation checks); this review's
independent contribution is verifying the final *gcd conclusion* by two
routes that avoid recomputing it the same way — together the two reviews
cover both ends of the argument (construction and conclusion) without
overlap.
