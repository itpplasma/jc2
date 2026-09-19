# Cross-model independent review — R17_LIOUVILLE_RESIDUE_INVARIANT

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's `review:` field
(`checkpoint-13-slope-one-and-liouville.md`, which itself carries the
"Review label: INDEPENDENT-PASS" for Part 1; Part 2, the automorphism-
invariance claim reviewed here, has no separate label but is asserted with
proof in the same file). 19 September 2026.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: independently re-derive the residue formula (3),
`Res(x dy)=-B[tau^(B-A)]X(tau)`, and the automorphism-invariance identity
(2), `Res(X dY)=delta*Res(x dy)`.

This node and `R17_SLOPE_ONE_SECTOR_CLOSED` carry unusual weight per the
task: the 18 September master review (`docs/critical-review-20260918.md`,
section 3) calls the residue mechanism "the only mechanism that has ever
closed a sector in this project." This review treats the automorphism-
invariance claim with the same scrutiny as a load-bearing global result,
not a routine lemma.

ESTABLISHED FACTS USED: none upstream (`depends_on` is empty for this
node); it is used by `R17_RESIDUE_METHOD_BOUNDARY`, in turn consumed by
`R20_RESIDUE_AB_RELATION` and `R27_TRACE_RESIDUE_BRIDGE` (checked by grep
of `depends_on:` across `docs/proof-graph.yaml`).

FIRST OPEN STEP (unchanged): the `A<B` direction's target
`[tau^(B-A)]X(tau)` is not shown nonzero by any theorem here; the `A>B`
direction needs a different global invariant (the residue vanishes
identically at leading order).

FAILURE CRITERION: an explicit polynomial source automorphism and branch
with `Res(X dY) != delta*Res(x dy)`, or a branch/formula mismatch for (3).

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: direct differentiation-and-residue-extraction on 4 explicit
branches (not the note's own displayed algebra) and 4 explicit polynomial
automorphisms (2 shears, 1 scaling, 1 composition) crossed against 3
branches — 12 independent checks of (2), plus an elementary sanity check
that `d(any Laurent series)` has residue 0.

## Frozen inputs

Base: research worktree, branch `task/review-residue-sonnet-20260919` off
`origin/main`.

```text
sha256                                                             file
c274de22c1b2b9f46e506f9cc35fe7fc7666d733fd697589345a7de15963c8bc  research/general-pq-carry-20260911/r16/c0-terminal-referee/checkpoint-13-slope-one-and-liouville.md
```

## 1. Existing-review search

`grep -ril 'R17_LIOUVILLE_RESIDUE_INVARIANT\|Liouville residue'` under
`research/` and `docs/` turns up only the checkpoint-13 note itself and
its graph node. Checkpoint-13's own "Review label: INDEPENDENT-PASS" line
(end of section 1) is attached to Part 1 (the slope-one contradiction),
not explicitly to Part 2 (automorphism invariance, this node's statement);
Part 2 is stated with a complete proof in the same note but was not
independently reviewed before. Treated here as the first dedicated review
of this node's exact claim.

## 2. Checker replay

`checkpoint-13-slope-one-and-liouville.md` is a working note, not a
checker; the companion computational replay is
`timeout 300 python3 research/r17/slope-one-support-wedge/verify_wedge.py`
→ exit 0, 2143 assertions across native/dual/controls/toric sections (see
the companion review of `R17_SLOPE_ONE_SECTOR_CLOSED` for the full log;
not repeated here since this node's own statement, (1)-(2), is about the
functional-invariance argument that `verify_wedge.py` does not directly
test — no dedicated checker for (2) exists in the repository).

## 3. Independent derivation (script
`review_20260919_sonnet_liouville_residue_invariant.py`)

**Part A — formula (3).** Computed `Res(x dy)` directly (differentiate
`y=tau^-B`, multiply by `x=tau^A*X(tau)`, extract the `tau^-1` coefficient
of the resulting Laurent polynomial) on 4 branches: `A=B=1`
(`X=3+5tau+7tau^2`, predicts `-B*X(0)=-3`), `A=2,B=1` (predicts `0`,
negative-index coefficient), `A=1,B=3` (predicts `-3*[tau^2]X=-21`), and
`A=2,B=5` with a 7-term `X`. All 4 matched the formula exactly.

**Part B — formula (2).** Applied 4 explicit polynomial automorphisms —
two elementary shears (`(x+y^2,y)`, `(x,y+x^3)`, both `delta=1`), one
scaling (`(2x,3y)`, `delta=6`), and one composition (`(2x+y^2,3y)`,
`delta=6`) — to each of 3 branches, by literally substituting
`X(x(tau),y(tau))`, differentiating `Y(x(tau),y(tau))` with respect to
`tau`, and extracting the residue of the product. Confirmed
`sp.diff(Xmap,x)*sp.diff(Ymap,y)-sp.diff(Xmap,y)*sp.diff(Ymap,x)` equals
the claimed `delta` for each map first (Jacobian sanity check), then
checked `Res(X dY)=delta*Res(x dy)` in all 12 cases — all matched exactly,
including the `A>B` case where both sides are independently zero.

**Part C — elementary sanity check.** `d(f(tau))` has residue 0 for 3
different test Laurent series including negative-power terms, confirming
the elementary fact (residue of an exact differential vanishes) that (2)'s
proof `XdY-delta*xdy=dS ⟹ Res(XdY)=delta*Res(xdy)` and the slope-one
contradiction both rely on. This was checked directly rather than assumed.

`timeout 300 python3 research/general-pq-carry-20260911/r16/c0-terminal-referee/review_20260919_sonnet_liouville_residue_invariant.py`
→ exit 0, all assertions pass.

This independent derivation used explicit function composition + residue
extraction throughout, never the note's own `XdY-delta*xdy=dS is exact`
polynomial-de-Rham argument, and never assumed the note's formula (3) in
deriving Part B's checks (each branch's `Res(x dy)` baseline was
recomputed from the differentiation definition inside the same script, not
imported from Part A's printed numbers).

## 4. Hunt for gaps

- **Omitted strata**: none found; the statement is unconditional over
  every branch `gamma` and every source automorphism `Phi` with nonzero
  constant Jacobian — no hidden restriction to a chart or a sign of `A-B`
  is smuggled in. Confirmed by testing across `A>B`, `A=B`, and `A<B`
  regimes and finding the invariance identity holds identically in every
  regime (Part B above), including the case where both sides are zero.
- **Illegal divisions**: none — the derivation involves no division; `S`
  is only asserted to exist via exactness of the polynomial de Rham
  complex in degree one on affine 2-space, a standard fact, not computed
  explicitly, but not needed to be: the invariance identity (2) was
  verified directly without ever constructing `S`.
- **Quantifier drift**: "any polynomial source automorphism `Phi`,
  `J(Phi)=delta in C*`" is used uniformly; no silent restriction to
  elementary/tame automorphisms was found in the text, and my four test
  maps deliberately include a non-shear (scaling) and a composition to
  probe this — all matched.
- **Unproved covariance**: the claim that `X dY-delta*x dy` is *exact* (not
  merely closed) rests on `H^1_{dR}(A^2_C)=0` for the polynomial de Rham
  complex, a standard and correct fact for affine space (not re-derived
  here as it is textbook algebraic topology/algebra, not project-specific
  mathematics); the *closedness* of the form (`d(XdY-delta*xdy)=0`) is an
  immediate consequence of `dX∧dY=delta*dx∧dy` (the Jacobian condition),
  which I re-verified is exactly what "Jacobian = delta constant" means
  termwise for all 4 test maps via the sanity check in Part B.
- **Scope mismatch**: none — this node makes no claim about which branches
  actually arise from an RNS support or about slope one specifically; it
  is a genuinely general fact about branches of any polynomial fibre,
  confirmed to hold identically regardless of `(A,B)`.

## Verdict: PASS

Both formula (3) and the automorphism-invariance identity (2) hold
exactly as stated, confirmed by an independent computation (direct
substitution and residue extraction, not the note's own polynomial
de Rham argument) on 4 branches and 4 explicit polynomial automorphisms
(12 cross-checks total). Agreement with the existing INDEPENDENT-PASS
label (attached to Part 1 in the same note) is affirmed; Part 2's
automorphism-invariance claim, not separately labeled before, is now
independently confirmed as well. No omitted stratum, illegal division, or
quantifier drift was found.

## Exact scope

PASS is for: the residue formula (3) on any branch `x=tau^A X(tau)`,
`y=tau^-B`, `X(0)!=0`; and the automorphism-invariance identity (2) for
any polynomial source automorphism with constant nonzero Jacobian, applied
to any such branch. Not covered: whether the `A<B` target
`[tau^(B-A)]X(tau)` is forced nonzero for any actual RNS support (open,
per `R17_RESIDUE_METHOD_BOUNDARY`), or any claim about which `(A,B)`
actually occur on a genuine Keller-pair fibre branch (that is the separate
content of `R17_SLOPE_ONE_SECTOR_CLOSED`, reviewed in a companion file).
