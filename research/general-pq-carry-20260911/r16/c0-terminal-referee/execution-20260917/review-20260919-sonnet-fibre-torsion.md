# Cross-model independent review — R19_FIBRE_TORSION

19 September 2026. Model: **Claude Sonnet 5**. Cross-model independent review
by Claude Sonnet; the Luna Max review is recorded separately in the node's
`review:` field. Repository policy (2026-09-19): reviews target the live
dependency set; this is a working review, not the final publication-gate
review. Does not touch `status`.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: independently check the first-torsion-layer exact
sequence for `M_P = C[x,y]/delta(C[x,y])`, `delta = J(P,-)`.

ESTABLISHED FACTS USED: the node statement and boundary as recorded in
`docs/proof-graph.yaml`; the source note's section 3 (elementary exact
sequence); no checker exists for this node (verified below).

FIRST OPEN STEP (unchanged by this review): the higher torsion layers and
finite-generation of `M_P` (Friedland's module) remain open; this node only
fixes the first layer.

FAILURE CRITERION: a nonsingular primitive `P` with a reducible fibre for
which the connecting-map construction fails exactness at any of the three
spots, or for which `dim M_P[P-c] != n_c-1`.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: derivation review (no checker) plus an explicit instance
computation, both below.

## Frozen inputs

Base: research worktree at commit `487014800e3b27c5afc04bff05a3b4a8efaeba83`
(branch `task/review-r28-r19-sonnet-20260919`, from `origin/main`).

```text
sha256                                                             file
356dfd4cf17659dd8575b1e41b22d43d30718e87931fddaee754bf5f9885781  research/general-pq-carry-20260911/r16/c0-terminal-referee/execution-20260917/01-native-moments-and-fibre-torsion.md
2148f03815b6790177bd4998257d040f78a59670214a0eb979b4e71d37a9646  docs/proof-graph.yaml (before this review's edit)
```

## 1. Existing-review search

`grep -ril` for the note's directory name, `fibre-torsion`, and `01-native-
moments` under `research/` and `docs/` found no prior `review-*.md` file for
this node. This is the first review.

## 2. Checker replay

`docs/proof-graph.yaml` lists no checker for `R19_FIBRE_TORSION`, only the
note and `docs/literature-statements.yaml`. A `verify_native_moments.py`
does exist in the same folder, but its two assertions
(`d1_residue(Pe**(e-1),e)==1/e`, `d1_residue(Pe**e,e)==0`) test the D1
torsion-ladder moments of section 5.2, not the exact-sequence claim of
section 3. **No checker covers this node's statement; this is a derivation-
only review, as anticipated by the task protocol.**

## 3. Independent derivation

The note (section 3, eqs. 7-9) constructs the map `[G] -> [delta G/f]`
by hand and checks well-definedness/injectivity/surjectivity directly. I
re-derived the same exact sequence by a **different method** — the snake
lemma — and then checked the resulting instance numerically.

**Snake-lemma re-derivation.** For `f=P-c`, `delta(f)=J(P,P-c)=0`, so
`delta(fG)=f*delta(G)`: multiplication by `f` commutes with `delta`, and
`delta` descends to a well-defined `delta_bar` on `A/(f)`. Apply the snake
lemma to

```text
0 -> A --f--> A --> A/(f) -> 0
     |delta    |delta   |delta_bar
0 -> A --f--> A --> A/(f) -> 0
```

(the diagram commutes because of the identity above). Since `A` is a domain
and `f != 0`, multiplication by `f` is injective on `ker(delta)`, so the
snake lemma gives exactly

```text
0 -> ker(delta) -f-> ker(delta) -> ker(delta_bar) -> M_P -f-> M_P -> coker(delta_bar) -> 0.
```

Splitting this six-term sequence at `ker(delta_bar) -> M_P` using
exactness on both sides gives precisely the node's claimed sequence

```text
0 -> ker(delta)/f ker(delta) -> ker(delta_bar) -> M_P[f] -> 0,
```

with the connecting map recipe (lift, apply `delta`, divide by `f`, reduce
mod `delta(A)`) reproducing `[G] -> [delta G/f]` exactly. This is the
standard snake-lemma connecting-map construction, not the note's ad hoc
verification — an independent method reaching the identical sequence.

**Instance check (dimension formula, eq. 9).** Script:
`review_20260919_sonnet_fibre_torsion.py` (same folder). Take
`P = x + x^2*y = x*(1+xy)`, nonsingular (own Groebner-basis witness that
`<P_x,P_y> = (1)`), with fibre `P=0` splitting into the two disjoint smooth
components `x=0` and `1+xy=0` (`n_0=2`; coprimality confirmed by nonzero
resultants). Independently of the note's abstract argument, I found
`delta(xy) = P` exactly (a clean polynomial identity, own computation) and
evaluated `xy` directly on each component: `xy|_{x=0}=0`,
`xy|_{1+xy=0}=-1`. Since `(0,-1)` is not proportional to the diagonal
`(1,1)`, `[xy mod P]` is a genuinely nonzero element of `ker(delta_bar)/C`,
and the connecting map sends it to `[1] in M_P`. This directly confirms
`dim M_P[P] = n_0 - 1 = 1 > 0` with an explicit witness, and yields the
concrete corollary that **no polynomial `Q` solves `J(x+x^2y, Q)=1`** for
this specific `P` — a fact not stated in the note but implied by it.

Run: `python3 review_20260919_sonnet_fibre_torsion.py` — exit 0, all
assertions pass.

## 4. Hunt for gaps

- **Quantifiers**: the node's `ker(delta)=C[P]` hypothesis for the
  dimension formula (9) is invoked "for Keller components" via the
  common-generator lemma; the source note itself flags this restriction
  (section 3, paragraph after eq. 9) rather than hiding it. Since every
  `P` in this project's use is a Keller component by construction, this is
  not a silent narrowing.
- **Illegal divisions**: none found; the connecting map divides `delta G`
  by `f` only after establishing `f | delta G`, both in the note and in my
  snake-lemma account.
- **Omitted strata**: the boundary line explicitly excludes higher torsion
  and finite generation; the statement itself is honestly scoped to the
  first layer only.
- **Covariance**: no coordinate-transport claim is made in this node
  (contrast `R28_COMPLETE_NATIVE_POLAR_TORSION`, which extends this to all
  orders); nothing to check here.

No omitted stratum, illegal division, quantifier drift, or scope
overreach found.

## Verdict: PASS

The exact sequence and the dimension formula are correct as stated, boundary
is honest, and the statement matches `docs/proof-graph.yaml` verbatim. No
Lean module consumes this node directly (only `R28_COMPLETE_NATIVE_POLAR_
TORSION` depends on it, reviewed separately).

## Exact scope

PASS is for: the six-term-sequence claim (7)-(8) for any polynomial `P`,
`f=P-c`, `f != 0`; and the dimension formula (9) conditional on `P`
nonsingular with `ker(delta)=C[P]` (true for Keller components by the cited
common-generator lemma). Not covered: higher torsion depth, finite
generation, or any claim about `[1]` for a general `P`.
