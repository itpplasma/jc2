# Review of Lemma R-NM and (H5-std), 23 Sep 2026

Fresh reviewer (Claude), not the author. Frozen input: adjudication.md at cd38ce69 (sha256 8e742bde..), section 1.
Sources read with helpy pdf: GGV17 = literature/ggv-2017-shape.pdf (8b426751..); GGHV22 = literature/gghv-2022-degree.pdf
(ac18e80c..); [5] = arXiv 1708.07936v1 (e04e3bfd..); fetched: [3] = arXiv 1406.0886 (503bfa23..), [6] = arXiv 1708.09367v2
(331fe636..). One 1-second enumeration (scratch rnm/enum.py). No status written.

## Card
1. R-NM: INDEPENDENT-PASS-WITH-SCOPE. The reduction and the inequality G >= min(2G', G'+a0) are correct.
2. (i) Confirmed. In Prop 4.7, minimality is used only at "equality must hold" after (4.11), and again at
   "Hence (P̄,Q̄) is minimal pair and so, by Remark 4.2, we have m, n > 1". Every earlier step works for any pair.
3. (ii) Confirmed. The case M|N gives the stronger bound G >= G'+b0. The case N|M gives G'+a0.
4. (iii) Confirmed conditionally: under (H5-std) with its A0 table, 16 <= G <= 41 implies G = 36 (enumeration agrees).
5. (iv) (H5-std) is NOT proved in the literature, not even for minimal pairs. The case-75 discard is an
   unproved sketch: [3] s.5 says it does "not provide proofs for this first part". So D18 stays CONDITIONAL.
6. Load-bearing: without case 75, R-NM leaves G in {25,30,35,40}. Without case 84, it leaves {28,35}.
7. Scope refinement. The output also satisfies GGV17 Cor 5.21(3),(4), since (4.5) is kept and Prop 5.20
   preserves ℓ11, en10 and (4.5). It does not satisfy (2). [5] consumes (3) and [6] consumes (4), so state this.

## (i) Where minimality enters GGV17 Prop 4.7
Proof opening: "Since (P, Q) is a counterexample to JC, by [14, Corollary 10.2.21] there exists an automorphism
ϕ ... (a, b) ∈ Supp(ϕ(P)) ⊆ {(i, j) : 0 ≤ i ≤ a, 0 ≤ j ≤ b}" (4.6). Then "We can also achieve that inequality
(4.5) is satisfied." The steps from (4.7) to (4.9) use Thm 2.6(4) (a<b), Prop 4.1, Rem 3.1 and Props 3.7-3.8.
I read all of these, and each is a statement about a single pair. The step "either N|M or M|N" ([8], vdE 5.1.6(a))
is about the automorphism ψ. The first use of minimality is: "Since (ψ(P̄), ψ(Q̄)) = (P, Q) is a minimal pair,
equality must hold". The second is the final line quoted in the card, which goes through Rem 4.2.
R-NM replaces the second use with its hypothesis m,n > 1. The ratio is unchanged: v11(P) = m·M(ā+kb̄) and
v11(Q) = n·M(ā+kb̄). A Keller pair with coprime m,n > 1 is a counterexample, because for an automorphism one
degree divides the other. Trust point: I read vdE Cor 10.2.21 only through GGV17's quotation.
"Minimality enters only [at] Prop 4.7" holds for [5] (entry p.4/p.19; per-pair Thm 2.20, Prop 6.1), not [6]: see (iv).

## (ii) The inequality
Here (ā,b̄) = (1/m)·en10(P̄) = A0, and G' = ā+b̄, because m,n are coprime and (4.9) holds.
- Case M|N, N=kM>1: (4.11) gives G = M(ā+kb̄). If M >= 2, then G >= 2G'. If M = 1, then k = N >= 2 and G >= G'+b̄.
- Case N|M, M=kN>1: take R = ℓ11(ψ(y)). Then ℓ11(ψ(x)) = λR^k, and the rectangle argument gives
  v11(ψ(x^i y^j)) = (ik+j)v11(R), with the maximum only at (a,b). So G = N(kā+b̄) >= min(2G', G'+ā).
- Case M = N = 1: G = G'; ā >= 1 by (4.6). Prop 5.20 gives a standard pair "with v1,1(ϕ(P)) = v1,1(P),
  ... en1,0(ϕ(P)) = en1,0(P)"; its proof keeps ℓ11 and Succ, so Cor 5.21(3) (st11 = en10) and (4) survive and
  A0 is unchanged, as [5] p.19 needs: "By [1, Proposition 5.2 and Corollary 5.21(3)] A0 = (1/m) en10(P)".

## (iii) The deduction G <= 41 => G = 36
The chart pair is (2G,3G) with G <= 41, so the output has max 3G' <= 3G <= 123 < 125. Under (H5-std), G' = 36.
A0 is swap-invariant, since en10(P)/m = en10(Q)/n. So A0 ∈ {(8,28),(9,27)} (GGHV22 table p.3) and a0 >= 8.
If G' < G, then G >= min(72, 44) = 44 > 41. Hence G = G' = 36.
Independent oracle: enum.py lists every G = a+b, M(a+kb) or N(ka+b) with kM > 1 or kN > 1, for each table row.
Values <= 41: (8,28),(9,27) -> 36 only; (5,20)[75] -> 25,30,35,40; (7,21)[84] -> 28,35; (8,24)[96] -> 32,40;
(9,24)[99] -> 33; (8,32)[120] -> 40.
Precise form needed: (H5-std) = every standard (m,n)-pair satisfying Cor 5.21(3),(4) with max < 125 has
degrees {72,108} and A0 ∈ {(8,28),(9,27)}. The adjudication's wording "with GGHV22's table of cases" implies this.

## (iv) Status of (H5-std)
- Case 75: GGHV22 row "(5, 20) ... 75 ... [3, section 5], no detail in [10]". [3] s.5 (arXiv p.21) says:
  "We do not provide proofs for this first part, since it serves only to verify a known case". The unproved part
  is the reduction to deg(P1),deg(Q1) = (10,15), [P1,Q1] = x^2. It relies on [4, Remark 7.10] (A0 = (5,20)) and
  "[4, Section 8]", where [4] = GGV17. GGV17 s.8 is "The case B = 16". It starts from "a minimal pair (P0, Q0)" and
  from Cor 7.13, which is a statement about B. So this case is unproved for any pair, and patterned on minimal pairs.
- Case 84: [6] (arXiv v2, Thms 3.15/3.25; published Thm 7.3) fixes "(P0, Q0) ... satisfying the conditions
  required in [5, Corollary 5.21], which in particular means that (P0, Q0) is a minimal pair". A citation scan finds
  only uses of Cor 5.21(4), Prop 4.6(3) and similar per-pair facts, and no further use of minimality. So it plausibly
  extends to standard pairs, but I have not reviewed that. GGHV22 s.6 gives a second proof, which I did not check.
- Case 96: [5] Prop 6.1 is per pair ("can not be obtained from a standard (m, n)-pair"). Case 120: [2] Prop 3.29
  is per pair. (66,99) and (9,27): GGHV22 s.5 polynomial systems, not replayed. Table completeness (no other A0
  with G' <= 41) rests on [ALG], being replicated in bl4-r8c-b2-alg8-replication.
- Status: (H5-std) is OPEN as a literature fact, with case 75 as a hard gap. The rest is plausible at statement level.

## Recommendation
R-NM: INDEPENDENT-PASS-WITH-SCOPE, for Keller pairs with coprime m,n > 1. The output is a standard pair satisfying
Cor 5.21(1),(3),(4), with G' <= G and G >= min(2G', G'+a0) when G' < G.
D18 (in-chart G <= 41 => G = 36) stays CONDITIONAL on (H5-std); first unproved input: the case-75 sketch ([3] s.5),
which GGHV22 Thm 2.1 itself inherits even for minimal pairs.
