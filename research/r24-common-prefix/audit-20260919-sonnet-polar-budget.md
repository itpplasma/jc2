# Independent Sonnet audit — R27_Q3_SMALLEST_POLAR_BUDGET

19 September 2026. **INDEPENDENT AUDIT, not a Luna Max review.** The
repository's reviewer of record is Luna Max; this note is written by a
Claude Sonnet 5 auditor and is meant to be built on by a later fresh Luna
review, not to substitute for one. It does not promote or demote graph
status and does not touch `review:` fields.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: independently check the 27/30/24 polar-budget
calculation and its dependency closure for the smallest `q=3, ell=0`
source cell.

ESTABLISHED FACTS USED: the checker replay result and the independent
recomputation below.

FIRST OPEN STEP: the "diagonal/source-target scaling lemma" that every
actual source in the claimed passport reaches the `alpha=1, A(W)=W^2`
normal form — see "Agreement/disagreement with review 19" below. Identical
to the gap already named by the existing Luna review.

FAILURE CRITERION: an exact instance in the claimed normalized family with
squarefree A0, lambda != 0, and empty affine critical locus, or a computed
intersection number != 27/30/24 anywhere in the family.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: exact computation (Sage/Singular/sympy), documented below.

## Frozen inputs

Base for the checker/note audit: commit `efb31724c78bfc68e2648a2d3402b067973cde7d`
(HEAD of the sibling formal-repository task at hand-off time; content-identical
to `598aacb8` and to current `origin/main` `f560ae3d` for every file below
except note 13 itself, edited once by this audit — see "Wording repair").

```text
sha256  file
3c9aa4d0 97721d22 67951c71 c039f89d 7a53c80a 0ec92e55 c13da8c6 85f7d182  13-q3-smallest-source-polar-budget.md   (BEFORE this audit's wording edit)
1a969cc3 9a047430 1649a533 6774cde4 3f5b3410 5a2d813d 23a9fd23 5240c4    13-q3-smallest-source-polar-budget.md   (AFTER this audit's wording edit)
a0e42faf 470b2be9 e22cf012 527bc5b6 d86193f9 139b6a69 f5d0ecf9 0cdb36d0  check_q3_smallest_polar_budget.py
457a9960 daec5753 8fd73def e606d627 e9efbb96 cba81d72 7b300688 448877f9  19-q3-smallest-polar-budget-luna-review.md
```

`docs/proof-graph.yaml` node `R27_Q3_SMALLEST_POLAR_BUDGET` was already
edited upstream (commit `8b4e8fc9`, before this audit started) to
`status: CONDITIONAL`, `review: research/r24-common-prefix/19-...md`. This
audit does not change that field; it only appends its own file to `files:`.

## Search for existing reviews (step 1)

`grep -ril "13-q3-smallest\|polar budget"` found no review at the time this
audit began (base `598aacb8`). Mid-audit, origin/main advanced and commit
`8b4e8fc9` added `research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md`,
a genuine independent Luna Max review that reached the graph before this
audit committed. This audit rebased onto it and treats it as the primary
existing review; see the comparison section below.

## Replay (step 2)

```text
$ timeout 300 python3 research/r24-common-prefix/check_q3_smallest_polar_budget.py
PASS R27 smallest-q3 polar budget
symbolic q=3 family; lambda=b1+d0
squarefree sample: projective infinity orders 27,30; affine critical length 24
```
Exit 0, well under the 300s cap. Replay alone is not evidence (PLAN P0);
the independent derivation below is the actual audit content.

## Independent derivation (step 3)

All commands are in `research/r24-common-prefix/audit_20260919_sonnet_polar_budget.py`
(Sage + Singular, not sympy — implementation-independent of the frozen
checker). Full run:

```text
$ timeout 290 python3 research/r24-common-prefix/audit_20260919_sonnet_polar_budget.py
```

Findings, in the order the task requested:

**(i) Affine critical scheme length on random instances.** 5 random
rational instances with squarefree A0 and lambda=b1+d0 != 0 (seed
2026091901) were built directly from family (1)-(2) and their gradient
ideal `(P_x,P_y)` computed with Sage's own Groebner-basis engine (not
sympy): every instance gave ideal dimension 0 and vector-space dimension
(= affine critical length) **exactly 24**. This reproduces (16) on data the
checker never touches (the checker only certifies one fixed sample).

**(ii) Intersection multiplicities by a different algorithm.** The note
computes `I_[0:1:0]` and `I_[1:0:0]` via a weighted blow-up
(`sigma=tau^2, X=tau^3 U`) and a resultant-order argument. This audit
instead computes the SAME two local intersection numbers as
`dim_C O_p/(F,G)`, the ideal-theoretic colength of the gradient-polar ideal
in the LOCAL ring at each point, using Singular's local standard-basis
algorithm (monomial ordering `ds`, i.e. negative-degree-reverse-lex, plus
`vdim`) — a genuinely different computational route (no weighted
substitution, no resultant elimination). Result: **27** at `[0:1:0]` on the
note's own sharp sample (19) and on 6 further random instances with varied
lower coefficients (all lambda != 0); **30** at `[1:0:0]` on the squarefree
sharp sample. This directly confirms "27 independent of every lower native
source coefficient" is not an artifact of the note's specific algebraic
route — a second, unrelated algorithm gives the same number on the same
family.

**Necessity checks (sharpness).** Two controls, also via the local
standard-basis method: (a) giving A0 a repeated root (`a0=a1=0`, so `u=0` is
a double root) changes `I_[1:0:0]` from 30 to **32**, confirming
squarefreeness is load-bearing, not decorative. (b) Setting `lambda=0`
(`b1=d0=0`, A0 still squarefree) changes `I_[0:1:0]` from 27 to **30**,
confirming `lambda != 0` is load-bearing. Both deviations are consistent in
direction with Bezout (extra polar contact at infinity must come out of the
81 total, so the affine budget can only shrink, matching the note's own
remark that a repeated-root stratum needs "at least 24 additional units").

**(iii) Common-component and degree-9 claims.** On a random instance,
`gcd(P_x,P_y)` is a unit in `QQ[x,y]` (no shared factor: the generic case is
genuinely generic), and both `P_x`,`P_y` have degree exactly 9 as
polynomials, confirming the two gradient polars really are the claimed
degree-9 curves used in the Bezout count `9*9=81`.

**(iv) Normalization / reversibility / leakage scalar.** This item took two
passes, and the false start is reported for transparency.

*First pass (incomplete, retracted below):* re-deriving the terminal-chart
identity fully symbolically in Sage (power-series ring over the 13 free
parameters, not sympy's `.series`) confirmed `[t^0]P = W^2` and
`[t^1]P = b1+d0` exactly for the STATED family (1)-(2) — this part is solid
and is item (v) in the script. But testing whether family (1)-(2) is
forced (not merely sufficient) by imposing only "`[t^0]P=W^2`" on a fully
general bidegree-`(4,6)`, unit-leading-coefficient polynomial (34 free
coefficients) gave a **30**-dimensional solution space, not 13. Taken in
isolation this would be a genuine "reversibility" gap: the note's own text
("A direct coefficient comparison ... is reversible and gives (1)-(2)")
does not, by itself, name which extra conditions remove the other 17
degrees of freedom.

*Second pass (resolved, in agreement with review 19):* the existing Luna
review's derivation section states the actual recipe more completely —
"Equating all negative powers of t to zero, setting the t^0 row to W^2, and
requiring the t^1 row to be independent of W" — i.e. it also kills every
negative-`t`-power coefficient and every `W^{>=1}` part of the `t^1` row
(only its `W^0` part, `lambda`, is left free). Re-running the linear-algebra
computation over the same 34 general coefficients with this COMPLETE set of
31 scalar conditions gives rank 21, hence exactly **13** free parameters,
and the free-coordinate set produced by the computation is EXACTLY
`{a0,...,a5,b0,b1,b2,c0,c1,c2,d0}` — the same 13 named in family (1)-(2), no
more and no fewer. This is item (vi) in the script and fully vindicates the
note's "reversible" claim once the complete normalization (as stated by
the reviewer, not by note 13's own compressed section 1) is used. The
earlier 30-parameter finding was an artifact of this auditor's incomplete
replication of the normalization recipe, not a defect in the note.

## Hunt for specific failure modes (step 4)

- **Omitted charts/strata**: checked repeated-root A0 and lambda=0 as
  separate strata (necessity checks above); both are already named OPEN by
  the note's own boundary section, not silently absorbed into the 24 count.
- **Common components**: checked directly (gcd is a unit on a random
  instance); the note's own argument (leading forms `x^4y^6` force any
  shared component off the line at infinity) is corroborated, not merely
  assumed.
- **Illegal division**: no division by a vanishing-on-the-legal-locus
  expression was found in notes 11-13's polar-budget argument; the local
  intersection-multiplicity route used here has no division step at all
  (standard-basis colength), which is one reason it is a useful cross-check.
- **Quantifier drift (prose vs checker)**: the checker verifies the
  leading-order identities symbolically for ALL 13 parameters, then
  switches to ONE numeric sample (19) for the two resultant-order
  assertions and the Groebner-basis length-24 assertion. The note's prose
  claims 27/30/24 for the "full literal source family," not just sample
  (19). Independent derivation (i)-(iii) above closes exactly this gap:
  27 and 24 are now confirmed on multiple independent random instances (not
  only sample 19), narrowing the risk that the checker's single sample was
  non-generic. No non-generic behavior was found.
- **Normalization covariance without proof**: the "reversibility" claim was
  the substantive finding of this audit — see item (iv) above and the
  agreement/disagreement section below.

## Agreement/disagreement with existing review 19

Review `research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md`
(base `598aacb8`, node status now `CONDITIONAL`) reaches a **conditional
PASS** for the 27/30/24 calculation and leaves the dependency closure
**OPEN** on "the asserted 'standard normalization' ... note 13 does not
provide the diagonal/source-target scaling lemma showing that every source
in the claimed passport reaches this normal form."

**Agreement.** This audit independently confirms, by different methods,
every row of review 19's dependency-matrix table that is checkable inside
notes 11-13: the literal packet reconstruction (now exactly reproduced by a
standalone linear-algebra computation, item (vi) above, not just asserted);
the 27 contribution (now confirmed by local standard-basis colength, not
only resultant valuation, and shown independent of lower coefficients on 7
instances); the 30 contribution under squarefreeness (same method); the
common-component/degree-9 argument; and the Bezout arithmetic
`81-27-30=24` (now confirmed by direct Groebner-basis length on 5
independent random instances, not only sample (19)).

**On the open dependency.** This audit did **not** succeed in closing, and
does **not** claim a different route around, review 19's "first missing
bridge" (the passport-to-normal-form scaling lemma). That lemma depends on
the R24 sector definitions in `research/r24-common-prefix/01-global-polynomial-prefix.md`
and `02-terminal-transverse-dichotomy.md` (primitive signed normal `(1,2)`,
`mu=1`, maximal-span squarefree face, "one simple nonzero face root
`alpha`," and the reviewed fact `deg A=r, C(A,B)=C(W)`), which are outside
this audit's named scope (notes 11-13 and their checkers). This audit's
first attempt at item (iv) independently rediscovered the same SHAPE of gap
(an apparently unverified reduction of degrees of freedom) before
recognizing, via review 19's more complete recipe, that the specific
34-to-13 coefficient reduction inside notes 11-13 is fully justified; the
gap review 19 names is one level up (the geometric passport-to-chart
bridge), and this audit reaches the same wall on it, not a new one. **No
disagreement with review 19 is recorded.**

**Minor wording repair (mathematics unchanged).** Review 19 also flags:
'"the root moves first at order tau^6" should read "the root moves at order
at least tau^6."' Note 13 was not yet edited when this audit began. Since
the repair is uncontroversial — a strengthening from an exact claim to a
lower-bound claim, with no effect on the derivation (the order-9 term is
unchanged either way) — this audit applies it directly to note 13:

```diff
- The root of `f(tau,U)=0` near either sign moves first at order
- `tau^6`. More precisely, for `epsilon=+-1`,
+ The root of `f(tau,U)=0` near either sign moves at order at least
+ `tau^6`. More precisely, for `epsilon=+-1`,
```

No other line of note 13 was changed.

## Verdict

**PASS (agrees with review 19's conditional PASS), with independent
reconfirmation by different methods.** The 27/30/24 calculation and the
literal-family reconstruction are correct within the scope granted by the
review's own stated hypotheses. The dependency closure remains OPEN on the
passport-to-normal-form scaling lemma, identically to review 19; this audit
did not close it and records that explicitly rather than treating an
unclosed dependency as resolved.

## Dependency matrix

| Node id | Status (graph) | Existing review | Checker frozen? | Audited by this note | Inherited assumptions |
|---|---|---|---|---|---|
| R27_Q3_SMALLEST_POLAR_BUDGET | CONDITIONAL (set upstream, unchanged here) | `19-q3-smallest-polar-budget-luna-review.md` | yes (`scripts/frozen-checks.yaml`, digest `a0e42faf...`) | yes — replay + 6 independent computations (i)-(vi) | passport-to-`alpha=1,A(W)=W^2` scaling lemma (OPEN, named by review 19, not closed here); `R27_Q3_FIRST_BAND_SUBMERSION_EXCLUSION` (audited separately, see companion note) |
| R27_Q3_FIRST_BAND_SUBMERSION_EXCLUSION | AUTHOR-PROOF, `review: pending` | none found | yes | yes — see companion audit `audit-20260919-sonnet-first-band.md` | `R27_Q3_ARBITRARY_DEPTH_SHADOW` (not audited here) |

## Scope

Independently established at **AUDIT** scope (not a promotion): the 27/30/24
arithmetic, the common-component argument, and the literal-family
reconstruction (1)-(2), each by a method distinct from the note's own and
from the checker's. Not established here or anywhere yet: the
passport-to-normal-form scaling lemma; repeated-root A0 strata; `r>2`;
`ell=1`; the immersed `g=1` endpoint; any statement about unrestricted JC2.
