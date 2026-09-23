# Class-(I) nonabelian local screen: family generation and singularity certification reach checkpoint 0; pi_1 blocked by compute budget

Card (Sonnet frontier worker, w5r3, 23 Sep 2026, base 62b6a07c; writes only this directory)
- Claim: A 6-member sibling family of curve B (same mechanism: cusps at the common
  critical points of p,q, deg p=4, deg q=5) has all 6 members EXACT-COMPUTATION-SCOPED
  certified with mu=5, k=3 cusps, N=3 nodes, delta=6=(mu-1)(mu-2)/2 (genus-0 match).
  The counterexample-side LC screen itself (pi_1, GAP low-index, local-count
  application) is OPEN: sirocco `fundamental_group()` did not return within the
  120s compute cap for even the calibration shear (sh=0) on member M0.
- Status: singularity certification (cusps/nodes/genus match) AUTHOR-PROOF +
  EXACT-COMPUTATION-SCOPED (resultant computation, reproducible, see log).
  pi_1/G computation: OPEN (no output, not a negative result).
  LC screen (counts (4.2), node rule, budget (B), Thm Sigma applied to any rho):
  NOT REACHED.
- Base: 62b6a07c. Depends on: w5r2-g-level-gen-p/pi1_A.sage (sirocco call pattern,
  reused verbatim); C/284 section 4 (4.2) and node rule for the count definitions
  (read, not yet applied to any computed rho); genus-drop-attack/proof.md budget
  (B) and gluing-two-branch/proof.md Thm Sigma (read, not yet applied).
- Novelty: the family-generation mechanism (cusps at common roots of p',q',
  deg p=4/deg q=5, one free root r of q' plus random rational integration
  constants) is new relative to curve B itself, which repo-atlas records as the
  single known class-(I) nonabelian example; no prior programme in the atlas
  generates siblings of B. The genus-formula certification method (delta =
  (mu-1)(mu-2)/2 via rational normalization, cross-checked against an explicit
  resultant node count) is standard, not new.
- Plane enters: only through the target counts (4.2)/(node rule)/(B)/(Sigma),
  none of which were applied yet since no rho was computed.
- Controls (failing line, as specified in the task, not independently re-derived
  here): fold cusp W passes local types but fails (4.2) (n_1=0); PP fails (4.2)
  (chi(C*xC)=0); RK D_4 fails (4.2) (Omega != A^2); C3 control-normalization has
  no plane curve, fails before any count applies; Briancon has no mate, no rho;
  Henon has mu=1, vacuous. None of these controls were re-run in this session;
  they are the task's stated control list, carried here for the eventual proof.md
  that does apply the counts.
- First gap: `Curve(g).fundamental_group()` (Sage/sirocco) did not terminate
  within a 120s timeout for the degree-5, 3-cusp + 3-node member M0 (shear 0),
  the same pattern used successfully in w5r2-g-level-gen-p/pi1_A.sage for curve
  B/A. This blocks every downstream step: no G, no GAP low-index screen, no
  local cusp/node group extraction, no application of any of the four counts.
  The checkpoint (>=4 certified nonabelian members with rho table) is NOT met.

## 1. Family construction

Mirroring curve B's mechanism: put the 3 cusps at the common critical points of
p and q by choosing
```
p'(t) = a * t(t+1)(t-2)          (deg p = 4)
q'(t) = b * t(t+1)(t-2)(t-r)     (deg q = 5)
```
with `a, b, r` and the two integration constants `c0, c1` random rational, then
`p = integral(p') + c0`, `q = integral(q') + c1`. The 4th root `r` of `q'` is the
one free parameter beyond the shared triple root `{0,-1,2}`; `p',q'` share no
other structure, so this is the direct sibling family of B (B itself has
`q' = t^4 - ...` also vanishing at the same 3 roots by construction, confirmed
by inspection of `qs['B']` in `pi1_A.sage`).

6 members were generated with `(a,b,r,c0,c1)` random rational (see
`family_certify.sage` for the exact tuples used: `M0..M5`). No k=2 contrast
member was generated (time ran out before that stage).

## 2. Singularity certification (exact, reproducible)

For each member:
- **Cusps**: exact common roots of `p'` and `q'` over `QQ`, via `gcd(p',q')`.
  All 6 members reproduce exactly `{0,-1,2}` (k=3), as designed and as expected
  since the shared cubic factor is untouched by `a,b,r,c0,c1`.
- **Nodes**: `f(x,y) = resultant_t(p(t)-x, q(t)-y)`, exact over `QQ`; `mu = deg f`.
  All 6 members give `mu = 5` (deg q dominates deg p, as expected for a generic
  polynomial-curve degree). Node count via
  `resultant_{t2}((p(t1)-p(t2))/(t1-t2), (q(t1)-q(t2))/(t1-t2))`, a polynomial in
  `t1` of degree matching `N(mu-1)`-type bounds; the cusp parameters are always
  spurious *double* roots of this resultant (since `p'(t0)=q'(t0)=0` makes the
  divided difference vanish to order 1 at `t1=t2=t0` in each factor), and were
  stripped by dividing out `(t1-c)^2` for each certified cusp `c` before counting
  the remaining (genuine, off-diagonal) roots. All 6 members give exactly `N=3`
  ordered-pair roots after stripping, i.e. **3 nodes**.
- **Genus-formula match**: `delta = N + k = 6` (ordinary node/cusp both have
  `delta=1`); rational-normalization genus formula for a degree-`mu` plane curve
  with normalization genus 0 gives `delta = (mu-1)(mu-2)/2 = (4)(3)/2 = 6`.
  **All 6 members match exactly.** This certifies that the only singularities
  are the 3 constructed cusps and 3 ordinary nodes (no other singular locus,
  since the delta budget is exactly saturated).

This matches curve B's own invariants (`mu=5`, presumably `k=3, N=3` there too,
not independently re-verified in this session — B was read only as the
calibration row per the task, not recomputed).

Full output: `family_certify.log` (6 members, all MATCH=True). Script:
`family_certify.sage`.

## 3. pi_1 attempt (blocked)

`pi1_M0_attempt.sage` reuses the exact call pattern from
`w5r2-g-level-gen-p/pi1_A.sage` (`Curve(g).fundamental_group()` via sirocco,
under the plain projection and the `x -> x+2y` shear, on M0's `f`). Run with a
115s wall timeout: **no output was produced before the timeout** for even the
first (unsheared) projection. This is consistent with the task's own warning
that "sympy tacnode searches timed out before" for this kind of degree-5
multi-critical-point curve; the mitigation offered there (Singular / resultants
mod p) applies to the singularity certification (already done above), not to
`fundamental_group()` itself, which is a sirocco braid-monodromy call with no
finite-field fallback available in this session's remaining time.

## 4. What is NOT done

- No `G = pi_1(C^2 \ C)` computed for any member (blocks everything below).
- No abelian/nonabelian classification of the family (so the task's secondary
  question, "does nonabelian G hold across the family beyond B", is OPEN, not
  answered either way).
- No GAP low-index transitive image screen.
- No extraction of local cusp/node groups from braid-monodromy factors.
- No application of counts (4.2), node rule, budget (B), or Thm Sigma to any
  `rho`.
- No k=2 contrast member.
- No survivor, and no exclusion proof: this round produced no rho at all to
  test, so nothing here supports either `claimed-exclusion` or
  `counterexample-candidate`.

## 5. Suggested next step (not executed)

Retry `fundamental_group()` with a longer external budget (outside the 120s
per-call cap used here, e.g. a background/queued run), or compute the braid
monodromy directly via `sirocco`'s lower-level `braid_monodromy` entry point
used in the w5r2 base-point discussion, which may be cheaper than the full
`fundamental_group()` + Tietze simplification pipeline for a 3-cusp/3-node
degree-5 curve. Alternatively drop to a mod-p / finite-field first pass to at
least get the abelianization order (`H_1=Z/5` is guaranteed regardless, so this
alone will not resolve abelian-vs-nonabelian G).
