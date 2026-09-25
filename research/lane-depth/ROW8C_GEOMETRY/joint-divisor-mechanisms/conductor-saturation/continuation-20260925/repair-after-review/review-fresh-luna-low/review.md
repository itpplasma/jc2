# Fresh Luna LOW proof audit: conductor-saturation repair

**VERDICT: PASS.** The repair's stated carrier distinctions, local saturation dichotomy, and two-point m=9 source exception are supported by the frozen records. The claims remain deliberately local and scoped; no actual conductor conclusion is established at other marked points.

## Freeze and source checks

The requested artifact hash is `69958beafaa4056f4b8d46aeb55d028578ba6ba72be4cedce4489a1730bfbb9d`; `freeze.json` hashes to `7f0864b49e3fe8d8e09559364e95396d08ce6506560eba900a9bb646b2d7f4d5`. All 20 input hashes in that manifest match the bytes read, and `HEAD` equals its pinned base commit `99e6908c17286b38e0cc497e09fe5fe709efb00a`.

## Audit in dependency order

1. **Local saturation dichotomy — PASS.** For a one-dimensional local domain A with finite birational normalization, the conductor c is nonzero (clear denominators for finite normalization generators). If A is normal, c=A, so J:c^infty=J. Otherwise c is proper and nonzero; the only nonzero prime of A is its maximal ideal m, hence rad(c)=m. A finite-colength ideal J is m-primary. Thus c^N is contained in m^N and hence in J for sufficiently large N, whence J:c^N=A. This also covers finite semilocal normalization: the argument is in (A), and the conductor remains a nonzero ideal of (A).

2. **m=9 target-normalization conductor — PASS, target carrier only.** The parametrization X=z^2, Y=z^3+z has its two preimages of the node at z=+/- i, and the normalization conductor is (z^2+1). The pinned restrictions evaluate to (49/16) and (50/16) at both points, so each marked ideal, and their joint ideal, is coprime to the target conductor. Saturation there is the identity. This computes the target-curve conductor only; its pullback along a residue map does not compute the conductor of an actual prime (B).

3. **Selected m=9 actual points — PASS, exactly the two adapter points.** The independently reviewed retained-classification source record supplies the smooth normalizer chart, a smooth (M_i), and simple transverse restriction order one for (f_3\circ\pi). On the smooth surface chart, the effective divisor restriction is
   \[
   1=\sum_{D\ni p_i} n_D I_{p_i}(D,M_i).
   \]
   Positive integral summands force a unique component with coefficient and intersection both one. Intersection multiplicity one with the smooth (M_i) forces this component (B_i) to be smooth and transverse at (p_i). Thus (\mathcal O_{B_i,p_i}) is a regular one-dimensional local ring, its normalization equals itself, and its actual-prime conductor is the unit ideal there. Saturation of any local ideal at those two points is therefore unchanged. The source record's separate order-three calculation retains local length three for the individual marked output; the companion output is a unit. This conclusion does not extend to other preimages or primes.

4. **m=7 scope and repair map — PASS.** The cited reviewed m=7 source ideal gives the common ideal (Delta,R(Q)) and normalized branch length min(s_b,m_omega e_b). At a singular actual prime, the exact sequence leaves K=(J barA intersect A)/J and C/JC unevaluated, so the normalized minimum is not the unnormalized local length or a census of individual cubic contacts. The repair keeps that distinction, keeps the target conductor separate from actual-prime conductors, and requires pointwise source data and correction lengths before reopening broader m=7/m=9 claims. No stated conclusion promotes a target curve control to an actual source.

## First bad bridge, survivors, and reopening

**First bad bridge:** none in the repair's stated claims. The earlier potential bridge from the m=9 target-normalization conductor to an actual-prime conductor is expressly rejected. The two selected-point actual-prime conclusion instead follows from the separate frozen source adapter.

**Surviving conditional claims:** the local dichotomy and normalization length sequence; m=7's common-ideal branch minimum with its singular correction terms open; the m=9 target-conductor disjointness; and actual-conductor unit / saturation identity at the two selected smooth adapter points only. All other actual marked-point conductor status remains unknown.

**Reopening condition:** source-derived local rings or conductor support at each additional actual marked point, together with the needed local length corrections and complete component-resolved contact ledger. The cited records do not provide that data. No m=7 or m=9 exclusion, complete (T_{i,B}) bound, μ ceiling, parent closure, or unrestricted JC2 conclusion follows.
