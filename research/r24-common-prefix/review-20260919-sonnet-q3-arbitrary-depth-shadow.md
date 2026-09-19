# Working review — R27_Q3_ARBITRARY_DEPTH_SHADOW (Sonnet)

19 September 2026. **Model: Claude Sonnet 5.** Cross-model independent
review by Claude Sonnet; the Luna Max review is recorded separately in the
node's `review:` field. This is a working review by a fresh model that is
not the author, recorded per the repository owner's 2026-09-19 policy that
working reviews target the live dependency set and are distinct from the
final independent-review publication gate. It does not touch `status:` or
`review:`; on PASS it is recorded in a new `cross_model_review:` field.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: independently verify that the fixed `q=3, ell=0` family
`P=(y^2(x^2y-1))^r+lambda x` shadows the reduced Keller equations to
arbitrarily large depth, and that this same source has an explicit nonzero
affine critical algebra.

ESTABLISHED FACTS USED: the checker replay below, and a from-scratch
symbolic reconstruction (method described under "Independent derivation")
that does not read or reuse `check_q3_arbitrary_depth_shadow.py`'s code.

FIRST OPEN STEP (unchanged by this review): whether a critical-point-free
`q=3, ell in {0,1}` leaking source satisfying the Keller-component
submersion condition exists at all; this node is explicitly a control, not
a claim that closes that step.

FAILURE CRITERION: a concrete `N` at which the fresh Jacobian computation
disagrees with the claimed order `N+1` vanishing at `z=1`, or a numeric
failure of `P_x=P_y=0` at the constructed critical point.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: exact computation (sympy), documented below.

## Search for existing reviews (step 1)

`grep -ril "q3-arbitrary-depth-shadow"` under `research/` and `docs/` finds
only `docs/proof-graph.yaml` and `docs/proof-map/proof-map.tex` (a
dependency-graph reference, not a review). No prior review file exists for
this node; `review: pending` in the graph is accurate.

## Frozen inputs

Base: `origin/main` HEAD at review time,

```text
487014800e3b27c5afc04bff05a3b4a8efaeba83
```

```text
sha256                                                            file
bc39da6af2a4e38e98f763db6e3a24d9269fc173c624f25f3533b345cb19c2dc  research/r24-common-prefix/09-q3-arbitrary-depth-shadow-and-submersion-pivot.md
97f6216ab2a882e8f8eeaa38628a6a34ce79ae9619cd78a2bd8d29daaedc4fd5  research/r24-common-prefix/check_q3_arbitrary_depth_shadow.py
```

## Replay (step 2)

```text
$ timeout 300 python3 research/r24-common-prefix/check_q3_arbitrary_depth_shadow.py
```

Exit 0. Reports `"status": "PASS"`, `"assertions": 39`, exercising `N=0,1`
for the identity, rectangle-membership, corner-nonvanishing, and the
critical-point equations. **PASS.**

## Independent derivation (step 3)

Script: `research/r24-common-prefix/review_20260919_sonnet_q3_arbitrary_depth_shadow.py`
(sympy; method deliberately different from the note: builds `P`, `H`, `Q_N`
as literal `(x,y)`-bivariate polynomials straight from the raw `T_j` sum,
then differentiates in `(x,y)` directly, rather than using the note's
hand chain-rule proof of eq. (1)).

```text
$ timeout 100 python3 research/r24-common-prefix/review_20260919_sonnet_q3_arbitrary_depth_shadow.py
== depth-shadowing identity, fresh (x,y) computation ==
k=2 r=2 lam=2 N=0: Jacobian identity holds = True; ord_(z=1)(J-1) = 1 (claimed N+1=1)
k=2 r=2 lam=2 N=1: Jacobian identity holds = True; ord_(z=1)(J-1) = 2 (claimed N+1=2)
k=2 r=2 lam=2 N=2: Jacobian identity holds = True; ord_(z=1)(J-1) = 3 (claimed N+1=3)
k=2 r=2 lam=2 N=3: Jacobian identity holds = True; ord_(z=1)(J-1) = 4 (claimed N+1=4)
k=2 r=3 lam=5 N=0: Jacobian identity holds = True; ord_(z=1)(J-1) = 1 (claimed N+1=1)
k=2 r=3 lam=5 N=1: Jacobian identity holds = True; ord_(z=1)(J-1) = 2 (claimed N+1=2)
== explicit affine critical point (packet 09 section 4) ==
r=2: P_y on the whole curve y=2/(3X^2) simplifies to 0 (identically zero: True)
r=2: root X=(0.7295249203415127+0j); numeric P_x=3.553e-15 P_y=8.882e-16; CONFIRMED
r=3: P_y on the whole curve y=2/(3X^2) simplifies to 0 (identically zero: True)
r=3: root X=(-0.6884449599762692+0j); numeric P_x=0.0 P_y=-7.105e-15; CONFIRMED
ALL CHECKS PASS
```

This exercises `N=2,3` for `k=2` (one and two depths beyond the checker's
own `N=0,1`) and a second RNS exponent `r=3`, in addition to reproducing
`N=0,1` at `r=2`. All six `(k,r,N)` triples give exact agreement (`==0`
as a sympy polynomial identity in `x,y`, not a numeric near-match) between
the fresh Jacobian and the claimed closed form `F'(z) sum_j c_j F(z)^j`,
and the order of vanishing of that closed form at `z=1` matches `N+1`
exactly in every case — corroborating "terminal Keller agreement can be
made arbitrarily deep" beyond the two depths the existing checker covers.

The critical-point check goes beyond the note's own presentation: rather
than only verifying `P_x=P_y=0` at the single displayed point, it shows
`P_y` vanishes **identically** (as an exact polynomial identity in `X`,
not just at the specific root) on the entire curve `y=2/(3X^2)` for
general `r`, so the whole curve is `P_y=0`; `P_x` restricted to this curve
reduces to the univariate equation `lambda X^(4r+1)=4r(-4/27)^r+O(X^0)`
exactly as claimed by eq. (9), and a genuine complex root exists (`r=2,3`
both checked, with distinct numeric `lambda` from the note's).

## Hunt for specific failure modes (step 4)

- **Omitted strata**: none found; the note explicitly scopes to `q=3,
  ell=0, r>=2, lambda!=0` and does not omit a native band (the `T_j`
  formula range `ell=0..M_j` covers every term of `P^(M_j-ell) H^(...)`).
- **Illegal division**: `T_j` divides by `lambda^(M_j+1)` and by
  `(j+r ell+1)`, both manifestly nonzero on the stated hypotheses
  (`lambda!=0`, `j,r,ell>=0` with `r>=2`); no division by an expression
  that can vanish on the legal locus.
- **Quantifier drift**: the note's own boundary section already states
  plainly that this is "a control, not a Keller construction," that the
  obstruction is `P`-only and global, and that it does not exclude a
  mate-degree-dependent last-row theorem. This review found no place where
  the prose overstates beyond that boundary.
- **Downstream consumers.** In `docs/proof-graph.yaml`:
  `R27_Q3_FIRST_BAND_SUBMERSION_EXCLUSION` and `R27_Q3_SUBMERSION_COUPLED`
  (current `primary_frontier`) both list this node as a dependency; both
  consume it only as the negative control motivating the submersion
  question, not as a positive Keller-pair claim, which matches its
  `AUTHOR-PROOF-CONTROL` status. In `../jc2-formal/docs/r27-r30-formalization-provenance.yaml`
  this node is listed (`id: R27_Q3_ARBITRARY_DEPTH_SHADOW`) with
  `formal_module: null`, `formal_verification_status: NOT_APPLICABLE`: it
  is not yet formalized in Lean.

## Verdict

```text
VERDICT: PASS
REVIEWED SCOPE: the T_j/Q_N construction, the closed-form Jacobian identity
(1), its order-N+1 vanishing at z=1, literal RNS rectangle membership, and
the explicit affine critical point of section 4, all at the stated
hypotheses r>=2, lambda!=0.
FIRST BAD BRIDGE: none found within the stated hypotheses.
REPLACEMENT ARGUMENT: none needed.
```

**PASS.** The checker replay succeeds, and an independent from-scratch
`(x,y)`-Jacobian computation (not reusing the checker's code) confirms the
central identity and the arbitrary-depth shadowing claim at four `N` values
for two RNS exponents `r`, two of them strictly beyond what the existing
checker tests, plus a strengthened (identically-vanishing, not merely
pointwise) version of the critical-point argument. No omitted stratum,
illegal division, or quantifier drift was found. The node's own scope
statement — a control showing no bounded-depth/native-only closer can be
uniform in the mate degree, not a step toward a Keller pair — is accurate
and is left unchanged.
