Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# Cross-model review — R30_CONTACT_STAIRCASE_HERMITE (note 10)

19 September 2026. `cross_model_review:` companion to
`11-contact-staircase-hermite-luna-review.md`. Does not change `status` or
`review`.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: independently re-derive the newest-band pivot lemma
`g_n=(M-n)*phi_n`/`delta(phi_n)=R(alpha)` and the confluent-Hermite
left-nullspace mechanism behind relation (4), on data built from scratch
(not the note's/checker's literal packet-13 `[3,2,1]` source).

ESTABLISHED FACTS USED: checker replay; independent numeric-Hensel and
exact linear-algebra computations below.

FIRST OPEN STEP: identical to the note's own — constructing the later
native bands and their simultaneous jets at two-or-more smooth repeated
roots in an actual source cell (this note only audits the pivot/one-branch
case).

FAILURE CRITERION: a random generic instance whose newest-band shift is not
`(M-n)*R(alpha)`, a dependence of the shift on `R'(alpha)`/`R''(alpha)`, or
a confluent-Hermite left-nullspace dimension disagreeing with `4-rank`.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: exact computation (pure-rational-arithmetic Hensel solver,
independent Sympy linear algebra), documented below.

## Frozen inputs

Base: `origin/main` HEAD `51512209`.

```text
sha256                                                            file
f859ccdb160f70f43231e62046d01e8d3ed1eac833be932775de23512b807e0d  10-contact-staircase-hermite.md
8689bc70cdbb42a52e2c03eedad48b0ef2bc7d45cde77659967f499df7516f0b  check_contact_staircase_hermite.py
```
Both match the digests frozen in Luna review 11 exactly — no drift.

## Replay (step 2)

```text
$ timeout 300 python3 research/r30-general-polar-rules/check_contact_staircase_hermite.py
PASS R30 smooth contact staircase/Hermite compatibility checkpoint
newest-band shifts: n=2 -> +2R(c), n=3 -> +R(c), n=4 -> 0, n=5 -> -R(c)
quadratic Hermite relation: 2(B(a)-B(c))+h(B'(a)+B'(c))=0
q3 position-honest shared data satisfy the relation identically
scope: smooth double-root branch and degree-two band only
```
Exit 0.

## Independent derivation (step 3)

Script: `review_20260919_sonnet_contact_staircase.py`. Two independent
pieces, neither importing the checker's literal q3 source:

**(A) Generic Hensel pivot, own solver.** Wrote a from-scratch Hensel-branch
solver over exact `Fraction` arithmetic (no sympy symbols, to sidestep an
earlier fully-symbolic attempt that never finished in time): given a random
rational `A''(alpha)=a2!=0` and random rational higher Taylor data
`A^{(k)}(alpha)`, `k=3..N+2` (no relation whatsoever to the literal `[3,2,1]`
source), solve `v(s)` order by order and compute `phi_n`, `g_n`. Then insert
an extra band `R(x)=r0+r1 x+r2 x^2` at order `n`, for `M in {3,4,5}`,
`n in {M-1,M,M+1}`, 2 random base instances each, and 3 choices of
`(r1,r2)` including nonzero ones:

```text
M=3 n in {2,3,4}: ok=True   (both trials)
M=4 n in {3,4,5}: ok=True   (both trials)
M=5 n in {4,5,6}: ok=True   (both trials)
ALL PART A CHECKS PASSED
```
Every one of the 3x2x3x(3 n-values) = 54 instances gave
`delta(phi_n)=r0` exactly (no `r1`,`r2` dependence) and
`delta(g_n)=(M-n)*r0`, including the resonant `n=M` case going to exactly
zero. This reconfirms the note's lemma on generic (non-literal) data,
across three different `M` and both sides of the resonance, not only the
checker's fixed `M=4` packet.

**(B) Confluent-Hermite left-nullspace by degree, independent of the
note's specific quadratic case.** Built the `4 x (d+1)` value/derivative
evaluation matrix at two points `a,c=a+h` directly (Hasse/ordinary
derivative rows `[point^k]` and `[k*point^(k-1)]`), for `d=0,...,4`, and
computed its rank and left nullspace with Sympy's own linear algebra
(`Matrix.rank`, `Matrix.T.nullspace`) — not by writing down the note's
displayed left-null vector and checking it annihilates the matrix, but by
solving for the nullspace from scratch:

```text
d=0: rank=1, dim(left nullspace)=3
d=1: rank=2, dim(left nullspace)=2
d=2: rank=3, dim(left nullspace)=1   vector (1, h/2, -1, h/2)
d=3: rank=4, dim(left nullspace)=0
d=4: rank=4, dim(left nullspace)=0
```
At `d=2` the computed left-null vector, scaled by 2, is
`(2,h,-2,h)` on `(B(a),B'(a),B(c),B'(c))`, i.e. exactly
`2(B(a)-B(c))+h(B'(a)+B'(c))=0` — relation (4), reproduced by generic
linear algebra with no reference to the note's own derivation. The table
also shows exactly WHERE the "obstruction" (nonzero left nullspace) lives:
it is present for `d<=2` and vanishes identically at `d=3` (matrix becomes
square/invertible: the classical two-double-node Hermite existence/
uniqueness fact) and stays trivial for `d=4`. This directly confirms, by an
independent computation, the same degree-boundary phenomenon the sibling
note 11 states in words ("If C is allowed degree three, its four Hermite
data are freely interpolable and this particular ... obstruction
disappears").

## Hunt for specific failure modes (step 4)

- **Omitted strata**: `A''(alpha)=0` (triple root) is out of scope and was
  not tested (matches the note's own explicit exclusion). No collision
  strata (`h=0`) tested either, since the note's own scope excludes it.
- **Resonance handled correctly**: `n=M` gives an exact zero shift on every
  one of the 6 generic `(M, instance)` pairs tested — a genuine rank drop,
  not silently divided through.
- **Illegal division**: the pivot solver divides only by `a2=A''(alpha)`
  (assumed nonzero throughout, matching the smooth-branch hypothesis); no
  other division occurs.
- **Quantifier drift**: the note's own text is careful that (4) is "a
  compatibility constraint, not an obstruction," and that it can vanish
  identically for the specific q3 allocation — my computation agrees this
  is degree/rank-driven, not source-specific: the same table would hold for
  *any* pair of smooth double roots, since `a,h` were kept fully symbolic
  in part (B).

## Agreement/disagreement with the Luna review

Luna review 11 reaches **INDEPENDENT-PASS** on the literal q3 `[3,2,1]`
replay and the general chain-rule argument for (2)/(4). **Agreement, no
disagreement**: this review reconfirms the pivot lemma by an independently
written numeric solver on generic (non-q3) data across three `M` values,
and reconfirms and generalizes the left-nullspace relation by direct
Sympy linear algebra across five band degrees, exhibiting exactly where it
appears and disappears. Both reviews name the identical first open step
(constructing later native bands and multi-root simultaneous jets); neither
closes it.

## Lean scope comparison

None of `JC2Formal/R30/HermiteJets.lean`, `HermiteLinear.lean`,
`HermiteInterpolation.lean`, or `AffineHermite.lean` cites this node, note
10, or its checker; `grep -rl "CONTACT_STAIRCASE\|contact-staircase"
JC2Formal/` returns nothing. These four modules are generic reusable
confluent-Hermite infrastructure — a Hasse-jet evaluation predicate
(`HermiteJets`), its bundling as a linear map (`HermiteLinear`), a
constructive CRT-based interpolation existence theorem
(`HermiteInterpolation`), and affine transport of jet conditions
(`AffineHermite`) — each explicitly disclaiming any "shared-band
absorption, rank-drop, source, or Jacobian-conjecture theorem." This is
anticipatory scaffolding under `../jc2-formal/CLAUDE.md` section 6, not yet
a consumer of this specific note's pivot lemma or left-nullspace relation.
No `docs/r27-r30-formalization-provenance.yaml` entry exists for this node
either. **No scope mismatch**: nothing in Lean currently claims this note's
content, so there is nothing to overclaim or contradict; the formalization
gap is honest and consistent with the four other Hermite/valuation nodes
reviewed in this batch (see the companion reviews).

## Verdict

**PASS, agrees with Luna review 11's INDEPENDENT-PASS.** Independently
reconfirmed by a from-scratch numeric Hensel solver (generic data, 3 values
of `M`, both sides of resonance) and by from-scratch Sympy linear algebra
recovering the left-nullspace relation and its degree-boundary behavior. No
wording repair needed.

## Scope

Independently established: the newest-band pivot shift formula and the
quadratic confluent-Hermite left-nullspace relation, for smooth double-root
branches, on generic data unrelated to the literal q3 source. Not
established here or anywhere yet: triple-root branches, construction of
later native bands, multi-root simultaneous compatibility, any uniform
contact-capacity theorem, any Lean formalization of this specific
statement, or any Keller/unrestricted-JC2 conclusion.
