# Working review — R27_Q3_DIAGONAL_NORMALIZATION_BRIDGE (Sonnet)

19 September 2026. **Model: Claude Sonnet 5.** Cross-model independent
review by Claude Sonnet; the Luna Max review is recorded separately in the
node's `review:` field (`21-q3-normalization-bridge-luna-review.md`,
already `INDEPENDENT-PASS`). This is a working review recorded per the
repository owner's 2026-09-19 policy that working reviews target the live
dependency set and are distinct from the final independent-review
publication gate. It does not touch `status:` or `review:`; on PASS it is
recorded in a new `cross_model_review:` field.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: independently verify the diagonal source/target scaling
lemma (notes 20/21) — that, at the exact stated hypotheses, `alpha=1`,
`A(W)=W^2` and the leakage-scaling law are reachable by a legal invertible
diagonal coordinate change — and independently determine exactly which
sources in the wider `(q=3,ell=0,r=2)` passport cell that lemma does and
does not reach.

ESTABLISHED FACTS USED: the mechanized replay under "Independent
derivation," which reuses none of notes 20/21's hand algebra.

FIRST OPEN STEP (unchanged, sharpened below): notes 20/21 already state
that a nonconstant common prefix `h(T)` is not removed by diagonal scaling;
this review derives the exact transformation law and shows precisely which
sources are excluded (Part B below), rather than only the qualitative
statement.

FAILURE CRITERION: any of the three headline identities failing a fresh
symbolic series-expansion check, or a demonstration that some nonzero
`h_1,h_2,h_3` CAN be removed by a legal diagonal choice of `(a,b)`.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: exact computation (sympy `series`/`limit`, algebraic
identities), documented below.

## Search for existing reviews (step 1)

`grep -ril "q3-normalization-bridge"` finds
`research/r24-common-prefix/21-q3-normalization-bridge-luna-review.md`
(the existing Luna Max review, already recorded in `review:`) and
`docs/proof-graph.yaml`. No prior cross-model review exists.

## Note on node status (context, not an action taken)

This node was promoted to `INDEPENDENT-PASS` with a Luna review already in
place (`origin/main` commit `48701480`, "Promote reviewed q3 normalization
and completeness," dated today) before this review began. The 19 September
Sonnet audit `audit-20260919-sonnet-polar-budget.md` (read for context, not
reviewed here) independently named this exact diagonal/source-target
scaling gap as the "first missing bridge" before notes 20/21 closed it;
this review's task brief predates that promotion. This review proceeds as
requested — an independent cross-model check of the now-existing
20/21 argument — rather than re-treating it as unreviewed.

## Replay (step 2)

No dedicated checker script is named for this node in
`docs/proof-graph.yaml` (`files:` lists only the two `.md` notes). The
underlying packet-13 checker was already replayed by review 20/21
(`check_q3_smallest_polar_budget.py`, `check_global_prefix.py`, both PASS);
this review does not re-replay those (out of this node's own file list) and
instead supplies a fresh independent derivation.

## Frozen inputs

Base: `origin/main` HEAD at review time,

```text
487014800e3b27c5afc04bff05a3b4a8efaeba83
```

```text
sha256                                                            file
8a2d4fcbfc0dd0fe74cda0fcee0aab7393fbb2667135144c7630bbd6c9dfac24  research/r24-common-prefix/20-q3-normalization-bridge-review.md
1e97e95581251f10e8ef57887d430561357ac023c9ac9b51e7f765f2a03c1381  research/r24-common-prefix/21-q3-normalization-bridge-luna-review.md
e68c968812010aea9b282cbf504e5873d404701a31092f2aa1c5491a1625ae6b  research/r24-common-prefix/02-terminal-newton-and-controls.md
64c351aa8b245feac6bf38e5e731d507a479d1b45f1c590658adb19fe045cd4b  research/r24-common-prefix/01-global-polynomial-prefix.md
```

## Independent derivation (step 3)

Script: `research/r24-common-prefix/review_20260919_sonnet_q3_normalization_bridge.py`
(sympy `series`/`limit`, not the note's hand chain-rule/coefficient
algebra).

**Part A — mechanized replay of the three headline formulas**, at the
note's exact stated hypotheses (`h(t)` already constant `= alpha`):

```text
Ctilde(z)^2 - z^-4(z-1)^2            =  0                       [eq. (2), confirmed]
lim_{t->0} t^-8 Ctilde(z(t))^2       =  W^2   (z=1+t^4 W)        [A(W)=W^2, confirmed]
[t^0] Ptilde (after imposing a^2 b=alpha) = W^2                 [confirmed]
[t^1] Ptilde                         =  a^9 lambda / alpha^7
                                      =  a^-5 b^-7 lambda|_{b=alpha/a^2}  [eq. (4), confirmed]
```

All four match the note exactly. One subtlety surfaced and is worth
recording: the identity "`mu*alpha^-4*[alpha(ab)^4]^2=1`" stated in review
20 is **not** an identity in free `a,b,alpha` — it holds only after
imposing the defining constraint `sigma=a^2 b=alpha` (equivalently
`b=alpha/a^2`), which is exactly the normalizing *choice* of `(a,b)`, not a
free algebraic coincidence. This is implicit throughout notes 20/21 (they
always work with `a,b` already subject to this constraint) but is worth
stating explicitly for anyone re-deriving the lemma from the raw formulas;
it is not a defect, only a documentation gap this review closes.

**Part B — exact transformation law for a nonconstant common prefix**
(the substantive independent contribution). Per
`02-terminal-newton-and-controls.md`, a general passport source has
`z=h(t)+t^delta W` with `h` a genuine polynomial of degree `<= delta-1=3`
(`h(0)=alpha`; `h_1,h_2,h_3` otherwise free — nothing in the cited general
theory forces them to vanish). Applying the *same* diagonal map
(`T=t/(ab)`, `Z=alpha z`) to `h(T)` and dividing by `alpha` gives the new
prefix `h~(t) = 1 + c_1 t + c_2 t^2 + c_3 t^3` with, exactly,

```text
c_1 = h_1 / (alpha (ab)),   c_2 = h_2 / (alpha (ab)^2),   c_3 = h_3 / (alpha (ab)^3).
```

Since `1/(alpha (ab)^k)` is finite and nonzero for every finite nonzero
`a,b,alpha`, **`c_k=0` if and only if `h_k=0`**. The diagonal 2-parameter
family can only *rescale* a nonconstant prefix's coefficients; it can never
annihilate a nonzero one, for any legal choice of `(a,b)`.

**Answer to the task's question ("reachable from an arbitrary source, or
which sources it excludes").** Not reachable from an arbitrary source. The
bridge to the literal `z=1+t^4 W` chart is reachable by this diagonal map
**exactly from the sources that already have a direct `(q=3,ell=0,m=1)`
row**, i.e. `h_1=h_2=h_3=0` at the raw (pre-scaling) level; it excludes
every source in the passport cell whose common-prefix polynomial `h(T)` is
genuinely of degree `>=1` (any of `h_1,h_2,h_3 != 0`). This sharpens notes
20/21's own qualitative remark ("diagonal scaling changes the coefficients
of `h` but does not remove a nonconstant `h(T)-alpha`") into an exact
if-and-only-if transformation law, and confirms it is not merely that the
note's specific method fails on such sources — no diagonal (2-scalar)
legal move whatsoever can reach the target chart from them. Whether a
*non-diagonal* legal move (translation-type, `T`-dependent) exists to
remove `h_1,h_2,h_3` is exactly the open source-reduction question the
node's own boundary already names, and remains untouched by this review.

## Hunt for specific failure modes (step 4)

- **Omitted strata**: none in the diagonal computation itself; Part B shows
  the omission is structural (every passport source with degree-`>=1`
  prefix), not an oversight of a special case.
- **Illegal division**: none found; `mu,nu,sigma` are all explicit nonzero
  monomials in `a,b,alpha` on the stated hypotheses (`alpha!=0`).
- **Quantifier drift**: the node's own boundary text ("This is a conditional
  legal coordinate lemma, not the RNS source-reduction theorem... The
  source-to-chart implication remains OPEN") is accurate and, per Part B,
  understates rather than overstates how narrow the reachable set is.
- **Unproved covariance**: none found; the reversibility claim (the map and
  its inverse preserve support and intersection multiplicities) was not
  independently re-derived here (it is a direct consequence of `(a,b)`
  being invertible scalars) but no gap was found in it.
- **Downstream consumers.** `docs/proof-graph.yaml`:
  `R27_Q3_SMALLEST_POLAR_BUDGET` (status `CONDITIONAL`) depends on this
  node; its own dependency-closure text already names exactly the Part-B
  gap as open. No Lean module in
  `../jc2-formal/docs/r27-r30-formalization-provenance.yaml` names this
  node or `R27_Q3_SMALLEST_POLAR_BUDGET`; neither is yet formalized.

## Verdict

```text
VERDICT: PASS (agrees with the existing Luna INDEPENDENT-PASS)
REVIEWED SCOPE: the diagonal/source-target lemma's three headline formulas
(Ctilde(z)^2, A(W)=W^2, leakage scaling), reversibility, and the exact
transformation law governing which sources the bridge reaches.
FIRST BAD BRIDGE: none within the stated hypotheses.
REPLACEMENT ARGUMENT: none needed; Part B supplies a sharper, exact
characterization of the already-acknowledged scope gap, not a repair.
```

**PASS.** All three headline identities of notes 20/21 were reproduced by
an independent sympy series-expansion computation. This review's
substantive addition is Part B: an exact, closed-form transformation law
(rather than the qualitative statement already in the notes) proving that
the diagonal bridge is reachable if and only if the source already has a
direct `(q=3,ell=0,m=1)` row, and excludes every source with a genuinely
nonconstant common prefix — confirming, and precisely quantifying, that the
"first remaining gap" already named by notes 20/21 and by
`audit-20260919-sonnet-polar-budget.md` is real and structural, not an
artifact of the diagonal method's presentation.
