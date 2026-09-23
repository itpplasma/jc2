# Fresh review: U12 constancy + id-12 non-member correction (R6(a') I=2, special (4,6))

    VERDICT    INDEPENDENT-PASS-WITH-SCOPE (claim and correction both reconstructed; no bad bridge)
    SCOPE      bb6 s.1 cell, id-12 k=6s(s^2+m), (s,m) off s, m, s^2-4m, 81m-8s^2, 2s^2+m, 3m-4s^2,
               32s^2+m, 3s^2+4m, 12s^2+m: pi_1(A^2\C)=Z, so C is not the complete nonproper set of a
               plane Keller map with mu>1; the R6(a') I=2 mu=9 survivor is excluded there.
    CORRECTION id-12 with m=0 or s=0: p,q even in t, F=G^2 (G a (2,3) cuspidal cubic), not a cell member.
               The in-cell id-12 residue is c=m/s^2 in {8/81,-2,4/3,-32,-3/4,-12}, one C*-class each.
    DEPENDS    bb6 s.1 (Opus IPWS); Lemma LC (bb5 Opus IPWS, no graph node); abelian consumer (IPWS)
    ORACLES    sympy resultant/disc (o1); own numpy braid monodromy + own Artin action + GAP (o2)
    DEFECT     cosmetic only: review.md s.3 "together with the s=0 line" misdescribes U12 (s=0 is bad)
    BASE       HEAD 7343ea8f; writes only review-opus/

## 0. Frozen inputs (sha256, first 16 hex)
review.md 8668199782c21892; c1_disc_trace.sage 01103892317a0662; c2_badlocus_scan.sage 35bd0a7c01af3f1c;
c3_pi1_swap.sage 809b37c25319dc12; c4_controls.sage 3d1ad5438cb6df39; c5_exact_chain.sage 029248ad08eb5023;
c2.log 6818c18183601e36; c4.log 2adc5d8b8d717602. Own: o1_sympy_disc.py (o1.log), o2_F.py, o2_braid.py
(o2.log, *.g). Every run < 20 s.
## 1. Lemma LC and its hypotheses on U12 (reconstructed)
LC (bb5 s.1): S connected, F monic of fixed y-degree, D=disc_y F of fixed x-degree with a constant
number of distinct roots => pi_1(C^2\{F_s=0}) constant. Proof checked: Delta->S is proper with
constant fibre count, so it is a covering by Rouche. Monic in y means affine ZvK needs no genericity.
The braids are locally constant on loops avoiding Delta. Only the group is claimed.
Own derivation (o1, sympy only; the author used a Sage trace-Hankel and bl2 used Groebner): with k
substituted first, F=Res_t(p-x,q-y) has lc_y=1, deg_y 4, lc_x=1, deg_x 6, and
D = -2^20 s^4 m^8 lin quad^3 cub^2, lc_x(lin,quad,cub)=(1,1,9), deg_x D=13, lc_x D=-84934656 s^4 m^8.
This matches the author's c1 exactly. U12 (a curve complement in C^2) is connected.

## 2. Bad locus: complete and exact (own route)
For sm!=0, D_(s,m) = const * lin quad^3 cub^2 at (s,m). Its distinct roots are those of R=lin quad cub,
whose lc_x=9 is constant. So #roots=6 iff disc_x R(s,m)!=0, and deg_x D=13 iff sm!=0. I computed
disc_x R in one product discriminant (no per-factor chain, no F_p scan):
  s^14 m^21 (4m+3s^2)^2 (4s^2-3m)^2 (m+12s^2)^2 (m+32s^2)^4 (m+2s^2)^6 (8s^2-81m)^7 (s^2-4m)^9.
The zero set of s*m*disc_x R is exactly the 9 curves, so the locus is complete, with no spurious
curve. This agrees with c5 (per-factor chain), with the c2 exhaustive F_101/F_103 scans, and with bl2/bl3.
So LC's hypotheses hold at every point of U12 (no root escapes to infinity). D!=0 there, so F is
reduced and the parametrisation birational (a k:1 map gives F=G^k, D=0).

## 3. The Z sample: own engine, fresh points
o2 tracks the 4 y-roots with numpy along straight rays from a random base point plus small circles.
It turns real-order swaps into Artin letters, applies its own Artin action on F_4, and simplifies in
GAP (TzGoGo); no Sage ZvK, no sirocco. Two fresh U12 points (unused by author, bl2, bl3):
  (s,m)=(1,3), c=3:     6 critical values, exponent sums 2,2,2,3,3,1 -> <f|>, abinv [0] = Z
  (s,m)=(3,-1), c=-1/9: 6 critical values, exponent sums 2,2,2,3,1,3 -> <f|>, abinv [0] = Z
The exponent sums 1 (fold), 3,3 (A2 cusps) and 2,2,2 (three finite nodes) match lin, quad^3, cub^2. This
checks each braid independently. Oracle controls (o2.log): y^2=x^3 gives <a,b|aba=bab>, i.e. B_3;
y(y-x) gives Z^2; (y^2-1)(y-x) gives abinv Z^3 with two commutators; y^4=x^3 gives a 3-generator
nonabelian torus-knot presentation. So the oracle is not forced to Z. With LC, pi_1=Z on all of U12.
The engine is independent of the author's c3 (Sage/sirocco, y-projection) and of bl2's.

## 4. Consumer and applicability
UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (graph: IPWS) needs only an abelian complement
group of the complete nonproper set. With pi_1=Z, the degree-mu etale cover is a transitive
Z-action, so it is free. A meridian fixes a retained sheet, so mu=1. bb6 s.1 (Opus IPWS) puts every
birational cell member at some (s,m,k). On id-12, U12 therefore covers every member except the 6
residue curves. Scope: C irreducible and equal to the whole nonproper set (as in bb6).

## 5. The correction (verified exactly)
o1: at m=0 and at s=0 on id-12, p(-t)=p(t) and q(-t)=q(t) identically. So (p,q) factors through u=t^2,
the image has degree 3 in x, and F(1,0)=G^2 with G=y^2-2y-x^3+6x^2-6xy+3x, the image of
u->(u^2-2u,u^3-3u), which has a cusp at u=1. This agrees with c4 at (1,0),(2,0),(0,1),(0,-3).
Own oracle on G gives B_3, reproducing bl3's B_3 at (1,0,6) as the group of this cubic. On F at
(1,0) itself, D vanishes identically and the oracle aborts, exactly where LC's input fails.
bb6 s.1 requires birational (p,q), independent of normalisation, so c=0 and s=0 on id-12 are not
R6(a') members (c=1/4, t1=t2, is outside too). On m=cs^2, s!=0, (s,m,t)->(ls,l^2m,lt) scales (p,q)
by (l^4,l^6): each of the 6 residue curves is one C*-orbit, so one exact pi_1 decides it.

## 6. Controls (where the argument fails)
* 3D control (docs/control-normalization.md): the nonproper set is a surface in A^3. There is no
  plane ZvK, so LC and the consumer are both unavailable. The dimension-two input is plane ZvK
  plus the finite etale cover of a plane-curve complement.
* Danielewski A^2->Y: the target is not A^2. C* x C / RK pairs: the source is not A^2 (consumer).
* Fold cusp (z^3+wz,w): not etale (no Keller mate), and its (2,3) cusp complement is B_3. This is
  the same local type as the c=0 cubic G; the abelian hypothesis fails too. Briancon: no mate.
* In the family: LC's input fails at c=0 (D=0) and on the residue curves (root count drops).

## 7. Non-claims
The 6 residue curves; ids 7, 8 and other E-strata; I>=3; depth>=2; multiplicity-3 branches;
certified-interval braids (o2 is double precision; exponent-sum match plus GAP triviality at two
points; the author's and bl2's runs corroborate); geometry at infinity; unrestricted JC2.
