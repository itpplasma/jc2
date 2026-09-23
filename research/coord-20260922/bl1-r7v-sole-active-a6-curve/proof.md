# R7(v) sole-active, r=3, mu=6 (A_6 datum): Euler/braid pinning and the d=5 stratum

- CLAIM (Theorem PIN). Let F be a plane Keller map in the bb7 SA3 datum: sole ramified curve W,
  W^nu=A^1, r=deg x|W=3 minimal, mu=6, sigma one 3-cycle, m_W=w_W=3, u companion curves. Then
  (P0) the generic fibre of P=x.F is P^1 minus 5 points (genus 0) and rho(g1g2g3) has 2 cycles;
  (P1) E := sum over branch places of (|O_beta|-3) = 2-u;
  (P2) x|W^nu has two simple critical places; each is a unibranch A_2m cusp of W with 2m+1 = 0 mod 3,
       local image A_4 on 4 points; u=0; W has no smooth vertical tangency; every other singular
       point is a two-branch A_(2k-1) with both branches transverse to {x=c} and disjoint local 3-cycles;
  (P3) after a triangular automorphism 3 does not divide d=deg y|W, rho(g1g2g3) is a 5-cycle, and 5 | d.
  Corollary: d=4 and every d not divisible by 5 are excluded. For d=5, the A_4-cusp stratum is excluded
  by (P1)-(P2), although it carries an explicit A_6 representation passing every group filter.
- STATUS: AUTHOR-PROOF, unreviewed, for (P0)-(P3). Finite 3-cycle facts: EXACT-COMPUTATION-SCOPED, with
  two engines (GAP + pure Python). The d=5 generic and tacnode strata are EXACT-COMPUTATION-SCOPED on a
  single ZvK engine (Sage/sirocco). (P0)'s reducible-fibre remark is QUOTED-CHECKED (Friedland C5.2).
- BASE: dd735ccc (clean main). This agent wrote only this directory (see NON-CLAIMS on the directory name).
- CELL: FA/08 R7(v) = FA/15 s.3 R7(v), audit hole H3, FA/15 s.5 attack 5 (curve-level lemma for tight HS).
- MECHANISM: fibrewise Riemann-Hurwitz for Y -> A^2 restricted to the pencil {x=c}, plus orbit counting at
  each special point (normal Y: points = local orbits). This gives chi(Y)=4-E=2+u. Local 3-strand braid
  types are then tested against 3-cycle pairs in S_6, and the braid at infinity is (s1 s2)^d.
- DEPENDS-ON: [SA3] bb7 Cor. SA3 + Lemma MG (Opus IPWS, F2 s.1 / Thm 3 scope): the pinned datum, tight
  collisions (r_W(v)=2, no X-point over v), w_W=m_W. [TA] Theorem A (IPWS): missing curves are disjoint,
  with bijective normalization A^1. [T3] Thm 3 / IB (IPWS scope): W has a multibranch point. [ZN]
  Zariski-Nagata purity (standard). [ZvK] affine ZvK generation by fibre meridians (MG Step 1, IPWS).
  [FR] Friedland 1999 C5.2 (QC, docs/literature-statements.yaml FRIEDLAND99-C52), for the remark only.
- CONTROLS (first failing line):
  fold cusp (z^3+wz,w): s.1 Step 2, line (F): X-points over W are ramified (JF vanishes), so non-Z
    orbits are not fixed points; also mu=3, r=2 fails [SA3].
  C x C* pairs: s.1 Step 2, line (chi): chi(X)=0, and Theorem A fails, so chi(Y)=2+u is false.
  Danielewski A^2 -> Y_(l+1) (review-luna): target not A^2, so there is no pencil {x=c} of lines; Step 1 fails.
  3D control (docs/control-normalization.md): branch locus is a surface, with no 3-strand plane braid
    monodromy; s.2 and s.3 fail (Step 1's RH needs a plane curve W meeting lines in r points).
  Briancon: no mate, hence no rho. RK maps: source not C^2, so Theorem A fails at line (chi).
- FIRST GAP: 5 | d, d>=10, 3 not dividing d (smallest d=10): W=(t^3-3t,q(t)) with q' divisible by t^2-1,
  two A_2 (or A_8, ...) cusps at t=+-1, other singularities two-branch transverse, rho(g1g2g3) a 5-cycle.
- NON-CLAIMS: no R7(v) closure; no d>=10 result; the d=5 generic/tacnode verdicts are single-engine
  ZvK. The task text named two directories (bl1-... in the harness line, bb8-... in the body). This agent
  used the harness's "Assigned directory" bl1-r7v-sole-active-a6-curve.

## 1. Euler budget along the pencil {x=c} (proves P0, P1)

Notation. pi: Y -> A^2 finite of degree 6, Y normal, X=C^2 inside Y, Z the e=3 missing curve over W.
[SA3] gives f=1 and no unramified missing prime over W. Companions Z'_1..Z'_u (e=1) lie over other curves.
[ZN] makes pi etale off W. For w in W, the points of Y over w are the orbits of the local group
G_w=pi_1(B_w minus W) (Y is normal, so each preimage germ is unibranch).
Step 1 (generic fibre). A generic c gives L={x=c}, meeting W in 3 smooth points transversally. Each
local group is <3-cycle>, with 4 orbits. Y_c=pi^-1(L) is smooth and connected ([ZvK] surjectivity).
RH on its completion over P^1: chi = 6*2 - 3*2 - (6-c_inf) = c_inf, where c_inf = #cycles of rho(g1g2g3).
Since chi = 2-2g, c_inf=2 and g=0. So Y_c = C*, and P^-1(c) = X_c = Y_c minus 3 Z-points = P^1 minus 5 points.
(General form: 2-2g = mu + c_inf - r(s-c). This is MG Step 2 with its equality case.)
[FR] then says P has a reducible fibre (else genus >= 2).
Step 2 (orbits). Over w, the non-Z orbits are fixed points (F). X-points are etale. A companion point
is unramified in codim 1, hence etale by [ZN]. The Z-orbits correspond to Z-points, hence ([TA]) to
branches beta of W at w. Each O_beta contains the support of a beta-meridian, so |O_beta| >= 3.
Hence n_w = r_W(w) + 6 - sum_beta |O_beta|.
For any c, chi(Y_c) = 6 + sum_w (n_w - 6) = sum_beta (2k(beta) + 1 - |O_beta|), with k(beta) the x-order.
A generic branch gives 0. The fibration is locally trivial off the special c, with fibre chi 0. RH for
x(t) gives sum_beta (k(beta)-1) = 2. So chi(Y) = 4 - E. Also (chi): chi(Y) = chi(X) + chi(Z) + u = 2 + u
([TA]: disjoint curves, each homeomorphic to C). Therefore E = 2 - u. This matches bb7's budget 2,
derived here independently. The same count along {y=c} returns chi(Y) = (6-2d) + 2(d-1) - E = 4-E
(sanity check: the count is independent of the projection).

## 2. Local braid types and their 3-cycle solutions (proves P2)

Local meridians at a special fibre are adjacent entries of a triple T' Hurwitz-equivalent to
T=(rho g1, rho g2, rho g3). T' generates the same transitive group and has the same product.
Two 3-cycles never act transitively on 6 points.
(a) Smooth vertical tangency (sigma): G_w = Z, so T' has adjacent equal entries, and T' is generated
    by two 3-cycles. Impossible.
(b) Collision (tight, [SA3]): every orbit is a Z-orbit, and each has size 3 (sizes >= 3, sum 6). The local
    meridians of branch beta act as one 3-cycle tau_beta on O_beta (A_3 on O_beta; the other branch acts
    trivially there). If a branch has k(beta)=2, then T' = {tau_1, tau_1, tau_2}. Impossible. So every
    collision is A_(2k-1) between smooth transverse branches, with (tau_1, tau_2) disjoint (sigma^(2k)
    holds automatically).
(c) Case x = t^3 (a single totally ramified place): all 3 strands meet at a unibranch point, so G_w is
    transitive. Then there is one orbit of size 6, E >= 3 > 2. Impossible. Hence x = t^3 - 3t after
    normalization, with two places of x-order 2.
(d) By (a) and (b), each such place is a unibranch singular branch of multiplicity 2 (A_2m), with local braid
    sigma^(2m+1). The local group <a,b> has one moving orbit O = supp a u supp b. If |O|=3, the third
    meridian c must be disjoint from O. So |O| >= 4, and two cusps give E >= 2. Hence u=0, |O|=4 at
    both cusps, and |O_beta|=3 elsewhere. Exact check (local.g, oracle.py): a pair of 3-cycles with
    sigma^n-relation and |supp u supp| = 4 exists for odd n iff 3 | n (sigma-periods of such pairs are 3 or 4).
    It generates A_4. The sigma^5 (A_4-cusp) pairs have support 3 or 5; support 5 has excess 2.
(e) Cusps at t=+-1 mean y'(t) = 0 there: x'(t) | q'(t) (P4).

## 3. Infinity (proves P3)

Put y -> y - c x^k until 3 does not divide d. The case d<3 contradicts MG for the coordinate y, and d=3
reduces again. The single place at infinity has Puiseux pair (3,d), so the braid at |x|=R is (s1 s2)^d
up to conjugation, and T is fixed by it (a consequence of the finite ZvK relations). Exact (hurwitz.g,
oracle.py) over all 23040 transitive triples of 3-cycles:

| product type | triples | adjacent disjoint | adjacent A_2-cusp (supp 4) | (s1 s2)^d fixes some triple iff |
|---|---|---|---|---|
| (1,5) | 7200 (144 Hurwitz orbits x 50) | 2880 | 4320 | 5 divides d |
| (2,4) | 11520 (180 x 64) | 2880 | **0** | 4 divides d |
| (3,3) | 4320 (40 x 108) | **0** | 1440 | 9 divides d |

No triple has adjacent equal entries. A cusp (P2(d)) and a collision ([T3]) both exist, and 3 does not
divide d. So only (1,5) survives, and it forces 5 | d. QED (P0)-(P3).

## 4. The d=5 stratum, and an explicit group-level survivor killed only by the budget

By (P4) and triangular moves, d=5 is the family W_b=(t^3-3t, t^5+b t^4-2b t^2-5t), with b ~ -b.
The double-point polynomial in e1=s+t (with st=e1^2-3) is -(e1-2)(e1+2)(e1^2+b e1+1) (d5nodes.py).
d5cusp.py shows that the cusp at t=1 (resp. t=-1) is A_2 iff b != -5/2 (resp. b != 5/2).
The strata, whose union is all b (delta=4 each time):
- generic (A_2, A_2, 2 nodes): b in {0,1,3,1/2,-5/7} give pi_1 = Z. No rep (ECS, single engine;
  equisingular constancy is assumed for the rest of the stratum).
- tacnode, b=+-2 (A_2, A_2, A_3): pi_1 nonabelian, with 0 transitive 3-cycle reps (ECS, Sage + Python brute force).
- A_4-cusp, b=+-5/2 (A_4, A_2, node): excluded by (P2). The sigma^5 pair needs support 5, excess 2, and
  the A_2 cusp adds >= 1, so E >= 3 > 2.
**Explicit no-go model.** For b=5/2, the ZvK group has exactly one S_6-class of reps g_i -> 3-cycles
(720 reps, image A_6 of order 360, product g1g2g3 a 5-cycle, as s.3 predicts for d=5). Two independent
searches over the same Sage relators agree: Python brute force and a GAP replay. Example (0-based images):
g1=(0 1 2), g2=(0 3 4), g3=(0 5 1) [Sage tuples ((1,2,0,3,4,5),(3,1,2,4,0,5),(5,0,2,3,4,1)).]
This (W, rho) satisfies transitivity, image A_6, 3-cycle meridians, MG, and the (1,5)/5|d infinity
test. Only the Euler budget chi(Y)=4-E>=2 kills it. **This retires the implication "group filters +
(*) + MG + infinity => R7(v) r=3 closed". The fibre Euler budget of s.1 is indispensable.** The local
check of (*) at its node was not run (it is irrelevant to the exclusion).

## 5. Logged checks (all under timeout 120; files in this directory)

| file | engine | result | oracle |
|---|---|---|---|
| hurwitz.g, hurwitz2.g | GAP | 23040 transitive triples, 364 Hurwitz orbits; s.3 table | oracle.py |
| oracle.py | pure Python (no GAP, no presentation) | same counts, same d-periods; support-4 sigma-periods {3,4} | hurwitz*.g, local.g |
| local.g | GAP | sigma^n pair table n<=15 (s.2(d)) | oracle.py periods |
| census.sage | Sage/sirocco ZvK, unsimplified (3 fibre meridians) + Python rep search | d=4 W=(t^3-3t,t^4-2t^2): nonabelian, 0 reps; d=5 s.4; d=8 (3 random): pi_1=Z | theory (d=4, 8 excluded by s.3) |
| d5nodes.py, d5cusp.py | sympy | d=5 stratification | delta count = 4 |
| survivor.sage, replay.g, survivor_rels_*.g | Sage + GAP | 720 reps at b=+-5/2, image order 360 | two engines on the rep search |
A d=10 sample (gen.py seed 7) produced no ZvK result within 120 s. Nothing is claimed for d=10.

## 6. What this retires, and the next step

- Retires, inside R7(v) r=3 mu=6: the case x=t^3; smooth vertical tangencies; non-transverse
  collisions; companions (u=0); rho(g1g2g3) of type (2,4) or (3,3); every d not divisible by 5. With the
  ECS strata, it also retires d=5.
- No-go (s.4): no argument using only pi_1-level filters closes the cell. The Euler budget along the
  pencil is needed.
- Plane-specific input: [TA] (chi(Y)=2+u), (F) at X-points, and a 3-strand pencil with W^nu=A^1.
- Next decisive test: d=10, W=(t^3-3t,q), q'=(t^2-1)h, deg h=7 (4 parameters after moves). Enumerate the
  equisingular strata with two A_2 cusps and 8 delta of transverse two-branch collisions. Test the
  Hurwitz stabiliser of each (1,5) orbit (index 50 in B_3) against two sigma^3-conjugates, the
  collision braids, and product (s1 s2)^10. Faster than sirocco is to compute the braid monodromy and
  check fixed triples in hurwitz.g. A uniform exclusion of (1,5) would close r=3 mu=6.
  Also worth trying: the genus-0 P-fibre (P0) with 5 punctures, plus Kaliman's disjoint reducible-fibre
  components, as a non-braid route.
