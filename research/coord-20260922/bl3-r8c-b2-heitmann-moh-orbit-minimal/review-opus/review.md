# Fresh review (Opus, not the author): bl3 Heitmann/Moh quantifier, Lemma R, Corollary R, row 8c (b2) cells

| Card | |
|---|---|
| VERDICT | CONDITIONAL. Lemma R PASS. Upward closure in max degree PASS. Heitmann part of (i) PASS. Moh part of (i) FAILS as stated. |
| FIRST BAD BRIDGE | R4 -> Cor R: "the terminal pair of Lemma R lies in Moh's search space". Moh's search also imposes (6) d_s>=4. Moh derives it (p.201, "it follows from Corollary 6.1") only for a counterexample "of the smallest possible degrees" (p.200). A Lemma-R terminal pair with d_s=3 is outside the search. |
| REPAIR / SCOPE | Moh minimizes over degrees, not over a gcd as GGV17's B does. His conclusion has no exceptional list. It is the global, upward-closed statement "no counter-example of degrees <= 100" (M7). Cor R holds CONDITIONAL on that statement. Its proof includes the Cor 6.1 descent. Moh's text controls only the new pair's pi-degrees (m/3,n/3), not its total degree. |
| CELLS | Conditional on the repaired condition: (2G,3G) is out for G<=33, including (32,48) and the d=10 cells. The first survivors are d=18: (68,102),(70,105),(72,108). My own oracle agrees. G>=16 (Heitmann) is no longer needed here. |
| INPUTS | base 6f745727; sha256 prefixes: proof b2fa6158, quotes 24c21e2a, cells.py d3a27855, cells.log 35696bda |
| ORACLE | review-opus/oracle.py (exit 0, oracle.log). A: raw (degP,degQ) enumeration with factorint. B: Lemma R moves on genuine Jacobian pairs and their shears. |
| DEPENDENCIES | Reviewed inputs: TD(iv), T (G<=2d+1), bl2 s.2 exact (2G,3G), ABH94-T36. Unreviewed: MOH83-DEG100 (whole proof, computer search, App II, Cor 6.1 degree control). |
| STATUS | Recommend: Lemma R -> IPWS (elementary). The quantifier claim for Moh is corrected, see s.2. Cell exclusion stays CONDITIONAL with the enlarged condition. |
| NOT CLAIMED | Correctness of Moh's search. GGHV/[5] scope. Heitmann C2.26 (unproved in source; H9 confirmed). |

## 1. Lemma R reconstructed (PASS)
- R0: J(P o s,Q o s)=(J o s)J(s) is in C^*. s^* is an automorphism of C[x,y], so noninvertibility is kept. (T) keeps C[P,Q] and J. Correct.
- R1: a counterexample has deg P, deg Q >= 2. If deg P = 1, a linear change makes P=x, and then J=Q_y constant makes the pair invertible.
  The top-degree part of J is J(P_top,Q_top), which must vanish because deg P+deg Q-2>0. Hence the forms are dependent: P_top^b = c Q_top^a.
  Unique factorization gives a common h with P_top=a h^r and Q_top=b h^s, where r|s iff deg P|deg Q. Q_top=b a^{-s/r} P_top^{s/r}. Correct.
  Oracle B checks the identity Q_top=c P_top^{b/a} and the strict drop on 6 random tame automorphisms, 3 of them sheared (P+Q,Q).
- R2/R3: deg P+deg Q drops strictly, and max(deg) never rises. Correct. R4: a terminal pair has no divisibility, and no source s lowers the
  degrees (weak-both plus one strict). So it satisfies Moh's (3) under either reading of "simultaneously". A generic linear change gives
  deg=deg_y (monic) without changing any degree. Correct.
- Moh's (2) is not a gap for Lemma R. I read "M_s=n-2" as derived: Lemma 5.3 (p.185-186) gives M_s=n-2 when the root disc has
  logarithmic radius -1. Otherwise Prop 5.4 (p.183) gives invertibility or a degree-reducing automorphism, which is (3).
  "f=T_f" is harmless. T_1^* is the d_1=n-th approximate root of F*(f,g). It has f-degree 1, so it is f+a(g). Because
  deg_y f=m<n, its y-degree is -M_1=m only when a is a constant. So the normalization is a translation, which keeps degrees and J. This is
  my reading of pp.150-153 and p.183. The OCR is poor.

## 2. Moh's quantifier (claim (i), Moh half): FAIL as stated
- The search list (p.201, my helpy text read of pdf pp.61-62) continues past (1)-(5): "Note that it follows from Corollary 6.1 that
  d_s>=4 ... we conclude (6) 3<=s<=5, d_s>=4". The justification is p.200: "The previous corollary shows that in looking for a possible
  counter-example for the Jacobian conjecture of the smallest possible degrees we must assume that d_s>3."
- Cor 6.1 (p.199) is not an automorphism move. It takes a pair with M_s=n-2, d_s=3, delta_s=-1 to a new pair in k[gamma,pi]. The new pair
  is monic in pi with pi-degrees m/d_s, n/d_s and constant Jacobian. So the search runs over *globally degree-minimal* counterexamples
  (reading (b)), not only over per-pair reduced ones. quotes.md M4 stops at (4) and omits (5)-(6). proof.md s.1 therefore misreports
  Moh's quantifier.
- Why the corollary still survives, conditionally. The minimum is over degrees, and the conclusion (M7) is the upward-closed statement "no
  counterexample of degrees <= 100". If a counterexample of degree <= 100 exists, then a degree-minimal one exists, and it has degree <= 100.
  Its image under Lemma R is still minimal and satisfies (1)-(5). Cor 6.1 gives (6) *provided* that the descent output (i) is again a
  counterexample and (ii) has smaller degree in the measure used by search (1) (total degree = y-degree).
  (i) I can supply (reviewer argument): an automorphism would embed the line gamma=0 with pi-degrees m/3, n/3. By Abhyankar-Moh-Suzuki,
  one of these would divide the other, but m does not divide n, so neither does.
  (ii) does NOT follow from Cor 6.1 as printed, because it controls only pi-degrees. It is part of "Moh is correct" and must be named in the condition.
- Contrast with bl2. GGV17's B is a minimum of the gcd, and GGHV's conclusion carries the exceptional list (72,108). Neither is monotone
  in max degree. Moh's measure is degree and his statement has no list, so the bl2 shear defect does not recur. See s.4.

## 3. Heitmann half of (i): PASS (not used)
My text extraction of all 38 pages finds "minimal" at lines 35/36 (H1), 571 (H3), 600 (1.13), 640/671 (1.14), 692 (H6) and 1463 (H7).
The remaining hits (lines 986, 1371, 1383, 1535, 1601) choose indices. Line 1601, "(9) ... choose b_2k minimal among counterexamples",
concerns counterexamples to claim (9) and does not use JC minimality. The corollary does not use C2.26, as H9 (unproved) requires. The s.5
sketch (Claim H) is not needed and I did not review it.

## 4. Controls
- Shear (P0+Q0,Q0) of a (2G,3G) pair: degrees (3G,3G). The max is unchanged, and (T) returns the pair to (P0,Q0). It cannot violate
  "max>100". Oracle B's shear trials reduce monotonically. This control blocks a per-pair use of a *list* (GGHV) and nothing more. PASS.
- 3D control (control-normalization Thm C): Lemma R has a 3D analogue that proves nothing. The only plane inputs are Moh's
  characteristic data and AMS in the Cor 6.1 repair, which fail on A^3 exactly as they should. PASS.
- C x C^*, Danielewski, fold, Briancon, RK: each fails L0 (a polynomial Keller pair on A^2 with target A^2). PASS.

## 5. Computation
- cells.py compares the closed-form filter with a brute-force `3G>100` check. oracle.py A takes a different path: it enumerates raw
  degree pairs with exact ratio 2:3 and G<=2d+1, and tests compositeness by factorization. Both agree. Removed G = {16,...,33}\{17,19,23,29,31}.
  At d=18 the survivors are exactly (68,102), (70,105) and (72,108). d=20 adds (76,114), (78,117) and (80,120). d=10 has 4 cells before
  the Moh filter and none after.
- No cell arithmetic defect was found.

## 6. Required edits before integration (coordinator)
1. quotes.md M4 and proof.md s.1/R4: add the search items (5)-(6) and the p.200 "smallest possible degrees" sentence. Replace "per pair"
   with "global degree-minimal, upward-closed conclusion".
2. Condition wording: CONDITIONAL on MOH83-DEG100 (global statement M7). That condition includes the Cor 6.1 descent lowering total degree
   (or Moh's measure being compatible with search (1)).
3. The reviewed chart floor stays d=8 (32,48) unconditionally. Under this condition it moves to d=18 {(68,102),(70,105),(72,108)}.
