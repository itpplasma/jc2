# Adjudication, 23 Sep 2026: GGHV22 scope, special (4,10) j=5, d=22 corner filter

Fresh adjudicator (Claude). Base 6ec31595. No status written; recommendations only. Primary texts read with helpy pdf:
GGHV22 = literature/gghv-2022-degree.pdf (sha256 ac18e80c..); GGV17 = literature/ggv-2017-shape.pdf (arXiv 1401.1784v3,
8b426751..); [2] = literature/ggv-2016-standard-pairs.pdf (arXiv 1605.09430v2, c3828c79..); [5]=[ALG] = arXiv 1708.07936v1,
fetched to scratch (e04e3bfd..), not in repo.

## Card
1. (1) SPLIT. bl2 is right that the recorded GGHV step is invalid: both Luna reviews rely on the literal quantifier.
   The Luna IPWS verdicts are wrong at that step. bl2's salvage list {38,39,40} is too pessimistic.
2. The shear refutes the literal "every counterexample" reading. It does not refute the connector's use class,
   where deg P:deg Q = m:n with m,n>1 (neither degree divides the other). The shear output (108,108) leaves that class.
3. GGHV22 Thm 2.1 is printed over all counterexamples. Its proof, via [5], is valid only for standard (m,n)-pairs.
   Minimality enters only where an arbitrary counterexample is turned into such a pair (GGV17 Prop 4.7).
4. New adapter R-NM (author: this adjudicator; needs a fresh review). A non-minimal reduction gives G' <= G, and G' < G
   forces G >= min(2G', G'+a0). Under (H5-std), this gives D18's claim exactly: in-chart G <= 41 forces G=36.
5. D8: the s=3,5,7 step is re-sourced to Theorem G16. With B=G=16 the pair is minimal, so no GGHV step is needed.
   The G=16 branch is empty for every odd s, with [ALG] as the trust point.
6. Reviewed in-chart floor: d=10, G=18, deg_u=(10,15), degrees (36,54). With (H5-std) and R-NM reviewed: d=18, (72,108).
7. (2) PASS. e means the same thing in C410, Lemma W and J5-NON4: the normal index of the unique missing prime M
   (mu=2e, cusp (2,2e-1)). j means the same level in all three (a2=20-j=15). Special (4,10) j=5 is empty on J5-NON4's contract.
8. (3) NO. The d=22 filter needs neither the minimal-pair condition nor (G1'). It uses Prop 5.20 and [5]'s all-standard-pair
   Thm 2.20. Its only extra trust point is the [ALG] table. Retract the scope note in Map 18, lines 175-177.
9. No computation was run. Every claim below is a primary-text reading or a short derivation stated in full.
10. Owed: a fresh review of R-NM. Also a read of [3] s.5 (the 75 case) and [6] Thm 7.3, which (H5-std) inherits.
## (1) GGHV22 Theorem 2.1 and the shear
Quote (GGHV22 p.2): "Theorem 2.1. If (P, Q) is a counterexample to the Jacobian Conjecture, then we have either
max{deg(P), deg(Q)} >= 125, or (deg(P), deg(Q)) in {(72,108),(108,72)}." The theorem is preceded by "Based on the
tables obtained in sections 5 and 6 of [5]". The paper never uses the word "minimal".

Where minimality enters. [5] p.4 and p.19: "by [1, Corollary 5.21] there exists a counterexample (P, Q) ... such that
(P, Q) is a standard (m, n)-pair and a minimal pair". Every tool downstream is stated per pair:
- [5] Thm 2.20: "For each standard (m, n)-pair (P, Q), there exist ...". After Def 2.25: "every complete chains arising
  from a standard (m, n)-pair (P, Q) is admissible".
- [5] s.3: "all the possible m and n such that there could exist an (m, n)-pair (P, Q) that generates C".
- [2] Rem 3.20 begins "Let (P, Q) be an (m, n)-pair in L"; Def 3.21 reads "from a standard (m, n)-pair". In [2],
  "minimal" appears only in the abstract, the introduction and the s.2 opening.
- The GGV17 results cited by [5] or GGHV22 are all per-pair statements: Props 5.2, 5.13-5.20, 6.1, 6.5, Thm 7.6,
  Cor 7.4 and Prop 8.2. None of them is a B-statement such as Cor 7.12 or 7.13.
- GGV17 Prop 4.7 ("Let (P, Q) be a minimal pair") uses minimality twice: at (4.10), "Since (psi(P),psi(Q)) = (P,Q) is a
  minimal pair, equality must hold", and to get m,n > 1 (Rem 4.2).
So the printed quantifier overstates the proof. The shear (P0+Q0, Q0) turns (72,108) into (108,108). The literal
theorem would then close the (72,108) case, which the authors leave open. bl2's s.3.2 is correct.
That counter-model has dividing degrees. Target reductions Q - cP^k handle such pairs, so they are outside the
consumers' class. The in-chart pairs (2G,3G) and (32,16s) are non-dividing.

Lemma R-NM (author proof; needs a fresh review). Let (P,Q) be a Keller pair with deg P = mG, deg Q = nG, gcd(m,n)=1 and
m,n > 1. Then some phi in Aut C[x,y] makes (phi P, phi Q) a standard (m,n)-pair. It has v11 = (mG', nG') and
A0 = (a0,b0) with a0 < b0 and G' = a0+b0 <= G. If G' < G, then G >= min(2G', G'+a0).
Proof.
- The pair is a counterexample, because an automorphism has one degree dividing the other.
- Run the proof of Prop 4.7 through (4.11). Its inputs are vdE Cor 10.2.21 (any counterexample), Prop 4.1, Rem 3.1
  and Props 3.7-3.8. None of them uses minimality.
- Case M=N=1: psi is affine and preserves degree.
- Case M|N, N>1: (4.11) gives G = M(a0+k b0) with N = kM. Case N|M, M>1: symmetrically, G = N(k a0+b0).
- A coefficient >= 2 gives G >= 2G'. Otherwise k >= 2 gives G >= G'+a0.
- The ratio is unchanged, so the (m,n) of (4.9) is the given pair, and m,n > 1.
- Prop 5.20 standardizes the pair and preserves v11 and en10. QED.

(H5-std): the conclusion of Thm 2.1, with GGHV22's table of cases, holds for every standard (m,n)-pair.
- Statement-level support is above.
- Unchecked: the discards via [3] s.5 (case 75, G=25), [6] Thm 7.3 (case 84; Thm 6.1 of GGHV22 is a second, per-pair
  proof) and [5] Prop 6.1 (case 96). Also the [ALG] computation.
- Consequence for a non-dividing pair with max < 125: G' <= G, so G' = 36 and A0 is in {(8,28),(9,27)}, so a0 >= 8.
  Then G = 36 or G >= 44, and G >= 44 gives max >= 132. So Thm 2.1 holds for non-dividing pairs under (H5-std)+R-NM.
- In the chart: 16 <= G <= 41 forces G = 36. So G in {38,39,40} at d=20 (bl2 salvage; Map 18 line 77) is also excluded.

Corrected statuses (the coordinator applies them):
- C_20260923_ROW8C_D18_FIRST_CHART_CELL: INDEPENDENT-PASS-WITH-SCOPE -> CONDITIONAL on (H5-std) and on review of R-NM.
  Unconditional reviewed part: TD(iv)+T give (2G,3G), 16 <= G <= 2d+1; ABH removes prime G; G16 removes G=16.
- C_20260923_ROW8C_D8_REFINED_DEGREE_FLOOR: keep IPWS for G=17 (ABH, s >= 3), s=1 (prime-source inverse) and G=16, s=1 (H16).
  Replace "GGHV22 excludes s=3,5,7" with "Theorem G16 excludes G=16 for every odd s". The ratio set of G16,
  {(2j+3):(3j+4)}, never contains 2:s. The d=8 cell is empty, with [ALG] as the trust point.
  G16's bridge (B <= 16 <= B, so the pair is minimal) makes Prop 4.7 apply literally.
- GGHV22-125 (yaml): replace "every pair" by "every standard (m,n)-pair (H5-std); per pair only for non-dividing
  degrees via R-NM". Also correct the d8-g16 Luna review's "no minimal-counterexample restriction".
- Reviewed in-chart floor: d=10, G=18, (36,54), since bl2 lists G in {16,18,20,21} at d=10 and G16 removes 16.
  Conditional floors: MOH83-DEG100 gives d=18, (68,102) (Lemma R). (H5-std)+R-NM gives d=18, (72,108), with G=36
  or composite G >= 42 (after ABH). The open (72,108) row is A0=(8,28), since GGHV22 s.5 discards (9,27).

## (2) Special (4,10) j=5 composition
- C410 (bl3 Opus IPWS, s.3-4): N = 2e-1 comes from entrance 01 eq. (9), "cusp type (2,2e-1)". Here e is the normal index
  of the unique missing prime M, with mu = 2e (eq. (5)). j is the first odd i with a_i != 0 in p = sum a_i q^((4-i)/10).
  For j >= 5, N <= 11, so e in 2..6.
- Lemma W (bb3 review-opus): the scope is irreducible, A1-normalized (4,10), I=1 with "mu=2e with one missing prime,
  residue one, index e". e <= 4 is excluded "at every end level a2 in {1,...,19}". This includes a2 = 20-j = 15.
- J5-NON4 (Luna IPWS): the same entrance ("mu=2e ... one missing M=A1 with residue degree one"), literal j=5,
  a = 20-j = 15. It excludes every e with 4 not dividing e.
- 2..6 minus {2,3,5,6} = {4}, and Lemma W excludes e=4, so the cell is empty. The combination is valid on J5-NON4's
  contract: actual source, complete irreducible nonproper divisor with birational (4,10) normalization, I=1, a finite
  multibranch point, and the reviewed smooth residue-one marked cap. The other two contracts contain it.
- Recommended: a composite node with INDEPENDENT-PASS-WITH-SCOPE, depending on the three nodes. Generic (4,10) (e in 2..9) stays open.
## (3) The d=22 corner filter
- The adapter (row8c-d22-corner-low/proof.md s.3) reads the chart pair directly as a (2,3)-pair and applies Prop 5.20.
  Proof line 102: "No invocation of minimality". A0 = (11, G-11) satisfies v_{1,-1}(A0) < 0 because G > d.
- The import is [5] Thm 2.20 and the s.6 table (max <= 150). Both are stated per standard (m,n)-pair. Minimality appears
  in [5] only at the entry paragraphs, which the adapter does not use.
- (G1') is a different question: it asks whether GGHV22 Prop 4.1's upper corners transfer to Thm D. That concerns Cor D only.
- Verdict: the map's suggestion is not supported. The filter keeps IPWS, with the [ALG] table (being replicated in
  bl4-r8c-b2-alg8-replication) as its only extra trust point. G=42 and G=45 stay out; G=44 stays listed.
