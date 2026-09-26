# w5r1: Conjecture Delta-RT1, deg-p=4 tacnode curve — checkpoint (one new curve, abelian again)

| Card | |
|---|---|
| Claim | Conjecture Delta-RT1 test (NOT PROVED): one new exact, singularity-certified curve in the target class (deg p=4, deg q=5, honest A_3 tacnode) was built and certified, closing the "no quartic base tried" gap left open by w4r3. Its pi_1 is abelian (=Z, confirmed by two independent projections), so it is excluded by the same pi_1 prefilter used in w4r3 before F1-F3/GAP are reached. No survivor, no nonabelian curve found this round. |
| Status | EXACT-COMPUTATION-SCOPED (singularity certification: two independent methods — primary decomposition of the Jacobian ideal over QQ, and a GF(999983) point count as a sanity cross-check; pi_1: sirocco `fundamental_group` run under two independent linear projections, agreeing). |
| Base | 9ff330f9. Writes only this directory. |
| Depends-on | gluing-two-branch/proof.md (Sigma, AUTHOR-PROOF); excess-cost/proof.md (Theorem L, AUTHOR-PROOF); w4r3-nonnode-multibranch-scan/proof.md (method template, same pi_1 prefilter logic); torsion/19-universal-theorem-state.md (T1-T3, not reached). |
| Controls | B_4=(t^3-3t,t^4-2t^2): NOT rerun this round; reused verbatim from gluing-two-branch "Survivors" (edge covers mu=4,8,12 fail Sigma by exactly one, gluing-two-branch Sec.5-6) — flagged, not independently re-verified here. Fold-cusp W(z,w)=(z^3+wz,w): NOT rerun; reused verbatim from excess-cost card (passes every group/cycle-type filter, fails only budget line (1) at chi(source)=0). Nodal cubic control (pi_1=Z expected): consistent with this round's own finding that a tacnode+4-node quintic ALSO gives pi_1=Z — see "First gap" for why this is not yet informative. |
| Where controls fail (cited, not rechecked) | B_4 edge covers fail Sigma exactly by one (gluing-two-branch Sec.5-6). Fold-cusp W fails only budget line (1), never a group/cycle-type filter (excess-cost Sec.2-3). C3 control (docs/control-normalization.md), Briancon, Henon maps: not applicable — this is a planar branch-curve pi_1 scan, no 3-fold, no mate, no Henon map entered; correctly not attempted. RK control factory (unconventional/ideas.md sec.3): calibration only, not exercised. |
| First gap | Three sampled curves in the required class (w4r3's two cubic-base curves, plus this round's one quartic-base curve) all have pi_1=Z. No curve in this class has reached the GAP LowIndexSubgroupsFpGroup/F1-F3 stage. The class may simply be pi_1-abelian at these degrees (an empirical pattern, not a theorem — no mechanism proved here that forces it), or the search is not yet sampling the curves that would break it (only c1,c3 were fixed by the tacnode equations; c2,c4 and the base coefficient a were barely varied — 4 of ~6 free parameters unexplored). |
| Survivors | None. |
| Flag | proof-candidate: NO. counterexample-candidate: NO. claimed-exclusion: NO NEW THEOREM (one more curve killed by the existing pi_1-abelian prefilter, not a general exclusion of deg-4-base curves). |

## 1. Curve construction (deg p=4, deg q=5, new base degree vs. w4r3)

Take p(t)=t^4+a t^2 (translation removes the cubic term, dilation/shift removes
the linear and constant terms without loss for this scan). For the symmetric
root pair t1=1,t2=-1, p(1)-p(-1)=0 automatically for ANY a (p is even), so
t=1,-1 always collide in p. Requiring q(1)=q(-1) and the tacnode tangency
condition q'(1)p'(-1)=q'(-1)p'(1) (equal, not just proportional-transverse,
tangent directions — this is what makes it a tacnode rather than a node) gives
two linear equations in q's coefficients (q=t^5+c4 t^4-2t^3+c2t^2+c1 t after
also removing q's constant term): solving forces c3=-2, c1=1 for ANY a
(p'(1)=-p'(-1) always by evenness, so the tangency condition reduces, when
p'(1)!=0, to q'(1)+q'(-1)=0, i.e. two equations in c1,c2,c3,c4 independent of
a, leaving c2,c4 and a free).

Sampled: a=1, c2=1, c4=0, giving **p(t)=t^4+t^2, q(t)=t^5-2t^3+t^2+t**.
`build_and_certify.sage` confirms p(1)=p(-1)=2, q(1)=q(-1)=1, tangent slopes
q'(1)/p'(1)=q'(-1)/p'(-1)=1/3 (equal — honest common tangent line, not a
transverse node).

**Full singularity certification (not just the forced point).** The implicit
curve F(X,Y) = Res_t(p(t)-X, q(t)-Y) has degree 5 (log confirms; this is the
generic degree = max(deg p,deg q) for gcd(4,5)=1, not the product). The
Jacobian ideal (F,F_X,F_Y) has QQ-primary decomposition into exactly 2
components:
- colength 3, supported entirely at (X,Y)=(2,1) (elimination ideal in X is
  (X-2)^3): Milnor number mu=3, i.e. an honest **A_3 tacnode**, delta=2 — the
  point we constructed.
- colength 4, supported on an irreducible-quartic Galois orbit in X
  (X^4+34X^3+347X^2+642X+289, verified squarefree via gcd(f,f')=1): 4 distinct
  conjugate points, colength 1 each, i.e. 4 conjugate **ordinary nodes**
  (mu=1, delta=1 each).

Total delta = 2 + 4×1 = 6 = (deg-1)(deg-2)/2 = 4·3/2 for a degree-5 curve —
exactly the rational-curve budget. This certifies that the Jacobian ideal
decomposition above accounts for ALL singularities of the curve (nothing
missing at infinity or over an extension field beyond the found orbit,
since the delta count already saturates the genus-0 budget). Curve is
irreducible, one place at infinity (gcd(4,5)=1), rational, in the target
class (tacnode present). Independently cross-checked via a GF(999983) point
count of the same Jacobian ideal (2 rational points found there, one of which
reduces to (2,1) mod p; consistent, not a full second certification but a
sanity check against a gross error in the QQ Groebner computation).

## 2. pi_1 computation and cross-check

`sage.schemes.curves.zariski_vankampen.fundamental_group(F)` (sirocco, default
vertical-line projection) returns `<x0 | >` — free group on 1 generator, i.e.
**pi_1(C^2\C) = Z** (abelian). Independent cross-check: applying a generic
linear change of coordinates (X,Y) -> (X+3Y, 2X+Y) before calling
`fundamental_group` again (a different projection direction, per METHOD's
"different generic projection" cross-check instruction) gives the identical
presentation `<x0 | >`. Both runs completed in well under the 120s cap (no
GAP LowIndexSubgroupsFpGroup step was reached, correctly, since pi_1 is
abelian — same gate as w4r3/zero-excess theorem).

## 3. Verdict and controls

No survivor. Abelian pi_1 continues to hold across all three sampled curves
in the target class (2 cubic-base from w4r3, 1 quartic-base here), so
Conjecture Delta-RT1 is not tested at the F1-F3/GAP stage by any curve found
so far — only the coarser pi_1-abelian prefilter (already an established,
already-reviewed mechanism, not a new theorem) has been exercised. Controls
B_4 and fold-cusp W were reused verbatim, not rerun (same flag as w4r2/w4r3);
that remains an open re-verification debt for whichever round next has
budget. C3/Briancon/Henon/RK: not applicable to this planar branch-curve
scan, correctly skipped (see card).

## 4. Next step (not done here)

Vary c2, c4, and a more widely (they are the 3 genuinely free parameters left
after the tacnode equations fix c1,c3) to see whether abelian pi_1 persists
class-wide for deg-4-base tacnode curves, or whether it is an artifact of
this particular small-coefficient slice. A cheap first move: recompute pi_1
for (a,c2,c4) in a small integer grid using the same `build_and_certify.sage`
+ `pi1_projection_x.sage` pattern, batched, before spending GAP time.
