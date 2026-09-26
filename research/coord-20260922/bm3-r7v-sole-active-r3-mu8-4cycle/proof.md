# R7(v) sole-active, r=3, mu=8: the U=5 cusp has a non-cyclic link group, so LAT excludes the cell

- CLAIM (Theorem SA8). No noninvertible plane Keller map has a sole-active branch curve W with r=deg x|W=3
  and mu=8. (At mu=8, r=3 forces a 4-cycle meridian, so this closes the whole 4-cycle, mu=8 CB survivor,
  u in {0,1}.) Uniform: an r=3 4-cycle datum exists only at mu in {8,9}; mu=9 has the survivor list of s.6.
- STATUS: AUTHOR-PROOF (s.4, unreviewed) on EXACT-COMPUTATION-SCOPED inputs (s.2-s.3, two engines each:
  Python cellular Fox complex / GAP Reidemeister-Schreier). mu=9: OPEN, local survivor list only.
- BASE: main@cb36594a (HEAD bbb7cbb4 at write; no dependency file changed). Writes only this directory.
- CELL: FA/08 R7(v) = FA/20 s.3 R7(v), audit hole H3; first gap of bm2 SA7 (r=3, mu=8, 4-cycle, u<=1).
- MECHANISM: budget (B) forces one cusp with active support U=5; the T(2,n) relation forces its local
  group to be S_5 with n=5 mod 10; that 5-sheeted link has H_1=(Z/2)^2 for every such n; LAT/MLAT need
  every discriminant group on Z to embed in Q/Z, hence be cyclic. Contradiction. No Hurwitz input needed.
- DEPENDS-ON: bm2 SA7 s.2 (MG, (Z), (a)-(d), (D), CB; Opus IPWS); [SAT] C_20260923_SATURATED_MULTI_ACTIVE_
  WEIGHTED_CORE (IPWS); LAT (bl3, Opus IPWS) for u=0 and MLAT C_20260923_COMPONENTWISE_MULTIPLE_MISSING_LAT
  (Luna IPWS) for u=1; Theorem A (IPWS: disjoint missing curves, QHS links).
- CONTROLS: s.7 (each with the failing line). Plane enters only at (B) (chi(U)=1+u) and at LAT (s.4 step 4).
- FIRST GAP: mu=9, 4-cycle, u=0, cusp pair of types (6a,6a) or (6a,6b) with coprime link orders (s.6);
  then r=3 at mu>=10 (5-cycle and larger), then r>=4.

## 1. Setting and reduction (only reviewed inputs)

F Keller, noninvertible, degree mu; pi:Y->A^2 the finite normalizer; W the sole active branch curve with
normalization A^1; x a coordinate with deg x|W=3; sigma a generic meridian (s=|supp|, c cycles); u the
number of index-one missing primes; Z the ramified missing prime over W. MG: s<=mu/2 and 3(s-c)>=mu-1.
At mu=8: s<=4 and s-c>=7/3, so s=4, c=1: sigma is a 4-cycle, e=4, f=1. CB: 8<=12-2-1-u, so u<=1.
By bm2 s.2 (a)-(d), x|W^nu has two critical places t_+-, each a unibranch (2,n_+-) cusp w_+- (n odd>=3),
transverse to the pencil (x-order 2 = multiplicity), with local meridians (a,b) in a nearby line, both
conjugate to sigma, satisfying the T(2,n) relation R_n: (ab)^k a = b(ab)^k, n=2k+1. R_n makes a,b conjugate
in <a,b>, so <a,b> is transitive on U=|supp a u supp b| sheets and fixes the rest. (D): U>=mu-s+c=5.
[SAT] (B): sum_y Delta_y = mu-1-u-e = 3-u, with Delta_y>=0 everywhere and Delta_(w+-)=U_+- - 4 >= 1.
Hence Delta_+ + Delta_- <= 3, so **min(U_+,U_-)=5**: one cusp, say w_+, has active support exactly 5.
(With equality elsewhere one even gets (U_+,U_-) in {(5,6),(6,5)} for u=0 and (5,5) for u=1, since a
2-branch point of W has two smooth branches and Delta=s1+s2-8=0; not needed.)

## 2. Stage (a): T(2,n) census of 4-cycle pairs (pairs_py.log, oracle2.log agree exactly)

a=(0123) fixed; b over all 420 4-cycles of S_8; residues n mod 2 ord(ab) with R_n (k>=1).

| U | #b | #b with some R_n | ord(ab) | n | <a,b> on U points |
|---|---|---|---|---|---|
| 5 | 96 | 16 | 5 | n = 5 mod 10 | S_5 (order 120), natural action |
| 6 | 216 | 24 | 3 | n = 3 mod 6 | order 24 (S_4 on 6 points) = type 6a |
| 6 | 216 | 48 | 5 | n = 5 mod 10 | order 120 (S_5 on 6 points) = type 6b |

R_n kills 80 of 96 (U=5) and 144 of 216 (U=6). No U=5 pair satisfies R_n for n not 5 mod 10.

## 3. Lemma L5 (link of the U=5 cusp). EXACT-COMPUTATION-SCOPED, all n

Let M_n be the 5-fold branched cover of S^3 along T(2,n), n=5 mod 10, given by any of the 16 pairs.
Then H_1(M_n) is finite and H_1(M_n) (x) F_2 = F_2^2; in particular H_1(M_n) is NOT cyclic.
Engines: links_py.py (Fox chain complex of <a,b|R_n> lifted to the permutation cover, plus one meridian
disc per cycle of a; coker d_2' = H_1 + Z^(U-1)) gives H_1=(Z/2)^2 for n=5,15,25,35,45, every pair;
oracle2.g (GAP: K = preimage of a point stabiliser, kill the meridian powers, AbelianInvariants) gives
[2,2] for n=5,15,25,35, every pair. The two engines share no code.
All n (alln.py/.log): write k=2+5m (n=5+10m). rho(ab) has order 5, and the Fox derivative of (ab)^k is
(1+v+...+v^(k-1))d(ab), so the lifted matrix D_n = D_5 + m E exactly (checked: D_25-D_15 = D_15-D_5).
So D_n mod p depends only on m mod p. For all 16 pairs, rank_F3 D_n = 6 = U+1 (the maximum) at m=0,1,2,
hence rank_Q D_n = 6 and H_1 is finite for every m; and rank_F2 D_n = 4 at m=0,1, so
dim H_1 (x) F_2 = U+1-rank_F2 = 2 for every m. H_1 of a cover is the abelianised finite-index subgroup,
so any presentation of the T(2,n) group computes it; R_n is the local ZvK presentation. QED.

## 4. Theorem SA8. AUTHOR-PROOF

Suppose the datum exists. By s.1 the cusp w_+ has active support U_+=5, and by s.2 its local pair
generates S_5 on those 5 sheets with n_+ = 5 mod 10. (1) The Y-points over w_+ are the orbits of the local
group: one 5-sheeted orbit z_+ and three singleton (etale) sheets. (2) z_+ is not etale, so z_+ lies on Z
([SAT]: every non-etale point lies on one omitted ramified prime). (3) The link of (Y,z_+) is the branched
cover M_(n_+) of the link S^3 of w_+ along the cusp knot T(2,n_+); by L5, H_1 is finite (as Theorem A also
requires) and non-cyclic, so z_+ is singular and A(z_+) = coker(resolution matrix) = H_1(M_(n_+)) is
non-cyclic. (4) Y is normal affine, contains X=A^2 densely, and Y\X = Z (u=0) or Z u Z' with Z' the
companion, disjoint from Z by Theorem A (u=1). LAT (u=0) resp. MLAT (u=1) embed the sum of A(z) over
singular z on Z into Q/Z; finite subgroups of Q/Z are cyclic. Contradiction with (3). QED.
Remark. Only one cusp is used; w_- (U=5 or 6) and the collision points are irrelevant.

## 5. Stage (b) and built-in filters (supplementary; the theorem does not use them)

hurwitz_b.py / hurwitz_check.py (Python) with f1_groups.g (GAP): transitive triples (g1=(0123),g2,g3) of
4-cycles: 44928 of 176400 (both engines agree); 470 classes up to S_8 conjugation; 8 braid orbits.

| orbit | classes | product (infinity) | adjacent cusp/collision pairs | G | F1 |
|---|---|---|---|---|---|
| 1 | 40 | 8-cycle (g=1) | cusp5, cusp6a, disjoint | S_8 | pass |
| 2 | 192 | 8-cycle | cusp6a, cusp6b, disjoint | S_8 | pass |
| 3,4 | 60, 18 | 5+2+1, 6+1+1 | cusp6b, disjoint | S_8 | pass |
| 5,6 | 54, 60 | 3+3+2, 4+3+1 | cusp6a (and 6b in 6), disjoint | S_8 | pass |
| 7 | 42 | 4+2+2 | disjoint only | S_8 | pass |
| 8 | 4 | 8-cycle | cusp6a, disjoint | order 192, imprimitive | pass |

Kills per filter. R_n (stage a): 80/96 and 144/216 pairs. Budget (B)+(D) (needs a cusp5 pair in the
orbit; for u=1 two, for u=0 cusp5+cusp6): kills orbits 2-8 (430 classes), leaves orbit 1 (40 classes).
Infinity (sigma1 sigma2 periods 8, 24 on orbit 1; the infinity braid is (s1 s2)^d with 3 not | d after a
triangular target change): kills nothing, forces 8 | d. F1 (non-nilpotent, NC(Stab)=G): 0 kills.
F2/HS (s=4<=mu/2): 0. AF (G not in A_8 > AGL_3(2); 8 is not an odd prime power): 0.
F3 (collapsed fibre / one-fibre core): kills case (i) of bm2 s.2(c) at class level, 0 tuple kills.
**Checkpoint list:** orbit 1 (40 classes, product 8-cycle, G=S_8) is the unique survivor of (a)+(b)+
F1-F3+CB, for both u=0 and u=1. LAT kills all of it (s.4). No counterexample seed remains at mu=8.
The Hurwitz census is one engine for the orbit split (GAP checks the raw count, groups and F1 only); it is
not load-bearing.

## 6. The uniform r=3, 4-cycle statement and the mu=9 survivor list

4-cycle, r=3: MG gives 8<=mu<=10 and CB gives mu<=9-u. So only mu=8 (closed, SA8) and mu=9 with u=0.
At mu=9: (D) gives U>=6, (B) gives Delta_+ + Delta_- <= 4, so U_+ = U_- = 6 exactly, types 6a/6b only.
Links (two engines, n<=45 resp. 35): 6a: H_1 = Z/(n/3) (n=3 gives 0); 6b: H_1 = Z/(3n/5).
All n for 6b mod 3 (alln6b.py: D_n affine in m, rank_F3 < 7 at m=0,1,2): 3 divides |H_1| or H_1 is
infinite, for every n=5 mod 10. Hence LAT excludes (6b,6b) at every n (two orders divisible by 3 on Z,
or a non-QHS link against Theorem A). **mu=9 survivors (OPEN):** (6a,6a) and (6a,6b) with coprime link
orders on Z (on the observed formulas: gcd(n_+/3, n_-/3)=1, resp. gcd(n_a/3, 3n_b/5)=1, e.g. n_a=3).
Next test: the Hurwitz/infinity census in S_9 plus the collision (Theorem IB) and delta-count
2d = n_+ + n_- + 2 sum m_y, 3 not | d. The 6a formula is observed, not proved for all n.

## 7. Controls (the line where each fails)

- Punctured-plane C* x C pairs: chi(source)=0, so chi(U)=1+u and budget (B) fail: s.1 line "[SAT] (B)".
- Danielewski etale maps A^2 -> Y_(l+1) (danielewski-general review-luna): etale, no branch curve and no
  pencil of lines in a plane target; hypotheses fail at s.1 line 1 (no W, no (Z)).
- Fold cusp W=(z^3+wz,w): mu=3, transposition meridian; fails MG/s.1 "s=4" (a 4-cycle needs mu>=8). Its
  S_3 germ over T(2,3) has link S^3 (smooth), as LAT requires.
- Briancon: no Keller mate, no rho; hypothesis fails at s.1 line 1.
- 3D control (docs/control-normalization.md; control3d.py): Jacobian -2 replayed; branch locus is the
  surface 27a^2c^2-18abc+16a+b^3c-b^2=0 with transposition meridian, mu=3, smooth normalizer. No curve W, no
  3-strand pencil fibre, no 3-manifold cusp link and no boundary lattice: fails at s.1 "(Z)" and s.4 (4).
- RK maps: source not A^2 (Omega != C^2); Theorem A/[SAT] fail at (B) and LAT's unimodular A^2 boundary
  lattice fails at s.4 (4).
- Abstract rho: orbit 1 of s.5 passes every permutation filter, as expected. It dies only at s.4 (4),
  which uses the actual plane source. The U=5 germ itself exists as an abstract normal germ (finite
  branched cover of a ball); only the global LAT embedding excludes it.

## 8. Files and non-claims

pairs_py.py/.log, links_py.py/.log (engine 1); oracle2.g/.log (engine 2); alln.py/.log (all-n, U=5);
alln6b.py/.log (all-n mod 3, 6b); hurwitz_b.py/.log, hurwitz_check.py/.log, hurwitz_reps.g, f1_groups.g/.log;
control3d.py/.log. Every run under timeout 120. No closure of mu=9, of r=3 at mu>=10, or of r>=4; no JC2
claim. SA8 needs a fresh review; checkpoints: s.1 min(U)=5 from (B)+(D), L5 periodicity, s.4 step (3).

CLAIM: no sole-active r=3 datum at mu=8 (all u); mu=9 reduced to (6a,6a)/(6a,6b) coprime-link cusps.
STATUS: AUTHOR-PROOF on EXACT-COMPUTATION-SCOPED two-engine inputs; mu=9 OPEN.
BASE: main@cb36594a. CELL: R7(v) sole-active (H3), r=3, mu=8, 4-cycle, u<=1.
MECHANISM: (B)+(D) force a U=5 cusp; R_n forces S_5, n=5 mod 10; H_1(link)=(Z/2)^2 non-cyclic; LAT/MLAT.
DEPENDS-ON: bm2 SA7 s.2 (Opus IPWS), [SAT] (IPWS), LAT (Opus IPWS), MLAT (Luna IPWS), Theorem A (IPWS).
CONTROLS: s.7; plane source used at (B) and LAT only; abstract rho (orbit 1) survives without them.
FIRST GAP: mu=9, u=0, cusp types (6a,6a)/(6a,6b) with coprime link orders.
NON-CLAIMS: no mu>=9 exclusion, no Hurwitz-level proof, 6a H_1 formula only for n<=45.
