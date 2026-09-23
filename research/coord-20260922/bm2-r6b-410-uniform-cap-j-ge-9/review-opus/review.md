# Fresh review: uniform cap lemma, special (4,10), I=1, levels j>=9

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE (Theorem U and Lemma G as stated; no bad bridge found).
- OBJECT: `../proof.md` sha256 prefix 6e98be33758fd747, base HEAD 9a1d5c93 (untracked packet). Reviewer: Claude Opus, not the author.
- SCOPE: actual plane Keller map, complete irreducible A1-normalized nonproper D, degrees (4,10), I=1, odd literal level j>=9. No finite multibranch point: node-free. Otherwise e=5,6 is impossible, so the sector is empty. With the reviewed j=1,3,5,7 closures, every (4,10), I=1 level is closed.
- NEW, REVIEWED HERE: Lemma G (G=gcd(e,13-j)<=2 is impossible for every sign and parity of A) and the level range (e>=5 needs j in {9,11,13,15}). j=13 relies on the reviewed Luna packet r6-j13-zero-b-low.
- NOT COVERED: I>=2, reducible D, other degree types, and JC2. The section 5 remark that slope (3) also kills an abstract j=5, e=8 cell is outside the theorem. It is harmless, and its algebra checks.
- The j=15 example is EXACT-COMPUTATION-SCOPED; I reproduced it on PARI. The Abhyankar-Moh exclusion of j=17,19 is quoted and not used.
- COMPUTATION: reviewer oracle `oracle_r.py` gives 0 survivors in all 12 target cells and reproduces the controls. The author's oracles rerun byte-identically.
- CONTROLS: the positive control j=1, e=9 keeps the 2 reviewed records. The 3D control fails at the S3 homology used in (1) and (2).
- FIRST GAP: none inside scope.

## 1. Level range (s.0), reconstructed
- Repair R1 (bb3 review-opus s.3(iii)) gives G(p,q) in C[p,q] of t-degree 20-j. So j<=19 and the degree semigroup contains <4,10,20-j>.
- C[t] is the normalization of the affine image, so the finite delta is dim C[t]/C[p,q] = #gaps(deg C[p,q]), which is at most #gaps<4,10,20-j>. My independent count: 9,8,7,6,3,0 for j=9..19. This matches.
- Delta is at least e. The reviewed entrance (01-source-extension, lines 77-92) gives an isolated unibranch cusp (2,2e-1) with delta e-1, plus a distinct multibranch point with delta at least 1. Cusps incident to another branch were excluded there. The same step is used in the reviewed j=3 extension (s.2).
- Hence e>=5 forces j<=15. At j=17 and j=19, e<=3 falls under the reviewed all-level e<=4 exclusion (a2 in 1..19).

## 2. Cap constants and equations (s.1-2)
- Bridge B (0.2) with m=2 and (r,s)=(2,5) gives B = a-20+14-1 = a-7 = 13-j and c_inf = a+7.
- The sign is retained (bridge B, line 211). The missing cap has distance |A| (3.3). Bridge B needs a>0 and gcd(2,beta)=1, where beta=10-j is odd. Negative beta was already accepted in the reviewed j=13 (a=7) packet.
- I re-derived (1) from raw Riemann-Hurwitz. The base has degree G+k over an annulus with one order-2 cone, with boundaries t+1+k, before the k retained discs are filled. The parity d≡v (mod 2) is automatic.
- The filled piece is a compact submanifold of S3 with t tori, so H1=Z^t by Alexander duality. Smith normal form of the Seifert presentation then forces b=0 and pairwise coprime cone orders. So v<=1, v=0 when |A| is even and at least 2, and |A|=1 is a regular fill.
- Companion equation (2) is from Euler: 1-r-a2/2-4a5/5 = -3(q+r)/10. The congruences d≡a2 (mod 2) and d≡a5 (mod 5) follow from it. The records with q<=5 are (1,0,-3), (3,2,5) and (4,2,2). For q>=6, E<=10 gives r/q<=2/3. So D<=5L/3 is confirmed.
- The derivations of (1) and (2) depend on a only through (B, c_inf). The same derivation is reviewed at a=17, 15, 13 and 7.

## 3. Lemma G (s.3), reconstructed
- The totals give 2NG <= 5N(G+k)/3, so k>=G/5 and hence k>=1. Also D>=L gives k<=G.
- k=G: every r_i=0, and (1) gives t=1. The companion is ordinary of degree 2e, which is even. The reviewed gcd(D,10)=1 obstruction kills it.
- G=2, k=1: (1) gives b=0, t=1, v=1, so |A| must be odd (only j=11 and j=15 at e=6 have A=±1). Then L=3N, D=4N, q=3r, and E=-2r, which is not in {10,5,2,-3}.
- G=1: only k=1=G remains. The six cells j=9, 11, 15 × e=5, 6 all have G in {1,2}, and my table matches s.1.
- Oracle sweep, with no slope and without imposing D<=5L/3: every odd j<=19 and e=2..12 with G<=2 has 0 survivors.

## 4. N=1 slope and composition (s.4, s.6)
- h0 = j d - ((j-1)/2) hC holds exactly for every a+j=20: the m0 coefficient is (a+j)/2 = 10, and det(d,hC) = 1.
- At j=13, L<=e+k<=12 gives q=1. This agrees with reviewed r6-j13-zero-b-low (Luna IPWS, verdict read).
- Composition inputs, all reviewed:
  - 01 entrance (Luna);
  - CAP-SI and R1, plus e<=4 at every a2 (bb3 Opus);
  - bridge B (Luna);
  - r6-c25-a17-e5 and its extension (Luna);
  - C410, N<=11 for j>=5, i.e. a1=a3=0 (bl3 Opus; scope lines 103-105);
  - node-free (IPWS);
  - j=1,3,5,7 closures (registry lines 396-401).
- Exhaustion:
  - j>=21 is impossible by R1;
  - j=17,19 by the gap bound (Lemma G also covers j=17);
  - j=9,11,15 by Lemma G;
  - j=13 by the reviewed packet.
- Dependency closure is complete. No author-only input is consumed.

## 5. Computations (all under timeout 120, exact)
- `oracle_r.py` (this directory) is a different code path from `oracle_a.py` and `oracle_b.gp`:
  - raw orbifold Riemann-Hurwitz with Fractions;
  - sympy Smith normal form for H1;
  - companions from explicit (a2,a5) cones;
  - no imported D<=5L/3.
- Results: all 12 target cells (j=9..19, e=5,6) have 0 survivors.
  - Controls j5e5, j5e6, j7e5, j3e5 and j1e5/e7: 0.
  - j7e6 and j5e8: 5 each without the slope, 0 with it.
  - j13e6: 4 without the slope, 0 with it.
  - j1e9: 2, the reviewed (9,15,3,3,2) and (8,12,2,4,2) records.
  - All of these match the author's logs. Log: `oracle_r.log`.
- `j15_check.gp` uses PARI serreverse, not Fractions:
  - a1..a13 odd are 0, and a15 = -1/320;
  - gcd(p-p(z), q-q(z)) has degree 1 at 3 random rational z, so the map is birational;
  - q^2 - poly(p) = t^5/64 + 5t^2/256, of degree 5 = 20-15.
  - Log: `j15_check.log`.
- The author's `oracle_a.py` and `oracle_b.gp` rerun identically to their logs.

## 6. Controls
- The 3D control (docs/control-normalization.md) has a 5-dimensional boundary, so there is no S3 and no H1=Z^t. Steps (1) and (2) and the gcd(D,10) obstruction are unavailable.
- Danielewski and punctured-plane: no plane target or no A1-normalized (4,10) nonproper divisor. The entrance and CAP-SI fail.
- The abstract j=5, e=8 cap lattice survives (1) and (2) without the slope. It is not claimed as a realized S3 configuration: the ledger calls it "outside C410's admission". So no control is over-killed by Theorem U.
- The positive Euler record q=3, r=2 and the j=1, e=9 survivors show that the enumerators do not over-kill.

## 7. Minor points (no bad bridge)
- s.2 says "b=0 and v<=1". State it as "b=0, v<=1, and gcd(|A|,2)=1 if v=1". This is already used correctly in (ii).
- s.5 "excludes j=5, e=8 without C410" transfers the j7 slope to a=15. That is not needed and not reviewed as a theorem. Keep it a remark.
