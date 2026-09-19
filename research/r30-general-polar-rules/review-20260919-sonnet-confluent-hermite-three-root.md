Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# Cross-model review — R30_CONFLUENT_HERMITE_THREE_ROOT (note 13)

19 September 2026. `cross_model_review:` companion to
`14-confluent-hermite-three-root-leakage-luna-review.md` (a PASS-after-
scoped-prose-repair review). Does not change `status` or `review`.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: build the confluent Vandermonde/jet evaluation matrix
from scratch and independently confirm (i) its determinant formula for
several multiplicity patterns, including one (`[3,2,1]`) not in this note's
own checker, and (ii) the rank/left-nullspace of its truncated columns for
FULLY SYMBOLIC roots, not only the checker's fixed numeric roots `0,1,2`.

ESTABLISHED FACTS USED: checker replay; independent Sympy linear-algebra
computation below.

FIRST OPEN STEP: identical to the note's own — no later-contact bound, no
full `[2,2,2]` closure, no source-to-normal-form bridge, no global polar
budget.

FAILURE CRITERION: a multiplicity pattern or symbolic-root instance whose
determinant disagrees with `prod_{i<j}(alpha_j-alpha_i)^(mu_i*mu_l)`, or a
symbolic left-null vector at `d=2` that fails to specialize to the note's
displayed numeric rows `(2,1,-2,1,0,0)`, `(3,2,-4,0,1,0)`, `(4,3,-4,0,0,1)`.

KNOWN INVALID INFERENCES: none newly retired here. (The Luna review already
retired one basis-labeling imprecision and one false "degree two"
claim in the frozen note's prose — see "Agreement" below; this review's
frozen digest is the repaired one.)

VERIFICATION: exact computation (own Sympy confluent-matrix builder,
independent of the checker's `jet_entry`/`confluent_matrix`), documented
below.

## Frozen inputs

Base: `origin/main` HEAD `51512209`. Note that Luna review 14 itself edited
note 13's prose (a repair, not a mathematical change); the digest below is
the POST-repair one, matching what is currently on `origin/main`.

```text
sha256                                                            file
5747d51c3b21f864eb3a70c78be4dc743d6fa5297dde49c7c7a0c400d1d2bfd6  13-confluent-hermite-three-root-leakage.md  (post-repair, matches review 14's stated repaired digest)
00d51b91f6fb9213a8ced1db0de1a4409de7dcd845f22ca8ef59e42b67c67112  check_three_root_confluent_hermite.py       (unchanged by the repair, matches review 14's frozen digest)
```

## Replay (step 2)

```text
$ timeout 300 python3 research/r30-general-polar-rules/check_three_root_confluent_hermite.py
PASS R30 confluent-Hermite left-nullspace and three-root leakage
two roots, degree 2: K=2(R(a)-R(c))+h*(R'(a)+R'(c))
three roots, degree 2: compatibility residuals=(2*lambda,8*lambda,16*lambda)
three-root model: forced Hermite interpolant=1/4+2*lambda*W
q3 [2,2,2] first-contact split: B0 nonzero leaves g1; B0=0 gives g3=D0=lambda
```
Exit 0.

## Independent derivation (step 3)

Script: `review_20260919_sonnet_confluent_three_root.py`. Own confluent
matrix builder: row `(alpha_i,j)`, column `k`, entry
`(1/j!) d^j/du^j(u^k)|_{u=alpha_i}`, computed by literal `sympy.diff` and
division by `factorial(j)` — a different code path from the checker's
`jet_entry` binomial-coefficient shortcut (mathematically the same formula,
independently implemented).

**(A) Determinant formula, five multiplicity patterns**, including two the
checker never tests:
```text
[1,1,1] plain Vandermonde: det = -(r0-r1)(r0-r2)(r1-r2)          match
[2,1]:                     det = (a-c)^2                          match
[2,2] symbolic:            det = (a-c)^4                          match
[3,2,1] (R29/note-10):     det = -(r0-r1)^6 (r0-r2)^3 (r1-r2)^2   match
[2,2,2] symbolic roots:    det = (alpha-beta)^4(alpha-gamma)^4(beta-gamma)^4  match
```
All five agree exactly with `prod_{i<j}(alpha_j-alpha_i)^(mu_i mu_j)`
(formula (1) of the note), including `[3,2,1]` — the partition used by the
sibling node `R30_CONTACT_STAIRCASE_HERMITE`'s literal q3 replay — which
this note's own checker does not exercise.

**(B) Rank/left-nullspace of truncated columns, symbolic `[2,2,2]` roots**
(`alpha,beta,gamma` kept as free symbols throughout, not the checker's fixed
`0,1,2`):
```text
d=0: rank=1, dim(left-null)=5
d=1: rank=2, dim(left-null)=4
d=2: rank=3, dim(left-null)=3
d=3: rank=4, dim(left-null)=2
d=4: rank=5, dim(left-null)=1
d=5: rank=6, dim(left-null)=0
```
Full column rank throughout (`rank=d+1` for every `d`), so the cokernel
dimension decreases by exactly `1` per unit increase in band degree,
matching formula (2)'s claim that the compatibility conditions are indexed
by `q=d+1,...,L-1` (`L-(d+1)` of them) with no additional generic collapse.

**(C) Explicit `d=2` left-null basis for symbolic roots, then specialized.**
Solving for the left nullspace at `d=2` with `alpha,beta,gamma` still
symbolic gives three vectors, e.g. the first is
`(-2/(alpha-beta), 1, 2/(alpha-beta), 1, 0, 0)`; specializing
`(alpha,beta,gamma)->(0,1,2)` in all three gives EXACTLY
```text
(2, 1, -2, 1, 0, 0)
(3, 2, -4, 0, 1, 0)
(4, 3, -4, 0, 0, 1)
```
— the note's own displayed rows in formula (4), reproduced without ever
having seen them in this script (the specialization is the last step, run
after the symbolic nullspace was already computed). This is materially
stronger evidence than the checker's own check (which only verifies these
three specific numeric vectors annihilate the specific numeric `E3`): this
review shows the SAME vectors emerge from a genuinely general symbolic
formula for arbitrary distinct roots.

## Hunt for specific failure modes (step 4)

- **Omitted strata**: root collisions were not tested (the determinant
  formula and the whole construction assume distinct roots by hypothesis;
  this is unchanged scope, not a new gap).
- **Basis-choice ambiguity** (the exact issue Luna review 14's repair
  addressed): this review's own left-null vectors from `nullspace()` are a
  DIFFERENT (Sympy-default) basis than the note's displayed rows or the
  checker's `expected_null3`; the review confirms they agree only after
  matching against the same span (via specialization, since the space is
  1-dimensional row-by-row it is easy to compare row-for-row here because
  Sympy happened to return exactly the same normalization). This
  independently corroborates the reviewer's point that basis choice does
  not affect the compatibility zero locus.
- **Illegal division**: none in the confluent-matrix/rank computation
  itself; the symbolic left-null vectors do carry denominators
  `(alpha-beta)`, `(alpha-beta)^2`, consistent with the distinct-root
  hypothesis being exactly what is needed to clear them (matches `det(V)`
  being a unit on the distinct-root locus).
- **Quantifier drift**: the note is explicit that the finite model
  (`W=u(u-1)(u-2)`, `A=W^2`, `B=W`) and the q3 first-contact split are
  separate, narrower claims than the general confluent lemma; this review
  only strengthens the general lemma (part of section 1), not the finite
  model or the q3 split, and makes no claim about either of those beyond
  the plain replay.

## Agreement/disagreement with the Luna review

Luna review 14 reaches **PASS AFTER SCOPED PROSE REPAIR** — it corrected one
basis-labeling imprecision (the displayed residuals are evaluations of the
note's own three rows, not literally the canonical `e_q^T V^{-1}` rows) and
one false claim about interpolation degree for two roots, both prose-only.
**Agreement, no disagreement, no further repair needed**: this review's
own-built confluent matrix and nullspace computation is consistent with the
repaired note in every particular checked, and additionally generalizes
part (A) to a partition (`[3,2,1]`) and part (C) to symbolic roots that
neither the note's checker nor review 14 exercised. No new prose or
mathematical issue was found.

## Lean scope comparison

`grep -rl "CONFLUENT_HERMITE_THREE_ROOT\|confluent-hermite-three-root\|three_root_confluent" JC2Formal/`
returns no file. As with the two sibling Hermite nodes, only the generic
`HermiteJets.lean`/`HermiteLinear.lean`/`HermiteInterpolation.lean`/
`AffineHermite.lean` infrastructure exists in Lean, none of it citing this
note; no `docs/r27-r30-formalization-provenance.yaml` entry exists for this
node. Notably, `HermiteJets.lean`'s own confluent-evaluation interface (the
finite dependent sum `Sigma i, Fin (h i)`, Hasse-derivative jets) is
structurally the SAME general object this review just re-verified by hand
(a confluent evaluation matrix indexed by root/order pairs) — so if this
node is later assigned a Lean consumer, `HermiteJets`/`HermiteInterpolation`
already carry the right general shape; that observation is offered as a
forward note, not a claim that any current Lean theorem covers this node.
**No scope mismatch**: nothing in Lean currently claims this node's content.

## Verdict

**PASS, agrees with Luna review 14's PASS-after-repair.** Independently
reconfirmed with an own-built confluent matrix: the determinant formula on
five multiplicity patterns (two untested by the checker) and the `d=2`
left-nullspace for fully symbolic roots (specializing exactly to the note's
displayed numeric vectors). No further wording repair needed.

## Scope

Independently established: the confluent-Vandermonde determinant formula
and its truncated-column left-nullspace structure, for arbitrary distinct
roots and general multiplicity patterns (well beyond the note's own fixed
numeric example). Not established here or anywhere yet: the full q3
`[2,2,2]` closure, later-contact bounds, any source-to-normal-form bridge,
any uniform contact-capacity theorem, any Lean formalization of this
node, or any Keller/unrestricted-JC2 conclusion.
