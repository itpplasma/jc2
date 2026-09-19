# Independent audit — R27_Q3_FULL_FIVE_ONE_EXCLUSION (Sonnet)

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

Audited node: `R27_Q3_FULL_FIVE_ONE_EXCLUSION` (status `AUTHOR-PROOF`,
unchanged by this audit — auditors do not alter `status`).

## FULL-SCOPE GOAL

Unrestricted characteristic-zero polynomial Jacobian Conjecture
(`docs/target.md`). This audit only concerns one local exclusion inside
the smallest `q=3, ell=0, r=2` source cell.

## ESTABLISHED FACTS USED HERE (inherited, not re-audited)

- Packet 13's complete normalized source family and the "24 units"
  projective polar budget at the opposite infinity point — same
  dependency as the sixfold audit, out of this audit's scope by task
  instruction, covered by a sibling auditor. Since this audit started,
  `R27_Q3_SMALLEST_POLAR_BUDGET` was independently reviewed (commit
  `8b4e8fc9`, merged at `f560ae3d`) and its status changed from
  `AUTHOR-PROOF` to **`CONDITIONAL`**, review
  `research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md`:
  **CONDITIONAL PASS** on the 27/30/24 calculation itself, with the
  normalization bridge from an arbitrary passport source to packet 13's
  normal form left explicitly **OPEN**. This audit's conclusion inherits
  that same open dependency.
- `R27_Q3_CENTERED_FIVE_ONE_EXCLUSION` (note 15, the `A0=u^5(u-a)`
  centered slice) is a graph dependency of `R27_Q3_FULL_FIVE_ONE_EXCLUSION`
  but is **not** in this audit's named scope (the task lists only notes
  17, 18 and R29 notes 01-02). It is treated as an inherited assumption,
  not audited here.
- The route ledger's sixfold translation-covariance retraction (see the
  sibling sixfold audit) is the general template this family of results
  follows: R29 note 01 explicitly says it treats the full translated
  `[5,1]` partition "without translating the source, and therefore
  without using the false translation covariance withdrawn in packets
  14-15" — i.e. note 01 is itself already written as the repair, not a
  reused-covariance shortcut. This audit checks that claim directly
  (see "Independent derivation" step 1).

## KNOWN INVALID INFERENCES

- Source-translation covariance of packet 13's coefficient normal form
  (see sixfold audit) — checked not to recur here.
- None specific to notes 17/18/01/02 were found in the route ledger.

## Search for existing reviews

`grep -ril "five-one\|fivefold" research/ docs/ reviews/` finds notes 15,
17, 18, 01, 02, `WORKER-BRIEF.md`, `00-local-polar-setup.md`, the graph,
and the proof-map tex. **No prior review file exists** for notes 17, 18,
01 or 02 specifically; `review: pending` was accurate before this audit.

## Frozen inputs

Base commit `efb31724c78bfc68e2648a2d3402b067973cde7d` (ancestor of this
branch's integration base `f560ae3d`; `git diff efb31724 f560ae3d --
<all 8 files below>` is empty).

| File | sha256 |
|---|---|
| `research/r24-common-prefix/17-q3-five-one-Bzero-exclusion.md` | `e7c305fe6bca1e37b1b6b37a5e8a6bfb1beaadbcde9ed61b89b69307357bfe63` |
| `research/r24-common-prefix/18-q3-full-five-one-exclusion.md` | `674798841525fbeba609cc3b03a42124d7faec7c956d66198af208ad1a99ea17` |
| `research/r29-local-repeated-root-polar/01-fivefold-translated-newton-reduction.md` | `d33866485520a9ab01addc698fd9ba2bf868f2b6cfd7bf011489dde0ccccb47e` |
| `research/r29-local-repeated-root-polar/02-fivefold-translated-high-contact-exclusion.md` | `47a0ea540d71630901f4489cc92c04c74041615c1957724907c76e210a8303cd` |
| `research/r24-common-prefix/check_q3_five_one_Bzero.py` | `cb2c2daf170caebeb0599dbf4a813cf6593b10dcf589affe954b68635b87b88b` |
| `research/r24-common-prefix/check_q3_full_five_one_hensel.py` | `1a1c08f6e978389ed1d20c85c1c383b5c957ba616b88461053b1f6acb50ac82c` |
| `research/r29-local-repeated-root-polar/check_fivefold_translated_newton_reduction.py` | `bbe6ee7ff84cd3304cb6ca3ebd9acee5f028755dd952130f89854f0d56932355` |
| `research/r29-local-repeated-root-polar/check_fivefold_translated_high_contact_exclusion.py` | `8c060c79e2834f84ca52002a38987414dec9df6e6d82f06aab8fcec45572044d` |

No checker bug was found in this audit's four checkers (contrast with
the sixfold audit, where two were found and repaired). `18-q3-full-
five-one-exclusion.md` **was** edited — a one-line stale-filename repair,
described below; its digest above is the pre-repair value. All other
seven files are unedited and the digests above are current.

Environment: sympy 1.14.0, SageMath (`/usr/bin/sage`), Singular via
Sage, msolve installed but not needed.

## Note-18 wording repair (documentation only, scoped)

Note 18's header (line 4-5) said "Companion checker:
`check_q3_five_one_hensel_saturation.py`", but the actual file on disk
(and the one listed in `docs/proof-graph.yaml`, replayed throughout this
audit, and referenced by note 18's own sec.4 "Evidence scope" text) is
`check_q3_full_five_one_hensel.py` — a stale filename, unambiguous and
mathematics-free. Repaired:

```diff
- `check_q3_five_one_hensel_saturation.py`.
+ `check_q3_full_five_one_hensel.py`.
```

Before sha256: `674798841525fbeba609cc3b03a42124d7faec7c956d66198af208ad1a99ea17`.
After sha256: `246d55363c28c01685b9d1fce307628da5417922c8b3abf9b2217d5fd7a39b99`.
No other line of note 18 was touched.

## Replay results (300s cap)

```text
python3 research/r24-common-prefix/check_q3_five_one_Bzero.py
  -> PASS, 1.3s   ("PASS translated [5,1] B0=0 exclusion")

python3 research/r24-common-prefix/check_q3_full_five_one_hensel.py
  -> PASS, 7.9s   ("PASS full translated [5,1] q=3 Hensel saturation")

python3 research/r29-local-repeated-root-polar/check_fivefold_translated_newton_reduction.py
  -> PASS, 1.0s   ("PASS R29 translated [5,1] local Newton reduction")

python3 research/r29-local-repeated-root-polar/check_fivefold_translated_high_contact_exclusion.py
  -> PASS, 28.8s  ("PASS translated [5,1] high-contact exclusion")
```

**All four checkers PASS as-is, no repair needed.** No BLOCKED/timeout
occurred (all well under the 300s cap).

## Independent derivation

Script: `research/r24-common-prefix/audit_20260919_sonnet_five_one.py`
(deterministic, no network, sha256
`4b26dc92b3235f8d99db41056ab96bea583e284a44fcb25b6dcc88ef8f763de8`).
Companion: `research/r24-common-prefix/audit_20260919_sonnet_five_one_groebner.sage`
(sha256 `55d190a28a99f753e555b571ac70e471aa55bb1ca64725ea42b8a74df9d54103`).
Run: `python3 research/r24-common-prefix/audit_20260919_sonnet_five_one.py`
(41 checks, ~3s) and, from `research/r24-common-prefix/`,
`sage audit_20260919_sonnet_five_one_groebner.sage` (~10s). Both PASS.

1. **Local families, symbolic root position/separation.** Substituting
   `A0=(u-alpha)^5(u-alpha-1)` (note 17, B0=0 branch) and
   `A0=(u-alpha)^5(u-alpha-d)` (note 01, general branch, **symbolic
   separation `d`, never scaled to 1**) into packet 13's global family
   and shifting reproduces note 17 eq (1) and note 01 eq (2) exactly, as
   polynomial identities in `alpha` (and `d`). No source translation is
   used, matching note 01's own stated scope ("without translating the
   source, and therefore without using the false translation covariance
   withdrawn in packets 14-15") — independently confirmed, not merely
   quoted.
2. **Note 17's B0=0 low-contact bounds.** `ord_s Res_w(F,G)` is exactly
   8 (`C0!=0`) and 10 (`C0=0,C1!=0`) on 6 random rational instances with
   generic `alpha`, and the crux `C0=C1=0` resultant is exactly
   `[s^12]=-12500*d^4` (`d=lambda`), independent of `alpha` and `C2`,
   confirmed by full symbolic elimination (not an instance check) —
   matching note 17 secs.2-4 exactly.
3. **Note 01's B0!=0 low-contact bounds.** `ord_s Res_v(F,G)` is exactly
   7 (`C0!=0`), 8 (`C0=0, C1^2!=4bD0`), and 10 (`C0=C1=D0=0`) on 9 random
   rational instances with generic `alpha,d`, matching note 01 secs.3-4.
   The identity `lambda = D0(local) - alpha*b` (note 01 eq 3) is
   confirmed algebraically from `B0(u)=b*(u-alpha)^2` (the forced
   double-zero form) and packet 13's global `lambda=b1+d0`.
4. **The Hensel pair (h,k), fully from scratch.** Imposing
   `C1=2*b*rho, D0=b*rho^2` (note 01 eq 9), blowing up `v=S*wv`, and
   rescaling `S=rho*T, wv=rho*W, a=A*rho^2, d=D*rho^2, b=B*rho^7,
   C2=Y*rho^6` (note 01 eq 10) on the audit's own independently-derived
   local family (symbolic `aH,dH,bH,C2H`, never read from the note)
   reproduces note 01/18's `h,k` **exactly** (not up to a scalar) —
   under the convention that the audit's `F`-derived polynomial (order
   `S^2`) is the note's `k`, and its `G`-derived polynomial (order
   `S^3`) is the note's `h` (an `H->h, K->k` labelling, resolved by
   direct term-by-term comparison after an initial mislabelling was
   caught and corrected during this audit — see the script's part 4).
   Both `K` and `H` were confirmed to carry a **uniform** power of `rho`
   (`rho^8`, `rho^9` respectively) before that division, matching note
   01's "removing the nonzero factors `rho^8,rho^9`."
5. **E2, E3 from an independent Hensel lift.** Solving `h(T,W_*(T))=0`,
   `W_*(0)=-1`, with the audit's own recursive solver (distinct code
   from the checker's `mul`/`peval` routine) and extracting
   `k(T,W_*(T))`'s `T^2,T^3` coefficients reproduces `E2,E3` up to the
   same overall-sign ambiguity the checker itself documents
   ("primitive normalization may flip a sign").
6. **E4,E5,E6: scope limitation, stated honestly.** Two independent
   attempts to rederive `E4,E5,E6` from scratch (a Sage
   `Frac(Q[A,B,D,Y])`-valued power-series Newton iteration, and a plain
   sympy order-6 recursion) both exceeded a 280s budget and were
   abandoned rather than silently reported as passing. For `E4,E5,E6`
   this audit instead relies on (a) `h,k` — the sole inputs to the
   Hensel recursion — being independently confirmed exact in step 4,
   and (b) checking the ideal-membership CONCLUSION against the
   checker's own `E2..E6` with a different engine, step 7 below.
7. **Ideal membership, independent engine.** Using the checker's own
   computed `E2,...,E6` (loaded programmatically from
   `check_q3_full_five_one_hensel.py`, not retyped by hand), Sage/Singular
   confirms `(B*D*(A-1))^3 in (E2,...,E6)`, that the first and second
   powers are **not** in the ideal (the cube is sharp, matching the
   checker's own `GB.reduce` asserts), and that the ideal saturated at
   `B*D*(A-1)` has dimension `-1` (empty on the legal Hensel locus) —
   a genuinely different CAS/algorithm from the checker's sympy
   `groebner()` call.

## Hunt for gaps (task item 4)

- **Omitted charts.** For `[5,1]`, `alpha!=beta` is the partition
  hypothesis itself (a collision would be `[6]`, already excluded
  separately); the case tree `B0=0` (note 17) vs `B0=b*(u-a)^2, b!=0`
  (notes 01/02/18) is exhaustive by the forced-double-zero step (note 01
  sec.1, not independently re-derived by this audit — see "Established
  facts"/scope note below); within `b!=0`, `C0!=0` / `C0=0,
  C1^2!=4bD0` / `C1=D0=0` / the sole surviving branch are exhaustive by
  degree; within the surviving branch, `A=-1` / `A!=-1` (`R!=0`, `R=0`)
  in note 02, and the single Groebner certificate in note 18, both
  close the same variety (see next point). No chart found omitted.
- **Redundant but consistent proofs.** Note 02 excludes the same
  high-contact branch through an elaborate multi-case argument
  (`A=-1` dies at `K5`; `A!=-1` splits into `R!=0`/`R=0` subbranches)
  reaching `nu<=6`. Note 18 reaches the same conclusion by a single
  ideal-membership certificate `(BD(A-1))^3 in (E2,...,E6)`. These are
  not in tension: membership of the cube in the ideal generated by
  `{E2,...,E6}` is a strictly stronger, cleaner statement implying "no
  common zero of `K2=...=K6=0` off `BD(A-1)=0`," which is exactly what
  note 02's case-split also shows by more elementary means. This audit
  independently confirmed the note-18 certificate (step 7 above); it did
  **not** independently replay note 02's own multi-case argument
  (out of the task's named checker list — note 02's own checker is not
  named in this audit's scope either), so note 02's argument is reported
  as consistent-but-unaudited redundant infrastructure, not verified.
- **Illegal divisions on the legal locus.** The only divisor identified
  anywhere in the derivation chain is `b` (`B0!=0` case) via `1/b` in
  `C1=2b*rho, D0=b*rho^2` and the rescaling `s=(rho^4/b)*T`-style
  substitutions — exactly the `b!=0` case hypothesis. `D,A-1` appear as
  denominators only inside note 02's later closed-form solves (`y=
  -(A+1)^2/(4A^2)` etc.), which this audit did not re-derive (see
  previous point); the note-18 route this audit DID verify needs no
  division by `D` or `A-1` at all — the ideal-membership statement is a
  polynomial identity in `Q[A,B,D,Y]`, not a fraction-field claim.
- **Translation covariance.** Not used; independently confirmed absent
  in step 1 (symbolic `alpha`, symbolic separation `d`, never centered
  or translated).
- **Exact-computation scope.** All decisive claims (steps 2,3,4,7 above)
  are exact (`QQ`/`sympy.Rational`); no finite-field or numeric
  approximation was used as evidence for the conclusion in the files
  this audit checked. (Note 02's own argument does use exact — not
  modular — arithmetic per its own evidence-scope statement, but is
  unaudited here as noted above.)
- **"Arbitrary repeated-root position" genuinely covered.** Confirmed
  directly: step 1 uses symbolic `alpha` and symbolic separation `d`
  throughout, and step 2/3's random-instance checks vary `alpha` (and
  `d`) on every seed — never fixed to a convenient value.
- **24-unit budget dependency.** Enters exactly once, as `I(F,G)=8+nu`
  requiring `nu=16` (note 01 eq 15, note 18 sec.1) via the same packet-13
  budget as the sixfold audit. Not re-derived here; inherits the same
  now-CONDITIONAL status.

## FIRST OPEN STEP

Within the four checkers and the E2,E3/h,k portions this audit
independently rederived, no unsupported inference was found. Two
residual scope limitations, stated honestly rather than silently
patched over: (i) `E4,E5,E6` were not rederived from scratch (two timed-
out attempts, see step 6); the audit instead cross-checked the
CONCLUSION (ideal membership) that they feed into, using an independent
engine, on the checker's own values. (ii) Note 02's multi-case Hensel
argument was not independently replayed (not in this audit's named
scope); it is redundant with, not required by, the note-18 route this
audit did verify. Beyond the local exclusion audited here, the first
genuinely open step is upstream and inherited: the same normalization
bridge left open by the note-13 Luna review.

## FAILURE CRITERION

A random instance giving an intersection number other than
7/8/10/8/10/12 (as applicable) for the various sub-cases, a nonzero
`GB.reduce` result or a variety of dimension `>=0` for the unit-ideal
claims, or a mismatch between the audit's from-scratch `h,k`/`E2,E3` and
the note's displayed values, would invalidate the corresponding step.
None occurred.

## VERIFICATION

Proof obligation discharged by exact symbolic computation (sympy),
cross-checked by a second CAS (Sage/Singular) for the decisive
ideal-membership claim, with the crux resultant/E2,E3 computations exact
(not instance-based) and the Newton-polygon intersection-number claims
checked on multiple independent random rational seeds with generic
(never centered) root position/separation.

## Verdict

**PASS, with one scoped documentation-only wording repair** (note 18's
stale companion-checker filename; see above — no mathematics changed).
All four named checkers replay PASS as-is; no checker-code bug was
found in this audit (contrast with the sixfold audit). The local family,
low-contact Newton bounds, the Hensel pair `h,k`, and the decisive
ideal-membership certificate `(BD(A-1))^3 in (E2,...,E6)` are all
independently confirmed for symbolic/generic root position and
separation. `E4,E5,E6` were not independently rederived from scratch
(reported as a scope limitation, not silently assumed); the
ideal-membership conclusion built from them was independently confirmed
with a different CAS engine. The conclusion "the entire `[5,1]`
multiplicity partition is excluded" remains conditional on the same
inherited, still-open normalization-bridge dependency as the sixfold
audit.

## Dependency matrix

| Node / component | Status | Existing review | Checker frozen? | Audited by this note | Inherited assumption |
|---|---|---|---|---|---|
| `R27_Q3_FULL_FIVE_ONE_EXCLUSION` | AUTHOR-PROOF (unchanged) | none before this audit | No | Yes — full independent rederivation of local families, low-contact bounds, and `h,k`; ideal-membership cross-checked | `R27_Q3_SMALLEST_POLAR_BUDGET`, `R27_Q3_CENTERED_FIVE_ONE_EXCLUSION` |
| `17-q3-five-one-Bzero-exclusion.md` | consumed | none | n/a | Yes | packet-13 family |
| `18-q3-full-five-one-exclusion.md` | consumed | none | n/a | Yes (+ 1-line filename repair) | R29 notes 01/02 |
| `01-fivefold-translated-newton-reduction.md` | consumed | none | n/a | Yes | packet-13 family |
| `02-fivefold-translated-high-contact-exclusion.md` | consumed | none | n/a | Structurally consistent with note 18; own multi-case argument **not** replayed | note 01 |
| `check_q3_five_one_Bzero.py` | — | — | No | Replayed: PASS | — |
| `check_q3_full_five_one_hensel.py` | — | — | No | Replayed: PASS; its `E2..E6` reused (loaded programmatically) for the independent Groebner check | — |
| `check_fivefold_translated_newton_reduction.py` | — | — | No | Replayed: PASS | — |
| `check_fivefold_translated_high_contact_exclusion.py` | — | — | No | Replayed: PASS | — |
| `R27_Q3_CENTERED_FIVE_ONE_EXCLUSION` | AUTHOR-PROOF | none | No | **Not** audited (out of named scope) | `R27_Q3_SMALLEST_POLAR_BUDGET` |
| `R27_Q3_SMALLEST_POLAR_BUDGET` | **CONDITIONAL** | `19-q3-smallest-polar-budget-luna-review.md` (CONDITIONAL PASS; normalization bridge OPEN) | Yes, frozen | Not audited here (inherited, per task instructions) | zeroth-row/source normalization, `lambda!=0` |

## Search commands used

```text
grep -ril "five-one\|fivefold" research/ docs/ reviews/
git show 8b4e8fc9 -- docs/proof-graph.yaml
git diff efb31724 f560ae3d -- research/r24-common-prefix/17-q3-five-one-Bzero-exclusion.md \
  research/r24-common-prefix/18-q3-full-five-one-exclusion.md \
  research/r29-local-repeated-root-polar/01-fivefold-translated-newton-reduction.md \
  research/r29-local-repeated-root-polar/02-fivefold-translated-high-contact-exclusion.md \
  research/r24-common-prefix/check_q3_five_one_Bzero.py \
  research/r24-common-prefix/check_q3_full_five_one_hensel.py \
  research/r29-local-repeated-root-polar/check_fivefold_translated_newton_reduction.py \
  research/r29-local-repeated-root-polar/check_fivefold_translated_high_contact_exclusion.py
```