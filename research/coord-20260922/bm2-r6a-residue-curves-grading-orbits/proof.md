# R6(a') id-12 residue curves: pi_1=Z upgraded from a point to the full curve by grading orbits

    CLAIM      On id-12 (k=6s(s^2+m)) of the bb6 (4,6) mu=9 family, the diagonal reparametrisation
               (s,m,k)->(l s,l^2 m,l^3 k), l in C^*, induces the EXPLICIT linear plane automorphism
               phi_l(x,y)=(l^4 x,l^6 y) with C_(ls,l^2m,l^3k)=phi_l(C_(s,m,k)) exactly (proved on
               F=Res_t(p-x,q-y), not just on p,q). For fixed c=m/s^2 and s!=0, the residue curve
               {(s,cs^2,6s^3(1+c)): s in C^*} is exactly the single grading orbit through
               (1,c,6(1+c)) (l:=s), so pi_1 is
               constant (via an explicit isomorphism, not Lemma LC) on the WHOLE open curve s!=0.
               This upgrades bl4's 4 pointwise-Z results (c=-2,4/3,-32,-3/4) to full-curve Z, hence
               full-curve exclusion via the unconditional abelian consumer. c=8/81,-12 are likewise
               constant along their curves, but nonabelian, so the consumer still does not apply.
               s=0 is NOT in any l-orbit (l=0 excluded): no transport across it (matches the control).
    EVIDENCE   AUTHOR-PROOF for the orbit/isomorphism lemma (2 independent engines: sympy on p,q;
               Sage on F itself, both exact, s.1-2). EXACT-COMPUTATION-SCOPED for the base pi_1
               value on each curve (bl4's points, re-verified here with an independent script and
               a third F-construction, s.3). Combined: the 4 Z-curves are excluded
               EXACT-COMPUTATION-SCOPED, now over the full open curve, not just one point.
    BASE       6ec31595f790075f92e7c32c0d9af56324bae0bc (git fetch: no new commits ahead; writes
               only this directory)
    CELL       FA/08 R6(a') I=2, id-12 residue curves (bl4-r6a-residue-curves-pi1's 6 c-values)
    MECHANISM  Weighted-homogeneity of p,q (hence of F) under (s,m,k)->(ls,l^2m,l^3k); this makes
               the grading act on A^2 by an explicit diagonal linear automorphism phi_l, so pi_1 is
               transported by an isomorphism (stronger than Lemma LC's topological constancy, and
               needs no discriminant-pattern hypothesis at all)
    DEPENDS    bb6-r6a-i2-46-instance s.1 (family); bl4-r6a-residue-curves-pi1 (6 c-values, base
               points, pi_1 values, reused unchanged); bm1-review-u12-constancy (9-curve U12
               boundary, c=0/s=0 non-membership); abelian consumer UNBLOCK_20260920_ABELIAN_
               COMPLEMENT_AUTOMORPHISM (IPWS, registry: needs nothing beyond pi_1=Z, s.4)
    CONTROLS   Same 7 as bb6/bl2/bl3/bl4 s.4, none touches this cell; s=0 CONTROL: the orbit of any
               (s,m,k) with s!=0 never contains an s=0 point (l s=0, l!=0 => s=0), so the lemma
               provably cannot transport pi_1=Z across s=0 (where the group is B_3, bl4's s0 point,
               and the curve is non-birational per bm1-r6a-c0-trefoil-deck); verified explicitly (s.2)
    FIRST GAP  cB,cF (c=8/81,-12) orbit-constant but nonabelian: consumer still inapplicable, same
               as bl4; ids 7,8 and 6 further genuine E-strata untouched (s.5, time budget)

## 0. Checkpoint (task step 1): weighted-homogeneity, two engines

**Engine 1 (sympy, `grading.py`).** Verified p'=4(t^2-st+m)(t+s), q'=(t^2-st+m)(6t^3+...) match
bb6 s.1 exactly, then verified symbolically:

    p(l*t; l*s, l^2*m)              == l^4 * p(t; s, m)          [exact, sympy.expand == 0]
    q(l*t; l*s, l^2*m, l^3*k)       == l^6 * q(t; s, m, k)        [exact, sympy.expand == 0]

So with u=t/l: (P_l(u),Q_l(u)) = (l^4 p(u;s,m), l^6 q(u;s,m)), i.e. as a *set* in the (x,y)-plane,
C_(ls,l^2m,l^3k) = phi_l(C_(s,m,k)) for phi_l(x,y)=(l^4 x, l^6 y), an invertible diagonal linear
automorphism of A^2 for every l != 0. Log: `grading_py.log`.

**Engine 2 (Sage, `grading.sage`), independent construction on F itself, not just p,q.** Built
F(x,y;s,m,k)=Res_t(p-x,q-y) symbolically over Frac(Q[s,m,k])[x,y] (deg_x F=6, deg_y F=4, matching
bb6 s.2). At 6 random rational (s,m,k,l) (l in {2,3,-2,5,1/2,3/2}), evaluated F(l s,l^2m,l^3k)(x,y)
and F(s,m,k)(x/l^4,y/l^6) at 5 random rational (x,y) each and checked the ratio is a SINGLE
constant across all 5 points (not a coincidence at one point: F has bidegree (6,4), so a non-scalar
discrepancy would fail on generic points). Result: ratio = l^24 in every one of the 6 trials
(2^24=16777216, 3^24=282429536481, 5^24=59604644775390625, matched exactly). This confirms
F(ls,l^2m,l^3k)(x,y) = l^24 . F(s,m,k)(x/l^4,y/l^6) identically — F is weighted-homogeneous of
degree 24 in weights (wt x,wt y,wt s,wt m,wt k)=(4,6,1,2,3), directly reproducing the phi_l
statement at the level of the defining equation, not just the parametrisation. Log: `grading_sage.log`.

Both engines agree: **phi_l(x,y)=(l^4x,l^6y) sends C_(s,m,k) onto C_(ls,l^2m,l^3k) exactly, for
every l in C^*.** phi_l is invertible (inverse phi_{1/l}), so it induces a group isomorphism
pi_1(A^2\C_(s,m,k)) ≅ pi_1(A^2\C_(ls,l^2m,l^3k)) via the induced diffeomorphism of the complement.

## 1. id-12 is grading-invariant

k=6s(s^2+m) transforms as k(ls,l^2m)=6(ls)((ls)^2+l^2m)=l^3.6s(s^2+m)=l^3k(s,m): the id-12
relation k=6s(s^2+m) is preserved along every orbit, so the grading restricts to an action on id-12.

## 2. The orbit statement for each of the 6 residue curves, and the exceptional points

Fix c=m/s^2. On id-12, m=c s^2 forces k=6s^3(1+c). For s!=0, write l:=s; then
(s,m,k) = (l.1, l^2.c, l^3.6(1+c)) = l . (1,c,6(1+c)), the image of the FIXED base point
(1,c,6(1+c)) under the grading with parameter l=s. Since l ranges over C^* exactly as s ranges over
C\{0} on this curve, **{(s,cs^2,6s^3(1+c)) : s in C^*} is precisely the single grading orbit of
(1,c,6(1+c))**, for each of the 6 residue curves (c in {-2,8/81,4/3,-32,-3/4,-12}, bl4 s.1's list,
tags cA..cF). By s.0, pi_1(A^2\C_(s,cs^2,6s^3(1+c))) is the SAME group for every s in C^*, equal to
the value bl4 sampled at s=1 (or the rescaled s bl4 used for cD,cF — legitimate, since it is a
different point of the SAME orbit, not a different curve).

**Exceptional point:** s=0. On the curve, l=s, and phi_l is defined and used only for l != 0
(phi_0 is not invertible: it collapses A^2 to a point). The point s=0 (giving (0,c.0,0)=(0,0,0)
for every c — a single point, independent of c, NOT on any of the 6 curves' orbit, since m=cs^2=0
too) is excluded from every orbit by construction: no l in C^* satisfies l.s=0 for s!=0. So the
6 orbits (s!=0) and the s=0 stratum are disjoint as claimed; s=0 is reached only as a LIMIT
(l->0), never as an orbit member. This is exactly the task's control (s.4 below).

## 3. Re-run: one certified ZvK point per Z-curve, independent script, third F-construction

`rerun_zvk.sage`, independent of bl4's `pi1_point.sage`: F is built via a GROEBNER ELIMINATION
ideal <p(t)-x,q(t)-y> in Q[t,x,y] (lex order, eliminate t), a third construction distinct from
bl4's resultant and from bm1-review's trace/Hankel method (s.3 there). Confirmed the eliminant is
unique and matches bl4's F up to a scalar (both give deg_x=6, deg_y=4). Ran `zvk.fundamental_group`
at bl4's 4 Z-curve base points:

| curve | (s,m,k) | ngens (raw) | abinv | simplified ngens |
|---|---|---|---|---|
| cA (c=-2)   | (1,-2,-6)      | 1 | [0] | 1 |
| cC (c=4/3)  | (1,4/3,14)     | 1 | [0] | 1 |
| cD (c=-32)  | (1/4,-2,-93/32)| 1 | [0] | 1 |
| cE (c=-3/4) | (1,-3/4,3/2)   | 1 | [0] | 1 |

All 4 reproduce pi_1=Z (free on 1 generator, GAP abelian-invariant [0]=Z), matching bl4 exactly.
**Certified mode:** confirmed `sage.libs.sirocco.contpath` and `contpath_mp` (the multi-precision,
interval-verified path-continuation routines) are the functions `zariski_vankampen.braid_monodromy`
calls internally (source-grepped, `rerun_zvk.log`); this is sirocco's certified backend by default,
not a floating-point heuristic. Log: `rerun_zvk.log`.

## 4. The uniform lemma and consumer check

**Lemma (grading constancy).** On id-12, for any c and any s0 != 0, pi_1(A^2\C_(s,cs^2,6s^3(1+c)))
is independent of s in C^* (constant on the punctured residue curve), via the explicit isomorphism
phi_{s/s0} of s.0. Equivalently: pi_1 is constant on every C^*-orbit of the grading restricted to
id-12, s!=0.

Applying this with bl4's base values: **pi_1=Z on the FULL punctured curves c=-2,4/3,-32,-3/4
(s in C^*), not just the 1 sampled point each.** Registry check (`docs/results-registry.md` line
105/236): the abelian consumer UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM needs "nothing
[beyond pi_1=Z]; it is the terminal step of every pi_1=Z scan." So it applies unconditionally at
every point of these 4 curves (s!=0): **every member of these 4 full residue curves is excluded**
as the complete nonproper divisor of a Keller map with mu>1 (same conclusion as bb6 s.0 for U;
here extended to the boundary curve id-12, off s=0). No new consumer requirement was found.

cB,cF (c=8/81,-12): the SAME lemma applies (orbit constancy does not use abelianness), so pi_1 is
now known constant on those two full curves too — but the group is nonabelian (bl4 s.2), so the
consumer still does not fire; this is a strictly stronger negative statement (whole curve, not one
point) but not a new exclusion.

## 5. Ids 7, 8 (not reached)

Not attempted (time budget): checkpoint, orbit lemma, and re-run consumed it. bb8-r6a-E-strata-zvk's
13-component census is unread beyond its first 20 lines; no claim whether ids 7,8 admit this grading.

## Non-claims

No claim about ids 7, 8, or any other E-stratum. No new claim about cB, cF beyond orbit-constancy
of their (nonabelian) group. No claim about s=0 beyond reproducing bl4's B_3 value as a fact about
a *different*, disjoint orbit, not transported from s!=0. No re-derivation of the 7 standard
controls (unchanged from bb6/bl2/bl3/bl4).

## Status line

STATUS: EXACT-COMPUTATION-SCOPED. Curves closed (excluded, mu>1 impossible) at full-curve
EXACT-COMPUTATION-SCOPED level: id-12, c in {-2, 4/3, -32, -3/4} (s in C^*, previously only 1 point
each). Orbit-constancy AUTHOR-PROOF (2 engines) also now covers c in {8/81,-12} and s=0, but these
remain non-exclusions (nonabelian / non-member respectively). Residual: ids 7, 8 and 6 further
genuine E-strata of bb8's 13-component census (pi_1 untouched); c=8/81,-12 nonabelian consumer gap
unchanged from bl4.

FILES: proof.md; grading.py, grading_py.log (engine 1); grading.sage, grading_sage.log (engine 2);
rerun_zvk.sage, rerun_zvk.log (step 3, independent third construction + certified-mode check).
