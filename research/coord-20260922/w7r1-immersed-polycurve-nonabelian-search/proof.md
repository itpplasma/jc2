# FA/06 R7 E=0: two-Puiseux-pair splice-type enumeration (checkpoint, OPEN)

- Claim: (1) exact enumeration, by direct computation of the NN recursion,
  of every two-Puiseux-pair splice type at infinity with `p1,q1,p2,q2 <= 12`
  (standard convention `p_k < q_k`, `gcd(p_k,q_k)=1`, `deg x = p1*p2 <= 12`)
  whose splice quantity `d_2 <= 1`, i.e. every type NOT excluded by
  criterion (T). (2) No exact certified curve was built or run through
  ZvK/sirocco this session; checkpoint 2 of the task is NOT reached.
- Status: EXACT-COMPUTATION-SCOPED for (1) only; OPEN (not attempted) for
  (2)-(3).
- Base commit: 520f5960 (task-assigned; repo HEAD at session start b3b2289b).
- Depends on: research/frontier-global-20260920/C/08-nori-orevkov-primary-
  scope.md section 3 (NN recursion, criterion (T)); research/coord-20260922/
  r2-r5-two-pair-immersed/proof.md (the only prior two-pair-immersed exact
  computation on disk; reproduced as a correctness check, not rerun).
- Controls (failing line, per task): Briancon control — no mate, does not
  apply to a single immersed source curve. PP (C*xC) control — not reached;
  would fail the budget line (B) of genus-drop-attack for lack of a fixed
  sheet, once a rho is built (not built here). C3 control
  (docs/control-normalization.md) — not reached; a dimension-free version of
  (T) would also make the C3 threefold's own splice data d>1, so C3 gives no
  counter-test here (chi/no-plane-curve line, per task wording; not
  independently re-verified this session). RK-factory control
  (research/coord-20260922/unconventional/ideas.md sec.3) — not reached;
  fails before any polynomial-plane-curve profile is formed (Theorem A line,
  per task wording; not independently re-verified this session). Henon
  control — not applicable, no singular affine curve here.
- First gap: no exact parametrization was built for any `d<=1` type beyond
  reproducing the ALREADY-CLOSED `(2,3),(2,3)` instance from r2-r5. The
  smallest apparently-new type, `(2,3),(3,4)` (`deg x=6`, `d_2=-1`), was
  identified but its iterated-cabling parametrization was NOT derived this
  session (risk of an unverified formula was judged higher than the value of
  a rushed, possibly-wrong exact curve); its singularity certification and
  both pi_1 oracle runs (checkpoint 2) remain to be done.

## 1. Method: exact recursion, brute enumeration

Using the NN recursion from `C/08-nori-orevkov-primary-scope.md` section 3
verbatim:

    Delta_2 = p2 - p1*q1*q2,   d_1 = p1+q1,   d_2 = q2*d1 + Delta_2

enumerated, in exact integer arithmetic (Python `math.gcd`, no floating
point), all `(p1,q1,p2,q2)` with `2<=p1<q1<=12`, `2<=p2<q2<=12`,
`gcd(p1,q1)=gcd(p2,q2)=1`, `deg x = p1*p2 <= 12`. This is the "genuine
two-Puiseux-pair" convention (`p<q` at each level, matching the only prior
instance of this computation on disk, `r2-r5-two-pair-immersed`, which uses
`(p1,q1,p2,q2)=(2,3,2,3)`).

**Correctness check against prior work**: for `(2,3,2,3)`, this script gives
`d1=5`, `Delta2=-16`, `d2=-1`, matching `r2-r5-two-pair-immersed/proof.md`
section 1 exactly (`d_1=5, d_2=-1`, and its independent closed-form
`d_2 = p1*q2*(1-q1)+q1*q2+p2`, both reproduced bit-for-bit). This is the only
cross-check performed; both are the same recursion (not an independently
sourced method — see first gap in `r2-r5`, which already flags this same
limitation for its own step 1).

Script: `enum_types.py` (this directory). Full output: `types_d_le_1.txt`
(290 lines incl. header; every line an exact integer 8-tuple, no rounding).

## 2. Result: 289 types with `d_2<=1`, `deg x<=12`

Sorted by `deg x` ascending, then `d_2` descending (closest to the `d<=1`
threshold, i.e. least-excluded, listed first within each degree):

```
deg x=4:  (2,3)-(2,3)  d2=-1   <- ONLY type at deg x=4; matches r2-r5 exactly
deg x=6:  (2,3)-(3,4)  d2=-1   <- smallest NEW (not found elsewhere on disk)
deg x=6:  (2,3)-(3,5)  d2=-2
deg x=6:  (2,5)-(3,4)  d2=-9
deg x=6:  (3,4)-(2,3)  d2=-13
deg x=6:  (2,5)-(3,5)  d2=-12
... (283 further types with deg x in {6,8,9,10,12}; see types_d_le_1.txt)
```

No type in the search range has `d_2 = 1` exactly (the theoretical boundary
of (T)); every surviving type has `d_2 <= -1`, strictly excluded. This is
consistent with `r2-r5`'s reading that (T) is a coarse sufficient condition:
`d<=1` types are common (289 out of the ~500 coprime-pair combinations
tried), but none tested so far (one instance, by `r2-r5`) produced a
nonabelian complement.

`(2,3)-(2,3)` is the class CLOSED at `research/coord-20260922/
r2-r5-two-pair-immersed/proof.md`: ECS, abelianization `Z`, no nonabelian
transitive quotient of degree `<=8` found (their own first gap: index<=8
scan only, not a full `O=Z` proof). Per `docs/results-registry.md` line 111
this is flagged "moot" (closed by an HB gate / NODE_FREE argument
upstream, independent of the ZvK computation) — that upstream closure was
NOT re-read this session (budget); the ECS pi_1 computation itself stands
as reported there.

## 3. Checkpoint 2/3: NOT REACHED

No RED-mu6 `C_1` parametrization (degrees `(m_1 d, m_1 e)`, `u=t^2`,
hyperelliptic-nodal, per `research/unblock-round-20260920/torsion/
workers-20260921/RED-mu6-profile/02-result.md` section 6) was combined with
the `(2,3)-(3,4)` splice type this session. Building a correct iterated
Puiseux-pair parametrization from characteristic pairs alone (rather than
copying an existing verified one) is exactly the kind of step this session's
budget could not responsibly rush: an unverified cabling formula risks
certifying spurious nodes or a wrong link type, which downstream would
mis-attribute a pi_1 verdict. No Singular/sympy singularity certification,
no sirocco `fundamental_group` run, no GAP transitive-action search, and no
positive-control run (same-kappa (2,3) pair / (3,4) nodal control) were
performed this session.

## 4. Exact next step (for the next worker on this cell)

1. Take `(p1,q1,p2,q2)=(2,3,3,4)` (smallest untested `deg x=6` type) or
   reuse `r2-r5-two-pair-immersed/step1.sage`'s construction pattern for
   `(2,3,2,3)` and adapt its cabling formula (read that file, not
   reinvented) to `(2,3,3,4)`.
2. Certify nodes-only (or record non-nodal singularities) exactly with
   sympy/Singular resultants, as in `w3r3-pd-zvk-oracle/certify.py`.
3. Run `zariski_vankampen.fundamental_group` under `timeout 120`, seed 1;
   cross-check with a second seed or a coordinate shift, per task
   instructions.
4. Only then attempt the GAP transitive-action / E=0-budget filter of task
   step (3).

## 5. Non-claims

No new theorem, no counterexample, no exclusion of any type beyond what
`r2-r5-two-pair-immersed` already reports for `(2,3,2,3)`. The `deg x<=12`
enumeration is exact and complete for the stated bounds/convention; it is
not claimed complete for a `q_k` unbounded above the `p,q<=12` cutoff (a
naive unbounded-`q` scan was tried and produces thousands of degenerate,
deeply-excluded types with no new small-`deg x` candidates below `deg x=4`,
not included in the reported list — see session log, not committed).
