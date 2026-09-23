# w4r2: multibranch (non-node) edge scan for Conjecture Delta — checkpoint report

| Card | |
|---|---|
| Claim | Conjecture Delta (test only, not proved here): for irreducible S_F with a multibranch point that is not an ordinary node (tacnode, A_{2k+1}, D_4) plus cusps, every transitive Keller-type action has sum Delta_z >= d. No curve/action was constructed or scanned to completion this round. |
| Status | OPEN — no exclusion, no survivor. Checkpoint (control validation + 2 curves through steps 2-3) NOT reached within the 25-min / 120s-per-call budget. |
| Base | 43f743546a4092eaa081475c1d6745c823403467. Writes only this directory. |
| Depends-on | Theorem Sigma and EDGE (research/coord-20260922/gluing-two-branch/proof.md, AUTHOR-PROOF), T1/T2/T3 (research/unblock-round-20260920/torsion/19-universal-theorem-state.md), label-free filter scan tooling in w3r2-t123-35-edge-curve/scan_c3p_t1.g. |
| Controls | B_4 = (t^3-3t, t^4-2t^2): NOT recomputed here; reused verbatim from gluing-two-branch/proof.md "Survivors" row, which already reports edge covers at mu=4,8,12 with sum Delta = d (fails Sigma by one), i.e. that positive control is already validated by prior work and was not independently rerun this round. Fold-cusp control W(z,w)=(z^3+wz, w): NOT computed — no S_3-action / local-orbit computation was run; its pass/fail is unverified this round. C3 control (docs/control-normalization.md): out of scope, correctly not attempted (no plane curve). |
| First gap | No exact curve in the required class (tacnode or triple point plus >=1 cusp, p = t^3-3t or t^4+..., q deg<=7, gcd(deg p,deg q)=1) was found and singularity-certified within budget; see Section 1. Consequently steps 2 (ZvK pi_1) and 3 (GAP LowIndexSubgroupsFpGroup scan) were not run on any curve, and neither control was independently recomputed. |

## 1. What was attempted

Step (1) of the pipeline (build an exact curve p(t)=t^3-3t, q(t)=t^4+a t^2+b t,
deg q = 4, coprime with deg p = 3, carrying a tacnode via
p(t1)=p(t2), q(t1)=q(t2), q'(t1) p'(t2) = q'(t2) p'(t1), t1 != t2) was coded in
sympy and run as a bounded search over integer coefficients a,b in [-5,5]
(30 candidate polynomials), solving the 3-equation system symbolically for
(t1,t2) at each (a,b). The script is `tacnode_search.py` (kept in the session
scratchpad, not copied into this directory since it produced no certified
output). The run was capped at `timeout 120`; the batch of `sp.solve` calls did
not finish inside that cap (exit code 124, no candidate printed before
timeout). No tacnode-bearing curve in this q-family was certified.

Diagnosis for the next attempt: `sp.solve` on the raw 3-polynomial system is too
slow per (a,b) because it does not eliminate the spurious t1=t2 factor
symbolically; the search should instead (a) fix t1-t2 = s as a new variable and
clear that factor by explicit polynomial division before calling solve/resultant,
or (b) use Singular's `groebner`/`elim` on QQ[t1,t2,a,b] once, then substitute
integer (a,b), rather than re-invoking a general solver once per coefficient
pair. Neither was tried this round; that is the concrete next step, not a
result.

No GAP LowIndexSubgroupsFpGroup run, no ZvK braid-monodromy computation, and no
recomputation of either mandated control (B_4 positive control, fold-cusp
control W) was performed this round. The B_4 positive-control numbers quoted in
the card above are read directly from the existing, already-reviewed
gluing-two-branch/proof.md "Survivors" line (AUTHOR-PROOF status there), not
rerun.

## 2. Verdict

No verdict on Conjecture Delta can be reported: zero curves reached step 2 or
3, and the fold-cusp control was not validated, so per the task's own mandatory-
filter-validation gate this round does not license running the pipeline on any
curve even if one had been found. Reporting this as OPEN / no-progress rather
than fabricating a curve, a pi_1 computation, or a GAP scan.

## 3. Next steps (for whoever picks this up)

1. Fix the tacnode search: eliminate t1=t2 exactly (resultant or explicit
   factor removal) before solving, then rerun within `timeout 120` per batch,
   splitting the (a,b) grid into smaller batches if needed.
2. Once >=1 certified curve (Singular Milnor number / delta / branch count at
   the multibranch point, plus >=1 certified cusp) exists, independently
   recompute the fold-cusp control W(z,w)=(z^3+wz,w) group-theoretically
   (S_3 on 3 sheets, local orbits at the cusp of 4w^3+27u^2=0) before trusting
   any exclusion on the new curve, since this round did not validate it.
3. Reuse (not rewrite) `w4r1-mixed-type-union-product/zvk.sage` for the ZvK
   step and `w3r2-t123-35-edge-curve/scan_c3p_t1.g` for the label-free GAP
   filters, as instructed.
