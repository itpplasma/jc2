# Fresh independent review: nodal III* (Theorem N3, Lemma N, Prop S), bl2-r7

| Card | |
|---|---|
| VERDICT | **INDEPENDENT-PASS-WITH-SCOPE** for Theorem N3 on U5 u U7, Lemma N, and Prop S. No bad bridge found. |
| SCOPE | Plane Keller map, mu>=2, any excess and any Y, whose ramified part is exactly C1 u C2 in the bb6 III* normal form with al=1, c=1, e2=0, c1=1+3b/2, and (b,e0) in U5 u U7 (or an affine image of such a pair). Delta, the mixed cusp/node line b=-2/3, and k>=3 components are not covered. |
| DECISIVE | (i) pi_1(C^2-C1uC2)=Z^2 is abelian, so the two branch meridians g0,g1 at the self-node n1 of C1 are equal. (ii) (*) at n1 via [TA] gives supp rho(g0) n supp rho(g1) = empty, so rho(g0)=1 and C1 is unramified. This contradicts the hypothesis. |
| ORACLE | Sage zariski_vankampen, whose braid monodromy is path-certified by sirocco (not the author's float trackers): Z^2 at the U7 points (1/3,2/5), (3,7/2), (-3/2,1/5) and the U5 points (2,0), (-5/3,0). Negative controls: y^2=x^3 gives B_3 (nonabelian) and C1 alone gives Z. |
| DELTA | Recomputed with sympy (disc of x(x+1)(x-b)(x-b+c1)Res_y). The radical equals e0*Delta exactly, the Res_y leading coefficient is -4e0^2 (degree 3), and the U5 list was derived again by hand. |
| PROP S | Rederived by hand from the parametrisations (s.4). It agrees with symm.log. It is motivation only: N3 does not use it. |
| DEPENDS | [TA] Theorem A (IPWS), with (*) at a transverse self-node, as accepted in the Opus IPWS review of Thm L (its l.30). [S6] (IPWS). bb6 normal form (IPWS). Classical affine ZvK and parameter constancy. |
| INDEPENDENT ROUTE | Abelian pi_1 gives an abelian transitive monodromy group, hence a Galois extension. Campbell's theorem (Galois Keller maps are invertible, classical and not re-audited here) then gives mu=1. This is the same conclusion without Lemma N. |
| CONTROLS | The cuspidal (L)/(V) cases have a cusp group containing B_3 (oracle: y^2=x^3 gives B_3), so step (i) fails there, as it must. C*xC and RK lack [TA]. The 3D control has no plane complement. |
| BASE | 0e45682c; inputs are proof.md sha 99ae35a49249, upbm.py a0f8848b4ce6, disc.sage 0b1a6036523e. The reviewer wrote only review-opus/. |

## 1. Normal form and applicability
bb6 s.1 (IPWS) sends the shared end to [0:1:0], puts C1=(t^2,t^3+al t) and C2=(s^2+b, c s^3+e2 s^2+c1 s+e0), and defines III* by
c=1, e2=0, 2al+3b=2c1. Take a nodal III* pair, meaning at least one member is nodal. Relabel so that C1 is nodal (III* is symmetric
because it is defined by contact 6 at q), then scale by (x,y)->(l^2x,l^3y) to reach al=1. So (b,e0) in C^2 parametrises all
such pairs, and C2 is cuspidal exactly on b=-2/3, which Delta excludes. The node n1=(-1,0) of C1 has tangent cone y^2=-(x+1)^2, so it is
transverse. It lies off C2 on U7 (the factor b^3+b^2+4e0^2 is in Delta) and on U5 (x*=-1 iff b in {0,-1}), so n1 is a transverse node of C1 u C2.
Extra unramified components of W do not matter. By [S6], rho factors through pi_1(C^2-C1uC2), and the local argument for (*) at n1
is the one the Thm L review (l.28-30) already accepted with extra K'.

## 2. Lemma N (reconstructed)
Every Xbar-point over n1 is either an X-point, where the local orbit is trivial, or a point of one unibranch Z-germ ([TA]) lying over
one branch. Over the other branch Xbar=X is etale, so that branch's meridian fixes the orbit. Hence the supports of rho(g0) and
rho(g1) are disjoint. If g0=g1 then rho(g0)=1. The meridians of the irreducible C1 are all conjugate, so C1 is unramified. VALID. In an
abelian pi_1 the conjugate g0 and g1 are equal regardless of the path. The same argument at n2 kills C2, but that step is not needed.

## 3. Constancy on U5 and U7 (reconstructed)
Both factors are monic in y, so affine ZvK holds for the x-projection with no genericity assumption.
Disc_y(f1f2) = Disc(f1)Disc(f2)Res^2 = 16 x(x+1)^2 (x-b)(x-b+c1)^2 Res^2, where Res=(p-q+e0^2)^2-4e0^2 p and p-q=b(3b+4)/4 x + b d^2,
with d=1+b/2. For e0!=0, Res is a cubic with leading coefficient -4e0^2. Each of its roots carries exactly one intersection point,
because y is linear in x on C1 n C2. My sympy radical of the discriminant of the bad polynomial equals e0*Delta, factor for factor,
so on U7 the 7 bad points are distinct and none escapes to infinity. On e0=0, Res=l(x)^2 with x*=-(2+b)^2/(3b+4). By hand, the collisions
are exactly at b in {0,-2/3,-1,-2,-4/3}, with degree drop at b=0 and b=-4/3, and each root carries the tau pair of two transverse points.
Along any path in U7 (or U5) the bad set moves by an isotopy, and the braid of every transported loop varies continuously in
B_4, so it is constant. The ZvK presentation, and hence pi_1, is therefore constant. Both sets are connected: a hypersurface complement in
C x C*, and C minus five points. The step is VALID. Local equisingularity of the bad fibres is not even needed, because only loops
avoiding B enter.

## 4. Prop S (hand rederivation)
An affine A fixes [0:1:0], so A=(ax+p, dx+gy+q). A(C1)=C1 forces A(C1(t))=C1(lt), which gives p=d=q=0, a=l^2 and g=l^3=l, so A is id or tau.
tau preserves C2 iff e0=0. For a swap, A(C1(t))=C2(lt) gives p=b, q=e0, d=0, l^2=c1, and the return condition gives c1^2=1, b(c1+1)=0 and e0(g+1)=0.
So either b=0 (c1=1, sigma=(x,e0-y)) or b=-4/3 (c1=-1, g=+-i, e0=0). This matches symm.log. It is correct but not load-bearing.

## 5. Computations and non-issues
- zvk_sage.sage -> zvk_samples.log: five off-Delta points, all <x0,x1|[x0,x1]>. zvk_neg.log shows B_3 for the cusp, which
  proves the oracle can return a nonabelian group. zvk_delta_points.log: on Delta, (-5,5) (C2 through n1) and (-16/3,4)
  (mutual tangency) also give Z^2. These are single-point observations and NOT claimed. The cuspidal b=-2/3 points timed out at 110 s.
- The author's section 2 (the deck derivation a0=a1 at e0=0) and Prop S are not needed once pi_1 is abelian. The float braid words are
  now backed by a second, path-certified engine at both of the author's samples and at three more points.
- Cosmetic: disc.sage crashes after printing Delta (it calls factor(1) on the e0=0 line), and upgrp.g has a GAP unbound-variable
  warning. Neither affects the logged results.
- Status recommendation: Theorem N3 on U5 u U7 is IPWS. The pi_1 samples are EXACT-COMPUTATION-SCOPED (two engines).
  Delta components are OPEN.
- Next attack: the author proposes probes on each Delta component. The two single points above suggest that some "genuine
  degeneration" components still have pi_1=Z^2, which is cheap to extend by the same constancy argument per component.
