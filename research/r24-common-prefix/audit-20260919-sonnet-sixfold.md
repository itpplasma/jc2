# Independent audit — R27_Q3_SIXFOLD_OPPOSITE_FACE_EXCLUSION (Sonnet)

19 September 2026. **THIS IS AN INDEPENDENT AUDIT, NOT THE REPOSITORY'S
REQUIRED FRESH LUNA MAX REVIEW.** The repository policy (`AGENTS.md`)
names Luna Max as reviewer for load-bearing formal candidates; this note
is written by Claude Sonnet 5 acting as an independent auditor so that a
later fresh Luna Max review has a checked starting point, not a
substitute for that review. Per a mid-audit policy decision by the
repository owner, a working review by a fresh model that is not the
author is recorded in the node's `review:` field, while the final
independent (Luna) review remains a separate publication gate; this
audit's `review:` entry follows that policy and does not claim to be
that gate.

Audited node: `R27_Q3_SIXFOLD_OPPOSITE_FACE_EXCLUSION`
(status `AUTHOR-PROOF`, unchanged by this audit — auditors do not alter
`status`).

## FULL-SCOPE GOAL

Unrestricted characteristic-zero polynomial Jacobian Conjecture
(`docs/target.md`). This audit only concerns one local exclusion inside
the smallest `q=3, ell=0, r=2` source cell.

## ESTABLISHED FACTS USED HERE (inherited, not re-audited)

- Packet 13's complete normalized source family `Psi = A0+sB0+s^2C0
  +s^3D0+s^4E0` and the projective polar budget "24 units at the
  opposite infinity point" (`R27_Q3_SMALLEST_POLAR_BUDGET`,
  `research/r24-common-prefix/13-q3-smallest-source-polar-budget.md`).
  **This audit does not re-derive 27/30/24.** It is covered by a
  sibling auditor (task note: "another auditor covers the polar budget
  (note 13)"), and, since this audit started, that node was
  independently reviewed and its status changed from `AUTHOR-PROOF` to
  **`CONDITIONAL`** with review
  `research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md`
  (commit `8b4e8fc9`, merged into the branch base at `f560ae3d`). That
  review is itself a **CONDITIONAL PASS** for the 27/30/24 calculation:
  the calculation is correct given the stated normalization and
  `lambda!=0`, but the "normalization bridge" — that every source in the
  claimed passport actually reaches packet 13's normal form — is
  explicitly left **OPEN**. Both `R27_Q3_SIXFOLD_OPPOSITE_FACE_EXCLUSION`
  and, transitively, this audit inherit that same open bridge: nothing
  below closes it, and the "[6] partition excluded" conclusion is only
  as strong as that inherited, still-open dependency.
- The route ledger's recorded invalid inference
  (`docs/route-ledger.md`, "Scope correction to packet 14"): note 14's
  first version wrongly promoted its `A0=u^6` calculation to all
  translated roots `A0=(u-alpha)^6` by assuming source-translation
  covariance of packet 13's coefficient normal form. That promotion is
  **false** (translation changes the `C0,E0` relations) and was
  withdrawn; note 14 is consumed only at `alpha=0`. Note 16 is supposed
  to close exactly this gap **without** using translation.

## KNOWN INVALID INFERENCES

- "Packet 13's coefficient relations are covariant under source
  translation `y -> y+alpha`" — **false**, retired in the route ledger
  18 September 2026 (see above). This audit specifically checks that
  note 16 does not quietly reintroduce this inference.

## Search for existing reviews

`grep -ril "sixfold" research/ docs/ reviews/` (see full command in
"Replay commands" below) turns up notes 14/16 and their checkers, the
route-ledger entry above, `docs/proof-graph.yaml`, and
`docs/proof-map/proof-map.tex`. **No prior review file exists for notes
14/16 specifically**; `review: pending` in the graph was accurate before
this audit.

## Frozen inputs

Base commit for the audited blobs: `efb31724c78bfc68e2648a2d3402b067973cde7d`
(an ancestor of this branch's integration base `f560ae3d`; verified
`git diff efb31724 f560ae3d -- <all 4 files below>` is empty, i.e. these
files did not change upstream while this audit ran).

| File | sha256 (audited / before repair) |
|---|---|
| `14-q3-sixfold-opposite-face-exclusion.md` | `404be980c7bb3def5fe0ccb464d048c25e2fb134e84281c2e4272df5c8f1b8f5` |
| `16-q3-sixfold-all-positions.md` | `8066db2c7ce5b55aef92483a681027afe2f8e460be1c16e6057c8f812787c6eb` |
| `check_q3_sixfold_opposite_face.py` | `79d77d564b588451e716081c8a23bf0163c104edbe285a8534a6c1f8059423f0` |
| `check_q3_sixfold_all_positions.py` | `f18fcaaa081c5cab77a3db9fa2651bb542a4134e071666e0b217de0281615ac3` |

Neither markdown note was edited by this audit; their digests above are
also the current digests. `check_q3_sixfold_opposite_face.py` was not
edited either. `check_q3_sixfold_all_positions.py` **was** repaired (two
checker-code bugs, mathematics unchanged) — see "Checker repair" below;
its post-repair digest is `05b8d604fec2fd847d19c0ba0f0f70837ed859883fb8c4cc3d5f503cf5ba17d4`.

Environment: sympy 1.14.0, SageMath (system `/usr/bin/sage`), Singular
via Sage, msolve installed but not needed for this audit.

## Replay results (300s cap)

```text
python3 research/r24-common-prefix/check_q3_sixfold_opposite_face.py
  -> PASS, 10.2s   ("PASS q=3 sixfold opposite-face exclusion")

python3 research/r24-common-prefix/check_q3_sixfold_all_positions.py  (BEFORE repair)
  -> FAIL, <1s, AssertionError at line 117:
     assert s.expand(gamma[2]+P2/4)==0

python3 research/r24-common-prefix/check_q3_sixfold_all_positions.py  (after fixing line 117 only)
  -> FAIL, <1s, AssertionError at (then) line 150:
     assert s.expand(r18_center-7776*C2*d0**4)==0

python3 research/r24-common-prefix/check_q3_sixfold_all_positions.py  (AFTER both repairs)
  -> PASS, <1s   ("PASS q=3 sixfold exclusion at every opposite-root position")
```

**check_q3_sixfold_opposite_face.py: PASS as-is.**
**check_q3_sixfold_all_positions.py: FAIL as replayed (two independent
checker bugs); PASS after a scoped, described repair.**

## Checker repair (mathematics unchanged; code bug in the checker only)

This is a direct answer to the question raised mid-audit: **(a) checker
transcription bug, note's mathematics intact.** Evidence for ruling out
(b) sympy-version artifact and (c) a genuine error in note 16:

**Bug 1 (sign), line 117.** The checker asserts
`gamma[2] + P2/4 == 0`, i.e. `gamma_2 = -P2/4`. Note 16 itself states only
"`Pj=0` is necessary for `gamma_j=0`" (sec.3) — it never commits to a
sign for the proportionality constant, so this is purely a checker
assertion, not a note claim. Independently recomputing `gamma_2` from
the note's own displayed `Fh` (eq 7) with the audit's own recursive
power-series solver (not the checker's `mul`/`peval` routine — see
`audit_20260919_sonnet_sixfold.py` part 5) gives
`gamma_2 = +P2/4` exactly, with the SAME sign convention as the other
three (already-correct) assertions on lines 118-120
(`gamma_3=+P3/32`, `gamma_4=+3P4/32`, `gamma_5=+P5/16`). So line 117's
sign is the outlier, isolated to that one line, and the correct
statement is `gamma[2] - P2/4 == 0`.

**Bug 2 (illegal reduction via `.subs`), line 149 (pre-repair).** The
checker computes `r18_center = r18.subs(alpha,0).subs(C2**3, -27/4*d0**2)`.
Sympy's `.subs()` performs syntactic term matching, not polynomial
reduction: it replaces a literal `C2**3` sub-term but does **not**
rewrite `C2**4` or `C2**7` (verified directly:
`(C2**7).subs(C2**3, val) == C2**7`, unchanged). Since `r18` at `alpha=0`
is `256*(2*C2**7+21*C2**4*d0**2+81*C2*d0**4)`, the naive `.subs()` left
it almost untouched, so the assertion against `7776*C2*d0**4` failed.
The mathematically correct reduction is a genuine polynomial remainder
modulo `C2**3+27/4*d0**2` (`sympy.rem`), which gives exactly
`7776*C2*d0**4` — matching note 14's own `r18 = 256*c2*(243/8)*d0**4`
(sec.3) and note 16's `[s^18]R` claim (sec.4) exactly. This audit
verified the corrected value two independent ways: the `rem`-based
reduction, and a hand computation using `C2^7=C2*(C2^3)^2` and
`C2^4=C2*C2^3` substituted in the correct (multiplicative) sense.

**Both bugs are isolated, one-line, purely computational** (a sign typo
and a `.subs`-vs-`.rem` mixup); neither is a version artifact (the
underlying algebraic identities are checked independently below, not
merely "does sympy agree with itself"). The repair:

```diff
- assert s.expand(gamma[2]+P2/4)==0
+ assert s.expand(gamma[2]-P2/4)==0

- r18_center=s.factor(r18.subs(alpha,0).subs(C2**3,-s.Rational(27,4)*d0**2))
- assert s.expand(r18_center-7776*C2*d0**4)==0
+ r18_center0=r18.subs(alpha,0)
+ r18_center=s.rem(s.Poly(r18_center0,C2),
+                   s.Poly(C2**3+s.Rational(27,4)*d0**2,C2)).as_expr()
+ assert s.expand(r18_center-7776*C2*d0**4)==0
```

Before sha256: `f18fcaaa081c5cab77a3db9fa2651bb542a4134e071666e0b217de0281615ac3`.
After sha256: `05b8d604fec2fd847d19c0ba0f0f70837ed859883fb8c4cc3d5f503cf5ba17d4`.
This is the ONLY edit made to any audited file by this audit; note 14 and
note 16's prose are untouched (their content was confirmed correct, not
just their checker).

## Independent derivation

Script: `research/r24-common-prefix/audit_20260919_sonnet_sixfold.py`
(deterministic, no network, sha256
`22a4f2397f3446325b00e353e533c27d4150437d474ec65027f66c796b534e2e`).
Companion: `research/r24-common-prefix/audit_20260919_sonnet_sixfold_groebner.sage`
(sha256 `4ac06a45e2c82938ee47570eb5d52f66ff95ec929a965eb1d50940ed8298396a`).
Run: `python3 research/r24-common-prefix/audit_20260919_sonnet_sixfold.py`
(46 checks, ~5s) and `sage research/r24-common-prefix/audit_20260919_sonnet_sixfold_groebner.sage`
(~10s). Both PASS.

Every step below was computed independently from packet 13's **global**
family (note 13 eqs 1-2), never by reading notes 14/16's own displayed
local formulas first and checking equality — the notes' formulas are
compared only after the audit's own computation is complete.

1. **Local family, symbolic alpha.** Substituting `A0=(u-alpha)^6` into
   packet 13's global `(A0,B0,C0,D0,E0)` by direct coefficient matching
   (no source translation applied to `y`), then shifting `u=w+alpha`,
   reproduces note 16 eq (1) exactly as a polynomial identity in `alpha`
   — i.e. for **every** `alpha`, not `alpha=0`, closing the gap the
   route ledger recorded as invalid for note 14's first version.
2. **Double zero of B, from the Euler pencil.** With `B=beta0+beta1*w
   +b*w^2` left fully general (not yet reduced) and `alpha` random and
   nonzero, `ord_s Res_w(F,G)` for `F=Psi_w`, `G=4Psi-sPsi_s` is exactly
   `5` when `beta0!=0` and exactly `6` when `beta0=0, beta1!=0`, on 6
   independent random rational instances (3 seeds each), confirming note
   16 sec.2's `I=5`/`I=6` claims and that both are far short of the
   required 24 — for generic root position, not a coincidence of
   `alpha=0`.
3. **Forced C0=0, D0=C1^2/(4b).** Blowing up `w=Sz` with `C0,D0` kept as
   **free unknowns** (never pre-substituted, unlike the checker's `Fh,Gh`
   which already assume them), the two lowest-order coefficients of
   `G/S^2` reduce to `2*C0` and `(-C1^2+4*D0*b)/(4*b)`. Setting both to
   zero gives exactly note 16 eq (6), and the **only** divisor appearing
   anywhere in the derivation is `b` — matching the `b!=0` case
   hypothesis exactly, with no other hidden division and no additional
   case split needed.
4. **Legal scaling structural check.** Applying `w=rho*W`,
   `s=(rho^4/b)*S`, `Psi_new=rho^-6*Psi` to the local family: the `A`-
   and `sB`-bands reduce to `W^6` and `S*W^2` with **no constraint on
   rho**; the `C`-band's fixed numeric coefficients `-2,+2,-2` (on
   `w^5,w^4,w^3`) reproduce themselves with `alpha_new=alpha/rho`
   **if and only if** `rho^7=b^2` (checked as an exact polynomial
   remainder modulo `b^2-rho^7`, and confirmed nonzero without that
   relation) — exactly note 16's stated `rho^7=b^2`, and the only
   divisor is again `b` (via `1/b` and the existence of a 7th root in
   the algebraically closed field).
5. **gamma_2..gamma_5 vs P2..P5.** At the normalized slice `b=1`, an
   independently written recursive power-series solver (distinct code
   from the checker's `mul`/`peval`) gives
   `gamma_2/P2=1/4, gamma_3/P3=1/32, gamma_4/P4=3/32, gamma_5/P5=1/16` —
   all four **positive**, confirming Bug 1 above and note 16's own
   formulas.
6. **Unit ideal, independent engine.** `<P2,P3,P4,P5> = (1)` in
   `Q[a,x,y]`, confirmed by Sage/Singular's Groebner basis (`[1]`),
   `I.dimension() == -1` (empty variety over the algebraic closure — so
   no complex point exists, on or off any legal locus), and an explicit
   Bezout cofactor lift. This is a genuinely different CAS/algorithm
   from the checker's sympy `groebner()` call.
7. **B=0 branch, symbolic alpha.** `r15=64*d0*(4*C2^3+27*d0^2)^2` and
   `r16=13824*alpha^4*C2^3*d0^2` reconfirmed by direct elimination;
   solving `r15=r16=0` with `d0` symbolic and nonzero gives **exactly**
   `alpha=0` (all three roots of the resulting cubic in `C2` have
   `alpha=0` — checked by `sympy.solve`, not read off the note), and the
   correctly-reduced `r18` there is `7776*C2*d0^4 != 0`. The `C0!=0` and
   `C0=0,C1!=0` sub-cases (note 16 sec.4, not otherwise re-verified
   numerically by the checker) give `I=10` and `I=12` on 6 random
   instances, both far short of 24.

## Hunt for gaps (task item 4)

- **Omitted charts.** `[6]` has no second root to collide with (all six
  copies of the root coincide); the two branches enumerated (`b!=0`,
  `b=0`) are exhaustive given `B=b*w^2` is forced, and within `b=0`,
  `C0!=0` / `C0=0,C1!=0` / `C0=C1=0` are exhaustive by polynomial degree.
  No chart found omitted.
- **Illegal divisions on the legal locus.** Checked explicitly at every
  step above; the only divisor anywhere in notes 14+16's argument is
  `b` (in the `b!=0` branch), used exactly on `b!=0`. No division by a
  quantity that could vanish within a claimed-nonempty case was found.
- **Translation covariance.** Not used. Step 1 above is the audit's own
  proof that note 16 avoids the retracted inference; it substitutes
  `A0=(u-alpha)^6` directly into the fixed global coordinate system and
  never applies `y -> y+alpha` to the source.
- **Exact-computation scope.** All computations are exact (`sympy.Rational`
  / `QQ`), no floating point, no finite-field-only inference used for
  the final claim (the note's own `Res_A(R4,R5)`-style finite-field
  shortcuts belong to the *five-one* audit, not here).
- **24-unit budget dependency.** Enters exactly once, as the right-hand
  side of `ord_s R>=24` (note 14 eq 3) / `I=24` (note 16 eq 4). Neither
  note re-derives it; both cite packet 13. This audit does not re-derive
  it either (explicitly out of scope, covered by the sibling budget
  audit) and inherits the now-CONDITIONAL status of that dependency
  (see "Established facts" above).

## FIRST OPEN STEP

Within the audited scope (notes 14, 16 and their checkers), there is no
remaining unsupported inference: every algebraic step was independently
rederived and, where feasible, cross-checked with a second CAS engine.
The first genuinely open step is **upstream and inherited**: the
normalization bridge left open by the note-13 Luna review
(`19-q3-smallest-polar-budget-luna-review.md`) — showing that every
source in the claimed passport actually reaches packet 13's exact
normal form. Until that bridge is supplied, "`[6]` excluded" is
conditional on it, exactly as "`R27_Q3_SMALLEST_POLAR_BUDGET`" now is.

## FAILURE CRITERION

A counterexample to any of the independent checks above (a random
instance giving `I(F,G)` different from 5/6/10/12, a nonzero element of
`GB.reduce(...)` for the unit-ideal claim, or a nonzero remainder in any
of the exact symbolic identities) would invalidate the corresponding
step. None occurred across the seeds/instances tried; a failure of the
inherited budget/normalization-bridge dependency would not invalidate
the algebra here but would remove its applicability to any actual
passport source.

## VERIFICATION

Proof obligation discharged by exact symbolic computation (sympy) and
independently cross-checked by a second CAS (Sage/Singular) for the
decisive ideal-membership claim; random-instance checks used only where
the underlying claim is itself an intersection-multiplicity count that
is easiest to state as "generic behavior," always with several
independent seeds and never as the sole evidence for an exact identity.

## Verdict

**PASS, with a scoped checker-code repair** (two isolated bugs in
`check_q3_sixfold_all_positions.py`: a sign typo and a `.subs`-vs-`.rem`
mixup; see "Checker repair"). Notes 14 and 16's mathematics is
independently confirmed correct, including the specific point (removal
of translation covariance) that the route ledger had previously flagged
as a defect in an earlier version of this result. The conclusion
"the `[6]` opposite-face partition is excluded" remains conditional on
the inherited, still-open normalization-bridge dependency of
`R27_Q3_SMALLEST_POLAR_BUDGET`.

## Dependency matrix

| Node / component | Status | Existing review | Checker frozen? | Audited by this note | Inherited assumption |
|---|---|---|---|---|---|
| `R27_Q3_SIXFOLD_OPPOSITE_FACE_EXCLUSION` | AUTHOR-PROOF (unchanged) | none before this audit | No (`scripts/frozen-checks.yaml` has no entry) | Yes — full independent rederivation, both checkers replayed | `R27_Q3_SMALLEST_POLAR_BUDGET` (24-unit budget) |
| `research/r24-common-prefix/14-...md` | consumed at `alpha=0` only | none | n/a | Yes | packet-13 family, translation-covariance retraction |
| `research/r24-common-prefix/16-...md` | consumed for all `alpha` | none | n/a | Yes | packet-13 family; note 14's `alpha=0` base case |
| `check_q3_sixfold_opposite_face.py` | — | — | No | Replayed: PASS as-is | — |
| `check_q3_sixfold_all_positions.py` | — | — | No | Replayed: FAIL as-is, PASS after scoped repair (this audit) | — |
| `R27_Q3_SMALLEST_POLAR_BUDGET` | **CONDITIONAL** (changed 19 Sep by upstream commit `8b4e8fc9`, not by this audit) | `19-q3-smallest-polar-budget-luna-review.md` (CONDITIONAL PASS; normalization bridge OPEN) | Yes, frozen (`scripts/frozen-checks.yaml`, `provenance: gate-run`) | **Not** audited here (explicitly out of scope; inherited assumption per task instructions) | zeroth-row/source normalization, `lambda!=0` |

## Search commands used

```text
grep -ril "sixfold" research/ docs/ reviews/
git show 8b4e8fc9 -- docs/proof-graph.yaml
git diff efb31724 f560ae3d -- research/r24-common-prefix/14-q3-sixfold-opposite-face-exclusion.md \
  research/r24-common-prefix/16-q3-sixfold-all-positions.md \
  research/r24-common-prefix/check_q3_sixfold_opposite_face.py \
  research/r24-common-prefix/check_q3_sixfold_all_positions.py
```
