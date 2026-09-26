# w4r3: non-node multibranch edge scan for Conjecture Delta — checkpoint (2 curves, abelian-pi_1 prefilter)

| Card | |
|---|---|
| Claim | Conjecture Delta test, NOT PROVED: two exact, singularity-certified curves in the required class (tacnode/triple-point/cusp-branch-node) were built, and both are excluded from carrying a Keller counterexample by the abelian-pi_1 prefilter, before any GAP action scan. No survivor. |
| Status | EXACT-COMPUTATION-SCOPED (two independent Sage code paths per curve). No GAP LowIndexSubgroupsFpGroup scan run (correctly skipped, per METHOD, since both pi_1 are abelian). |
| Base | c5782fc0. Writes only this directory. |
| Depends-on | Theorem Sigma/EDGE/LM, gluing-two-branch/proof.md (AUTHOR-PROOF); excess-cost/proof.md Theorem L, Zero-Excess Theorem (IPWS, cited via docs/frontier-index.md); torsion/19 T1-T3. |
| Controls | B_4=(t^3-3t,t^4-2t^2): NOT recomputed this round; reused verbatim from gluing-two-branch "Survivors" (edge covers mu=4,8,12 fail Sigma by one) — same non-rerun gap as w4r2/w3r2. Fold-cusp W(z,w)=(z^3+wz,w): NOT recomputed; reused verbatim from excess-cost card (passes every group/cycle-type filter, fails only budget (1) at chi(source)=0). Neither control was independently re-verified this round; flagged, not silently assumed sound. C3 control (docs/control-normalization.md): out of scope, no plane curve here — correctly not attempted. Henon maps: not applicable (no Henon map entered). RK control factory (unconventional/ideas.md sec.3): not exercised this round. |
| Where controls fail (as previously established, not rechecked here) | B_4 edge covers fail Sigma exactly by one (chi(X\Z)=0, gluing-two-branch Sec.5-6). Fold-cusp W fails only the budget line (1) (mu-1=sum m_i+E), never a group/cycle-type filter (excess-cost Sec.2-3, calibration line). |
| First gap | (a) B_4/fold-cusp controls not independently rerun this round — only cited. (b) Both sampled curves in the target class hit abelian pi_1 = Z, so the GAP scan step (3) of METHOD was never reached; the conjecture is untested at the group/cycle-type-filter stage for this class — only the pi_1 prefilter was exercised. (c) Only ONE parametrizing base p=t^3-3t was tried (as instructed for the first attempt); no quartic p was tried, so degree-4-base curves in this class remain unexplored. |
| Survivors | None. |
| Flag | proof-candidate: NO. counterexample-candidate: NO. claimed-exclusion: NO NEW THEOREM (only two individual curves killed by an already-established mechanism, not a general exclusion of the class). |

## 1. Curve construction (deg p=3, deg q=4, coprime, p=t^3-3t)

Tacnode/triple-point/cusp-branch conditions p(t1)=p(t2), q(t1)=q(t2),
q'(t1)p'(t2)=q'(t2)p'(t1) are linear in q's coefficients once t1,t2 are fixed
rational roots of p(t1)=p(t2), i.e. t1^2+t1t2+t2^2=3 (from p(t1)-p(t2) =
(t1-t2)(t1^2+t1t2+t2^2-3)).

**Curve B (node with a cuspidal branch).** t1=2, t2=-1 (rational point on the
conic). Here p'(-1)=0, and the tangency equation *forces* q'(-1)=0 too, so the
branch at t=-1 is itself singular (a cusp), not a tangent-line coincidence of
two smooth branches — landing exactly in the third target subclass ("node one
of whose branches is singular") rather than in a tacnode. Solving gives
q(t)=t^4-3t^2-2t (a=0,b=-3,c=-2,d=0). Certified exactly (`check_curve.sage`,
`delta_check.sage`): implicit quartic X^4-6X^3+3X^2Y-Y^3+12X^2-12XY-8X+12Y;
singular locus Groebner basis reduces to the single point (X,Y)=(2,0) (checked
by explicit elimination of the two GB equations, no other component); local
tangent cone at (2,0) factors exactly as (2X-Y)(X+Y)^2 — one smooth branch
(mult 1, tangent 2X-Y=0) union one cuspidal branch (mult 2, tangent X+Y=0,
q''(-1)=6!=0 confirms an honest A_2 cusp, not higher), transverse tangent
lines. Local delta = 0(branch1)+1(branch2)+2(intersection mult, transverse
mult-1 x mult-2) = 3 = (deg p-1)(deg q-1)/2 = 3: matches the global affine
delta budget exactly, so this IS the only singularity (curve otherwise
smooth, rational, one place at infinity as a polynomial image of A^1).

**Curve A (tacnode + separate node).** t1=-2/7, t2=-11/7 (both p'(ti)!=0,
avoiding the degenerate case above), from the parametrization of the conic's
rational points through (1,1). Solving the 2 linear equations for
q=t^4+a t^3+b t^2+c t gives a 1-parameter family; fixing c=0 gives
a=4394/1029, b=213/49. Certified (`tacnode_check.sage`, `tacnode_mult2.sage`):
implicit quartic has TWO singular points, at (X,Y)=(286/343,92444/352947) and
at an algebraic point with A-approximation (-40.10,-250.55). At the first
point the local expansion has zero linear part, quadratic leading part
127209139200/7 X^2 - 65383718400 XY + 58811054400 Y^2 with discriminant
b^2-4ac = 0 exactly (verified by direct rational arithmetic): the tangent
cone is a perfect-square double line, so this is a genuine tacnode (two
smooth branches, common tangent, delta=2, A_{2k+1} type). The second point
is then forced to be a node (delta=1) by the total-delta budget
(3-1)(4-1)/2=3 = 2+1. This is the tacnode + ordinary-node configuration
(node not itself in the target class, but does not disqualify the curve,
which still has >=1 non-node multibranch point).

## 2. pi_1 computation (two independent Sage code paths each)

`zvk.sage`/`zvk2.sage` (braid_monodromy + fundamental_group_from_braid_mon,
simplified=True) and `zvk_crosscheck.sage` (fundamental_group with
puiseux=True, an independent internal algorithm) agree exactly:

| curve | singular fibres (braid exp. sums) | pi_1 (path 1) | pi_1 (path 2, independent) | abelian? |
|---|---|---|---|---|
| B (node+cusp branch) | 1, 7 | Z (1 generator, 0 relators) | Z | YES |
| A (tacnode+node) | 2,1,4,1 | Z | Z | YES |

Both curves have abelian (cyclic) pi_1(C^2\S_F) = Z, all under timeout 120
per call.

## 3. Verdict per curve (abelian-pi_1 prefilter, METHOD step "skip abelian")

Per METHOD's own instruction and the precedent already established in
gluing-two-branch/proof.md Sec.5 (the (3,7) curves there): a cyclic pi_1
forces any transitive rho to send the generator to a transitive element of a
cyclic subgroup of S_mu, which (transitive cyclic ⟹ regular) is a genuine
mu-cycle with ZERO fixed points for mu>1. A Keller meridian cycle type
(fixed points plus m-cycles) with mu>1 cannot be realized: no edge/Keller-type
datum exists on either curve at all, independent of any singularity detail.

- **Curve A** (tacnode+node, all branches of S_F smooth, E=0 by inspection —
  a tacnode's and a node's branches are all locally smooth): the abelian pi_1
  ⟹ abelian Orevkov quotient O(S_F), so the Zero-Excess Theorem
  (E=0 & abelian O(S_F) ⟹ no Keller rho, IPWS per frontier index) applies
  directly and gives the same conclusion by an independently-already-reviewed
  route — two mechanisms agree.
- **Curve B** (node+cusp branch, one singular branch, E>=1 expected by
  Theorem L if any nonabelian rho existed): abelian pi_1 forces every local
  image abelian too (image of an abelian group), which per Theorem L(L3)
  (a)<=>(d) would force the cusp branch to be smooth — a contradiction UNLESS
  no transitive Keller rho exists at all, which is exactly the conclusion:
  the mu-cycle argument above kills it before Theorem L's local dichotomy is
  even needed.

Neither curve reaches the GAP LowIndexSubgroupsFpGroup / C3P / T1 filter
chain: both are correctly and exactly excluded at the pi_1-abelian prefilter,
per METHOD's instruction to skip such curves. This is consistent with, but
does not newly prove, Conjecture Delta; it is 2 data points, both negative for
a survivor, in the requested class.

## 4. Next steps

1. Try a different base p (quartic t^4-2t^2, coprime deg q in {3,5,7}) or a
   genuine triple point (p(t1)=p(t2)=p(t3)) to get a nonabelian-pi_1
   representative of the class; only then does the GAP scan (step 3 of
   METHOD) become exercisable.
2. Independently rerun the B_4 and fold-cusp controls fresh in a future round
   (not done here, time-budgeted out) before any exclusion claim from this
   line is promoted past ECS.
3. `check_curve.sage`, `delta_check.sage`, `tacnode_check.sage`,
   `tacnode_mult.sage`, `tacnode_mult2.sage`, `zvk.sage`, `zvk2.sage`,
   `zvk_crosscheck.sage` are all kept in this directory, runnable in <120s
   each, self-contained.
