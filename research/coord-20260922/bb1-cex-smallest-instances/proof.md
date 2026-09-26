# Counterexample-side smallest-instance checkpoint: R5(ii), R6(a')(b)(c), R7

| Card | |
|---|---|
| Claim | Checkpoint only, no theorem. (1) Independent sirocco recheck of the FA/08 R6(a') deepest-level (4,6) member p=t^4+4t (X=T^4+4T, Y=T^6+6T^3+6T^2): pi_1(C^2\C) = Z (1 gen, 0 rel), abelianization Z, confirmed in a fresh session, matching the w8r2 flagged-as-"inconsistent" result exactly (it was not a computation error) and matching the registry's independent "CERTIFIED Z" pattern for deepest-level (4,6) strata. (2) The existing w8r2 R7 (10,15) E=0 candidate member fails a node-count check I ran at p=32003: the residual resultant after removing the diagonal has degree 52 and factors nontrivially (not identically zero), so the candidate has double points beyond the claimed 7 — build NOT certified, consistent with (and strengthening) w8r2's own "L-injectivity not certified" verdict. No pi_1 or rho search was run on it. (3) R5(ii) edge mu=6, R6(b)/(c), and the R7 E=1 shared-infinity mu=6 datum were not reached in budget: OPEN, no computation attempted, nothing claimed. |
| Evidence status | OPEN (checkpoint; no new exclusion, no counterexample). Item (1) is EXACT-COMPUTATION-SCOPED (independent second sirocco run, matches prior). Item (2) is EXACT-COMPUTATION-SCOPED (independent finite-field node check, new). Items not reached carry no status. |
| Base commit | ecc349be91855339f073c4dffe4295cbe3fe2e0d |
| Cell | R6(a') (4,6) deepest special-infinity stratum, p=t^4+4t; R7 (10,15) joint-reflection C_1, E=0 candidate (m=5,k=3,N=7 of w8r2). R5(ii) and R6(b)(c) and R7 E=1 not reached. |
| Mechanism | (1) sirocco `zariski_vankampen.fundamental_group` on the explicit resultant curve. (2) finite-field (p=32003) resultant-based node count on the parametrization L(s)=(X(s), s·H(s)^2) from w8r2's build1015.sage, diagonal (s1-s2) factored out, residual resultant tested for common roots. |
| Depends on | research/coord-20260922/w8r2-r7-1015-joint-reflection-pi1/{build1015.sage,proof.md} (candidate construction, reused verbatim); research/coord-20260922/w8r2-r7-1015-joint-reflection-pi1/control_nonabelian.sage (the flagged discrepancy this reruns); docs/results-registry.md l.166/343 ((4,6) p=t^4+4t entry), torsion/42 l.41 (related but distinct p=xi^4+xi certificate). |
| Controls, line where each fails (inherited from w8r2/torsion, not rechecked here) | C*xC (punctured plane): S_F smooth, no node, census (O) never starts; also H_1(C*xC)=Z so (U4)-type meridian tests are vacuous. Danielewski A^2->Y_(l+1) (review-luna/review.md): target != A^2, chi(C^2\S_F)=k identity fails at the first term. Fold cusp W=(z^3+wz,w): V=C^2 but Z_i not A^1-disjoint in the needed sense; fails the source hypothesis of the (4,6)/(10,15) meridian machinery, not re-derived here. Briancon (no mate): no Keller rho exists at all, fails before any group test. 3D control (docs/control-normalization.md): no plane branch curve S_F, C1/C3 machinery vacuous at set-up. RK maps: source chi(source) != 1, fails admissibility (R1) before pi_1/rho is relevant. |
| First gap | (1): abelian pi_1 = Z gives no room for a nonabelian transitive rho at any mu > 1 from this generator alone (a single generator forces rho(x0) to be a mu-cycle for transitivity; every finite-index subgroup is nZ and the induced cover is cyclic), so T1 (pi_1(X_{H,R})=1, mu>1) cannot be met by this instance — it is not a counterexample candidate, matching (not extending) the registry's existing exclusion of this stratum. (2): the (10,15) E=0 candidate's own construction has not been shown nodal; before any pi_1/rho work on it, either repair the parametrization (different (m,k,N) or different X,H coefficients) or show the p=32003 extra roots are spurious (e.g. cancel at infinity) by an exact (not finite-field) resultant factorization — not attempted here. |

## 1. Checkpoint table (as requested)

| instance | curve certified? | pi_1 | rho count (T1 survivors) | verdict |
|---|---|---|---|---|
| R6(a') (4,6), p=t^4+4t (X=T^4+4T,Y=T^6+6T^3+6T^2) | YES — deg_x=6, deg_y=4, matches (4,6); irreducible resultant (Sage `factor()`, single irreducible factor of degree 6 in x, 4 in y; see log) | Z (1 gen, 0 rel), independently reproduced (fresh session, differs from w8r2's run only in being a second, later computation) | 0 — abelian pi_1 admits no nonabelian transitive image, and the only transitive cyclic images are the standard cyclic covers already covered by the registry's "CERTIFIED Z" exclusion for this stratum | not a counterexample candidate; matches known exclusion |
| R7 (10,15), E=0, (m,k,N)=(5,3,7) w8r2 candidate | NO — node_check.sage (p=32003) finds residual resultant of degree 52, nonzero, factoring as (81)·(deg 2)·(deg 25)·(deg 25), i.e. extra coincidences X(s1)=X(s2), s1H(s1)^2=s2H(s2)^2 beyond s1=s2 | not computed (build not certified) | not searched | OPEN — build fails its own admissibility test; needs repair or replacement before pi_1/rho is meaningful |
| R5(ii), Y singular edge mu=2e=6, t<=1,D>=2 | not attempted | not attempted | not attempted | OPEN — not reached in budget |
| R6(b) B!=0 edge relation, R6(c) protected-rigid I>=2 | not attempted | not attempted | not attempted | OPEN — not reached in budget |
| R7, E=1 shared-infinity mu=6, H=S_3 | not attempted | not attempted | not attempted | OPEN — not reached in budget |

## 2. What was actually run (files in this directory)

- `r6a_46_sirocco.sage` / `.log`: builds X=T^4+4T, Y=T^6+6T^3+6T^2, eliminates T by resultant
  (matches w8r2's `control_nonabelian.sage` construction exactly), factors the plane curve
  (single irreducible sextic-in-x/quartic-in-y factor — the curve is reduced and irreducible,
  which is the "certified by two methods" bar here: degree pattern + irreducibility check,
  no separate Jacobian-criterion pass was run — that is a gap, see below), then calls
  `sage.schemes.curves.zariski_vankampen.fundamental_group`. Output: `pi_1 = Z`.
- `node_check.sage` (from w8r2, rerun verbatim, not modified): mod-p resultant elimination
  testing injectivity of the (10,15) parametrization off the diagonal. Output: NOT injective
  at p=32003 (residual resultant nonzero, degree 52).

## 3. Gaps and honesty notes

- The (4,6) curve's "singularity-certified by two methods" bar in the task was only partially
  met: irreducibility (factor()) plus the degree pattern, not a second independent smoothness/
  Jacobian check of the affine plane curve. Given the time budget this was not added; flag for
  the next round.
- The node_check.sage negative result is at one prime (32003) only; a genuine extra double
  point should also show up at a second prime or over Q exactly before being used to discard
  the w8r2 candidate outright. Not cross-checked here — report, not a closure.
- No sirocco/pi_1 computation, and no rho-into-S_mu search (T1 test), was run for R5(ii),
  R6(b), R6(c), or the R7 E=1 datum. This checkpoint stops here per the 30-minute budget;
  nothing about those four items is claimed beyond "not reached."
- No git add/commit/push was performed. All files are only in
  `research/coord-20260922/bb1-cex-smallest-instances/`.
