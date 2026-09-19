# Working review — R24_NATIVE_ARBITRARY_DEPTH_SATURATION (Sonnet)

19 September 2026. **Model: Claude Sonnet 5.** Cross-model independent
review by Claude Sonnet; the Luna Max review is recorded separately in the
node's `review:` field (currently `pending` — no Luna review exists yet for
this node; see below). This is a working review recorded per the
repository owner's 2026-09-19 policy that working reviews target the live
dependency set and are distinct from the final independent-review
publication gate. It does not touch `status:` or `review:`; on PASS it is
recorded in a new `cross_model_review:` field.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: independently check that, for `H=y^k(x^2y-1)`,
`P=H^r+lambda x`, explicit polynomial mates `Q_N` satisfy the full reduced
Keller equation to order `2k(N+2)-2`, for `N` (and `k`) beyond what any
existing checker in the repository exercises.

ESTABLISHED FACTS USED: the derivation below (no checker exists for this
node — see "No checker" below).

FIRST OPEN STEP (unchanged): a degree-dependent last-row theorem, and
whether a critical-point-free `q=k+1` leaking source can satisfy the
Keller-component submersion condition, remain open; this node is a control
establishing that no *bounded-depth* closer independent of mate degree can
work.

FAILURE CRITERION: a concrete `(k,r,N)` at which the fresh `(x,y)`-Jacobian
computation disagrees with the claimed closed form or its order-`N+1`
vanishing at `z=1`.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: exact computation (sympy), documented below.

## Search for existing reviews (step 1)

`grep -ril "native-arbitrary-depth-saturation"` under `research/` and
`docs/` finds only `docs/proof-graph.yaml` and `docs/proof-map/proof-map.tex`
(dependency-graph references). No review file exists; `review: pending` is
accurate.

## No checker (step 2)

`docs/proof-graph.yaml`'s `files:` list for this node names only
`research/r24-common-prefix/07-native-arbitrary-depth-saturation.md`; no
`check_*.py` is named, and no file in `research/r24-common-prefix/`
matches this note. **This node has no checker; per protocol it receives a
derivation review only, no replay PASS/FAIL/BLOCKED verdict.** (Its `k=2`
specialization, `R27_Q3_ARBITRARY_DEPTH_SHADOW`/note 09, does have
`check_q3_arbitrary_depth_shadow.py`, but that checker only exercises
`k=2`, `N=0,1` and is reviewed separately in
`review-20260919-sonnet-q3-arbitrary-depth-shadow.md`.)

## Frozen inputs

Base: `origin/main` HEAD at review time,

```text
487014800e3b27c5afc04bff05a3b4a8efaeba83
```

```text
sha256                                                            file
1b15668a7880e864e331c6c3f97d59eedd05e0519c98720805b840f9cd960ad3  research/r24-common-prefix/07-native-arbitrary-depth-saturation.md
```

## Independent derivation (step 3)

Script: `research/r24-common-prefix/review_20260919_sonnet_native_arbitrary_depth_saturation.py`
(sympy; same method as the shadow-control review: build `P`, `H`, `Q_N` as
literal `(x,y)`-bivariate polynomials from the raw `T_j` formula for
general `k`, differentiate directly, and compare against the claimed
closed form, rather than trusting the note's hand chain-rule proof).

This tests **`k=3`, `N=1,2`** — two depths beyond anything checked
anywhere in the repository for this node (no existing checker tests any
`k` other than `2`), plus a `k=2` sanity cross-check against the
already-checked case:

```text
$ timeout 100 python3 research/r24-common-prefix/review_20260919_sonnet_native_arbitrary_depth_saturation.py
== general-k saturation claim, k=3 (never checked elsewhere), N=1,2 ==
k=3 r=2 lam=3 N=1: fresh Jacobian identity = True; ord_(z=1)(J-1) = 2 (claimed N+1=2)
k=3 r=2 lam=3 N=2: fresh Jacobian identity = True; ord_(z=1)(J-1) = 3 (claimed N+1=3)
== sanity cross-check at the already-checked k=2 case, N=0,1 ==
k=2 r=2 lam=2 N=0: fresh Jacobian identity = True; ord_(z=1)(J-1) = 1 (claimed N+1=1)
k=2 r=2 lam=2 N=1: fresh Jacobian identity = True; ord_(z=1)(J-1) = 2 (claimed N+1=2)
ALL CHECKS PASS
```

All four `(k,N)` pairs give exact polynomial-identity agreement (`==0` in
`sympy`, not numeric) between the fresh `(x,y)` Jacobian and the claimed
closed form `F'(z) sum_j c_j F(z)^j`, `F(z)=z^k(z-1)`, and the order of
vanishing at `z=1` matches `N+1` exactly, corroborating the note's general
`k,r` claim beyond its only previously-tested specialization (`k=2`).

The note's further claims — the terminal normalization `A=W^r`,
`g=W^(r-1)`, `[h_1]=[lambda/r]`, and that "`g` divides `Wr(a,b)`, so the
first quadratic obstruction map vanishes identically on `C[W]/(g)`" — are
not independently re-derived here; they depend on the terminal-chart
machinery of `02-terminal-newton-and-controls.md` and the resonance
correction of `06-resonance-total-class-correction.md`
(`R24_RESONANCE_TOTAL_DEFECT_CORRECTION`, itself the sole listed
dependency of this node, `review: pending`, no checker in this batch's
scope either). This review's derivation covers exactly the central
row-agreement identity, which is the load-bearing claim consumed downstream
(see below); it does not re-review the dependency chain up to
`R24_TERMINAL_SELF_INTERACTION_RESONANCE`.

## Hunt for specific failure modes (step 4)

- **Omitted strata**: none found in the tested identity; the `T_j` formula
  range covers every term, as in the `k=2` case.
- **Illegal division**: same structure as the `k=2` case — division only
  by `lambda^(M_j+1)` and `(j+r ell+1)`, both nonzero under the stated
  hypotheses `lambda!=0`, `r>=2`.
- **Quantifier drift**: the note's own final line is explicit that "the
  exact global defect above is nonconstant for every finite N" and this is
  "not a Keller pair"; no overstatement was found beyond that.
- **Downstream consumers.** In `docs/proof-graph.yaml`:
  `R24_NATIVE_ALL_FACE_SATURATION` and `R27_Q3_ARBITRARY_DEPTH_SHADOW`
  both depend on this node; the latter is reviewed separately in this
  batch. No entry for this node exists in
  `../jc2-formal/docs/r27-r30-formalization-provenance.yaml`; it is not
  yet formalized in Lean.

## Verdict

```text
VERDICT: PASS (derivation review; no checker exists for this node)
REVIEWED SCOPE: the general k,r closed-form Jacobian identity and its
order-(N+1) vanishing at z=1, independently confirmed at k=3 (two depths
beyond any existing check) in addition to a k=2 sanity cross-check.
FIRST BAD BRIDGE: none found within the stated hypotheses, for the scope
tested.
REPLACEMENT ARGUMENT: none needed.
```

**PASS** at derivation-review scope. No checker exists for this node, so
this review supplies exact-computation corroboration in place of a replay:
the central row-agreement identity was independently confirmed for `k=3`
at two depths never previously exercised in this repository, in addition
to the already-checked `k=2` case. The terminal-normalization and
resonance-defect claims that build on this identity were not
independently re-derived here and remain covered by their own (separately
pending) reviews.
