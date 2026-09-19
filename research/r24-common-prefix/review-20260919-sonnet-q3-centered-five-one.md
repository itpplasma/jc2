# Working review — R27_Q3_CENTERED_FIVE_ONE_EXCLUSION (Sonnet)

19 September 2026. **Model: Claude Sonnet 5.** Cross-model independent
review by Claude Sonnet; the Luna Max review is recorded separately in the
node's `review:` field. This is a working review recorded per the
repository owner's 2026-09-19 policy that working reviews target the live
dependency set and are distinct from the final independent-review
publication gate. It does not touch `status:` or `review:`; on PASS it is
recorded in a new `cross_model_review:` field.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: independently verify that in the complete normalized
smallest `q=3, ell=0` source cell, the centered `[5,1]` opposite-face slice
`A0=u^5(u-a)`, `a!=0`, cannot satisfy the submersion condition when
`lambda!=0`.

ESTABLISHED FACTS USED: the checker replay below, and a from-scratch
symbolic/numeric reconstruction of the resultant `Res_u(F,G)` (method
described under "Independent derivation") that does not reuse
`check_q3_fivefold_plus_simple_opposite_face.py`'s code.

FIRST OPEN STEP (unchanged): the full translated `[5,1]` partition (root
not already at the normalized origin) is explicitly not covered, as the
note itself states; the full `[5,1]` exclusion is reviewed separately (this
review covers only the centered predecessor node).

FAILURE CRITERION: any of the reproduced resultant coefficients disagreeing
with the note, or a common root of `G21,H20` found by resultant or by
numeric evaluation.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: exact computation (sympy resultant + factor) and independent
numeric root evaluation (numpy), documented below.

## Search for existing reviews (step 1)

`grep -ril` for "fivefold-plus-simple", "centered-five-one" and "five-one"
under `research/` and `docs/` finds only `docs/proof-graph.yaml`,
`docs/proof-map/proof-map.tex` (dependency-graph references) and
`research/r29-local-repeated-root-polar/WORKER-BRIEF.md` (a task brief for
the *translated* `[5,1]` continuation, not a review of this node). No prior
review of `R27_Q3_CENTERED_FIVE_ONE_EXCLUSION` exists; `review: pending` is
accurate.

## Frozen inputs

Base: `origin/main` HEAD at review time,

```text
487014800e3b27c5afc04bff05a3b4a8efaeba83
```

```text
sha256                                                            file
be05821d74fc7819543a79f48274f958214e541b76caf62a7af65b0766d19852  research/r24-common-prefix/15-q3-fivefold-plus-simple-opposite-face-exclusion.md
2c9a1408994c3667eff8bb1fbd544b6d5ef0db16486fd4bc08be8c3a3a7dc887  research/r24-common-prefix/check_q3_fivefold_plus_simple_opposite_face.py
```

## Replay (step 2)

```text
$ timeout 300 python3 research/r24-common-prefix/check_q3_fivefold_plus_simple_opposite_face.py
PASS q=3 [5,1] opposite-face exclusion
strict polar order 24 is incompatible with lambda != 0
```

Exit 0, well under the 300s cap. **PASS.**

## Independent derivation (step 3)

Script: `research/r24-common-prefix/review_20260919_sonnet_q3_centered_five_one.py`
(sympy `resultant`, called directly on the literal family, plus independent
`numpy` root-finding for the final coprimality claim — a different route
from the note's manual implicit-function/elimination argument and from the
checker).

**Section 2 (b0=0, b1=0 forced), two random numeric instances each.**
Rather than the note's hand implicit-function argument, this computes
`ord_s Res_u(F,G)` directly and numerically (`b0,...,d0` all concrete
rationals, no symbolic parameters) — a fully independent route, since
`u=0` is the unique common root of `F,G` at `s=0` regardless of `b0,b1`
(checked directly: `F|_{s=0}=u^4(6u-5)`, `G|_{s=0}=4u^5(u-1)`, common root
only `u=0`), so `ord_s Res_u(F,G) = I_{(0,0)}(F,G)` exactly:

```text
b0=2/3, b1=0, (b2,c0,c1,c2,d0)=(-5/3,3/5,-1,-7/4,-7/5): ord = 4  (note: 4)
b0=1/3, b1=0, (b2,c0,c1,c2,d0)=(9,3,-2,-2/5,-3):        ord = 4  (note: 4)
b1=9/5, b0=0, (b2,c0,c1,c2,d0)=(-2,1/4,-6,-7,-9/2):     ord = 5  (note: 5)
b1=5/2, b0=0, (b2,c0,c1,c2,d0)=(-7/4,2/3,-9/4,4/5,7/2): ord = 5  (note: 5)
```

All four instances match the note's claimed orders 4 and 5 exactly.

**Section 3 (symbolic resultant, b0=b1=0, fully free b2,c0,c1,c2,d0).**
A fresh call to `sympy.resultant(F,G,u)` (not the note's manual elimination
sequence) reproduces every displayed coefficient exactly:

```text
r7                              = -10976 b2^5 c0                         [note eq.8, exact match]
r8 |_{b2=0}                     = -200000 c0^4                          [note eq.9, exact match]
r10|_{b2=0,c0=0}                = 5184 c1^5                              [note eq.9, exact match]
r12|_{b2=0,c0=c1=0}             = -12500 d0^4                            [note eq.9, exact match]
r8 |_{c0=0}  (b2!=0 branch)     = -1372 b2^4 (4 b2 d0 - c1^2)            [note eq.10, exact match]
r10|_{c0=0, c1^2=4 b2 d0 imposed via tau^7=d0, c1=tau^6 X, c2=tau^4 Y}
   = -343 X^5 tau^30/1024 * E10,  E10 = X^7+256 X Y^2-512                [note eq.12, exact match
                                          up to a nonzero monomial factor]
```

The removed factor `-343 X^5 tau^30/1024` is nonzero exactly on the legal
locus: `tau!=0` because `tau^7=d0!=0` (from `lambda=d0!=0`, forced by
Section 2), and `X!=0` because `c1=tau^6 X` with `c1!=0` (forced by
`c1^2=4 b2 d0` together with `b2 d0 != 0`) — so no illegal division by a
vanishing-on-the-legal-locus quantity occurs at this step.

**Final elimination (16).** `gcd(G21,H20)=1` is rechecked by a genuinely
different algorithm than the note's Euclidean gcd:

```text
resultant(G21, H20) = -6971715771...401088   (a specific nonzero 186-digit
                                               integer; nonzero implies coprime)
```

and independently, all 21 numeric roots of `G21` were computed (`numpy`)
and `H20` evaluated at each: `min |H20(root)| = 1.2e8`, far from zero, with
two randomly sampled roots shown explicitly in the script output. Both
independent methods confirm no common complex root, i.e. no valid
`(X,Y)` completes the `b2!=0` branch.

## Hunt for specific failure modes (step 4)

- **Omitted strata**: none within the stated centered slice; both branches
  `b2=0` and `b2!=0` are covered and both fail.
- **Illegal division**: checked explicitly above for the one "nonzero
  monomial/scalar factor" removal step; it is nonzero exactly where the
  branch hypotheses (`b2 d0 != 0`, `lambda=d0!=0`) already require.
- **Quantifier drift**: the note's own boundary is precise and this review
  found no overstatement: `A0=u^5(u-a)` (root already at the origin, no
  translation) is the exact and only slice treated; the note explicitly
  disclaims the translated `[5,1]` partition and the sixfold/other
  partitions.
- **Scope vs. dependency**: this node depends on `R27_Q3_SMALLEST_POLAR_BUDGET`
  (order-24 budget), which is itself `CONDITIONAL` pending the diagonal
  normalization bridge (reviewed separately in this batch,
  `review-20260919-sonnet-q3-normalization-bridge.md`); the exclusion proved
  here is therefore only as strong as that open dependency, exactly as the
  live graph already records (`depends_on: [R27_Q3_SMALLEST_POLAR_BUDGET]`).
- **Downstream consumers.** `docs/proof-graph.yaml`:
  `R27_Q3_FULL_FIVE_ONE_EXCLUSION` depends on this node (consumed as the
  centered predecessor case; the full translated exclusion is a separate,
  independently reviewed node per the task brief). No Lean module in
  `../jc2-formal/docs/r27-r30-formalization-provenance.yaml` names this
  node; it is not yet formalized.

## Verdict

```text
VERDICT: PASS
REVIEWED SCOPE: the centered-slice diagonal normalization (a=1), the
b0=b1=0 local forcing (Section 2), the full symbolic resultant reduction
r7..r12 and its two branches (Section 3), and the final G21/H20
coprimality (Section 3b), all at the stated hypotheses A0=u^5(u-a), a!=0,
lambda!=0.
FIRST BAD BRIDGE: none found within the stated hypotheses.
REPLACEMENT ARGUMENT: none needed.
```

**PASS.** The checker replay succeeds, and every displayed intermediate
resultant coefficient and the final coprimality claim were reproduced
exactly by a fresh, independent computation (a from-scratch sympy
`resultant` call rather than the note's manual elimination, four random
numeric instances for the Section 2 local-order claims, and a second
algorithm — resultant plus independent numeric root evaluation — for the
final gcd). No omitted stratum, illegal division, or quantifier drift was
found. The node's stated scope (centered slice only, not the translated
`[5,1]` partition) is accurate and unchanged.
