# Fresh review of Theorem D10 (bm2-r8c-b2-d10-corner-transfer)

## Card
VERDICT. INDEPENDENT-PASS-WITH-SCOPE (Opus, fresh reviewer, not the author).
CLAIM PASSED. On the exact original-plane TD/T E1 chart with d=10, u-degrees (10,15) and degrees (2G,3G),
  no plane Keller pair exists for G in {18,20,21}. With G16 (G=16) and ABH94 (G=17,19) the d=10 chart is empty.
  Corollary: for even d, 2d-2<=G<=2d+1 and 16<=G<=50, the lookup leaves only (14,28), (16,32), (18,36), (22,44), (24,48).
TRUST POINT. The same one as the reviewed d22 filter: the completeness of the [ALG] = arXiv:1708.07936v1 sec.5/6 tables,
  read per standard (m,n)-pair (adjudication 23 Sep, item 8). See R1 for one refinement of how it is worded.
FIRST GAP. None found inside the claim. Open outside it: G<2d-2 (first d=12, G in {18,20,21}), (14,28), (22,44),
  (24,48), G>50, chart admission for arbitrary row-8c sources, and JC2.
ORACLE. review-opus/oracle.py, oracle.log. It regex-parses the extracted text, runs a reverse scan and checks the lemma on random rationals.

## Frozen inputs
Base HEAD befbc3aa. The packet is untracked and was read as it stands on disk. proof.md sha256 e8aa7d4eb737384d...
sha256.txt verifies (all 6 OK). The [ALG] PDF sha256 is e04e3bfd..., the same file used by d22 and G16.

## Decisive steps, reconstructed independently
1. Chart degree lemma at d=10. Summand j of P=sum b_j L^j has top monomial f^(t_j+3j)u^j of weight t_j+4j, with t_j<=2.
   Distinct j give distinct u-exponents, so they cannot cancel. Weight 2G needs 4j>=2G-2, so j>=9 at G=18 and j=10 at G=20,21.
   This is the reviewed d22 lemma, whose hypothesis 2d-2<=G<=2d+1 is 18<=G<=21 here. Random-rational replay: 20 of 20 trials
   gave top degree 36 with u-exponents exactly {9,10} (oracle part 3).
2. Square/cube. Since 5G-2>0 and J is constant, {P_top,Q_top}=0. Euler then gives F=cR^2 and H=c'R^3.
   The least u-exponent of R^2 is even, so it is 10, and P_top=c f^(2G-10)u^10.
3. Setting x=u, y=f gives en10(P)=(10,2G-10), v_{1,-1}=20-2G<0, and v10 and v11 ratios of 2/3. This is a (2,3)-pair (GGV17 Def 4.3, quoted in G16 quotes.md Q3).
   Prop 5.20 (Q4) supplies y->y+lambda in Aut(L), which preserves v11 and en10.
   The translation also preserves l11, so st11=en10 still holds. That means Cor 5.21(3), which [ALG] p.4 uses for A0=(1/m)en10, holds here without minimality.
   So A0=(5,G-5)=(5,13),(5,15),(5,16), with v11(A0)=G.
4. Lookup. A0 is the first coordinate of an admissible complete chain (Thm 2.20, per standard pair).
   v11(A0)<=35, so sec.5 applies. Its A0 set is {(4,12),(5,20),(6,15),(6,18),(6,24),(7,21),(8,24),(9,21),(9,24)}.
   Independently, the max degree 3G is 54, 60 or 63, at most 150, so sec.6 applies. Its smallest listed max degree is 64 (F1 (3,4)).
   Both tables miss all three A0. My oracle finds no occurrence of (5,13), (5,15) or (5,16) anywhere in the sec.5/sec.6 text.
5. Closure of d=10. The reviewed Theorem T with TD(iv) gives 16<=G<=2d+1=21 (adjudication s.1).
   G16 (Opus IPWS) removes G=16: gcd(32,48)=16. The ABH94 prime adapter (IPWS in D8) removes 17 and 19. Steps 1-4 remove 18, 20 and 21.
   Invertible pairs cannot occur because 2G does not divide 3G. VALID.

## Computation (my own oracle, different code path)
- The engines index forward over (d,G). My oracle goes backward: it parses every table row (A0,{m,n}) from the text by regex,
  with the family formulas read from the printed "aj+b" strings, not transcribed. It then solves d=2a, G=a+b and filters
  {m,n}={2,3}, 2d-2<=G<=2d+1, 16<=G<=50. It parses 24 families and 21 sec.6 chain rows; with the 13 family rows that makes 34, the printed count.
- Survivors: (14,28,(7,21),F9), (16,32,(8,24),F22), (18,36,(9,27)), (22,44,(11,33)), (24,48,(12,36)).
  This matches proof sec.4 and engine1 exactly. At d=10 no row has A0 (5,13), (5,15) or (5,16).
- A bug found in my own first pass and fixed: the regex read "k=2, j+2" (F11) as 2j+2. After the fix F11=(j+2,3j+5); the output was unchanged.
- engine2 is a genuine second parse (awk, first pair per row), and it reproduces the reviewed d22 verdicts (G=42 and 45 absent, 44 present).
  engine1 is a hand transcription. A programmatic row-by-row comparison with my regex parse agrees on all 24 families and all 21 chain rows.
- Both tables' content agrees with the earlier independent PDF reads: G16 review (sec.5 p.25) and d22 Luna review (sec.6).

## Controls
- C1 is P=f^(2G-10)u^10+f^2, Q=f^(3G-15)u^15. deg J=54<5G-2, so {P_top,Q_top}=0 and steps 1-3 go through: C1 has the same A0 and is a
  "(2,3)-pair" in every clause except [P,Q] in K^x. C2 has P^3=Q^2 and J=0. Both fail only at the Keller clause of Def 4.3,
  which is where the mate is missing. The argument therefore rules out Keller pairs, not leading data. Replayed: controls.log, two engines.
- The 3D control (docs/control-normalization.md), C*xC, Danielewski, fold, Briancon and RK all lack a plane Keller pair in K[x,y].
  They fail at step 3 or earlier. The decisive plane-specific input is the classification of Newton-polygon chains of
  plane Jacobian pairs. The argument is not dimension-free.

## Remarks (none blocks the pass)
R1. Wording of the trust point. By proof 1(b), at d=10 the (-1,1)-face (the weight (1,-1) face) can come from
   the lower summands j=8,9, where y-x can reach 18>16. So Cor 5.21(4), the condition (-1,1)<Succ_P(1,0), is NOT guaranteed.
   The pair is therefore not literally "as in Cor 5.21", which is the standing assumption of GGV16 sec.2.
   The packet's use relies on the adjudicated per-standard-pair reading: Thm 2.20, Def 2.25, GGV16 Rem 3.20 and Def 3.21.
   That reading is shared with the reviewed d22 filter, whose G=44 cell has the same feature.
   The trust point should read: "[ALG] table completeness AND per-standard-pair scope of the chain machinery".
   Minimality is not needed; Cor 5.21(3) holds (step 3).
R2. [ALG] p.24 says "2 admissible complete chains of length 2", but the table shows 7 length-2 families,
   F18-F24, with 3 distinct A0 and 7 distinct final corners. This inconsistency inside the source points toward extra rows, not missing ones,
   and does not touch v11(A0) in {18,20,21}. It is still a caution on the imported table.
R3. Corollary items. (16,32) rests on [ALG] Prop 6.1, an imported proof that was not reviewed here, and (18,36) on the D18 IPWS.
   Neither is needed for the main claim.
R4. Step 1(b) of the proof (the G3 step does not transfer) is an observation. It is not used, and I did not rely on it.

## Disposition
Pass with scope. The exact d=10 chart cells G=18, 20, 21 are excluded, and with G16 and ABH94 so is the whole d=10 chart, on the reviewed chart contract,
modulo the shared [ALG] trust point worded as in R1. The reviewed in-chart floor rises past d=10.
The next cells are d=12, G in {18,20,21} (G<2d-2, where the lemma does not apply). No claim on admission or JC2.
