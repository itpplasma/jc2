# Cross-model independent review — R17_SLOPE_ONE_SECTOR_CLOSED

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's `review:` field
(`checkpoint-13-slope-one-and-liouville.md`, "Review label:
INDEPENDENT-PASS"). 19 September 2026.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: independently confirm the SW-theorem mechanism (a
polynomial Keller pair cannot have a slope-one mixed first face), that it
is genuinely GLOBAL over its stated hypothesis class (not chart-restricted
or fixed-instance), and compare against GGV 2016 Corollary 1.6.

This node carries unusual weight per the task: the 18 September master
review (`docs/critical-review-20260918.md`, section 3) calls this the only
mechanism that has ever closed a sector in this project — a load-bearing
global result, not a fixed-cell computation. This review is held to that
standard: I checked specifically whether the closure is global over all
sources in the stated class (arbitrary wedge-respecting `p,q`, arbitrary
root multiplicity `r,m`) or secretly restricted to a chart/instance.

ESTABLISHED FACTS USED: `R17_LIOUVILLE_RESIDUE_INVARIANT` (reviewed
separately, companion file, PASS) supplies the automorphism-invariance
half of the argument; not otherwise needed for the SW-theorem itself,
which is self-contained (branch construction + exact-differential
identity, no automorphism used).

FIRST OPEN STEP (unchanged): the surviving RNS terminal theorem must
address `A/B != 1`; in `A<B` the target is `[tau^(B-A)]X`, in `A>B` a
different invariant is needed (residue vanishes identically at leading
order there).

FAILURE CRITERION: an explicit wedge-respecting `p,q`, a nonzero root
`alpha` of `C(z)` of any multiplicity, and a genuine branch on which
`Res(kappa x dy) = 0` or `!= -kappa*e*alpha`; or a genuine wedge-respecting
Keller pair (any `r`) with a slope-one mixed face and `kappa != 0`.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: checker replay (`verify_wedge.py`, 2143 assertions, PASS);
independent construction of two GENUINE (not leading-order-truncated)
Weierstrass-factored branches at root multiplicities `r=2` and `r=3`;
independent re-derivation of `Lambda_gamma(x^h y^k)=0` for `h>k` directly
from its integral definition (8), cross-checked against closed form (10);
explicit tracing of where coprimality, face shape, and `kappa!=0` enter;
comparison against the existing GGV collision-verdict note and against
GGV 2016 Corollary 1.6 as cited there.

## Frozen inputs

Base: research worktree, branch `task/review-residue-sonnet-20260919` off
`origin/main`.

```text
sha256                                                             file
c274de22c1b2b9f46e506f9cc35fe7fc7666d733fd697589345a7de15963c8bc  research/general-pq-carry-20260911/r16/c0-terminal-referee/checkpoint-13-slope-one-and-liouville.md
305b7127d5d5e14b726c1723660a245aa492419667c653595486854b26df7653  research/r17/slope-one-support-wedge/02-wedge-terminal-theorem-or-control.md
968a32395952ec0440b08b22db299930e4dce266233261abf4af2e6adf88c787  research/r17/slope-one-support-wedge/verify_wedge.py
8029d8686ac2684f4ab81ddd9d30560a89b374ac25a07f37b2a4a630a3853287  research/r21-ggv-lowerside/01-collision-verdict.md
```

## 1. Existing-review search

`grep -ril 'slope-one\|R17_SLOPE_ONE'` under `research/` and `docs/` finds
checkpoint-13 (this node's `review:`), note 02
(`slope-one-support-wedge/02-...`), and the GGV comparison note
`research/r21-ggv-lowerside/01-collision-verdict.md`. Checkpoint-13's own
"Review label: INDEPENDENT-PASS" is an internal self-assessment by the
R16-C0 terminal-referee note, not a separate cross-model pass; this is the
first non-Luna review.

## 2. Checker replay

`timeout 300 python3 research/r17/slope-one-support-wedge/verify_wedge.py --section all`
→ exit 0. `{"assertions": 2143, "sections": {"controls": 96, "dual": 1678,
"native": 184, "toric": 185}, "status": "EXACT-COMPUTATION",
"terminal_verdict": "OPEN"}`. All four sections PASS; no FAIL/BLOCKED.

## 3. Independent derivation (script
`review_20260919_sonnet_slope_one_sector_closed.py`)

**Part A — genuine repeated-root branches, not leading-order truncation.**
Built `f(t,z)=(z-alpha)^2-t^3` (`r=2`, so `p(0,z)=(z-alpha)^2` has a
genuine double root at `alpha`) and its EXACT Puiseux solution
`t=tau^2, z=alpha+tau^3`: substituting into `f` gives `tau^6-tau^6=0`
identically (checked with `alpha=7`), not merely to some truncation order.
`e=2` here. Direct computation: `x=tau^2*(alpha+tau^3)`, `y=tau^-2`,
`Res(x dy)=-14=-e*alpha`, exact match, no approximation. Repeated with
`f(t,z)=(z-alpha)^3-t^4` (`r=3`, `alpha=-5`): exact branch
`t=tau^3,z=alpha+tau^4` (`f`-vanishing checked identically), `e=3`,
`Res(x dy)=15=-e*alpha`, exact match. This independently confirms the
note's "arbitrary root multiplicity" claim on two genuinely different
multiplicities using actual Weierstrass factorization, not the note's own
substitution.

**Part B — `Lambda_gamma` from its raw definition, not the closed form.**
Computed `Lambda_gamma(x^h y^k)=Res_gamma(A_G dy)` with
`A_G=x^(h+1)y^k/(h+1)` (the elementary antiderivative of `u^h y^k` in `u`)
directly on the `r=2` branch, for 8 `(h,k)` pairs. Cross-checked against
closed form (10) — all 8 matched exactly. The unconditional rule
`Lambda_gamma=0` whenever `h>k` was confirmed on 3 pairs (all zero, as
required). Two `h<=k` pairs were found to ALSO vanish for a structural
reason unrelated to the `h>k` rule (`Z(tau)=alpha+tau^3` only has support
on multiples of 3, so some admissible target indices miss it) — this
independently reproduces, on a fresh instance, the same phenomenon the
note itself flags in its case-3 analysis (`[tau^(B-A)]X` can vanish even
when the index is legal), not a defect in the theorem.

**Part C — tracing coprimality / face shape / `kappa!=0`.** Neither the
`r=2` nor the `r=3` branch construction referenced any second parameter
`s` or gcd condition — independently confirming the note's explicit
disclaimer ("No square-free hypothesis, coprimality... is needed").
`Lambda_gamma(x^h y^k)=0` for `h>k` is unconditional on the functional
alone (any wedge-respecting or non-wedge monomial); the wedge's actual
role, traced through the note's eq. (12), is to guarantee that **every**
term of `J(P,Q)-kappa` besides the constant `kappa` itself lands in the
`h>k` region, so `Lambda_gamma` annihilates them all and only `kappa`
survives. `kappa!=0` is used exactly once, in the final step
`-kappa*e*alpha != 0`; setting `kappa=0` gives `0=0`, matching the note's
own "kappa=0 full composition: no contradiction" hostile-control row
exactly (independently reasoned, not copied).

`timeout 300 python3 research/r17/slope-one-support-wedge/review_20260919_sonnet_slope_one_sector_closed.py`
→ exit 0, all assertions pass.

## 4. Globality check — is this genuinely global, or chart/instance-bound?

Checked specifically per the task's emphasis:

- The branch construction (note section 3, re-derived independently in
  Part A above) works for **any** nonzero root `alpha` of `C(z)`, of
  **any** multiplicity `m`, via Weierstrass preparation — a general fact
  about plane curve singularities, not restricted to a chosen chart. My
  two instances used different multiplicities (`r=2,e=2` and `r=3,e=3`)
  with different curve shapes, both going through the same argument with
  no case-specific patching.
- The functional `Lambda_gamma` (Part B) is defined for **every**
  polynomial `G`, and its vanishing for `h>k` is unconditional — not a
  property that holds "generically" or "for most instances." I verified
  this is a property of the functional's definition (residue of an
  antiderivative), true by construction for any Laurent series with the
  stated support, not an empirical pattern over sampled cases.
- Section 6 of note 02 (read directly) explicitly handles all root strata
  (multiple distinct roots, a single root of any multiplicity, mixed
  zero/nonzero roots) and states precisely which stratum is excluded (`C`
  a pure monomial `z^m`, i.e. no genuine mixed face) — this is a covered
  case split, not a silently dropped stratum.
- No hidden restriction to the `x=infinity` or `y=infinity` chart, or to a
  specific `(u,v)` rectangle, was found; the theorem in note 02 section 1
  is stated for arbitrary finite polynomials `p,q in C[t,z]` subject only
  to the two wedge inequalities.

**Conclusion**: the closure is genuinely global over the stated class
(every wedge-respecting `p,q` with a genuine mixed nonzero-root face, every
root multiplicity), not chart-restricted or fixed-instance. This matches
the master review's characterization.

## 5. Hunt for gaps

- **Omitted strata**: none found beyond the explicitly-flagged pure-
  monomial-`C` exclusion (section 6 of note 02), which is correctly
  outside the mixed-face hypothesis, not a silently dropped case.
- **Illegal divisions**: `Lambda_gamma(x^h y^k)` divides by `h+1`, always
  positive for `h>=0` — no zero-division risk; verified directly in the
  script (all 8 test cases used `h+1 in {1,2,3,4,5,6}`).
- **Quantifier drift**: "for every polynomial `q` in its entire allowed
  wedge and rectangle" (note section 5) is used consistently; no
  branch-local claim is silently promoted to a global one — the
  branch-to-global step is exactly the automorphism-invariance argument of
  the companion node, reviewed separately and found to hold unconditionally.
- **Unproved covariance**: none found; the branch construction and the
  residue computation are both elementary (Weierstrass preparation,
  differentiation), not asserted-without-proof.
- **Scope mismatch**: confirmed the theorem is slope-one only ("it does
  not touch `A != B`" — the `boundary` field itself says this, and my
  independent branch computations in `R17_LIOUVILLE_RESIDUE_INVARIANT`'s
  companion review show the residue vanishes identically for `A>B` and is
  an undetermined later coefficient for `A<B`, so the SW-theorem's
  restriction to `A=B` is not an artificial narrowing but the actual
  boundary of what the mechanism proves).

## 6. Comparison with GGV 2016 Corollary 1.6

`research/r21-ggv-lowerside/01-collision-verdict.md` (read in full, 108
lines, sha256 above) already establishes, via a symbol-by-symbol method
comparison, that checkpoint-13 Part 1 (this node's exact claim, the `A=B`
slope-one exclusion) **COLLIDES** with GGV 2016 (arXiv:1605.09430v2)
Corollary 1.6, p.5: "If `P,Q in L` and `[P,Q]=mu in K^x`, then there is no
edge of the Newton polygon of `P` with slope 1" — stated for ANY Jacobian
pair, no minimality hypothesis, exactly this node's hypothesis class. GGV
attribute the bare statement to Cassou-Noguès (2011), reproved via
Makar-Limanov's method (2014); GGV's own proof (Theorem 1.5, Lemma 1.1) is
an exact-differential / zero-formal-residue argument in the local
Laurent-Puiseux ring, the same mechanism as checkpoint-13's `dR=QdP+kappa
x dy` identity specialized from the local to the global polynomial ring.
I independently re-confirm this method identification: my Part A branch
construction (Weierstrass preparation + residue of an exact differential)
is precisely GGV's Proposition 1.4 + Theorem 1.5 mechanism, carried out on
the global polynomial primitive `R` (note section 2) rather than GGV's
local Laurent-series primitive `H`.

**Verdict on novelty**: same statement, not weaker or stronger, for the
bare `A=B` exclusion — this node's Part 1 is prior art (traceable through
GGV to Cassou-Noguès 2011 / Makar-Limanov 2014), a conclusion the note
itself accepts (`boundary` field: "NOT NEW... Verified by the controller
at the source, pages 4-5"). Two pieces of this node's total content go
**beyond** GGV 2016 and are not found there (confirmed by re-reading the
collision-verdict note's own explicit statement of this, and independently
consistent with my reading of note 02): (i) the "through-N" strengthened
endpoint statement with explicit finite native weights (13)-(14), proving
a forbidden monomial must exist rather than only excluding the bare
constant-Jacobian case; and (ii) the case-3 exact target
`[tau^(B-A)]X(tau)` for `A<B`, which is `R17_RESIDUE_METHOD_BOUNDARY`'s
content, not found in GGV. The one remaining gap already flagged by the
collision-verdict note (the edge-direction/branch duality translating
GGV's `(rho,sigma)`/`en`/`ell` notation into this project's `(A,B)/tau`
notation was not re-derived symbol-by-symbol) is unchanged by this review;
I did not close it either, since it is standard Newton-Puiseux-at-infinity
duality and re-deriving it symbol-by-symbol would not change the
collision verdict.

## Verdict: PASS (with the existing NOT-NEW scoping already correct)

The slope-one closure holds exactly as stated, is genuinely global over
its hypothesis class (arbitrary wedge-respecting `p,q`, arbitrary root
multiplicity — confirmed on two independently constructed exact Weierstrass
branches), and its bare `A=B` content is prior art via GGV 2016 Corollary
1.6 (Cassou-Noguès 2011 / Makar-Limanov 2014), exactly as the node's own
`boundary` field already states. I found no error, no chart restriction,
no omitted stratum, and no scoped-wording repair needed: the existing
`boundary` field's novelty disclaimer is accurate and does not need
revision.

## Exact scope

PASS is for: the SW-theorem (note 02, section 1) in full generality over
wedge-respecting `p,q` and arbitrary nonzero-root multiplicity; the branch
construction and residue identity `Res(kappa x dy)=-kappa*e*alpha`; and
the GGV collision verdict for the bare `A=B` case. Not covered: `A != B`
(explicitly out of scope, boundary field), existence of an actual RNS
survivor with a slope-one face (none is claimed to exist — the theorem
excludes them), or the strengthened endpoint statement's own independent
review (sections 5, 7-10 of note 02 were read for context but their
finite-weight bookkeeping (13)-(14) was not independently recomputed here
beyond the `Lambda_gamma` spot-checks in Part B).
