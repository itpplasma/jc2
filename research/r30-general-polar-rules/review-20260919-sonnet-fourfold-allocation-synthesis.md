Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# Cross-model review of R30_Q3_FOURFOLD_ALLOCATION_SYNTHESIS

19 September 2026. Base: worktree `task/review-fourfold-synthesis-sonnet-
20260919` from `origin/main` at `d7d0a0cc2247f75b92bdf7d6522489b1a962c4ef`
(verified identical to `origin/main` at fetch time). Scope: the umbrella
node `R30_Q3_FOURFOLD_ALLOCATION_SYNTHESIS`, status `INDEPENDENT-PASS`,
review `research/r30-general-polar-rules/51-q3-fourfold-allocation-
synthesis-luna-review.md`. This is an umbrella node; the review therefore
centres on exhaustiveness of the `[4,2]`/`[4,1,1]` allocation ledger, not
re-litigating each dependency's own algebra (already independently
reviewed today, see below).

## Frozen inputs (sha256)

```
a802df7f03a90d1420e9dfb890283f7e6f04be703c39c91370b48bfa98589d9a  50-q3-fourfold-allocation-synthesis.md
fcd6e58d34bd0e30100ebd096067d4c51e96a25779f4523fcdcd50fd997cc267  51-q3-fourfold-allocation-synthesis-luna-review.md
0460c6257ef48a54365d1a27a427be22f998aa1203de4dd15c9be6410f440b06  ../r29-local-repeated-root-polar/06-uniform-fourfold-luna-max-review.md
17d443bbd6a2e94b2796b247b699290620b33d50b275e10ff817b5e538b8d2ac  ../r29-local-repeated-root-polar/review-20260919-sonnet-fourfold-audit.md
907a371a7f2969782e94cd9a3ecf4477c420c6337b09bbe98760dd57098890a7  08-four-two-c0-next-hensel-p7-luna-review.md
3aaa677dbfbb8e444bcd870a05fa9c721d002b0a6949312047c8cef087ae655f  review-20260919-sonnet-c0-double-p7.md
7927637a78b78dc6327e8050441036da246e4854b19a68432d4dddbcfcba444c  06-four-two-simple-at-double-r10-luna-review.md
4da1bf2ad6c82e5dad48e85621789e359bf1add6b1cff1c382d65a84f0b7b40a  review-20260919-sonnet-simple-at-double-r10.md
873295e757b663cb3c4e63d2cea6b23a099a7d4d1b06f374bda6501d16633b9c  06-four-two-split-simple-closure-luna-review.md
f11dc4bcda86724cecfd3f814548dea334a92106e21294ba7e0ec1189ba25d1b  review-20260919-sonnet-split-simple-closure.md
5558efbd17a5279b30f6c882c200e0f64e7c09b7dd1e70ce45c6ec524ed6da91  ../r29-local-repeated-root-polar/13-four-one-one-c0-hensel-luna-review.md
6ef3c1f1c9743800f5f40adf38444d8c391146f310cba3544cf0c09781d0c49e  ../r29-local-repeated-root-polar/check_four_two_exclusion.py
398f396a5dd2720c1b3697575a7229f1605fa471e5cb9875634842cf494e6ca6  ../r29-local-repeated-root-polar/check_uniform_fourfold_audit.py
381aad05652cd5c8d3c275bd7fec647185715b53bc8bf716229c30b7767d8feb  ../r29-local-repeated-root-polar/check_uniform_fourfold_exclusion.py
b6ab45c0ef9a5f02654987b5049d8e67c4d3923c9e148c100b4f60d5e7cca47f  ../r29-local-repeated-root-polar/check_four_one_one_c0_hensel.py
67d002eb8b90caf2b3a8200b518306a01c312d78b0b993fb77169fb133bf7638  check_four_two_c0_hensel_p7.py
390b427d044e94a5455891c32adb7e5de3abe5385daad010b9acffc2f08dcad1  check_four_two_simple_at_double_r10.py
4cd2e96c592f4e11e55a6677844990fdc856457ae6af9270bdb7f129081e7872  check_four_two_split_simple_closure.py
f02b10355b1c07ed825b1ff3b4e8b91541509507725ca1c8ea5a6242be5e2cc6  review_20260919_sonnet_fourfold_synthesis.py
```
(paths relative to `research/r30-general-polar-rules/` unless prefixed
`../r29-local-repeated-root-polar/`.) The Luna review's own reconstructed
26-path manifest for note 50 (digest `8cceb99f...258311c`) was spot-checked
against `git show <base>:<path> | sha256sum` for 6 of the 26 paths; all
matched, and the empty-patch claim (base `265d143d...` to current `main`)
is consistent with `git diff --stat 265d143d..HEAD -- <paths>` showing no
changes.

## Reading the four dependency cross-model reviews first

All four are dated today and record clean **PASS** verdicts at their own
stated scope, with no open repair:

- `R29_Q3_UNIFORM_FOURFOLD_AUDIT`: PASS. The two refutation witnesses
  (`I=7`, `I=9`) replay under both the checker and an independent
  Newton-Puiseux/series re-derivation; agrees the generic `C0=0` branch and
  `[4,2]` coupled accounting stay open. Flags (for the coordinator, not for
  this pass) that newer `R30_Q3_FOUR_TWO_LINEAR_B_DEGREE_DROP` /
  `R30_Q3_FOUR_TWO_COMPLETENESS_SYNTHESIS` nodes exist on `main` beyond its
  reviewed scope.
- `R30_Q3_C0_DOUBLE_P7_FILTER`: PASS. `msolve` emptiness independently
  re-invoked plus new finite-field saturation at a fresh prime
  (`F_40009`); confirms no quantifier drift between the `nu>=8` accounting
  and the actual `(2,0)`/`C0=0`-only scope.
- `R30_Q3_SIMPLE_AT_DOUBLE_R10`: PASS. Fresh `msolve` re-invocation plus a
  second prime's saturation exponent match.
- `R30_Q3_SPLIT_SIMPLE_CLOSURE`: PASS. The `gcd(U,V,W)=T^32` conclusion
  confirmed by two routes independent of the note's own `sympy.gcd` call
  (an elementary valuation argument and a Singular cross-check); the Luna
  review had already independently verified the resultant *construction*
  (out-of-sample interpolation checks), so the two reviews jointly cover
  construction and conclusion.

None of the four raised an unresolved concern that would propagate into
the synthesis. `R29_Q3_FOUR_ONE_ONE_FRONTIER`, the fifth dependency
supplying the `[4,1,1]` half of the synthesis, has **no**
`cross_model_review:` field — it is Luna-reviewed only. This is not a
policy violation (`scripts/live_dependency_set.py --gaps` does not list it;
it sits downstream of, not upstream of, the three nodes `../jc2-formal`
actually cites), but it is a real asymmetry: the synthesis's `[4,1,1]`
half rests on one fewer independent layer than its `[4,2]` half. See
"Verdict" below.

## `proof_context.py` and Luna review of the synthesis itself

`python3 scripts/proof_context.py --node R30_Q3_FOURFOLD_ALLOCATION_SYNTHESIS
--deps 1` confirms the graph's `depends_on` list exactly matches the six
nodes named in the task and in note 50/51's manifest.

The Luna review (`51-...md`) gives **PASS WITH SCOPE**. It independently
reconstructs the 26-path input manifest (note 50 gives only the digest, not
the path list) and confirms all 26 hashes match; reruns all seven replay
commands; and gives its own allocation-ledger audit that reaches the same
conclusion as note 50: `[4,1,1]` is exhausted at the fixed cell, `[4,2]`
closes `(2,0)`, `(1,1)`, finite `(0,1)` but leaves `(0,2)` and the linear-`B`
`(0,1)` degree-drop boundary (`b_2=0`, `j=infinity`/`u=0`) open. I agree
with this verdict; my own independent enumeration below reaches the
identical two-cell gap before reading the Luna review's own statement of it,
so this is a genuine independent confirmation, not a copy.

## Replay (each `timeout 300`, run sequentially, one CAS process at a time)

```
check_four_two_exclusion.py                 PASS  (<1s)
check_uniform_fourfold_audit.py             PASS  (<1s)
check_uniform_fourfold_exclusion.py         PASS  (<1s)
check_four_one_one_c0_hensel.py             PASS  (<1s)
check_four_two_c0_hensel_p7.py              PASS  (41s)
check_four_two_simple_at_double_r10.py      PASS  (85s)
check_four_two_split_simple_closure.py      PASS  (34s)
```
All seven exit 0 and reproduce the exact fingerprints printed in note 50 and
in the Luna review (P7: degree 21/200 terms, F27: degree 40/793 terms; R10:
degree 21/1366 terms, `F_32003` saturation exponent 3; R9: degree 14/155
terms; all three `msolve` calls return `[-1]`). No timeout, no
projection-only result, no stale `C0!=b^2/(4e) => I=6` implication is used
anywhere in the replay.

## Independent enumeration of the `[4,2]`/`[4,1,1]` ledger

For a global quadratic band `B_0` (degree `<=2`) at the fourfold root `a`
and the distinct double root `c`, `(ord_a B_0, ord_c B_0)` with
`i+j<=2` (since `deg B_0<=2`) gives exactly the six pairs
`{(0,0),(1,0),(0,1),(1,1),(2,0),(0,2)}` — this is forced combinatorially
(a nonzero polynomial of degree `<=2` cannot vanish to combined order `>2`
at two points), so the six-row ledger is complete by construction, not by
citation.

| cell | closing node (exact scope) | claim vs. what's proved | status here |
|---|---|---|---|
| `B_0=0` | inherited fourfold/double-root Newton rule (pre-R30, not reproved here) | `I_a<=9`, `I_c<=3`, total `<=12`, below budget `24` | closed, cited only |
| `(0,0)` | first-band Newton rule | `I_a=3`, `I_c=1` | closed, cited only |
| `(1,0)` | first-band Newton rule | `I_a=4`, `I_c=1` | closed, cited only |
| `(2,0)` | `R29_Q3_UNIFORM_FOURFOLD_AUDIT` + `R30_Q3_C0_DOUBLE_P7_FILTER` | generic `C0!=b^2/(4e)`: `I_a=6`; `C0=b^2/(4e)` Hensel: `I_a<=14`; `C0=0` generic/`rho=0`/`rho!=0`: `I_a=7,9,<=14`. Exactly what those nodes prove, not stronger. | **closed at displayed scope** |
| `(1,1)` | `R30_Q3_SPLIT_SIMPLE_CLOSURE` | split-simple chart with `T!=0`: no legal point (`gcd_Q[T]=T^32`) | **closed, literal chart only** |
| `(0,1)` finite | `R30_Q3_SIMPLE_AT_DOUBLE_R10` | `B_0=bt(t-j)`, finite `j!=0,-1`, `H!=0`: `R6..R10` empty on legal locus | **closed, finite-`j` chart only** |
| `(0,1)` degree-drop `b_2=0` | none named here | `B_0` linear, projective `j=infinity`/`u=0`; R10 checker explicitly saturates by `u` and does not cover `u=0` | **OPEN under this manifest** (closed later, out of scope, by `R30_Q3_FOUR_TWO_LINEAR_B_DEGREE_DROP`) |
| `(0,2)` | none named here | `B_0` double at the separate double root `c` | **OPEN under this manifest** (an unrequested node, `R29_Q3_FOUR_TWO_OTHER_ROOT_REPAIR`, closes it at `I_a+I_c<=12` at its own scope, but is not in this synthesis's freeze) |
| `[4,1,1]` full split | `R29_Q3_FOUR_ONE_ONE_FRONTIER` (Luna-reviewed only, see above) | every stratum (`B_0=0`, `B_0(a)!=0`, `B_0(a)=0,B_0'(a)!=0`, `B_0=bv^2` x {generic `C0`, `C0=b^2/(4e)`, `C0=0` x generic/`rho=0`/`rho!=0`}) is `<=9,3,4,6,<=14,7,9,<=14` respectively, all `<24` | **closed at fixed literal cell**, one review layer thinner than `[4,2]` |

This matches note 50's and the Luna review's own table exactly: **the six
requested `[4,2]` controls do not exhaust `[4,2]`**; two strata,
`(0,2)` and the `(0,1)` linear-`B` degree-drop boundary, remain open under
this exact freeze. The `[4,1,1]` partition is exhausted at the fixed cell.

I checked specifically that no cell is claimed closed by a node whose own
boundary excludes it: `R30_Q3_C0_DOUBLE_P7_FILTER`'s boundary says "does
not by itself close other `(2,0)` charts" and the synthesis does not use it
for any chart beyond `C0=0`; `R30_Q3_SPLIT_SIMPLE_CLOSURE`'s boundary
excludes `(2,0)`/`(0,1)` and the synthesis does not use it there either.

## Independent computation of two cells

Both cells were recomputed by a method *different* from the one the
underlying checker uses, in
`research/r30-general-polar-rules/review_20260919_sonnet_fourfold_synthesis.py`
(runtime ~41s total, single CAS process at a time):

**Cell A** — the `(2,0)`/`[4,1,1]` `C0=0` witnesses `I=7` and `I=9`. The
checkers get these via Singular's local standard basis + `vdim` in the
local ring. I instead computed the local intersection multiplicity as the
`s`-adic order of the resultant `Res_v(F,G)`, after first checking (via
`gcd` of `F(0,v),G(0,v)`) that `v=0` is the *only* common root at `s=0` for
each witness (verified: in both cases the shared root at `s=0` has
multiplicity exactly 3, and no other common root exists, so no branch
contamination). Result: `Res_v(F,G)` vanishes to order exactly 7 and 9
respectively — an exact match, via resultant elimination theory rather
than local-ring standard bases.

I also traced where these two numbers are actually *used* downstream: they
are not merely the two numeric witnesses re-cited — `research/r29-local-
repeated-root-polar/12-four-one-one-c0-hensel.md` section 3 derives `I=7`
(generic `C0=0`, via a nonzero resultant `C1^2-4bD0` of the leading forms)
and `I=9` (`rho=0`, via an explicit three-branch Newton count `3+3+3`)
symbolically, with `a,b,d,e,C1,D0` (or `rho`) left as free parameters, not
at the fixed numeric points. The fixed-point checker witnesses in
`check_uniform_fourfold_audit.py` were used only to *refute* the retracted
universal claim `C0!=b^2/(4e) => I=6` (a valid existential use), and happen
to land exactly on the generic and `rho=0` strata's predicted values,
which is a real (if incidental) cross-check between the numeric and
symbolic derivations, not the source of the generic claim. I found **no
quantifier drift** from fixed-instance witness to generic-branch claim.

**Cell B** — the `(1,1)` split-simple closure's first projection
polynomial `U=Res_A(G67,G68)` (claimed degree 546, `T`-valuation 32). The
checker reconstructs `U` in `sympy` via Newton forward interpolation over
547 integer evaluations of an exact resultant. I instead fed the same
`G67,G68` (rebuilt via the shared packet recursion, not reused as
already-interpolated output) to Singular's own kernel `resultant` command
directly — no interpolation — and extracted the `T`-valuation by exact
repeated polynomial division by `T` inside Singular. Result: degree 546,
valuation 32, exact match, via a different tool (Singular vs. sympy) and a
different algorithm (direct symbolic elimination + division vs. sparse
interpolation reconstruction).

## Gap hunt (task item 5)

- **Cell closed by a node whose boundary excludes it**: none found (checked
  above).
- **Quantifier drift, fixed-instance to generic**: checked for the `I=7,9`
  witnesses specifically (the likeliest candidate); none found — see Cell A.
- **24-unit budget entering silently**: not found. Note 50 states plainly
  "the upstream 27/30/24 budget and source normalization remain
  conditional"; the node's `boundary:` field does not hide this; and
  `R27_Q3_SMALLEST_POLAR_BUDGET` itself carries `status: CONDITIONAL` in
  the graph, matching `research/r24-common-prefix/19-q3-smallest-polar-
  budget-luna-review.md`'s "CONDITIONAL PASS for the 27/30/24 calculation."
- **Unproved covariance**: the six-cell ledger is combinatorially exhaustive
  (checked directly above, not cited); the `rho=0`/`rho!=0` split covers the
  whole discriminant locus `C1^2-4bD0=0` over `C` (note 12 states this is
  "not a division by `rho`"), which I read as an explicit anti-covariance
  safeguard already built into the source note, not a gap.
- **Stratum absent from the ledger entirely**: the `B_0=0` stratum is
  present but is bounded only by citation to an earlier Newton rule, not
  reproved here or in note 50/51; this is consistent with its status as
  already-established infrastructure (pre-R30), not a gap introduced by
  this synthesis.

## Verdict

**PASS.** The synthesis's central claims replay exactly, its enumeration of
the `[4,2]` ledger is exhaustive by construction and its two open cells
match my independent enumeration before I read its own statement of them,
and two representative cells were independently recomputed by different
tools/algorithms than the underlying checkers, both matching exactly. I add
one scope note beyond the Luna review: the `[4,1,1]` half of the synthesis
rests on `R29_Q3_FOUR_ONE_ONE_FRONTIER`, which has no `cross_model_review:`
field, so the synthesis's two halves currently carry asymmetric independent
coverage. This does not change the verdict (the node accurately reports
itself as conditional, fixed-cell, non-JC2 evidence either way) but is
worth recording for whoever schedules the next cross-model campaign.

`R29_Q3_FOUR_TWO_EXCLUSION` correctly **remains OPEN**. This synthesis does
not justify closing it: by the node's own boundary and my independent
enumeration, two `[4,2]` cells are outside this freeze — `(0,2)` (quadratic
`B_0` double at the separate double root) and the `(0,1)` linear-`B`
degree-drop boundary (`b_2=0`, projective `j=infinity`/`u=0`). I note for
the record (out of this review's commissioned scope, not audited here) that
`main` already carries two later nodes, `R29_Q3_FOUR_TWO_OTHER_ROOT_REPAIR`
and `R30_Q3_FOUR_TWO_LINEAR_B_DEGREE_DROP`, each depending on
`R30_Q3_FOURFOLD_ALLOCATION_SYNTHESIS` and each claiming to close one of
these two residual cells, feeding a further `R30_Q3_FOUR_TWO_COMPLETENESS_
SYNTHESIS` node — but `R29_Q3_FOUR_TWO_EXCLUSION` itself has not been
touched by any of that work and is still, correctly, `OPEN`. Whether the
completeness synthesis actually justifies closing it is a question for that
node's own review, not this one.

## Comparison with the Luna review

Full agreement on verdict, scope, and the exact two residual `[4,2]` cells.
This review adds: an independent (non-cited) re-derivation of the ledger's
combinatorial exhaustiveness; two cells recomputed by tools/algorithms
different from both the checkers and from what the Luna review itself
re-ran; an explicit trace showing the `I=7,9` witnesses are not the source
of the generic claim (ruling out quantifier drift); and the explicit flag
that `[4,1,1]`'s supporting node lacks a `cross_model_review:` field, which
the Luna review (being the same-standard review, not the cross-model one)
does not and need not address.

**NON-CLAIMS:** no PLAN/proof-graph status change beyond adding this
review's own `cross_model_review:`/`files:` entries; no audit of
`R29_Q3_FOUR_TWO_OTHER_ROOT_REPAIR`, `R30_Q3_FOUR_TWO_LINEAR_B_DEGREE_DROP`,
or `R30_Q3_FOUR_TWO_COMPLETENESS_SYNTHESIS`, all out of this commission's
scope; no claim about `[4,2]` completeness, unrestricted JC2, `r>2`,
`ell=1`, or any other passport.
