# Fresh review of Theorem G16 (bl3-r8c-b2-g16-minimal-by-heitmann)

## Card
VERDICT. INDEPENDENT-PASS-WITH-SCOPE (Opus, fresh reviewer, not the author).
CLAIM PASSED. A plane Keller pair over C, noninvertible, with gcd(deg P, deg Q) = 16 has
  {deg P, deg Q} = {16(2j+3), 16(3j+4)} for some j >= 0. So min deg >= 48 and no degree is 32.
SCOPE. The bridge "gcd = 16 => GGV17 minimal pair" is elementary and valid. The rest imports
  GGV17 Cor 6.6, Prop 4.7, Prop 5.20 and Cor 5.21. It also imports GGV16 (last-lower-corner theory,
  which assumes a pair "as in Cor 5.21") and [ALG]=arXiv:1708.07936v1: Thm 2.20, Rem 2.24, Prop 3.2,
  Def 3.3 and the sec. 5 computer table. The completeness of that table at v11(A0)=16 is a published
  computer enumeration. It is NOT reproduced here, and v1 is the only arXiv version (no journal ref).
FIRST GAP. None in the bridge. The residual trust point is the [ALG] Algorithm 8 output at M=35.
CONSUMERS. The d=8, G=16 branch of the D8 refined floor is empty for every odd s, without (H5). This
  holds modulo the reviewed TD/T adapter. In the (2G,3G) chart, (32,48) falls.
BASE. HEAD 6f745727; files under review are untracked and were read as they stand on disk.

## 1. Bridge (Step 1), reconstructed
GGV17 p.14 defines B as min gcd(v11 P, v11 Q) over counterexamples, where a counterexample has
[P,Q] in K^x and is not an automorphism, with K of char 0 (Intro). It defines a minimal pair as a
counterexample with B = gcd. I re-read both lines in the PDF. For K=C a gcd-16 pair gives B <= 16.
Cor 6.6 (re-read, p.34-35) gives B >= 16. So B = 16 = gcd and the pair is minimal by definition,
with no further normal-form condition. The author's point is correct: minimality in GGV17 is a
property of the gcd, not of a degree minimum. Sec. 5 onward needs K algebraically closed, and C is.

## 2. Steps 2-3, reconstructed
- Prop 4.7 (re-read p.16-18). Its sole hypothesis is minimal pair. Minimality is used at (4.10), to
  force k=1 and v11(R)=1, and in Remark 4.2 for m,n>1. Both uses are legitimate here. The output
  (Pbar,Qbar) keeps v11, is an (m,n)-pair and satisfies (4.5) and (4.7): en10 = st11.
- Prop 5.20 (re-read p.29) has no minimality hypothesis. Its phi is x->x, y->y+lambda, so it keeps
  l11, and hence st11, and also en10. Cor 5.21(1)-(4) therefore hold for (P2,Q2), with gcd = 16 = B.
  I checked the identification independently: st11 P = (m/n) st11 Q by (4.9), m and n are coprime, and
  A0 = en10(P)/m = st11(P)/m. So v11 P = 16m and v11 Q = 16n, and m = deg P/16.
- [ALG] v1 (re-read). Thm 2.20 (p.12-13) is stated "for each standard (m,n)-pair". Rem 2.24 rests on
  GGV17 Thm 7.6, whose statement (re-read p.42) is per (m,n)-pair. GGV16 sec. 2 assumes "(P,Q), m, n
  as in [7, Cor 5.21]", and (P2,Q2) is literally such a pair. Every downstream minimality use is
  therefore satisfied by a TRUE minimal pair, not by a surrogate. Algorithm 8 (p.18) enumerates all
  admissible complete chains with v11(A0) <= M. The sec. 5 table (p.25) uses M = 35 >= 16.
- Table, re-read p.25. The A0 values give v11 in {16,21,24,25,28,30,32,33}. Only F1 has v11 = 16:
  A0=(4,12), A1=(7|4,3), k=1, (m,n)=(2j+3,3j+4), with swaps from (3.18). A chain with empty MN would
  only strengthen the result. Prop 3.2 applies at the type-I final corner of (P_{j+1},Q_{j+1}), after
  Prop 3.1 turns I.a into I.b. Thm 2.20(3) says this is an (m,n)-pair with the SAME m,n.
- Hand derivation. I(A1) = {k : k < 4 - 7/3} = {1}, and gcd(3, 5) = 1. Equation (3.17) reduces to
  3m - 2n = 1, so (m,n) = (2t+1, 3t+1) with t >= 1, and min(m,n) >= 3. Hence m = 2 (deg 32) is impossible.

## 3. Quotes Q1-Q6 re-read against the PDFs (sha prefixes match quotes.md)
Q1, Q3, Q4 and Q5 are verbatim up to extraction glyphs. For Q2 I checked Cor 6.6 and its proof. I
did not re-read the Heitmann side note; it is not used by the proof. For Q6, "B = 16 or B > 20" is at
GGV17 p.2 and in the theorem at p.47. GGHV22 cites [5] by v1 pagination (the p.25 table, p.28) and
lists only (3,4) and (5,7) at A0=(4,12). This is consistent, though it comes from the same authors
and is therefore not independent. arXiv abs page, fetched 23 Sep 2026: v1 only, "29 pages, 6 tables".

## 4. Computation (own oracle, different code path)
review-opus/oracle.py and oracle.log (timeout 120, under 1 s). The oracle:
(1) transcribes all 24 A0 from p.25 independently and confirms that F1 is the only row with v11 = 16;
(2) solves Prop 3.2 in its ORIGINAL rational form. It uses Fractions, treats (3.17) and (3.18)
    separately (no swap shortcut), loops k over 1 <= k < l - a/b and applies the divisibility
    k/e_k | n. At (7|4,3) this equals {3m-2n=1 or 3n-2m=1} for m,n <= 60, with no m or n equal to 2;
(3) POSITIVE CONTROL: the same code finds min(m,n)=2 in F2, F3, F7, F9, F10, F13, F17, F22 and F23.
    So an m=2 pair is detected whenever one is admissible.

## 5. Controls
- The bl2 shear control (P0+Q0, Q0) at (108,108): gcd 108 > B, so the pair is not minimal and Step 1
  fails. This is exactly where the bl2 per-pair GGHV22 reading broke, at Prop 4.7 (4.10). Correct.
- G in {17..20}: B = 16 or B > 20 forces B = 16 != G, so the pair is never minimal and Step 1 fails
  provably. For G > 20 minimality is unknown. So G16 does not overreach. Correct.
- The 3D control, C* x C, Danielewski, fold, Briancon and RK are all rejected at the hypothesis:
  there is no pair in K[x,y] with constant Jacobian. The plane-specific input is the similar Newton
  polygons in L ([14] Cor 10.2.21), used in Prop 4.7 (4.6). No control tests the [ALG] table (stated gap).

## 6. Consumers and non-claims
(a) Once the TD/T adapter yields an actual Keller counterexample (P, Qtilde) in C[x,y] with degrees
    (32, 16s), s odd, then gcd = 16 and m = 2, which G16 excludes for EVERY odd s. With G = 17 (ABH,
    bl2 s.4, PASS there) the exact TD/T chart has no d=8 pair. The adapter itself was not re-reviewed.
(b) Removing G=16 from the bl2 no-GGHV lists gives d=10: {18,20,21} and d=12: {18,20,21,22,24,25}.
    This matches bl2 review line 81 minus 16. The remaining lists are imported, not re-derived.
(c) "(32,48) under (H5)" is superseded: it falls unconditionally, modulo the [ALG] import.

## 7. Recommended status
IPWS for bridge and assembly; GGV17/[ALG] statements QUOTED-CHECKED (two readers). [ALG] table
completeness at v11(A0)=16 = unreplicated literature computer import; upgrade: re-run Algorithm 8 at a+b=16.
