Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# Cross-model review — R30_FIBER_LABELED_VALUATION_LEMMA (notes 44/45)

19 September 2026. `cross_model_review:` companion to
`45-fiber-labelled-valuation-lemma-luna-review.md` (INDEPENDENT-PASS,
promoted today). Does not change `status` or `review`.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: verify the three-case order identity for
`i_gamma(F,f_c)` (`N<M*n`; `N>M*n,c=K`; `N>M*n,c!=K`) by DIRECT exact
valuation on explicit ramified branches with `n=2` and `n=3`, built from
scratch, rather than by trusting the abstract coefficient-sum formula.

ESTABLISHED FACTS USED: the (partially blocked, see below) checker replay
and the independent exact-substitution computation below.

FIRST OPEN STEP: identical to the note's own — the ramified/non-Morse
global delta conversion, the native source bridge beyond the marked
double-root branches, and any uniform contact-capacity theorem.

FAILURE CRITERION: an explicit ramified branch instance where `ord(f_c)`
disagrees with the stated three-case rule.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: exact computation (own Sympy exact-monomial branch
construction, no truncated power series), documented below.

## Frozen inputs

Base: `origin/main` HEAD `51512209`.

```text
sha256                                                            file
28706c38f83038a17eecf545ad8aaa1fb5f2f330855d83db08d80726e03cfd2c  44-fiber-labelled-valuation-lemma.md
```
This matches review 45's own frozen digest for note 44 exactly (review 45
records `git diff <base> -- 44-...md` as the empty-diff hash
`e3b0c4...`, i.e. no candidate edit was made during that review either).
`45-fiber-labelled-valuation-lemma-luna-review.md` itself hashes to
`afb984ea4075a857d9dab4ff77034d61414b8f966141388623abb2013f011dee`
in this worktree (not separately frozen anywhere, recorded here for
provenance).

Supporting checkers named by review 45:
```text
916dd2e203517365a7ff9c35cfa1dbcbf4bf4ab834a38c47fa80c3ac56464c56  check_q3_two-two-one-one_g5_interpolation.py
8689bc70cdbb42a52e2c03eedad48b0ef2bc7d45cde77659967f499df7516f0b  check_contact_staircase_hermite.py
```
Both digests match review 45's frozen values exactly — no drift.

## Replay (step 2)

```text
$ timeout 300 python3 research/r30-general-polar-rules/check_contact_staircase_hermite.py
PASS R30 smooth contact staircase/Hermite compatibility checkpoint
```
PASS, exit 0 (identical replay already recorded for the sibling
`R30_CONTACT_STAIRCASE_HERMITE` review in this same batch).

```text
$ timeout 300 python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g5_interpolation.py
usage: sage [-h] [-v] [-q] [--simple-prompt] [-V] [-n [{jupyter,jupyterlab}]] [-c [COMMAND]] [file ...]
sage: error: unrecognized arguments: -python
(exit 2)
```
**BLOCKED (local environment, not a mathematical or content finding).**
This checker's own code (`subprocess.run(['sage','-python','-'], ...)`,
line ~239) shells out to `sage -python`. The `sage` binary in THIS
environment (`/usr/bin/sage`, version `10.9`) has a rewritten CLI
(`sage.cli.__main__`, argparse-based) whose `-h` listing shows only
`-c/--command`, `file`, `-n/--notebook`, `-v`, `-q`, `--simple-prompt`,
`-V` — no `-python`/`--python` passthrough at all; `sage --python` fails
identically. `grep -rl "sage.*-python"` finds this pattern in 7 checkers
under `research/r30-general-polar-rules/` alone (15 across all of
`research/`). This is a local Sage-CLI regression affecting every checker
using this subprocess pattern, not specific to note 44/45 or to this
review's mathematical content; it is reported here as a non-blocking
adjacent finding, not fixed (out of this review's scope). Review 45's own
frozen digest for this checker is unchanged since it recorded a successful
replay, so that historical PASS stands on record; this review could not
independently re-execute it in the current environment.

## Independent derivation (step 3)

Script: `review_20260919_sonnet_fiber_valuation.py`. Family
`Psi=v^(k+1)/(k+1)-s^m*v`, `F=Psi_v=v^k-s^m`, branch `v=tau^m'`,
`s=tau^k'` (`k'=k/gcd(k,m)`, `m'=m/gcd(k,m)`) chosen so `F=0` holds
IDENTICALLY along the branch — this makes `phi=Psi(s(tau),v(tau))` an
EXACT single monomial with no truncation/Hensel-iteration error, so every
order computation below is exact, not approximate.

**n=2 branch** (`k=2,m=1`, ramification `n=2`), three `M` values:
```text
M=1: phi=-2tau^3/3, G=tau^3/3,  N=3, M*n=2, K=0 (regime N>Mn)
     c=0(=K): ord(f_c)=3=N        OK
     c=1(!=K): ord(f_c)=2=Mn      OK
M=2: phi=-2tau^3/3, G=-tau^3/3, N=3, M*n=4 (regime N<Mn)
     c=0: ord(f_c)=3=N  OK      c=1: ord(f_c)=3=N  OK
M=3: N=3, M*n=6 (regime N<Mn); both c=0,1 give ord(f_c)=3=N   OK
```

**n=3 branch, a NEW instance** (`k=3,m=1`, different from the note's own
`k=3,m=2` example), three `M` values:
```text
M=1: phi=-3tau^4/4, G=tau^4/4,  N=4, M*n=3, K=0 (regime N>Mn)
     c=0(=K): ord(f_c)=4=N        OK
     c=1(!=K): ord(f_c)=3=Mn      OK
M=2,3: N=4, M*n=6 and 9 (regime N<Mn); both c=0,1 give ord(f_c)=4=N   OK
```
Every one of the 9 `(M, c)` sub-cases across the two ramification indices
matches the note's three-case rule exactly, and — crucially — the `M=1`
instances for both `n=2` and `n=3` are the FIRST exact confirmations of the
`N>M*n` regime (both the `c=K` and `c!=K` sub-cases) anywhere in this
node's evidence: the note's own explicit ramified example only exercises
`N<M*n` (see next paragraph), so this independently closes a gap the note
itself left untested.

**Cross-check of the note's own example** (`k=3,m=2`, `M=4`):
```text
n=3 (expect 3), phi=-3*tau**8/4 (expect -3*tau**8/4), G=-tau**8 (expect -tau**8)
N=8 (expect 8), M*n=12 (expect 12) -> regime N<Mn: True
```
Exact match to every number stated in the note (`phi`, `G`, `N=8`,
`M*n=12`). This also confirms, independently, an observation not spelled
out in either the note or review 45: the note's own explicit ramified
warning example instantiates ONLY the `N<M*n` branch of the three-case
rule (matching, incidentally, its role as a Morse-to-delta counterexample,
which does not need the resonant sub-cases) — the other two regimes are
untested by the note's own displayed example and are supplied by this
review's `n=2`/`n=3`, `M=1` instances above.

## Hunt for specific failure modes (step 4)

- **Omitted strata**: `N=infinity` (common-component case) was not
  separately re-tested; the note's own argument for it is a direct
  coefficient-vanishing argument not requiring a fresh independent replay.
  `e>1` (higher polar multiplicity) also not tested — `i_gamma=e*N` is a
  trivial multiplicative bookkeeping step once `N` is established, not
  independently at risk.
- **Illegal division**: none in this review's construction (exact
  polynomial substitution throughout, no division at all).
- **Quantifier drift**: confirmed absent for the general lemma — the
  three-case rule held on every tested `(n,M,c)` triple, with no silent
  restriction. The q=3 replay and native-Hermite-determinant sections of
  note 44 were NOT independently re-derived by this review (only the
  general branchwise valuation identity was); this review defers to review
  45's detailed audit of those sections (which this review's replay of
  `check_contact_staircase_hermite.py` partially corroborates).

## Agreement/disagreement with the Luna review

Review 45 reaches **INDEPENDENT-PASS** for the stated scope (branchwise
valuation identity, ramified example, q=3 replay, native-Hermite
determinant) and makes one precise clarifying remark not a repair: "this is
the standard normalization formula for a component of multiplicity `e`; it
does not identify `e` with the ramification index `n`" — i.e. `e` and `n`
are logically independent parameters of the branch, both explicit in the
lemma. **Agreement, no disagreement**: this review's exact-substitution
computation independently confirms the coefficient-sum formula's
consequences on 9 fresh `(n,M,c)` instances covering all three case
branches (including two, `N>M*n` with `c=K` and `c!=K`, that the note's own
single explicit example never exercises), and exactly reproduces every
number in the note's own ramified counterexample. Neither review supplies
the ramified/non-Morse global delta conversion or a source bridge; both
name it as the first open step.

## Lean scope comparison

`grep -rl "FIBER_LABELED_VALUATION\|fiber-labelled-valuation"
JC2Formal/` returns no file. `JC2Formal/R30/FiberCapacity.lean` and
`FiberRamificationData.lean` (the two other "fiber"-named R30 modules) are
about a DIFFERENT topic — a genus/delta capacity arithmetic shape shared by
four R29/R30 modules, and a conditional Riemann-Hurwitz interface — neither
formalizes the local branchwise Euler-valuation identity of note 44 (their
own docstrings explicitly disclaim any fiber-component/normalization/
place-at-infinity construction). None of the five Lean files named for this
review batch (`ToricPrimaryDeterminant`, `HermiteJets`, `HermiteLinear`,
`HermiteInterpolation`, `AffineHermite`) reference this node either. No
`docs/r27-r30-formalization-provenance.yaml` entry exists for it. **No
scope mismatch**: this is a same-day-promoted research node with no Lean
consumer yet, consistent with the anticipatory-formalization gap already
found across all four Hermite/valuation nodes in this review batch.

## Verdict

**PASS, agrees with review 45's INDEPENDENT-PASS.** The three-case order
identity is independently confirmed by exact (non-approximate) valuation
on 9 fresh ramified-branch instances at `n=2` and `n=3`, closing the
`N>M*n` regime that the note's own example leaves untested, and exactly
reproducing the note's own example numbers. One checker replay
(`check_q3_two-two-one-one_g5_interpolation.py`) is **BLOCKED** in this
environment by an unrelated `sage` CLI regression (see step 2); this does
not affect the verdict on note 44's core valuation lemma, which this
review verifies independently of that checker. No wording repair needed.

## Scope

Independently established: the three-case branchwise order identity for
`i_gamma(F,f_c)`, confirmed by exact substitution at `n=2` and `n=3` across
all three regimes, plus exact reproduction of the note's own ramified
example. Not established here: the ramified/non-Morse global delta
conversion, the native source-to-normal-form bridge, the g5-interpolation
determinant (checker BLOCKED locally; review 45's historical replay
stands unverified by this review), any uniform contact-capacity theorem,
any Lean formalization of this node, or any Keller/unrestricted-JC2
conclusion.
