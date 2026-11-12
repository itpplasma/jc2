# Computation review: GGHV survivors with maximal degree 125 to 150

2026-11-11. Independent hostile review, computation lens. Reviewed: `result.md`,
`triage.py`, `triage.log` of this folder. My code does not import `triage.py`
or the pole-count packet's `family.py`; every system was regenerated from the
printed sources (GGHV17a arXiv:1708.07936v1 pp. 3, 14-15, 25-28; GGV16
arXiv:1605.09430v2 pp. 13-17; GGV17 arXiv:1401.1784v3 pp. 30-43; GGHV22
arXiv:2204.14178v1 pp. 2-5, 13, 20-25; Orevkov jci-e.pdf pp. 12-13, read from
the rendered page images).

## Verdict: REPAIR

Every number in the packet reproduces exactly. Two statements must be
corrected and one weakened:

- **C1** (wording): the rows with maximum in [125,150] are 6 family rows,
  **8** length-1 chains, **9** length-2 chains and 1 length-3 chain. The claim
  text says "nine length-1 chains; eleven length-2 chains", which adds up to
  27, not 24. The totals (24, 23 without F11, 12 pairs) are correct.
- **C6** (diagnosis): the enumerator `family.py` is a *faithful* enumerator of
  Orevkov's printed equations (8)-(16). My own transcription gives the same
  solution set, and a second enumeration that does not bound N shows that
  (75,50) and (84,56) are degree pairs of **no** solution of the printed system,
  for any N. The control therefore fails between Orevkov's printed equations
  together with his degree formula (16) and his sentence on p. 13. It does not
  fail in the enumerator. The census "227 / 124 / 67" reproduces exactly.
- **C7** (overstatement): "Equivalently" must become "necessary conditions".
  The 7 identities with only the bounds deg_y w_i <= 3i form a relaxation of
  N(P) = 3 Delta, N(Q) = 5 Delta, [P,Q] = x.

C2, C3, C4, C5 and C8 pass at their stated status. The arithmetic of C3-C5
does not depend on the implementation of GGHV17a Algorithm 1 (see section 2).

| claim | verdict | reproduced |
|---|---|---|
| C1 | REPAIR | 34 rows, 10 below 125 = GGHV22 table, 24 in range, 23/12 pairs, gcds 21..50; breakdown wrong |
| C2 | PASS (OPEN) | library rows B7, Ac1, Ac2, Cc6, F18, F19 and GGV16 Rem. 3.31 wording checked |
| C3 | PASS (conditional H1-H3) | q0 = 4, D = 4, d = 4, deg r = 3; all three root patterns excluded |
| C4 | PASS (conditional) | survivors exactly: squarefree, and pattern (3,1) |
| C5 | PASS (conditional) | L3: d = 6 excluded, d = 3 with r of two simple roots survives; (12,33) row silent |
| C6 | REPAIR | four solutions below 100 and failure to produce (75,50), (84,56) reproduced and strengthened; localisation refuted |
| C7 | REPAIR (OPEN) | 140 = sum_{i=2..9}(3i+1); F_{-7} = y^{-2}/3; y-weights 2, 8, 12, 14, 15 |
| C8 | PASS (CONJECTURE) | I_M = 2(j+2) = 6 at j = 1, I_m = 5 from GGHV22's formula |

## 1. Rows (C1) — `review_computation_rows.py`, `.log`

Transcribed from the p. 25 family table (m, n as functions of j) and the four
tables on pp. 27-28. All 34 printed maximal degrees are recovered as
(m,n)(a+b). The ten rows below 125 coincide with the GGHV22 table on p. 3 in
A0, (m,n) and maximal degree. In [125,150] the breakdown is
`{family: 6, L1: 8, L2: 9, L3: 1}`. The L1 row (8,28), (11/4,7), (3,2) has
maximum 108, and the L2 rows (8,32) and (9,27) have maxima 120 and 108. The 12
unordered pairs and the gcd set {21, 25, 28, 32, 36, 42, 44, 45, 48, 49, 50}
are confirmed; none of these gcds is prime or twice a prime. The only row with
A0 = (8,40) is the L2 row with A1 = (8,28). No row has A0 = (9,36) and
A1 = (9,12), and no family has A0 = (8,40) or (9,36). This is the input H1
needs in C3 and C4.

## 2. Possible last lower corners and the vertical-shift test (C3-C5) — `review_computation_pllc.py`, `.log`

The reimplementation of Algorithm 1 encodes directions by t = rho/(-sigma)
and uses the exact form (2a-2b-1)^2 >= 4a-3 of the b bound. It gives 1266
points for xmax = 60, the same count as the packet, and 3695 for xmax = 100.
Controls:

- Positive: GGV16 Remark 3.28 states that (n^2+n+1, n^2) is a possible last
  lower corner. All points for n = 1..9 are found, including (7,4) and (13,9),
  which go through the general branch of the algorithm.
- Negative: no point p(n',n'-1) with a <= 100 is found, which agrees with
  Proposition 3.29. Neither (2,1), (3,2), (6,3) nor (8,4) is found.

I regenerated the shift arithmetic from the printed chains. The edge
direction comes from A1 and A2, q0 is the denominator of (rho+sigma)/v(A1),
D = gcd(A0, A1), q0 | d | D, and a root of multiplicity e moves st/m to
(a1, d e). Every verdict in triage.log part 3 is reproduced, including the
controls: (8,32) is closed and (9,27) is not.

The verdicts do not depend on Algorithm 1. The excluding points (8,4) = 4(2,1),
(9,6) = 3(3,2) and (12,6) = 6(2,1) are excluded by Proposition 3.29 directly.
The surviving points (9,3) and (12,3) satisfy a > 2b > 0 and are possible last
lower corners by Remark 3.19.

Source checks of the cited inputs:

- In GGV17 Theorem 7.6 the regular corners are indexed by increasing
  direction, so the starting corner ((8,28),(4,-1)) has index 0 and the
  (1,0)-corner has index 1. Items (2), (7) and (8) then give exactly
  l10(P) = R^{md}, d | gcd(8,40,8,28) and q0 | d, as the packet uses them.
  GGHV22 p. 4 cites item (5) for the same step under the reversed order.
- GGV17 p. 31 gives Dir(P) ∩ ](rho,sigma),(1,0)] ⊆ A(P), and Definition 6.2 and
  Remark 6.3 say that the starting corner is the unique type II.b corner, with
  its st below the diagonal. GGHV17a p. 14 says that a type II.a corner has
  A_{t+2} = A'_{t+1}. Together these justify "chain (8,40) -> (8,12)" in the
  perfect-cube case. If that corner were of type II.b instead, the next corner
  would be (8, m_lambda/m) = (8,28) and the contradiction would disappear. The
  argument therefore needs (1,0) to lie in A(phi P), and it does.

Notes outside the computation lens, neither blocking:

1. The proof starts from "type II.a". If the (1,0)-corner of P were itself
   the starting (II.b) corner with A1 = (8,28), then P1 = phi(P) from GGHV17a
   Theorem 2.20 is a standard pair with the same degrees and chain whose
   (1,0)-corner is of type II.a, and the argument applies to P1. One sentence
   would close this case.
2. GGHV17a section 2 derives the chains for a standard pair that is also a
   *minimal* pair. Whether the printed list covers every standard pair is part
   of H1, which the packet already states as an assumption.

## 3. Orevkov's equations (C6) — `review_computation_orevkov.py`, `_relax.py`, `_census.py`, logs

The equations were transcribed from the rendered p. 12-13 images and each
found solution is checked against every one of (8)-(15) separately:
(9) -Q2 = R2 - R1 D1 D2; (10) -x Qt2 = St1 - St2 Dt1 Dt2;
(11) D_j = d_j Dt_j, Qt2/Q2 = n1/m2 = n2/m1', St2 = n2/m = n/m2';
(12) k0 R1 = d1 + k1 D1 = m1' + k1' = m1, d2 + k2 D2 = m2;
(13) m1' = k1 + k0, m2' = k2 + 1; (14); (15) x = a + n; (16) degrees.

- Positive controls: there is no solution for N < 9. At N = 9 there is exactly
  one solution, Orevkov's (17), with degrees (64,48). The section 3 example
  (R1 = 3, D1 = 20, ..., a = 3) is found at N = 21.
- For N <= 300 there are 4173 solutions, the same count as the packet. Below
  maximal degree 100 there are exactly four: (64,48), (72,48), (96,72),
  (99,66). The (72,48) solution has St2 = 2 and the (96,72) solution St2 = 3;
  for the latter, k0 Dt1 Dt2 = 84. The ten solutions in [125,150] agree
  parameter by parameter with triage.log part 2.
- A second enumeration bounds the variables by maximal degree <= 150 through
  (16) instead of bounding N. It gives the identical 17 solutions, the largest
  with N = 45. Hence (75,50) and (84,56) are not produced **for any N**.
- Relaxing k1' >= 0, a >= 0, k1 >= 0, k2 >= 0 or R2 >= 1, singly or all at once,
  leaves the solutions below 100 unchanged.
- Census: N <= 60 gives 227 solutions, 124 of them with a = 1 and 67 with
  (a,n) = (1,2), exactly as in the series-A scope notes.

Repair for C6: replace "It misses solutions, or its transcription of (8)-(16)
is wrong where S2 > 1" with: "family.py enumerates Orevkov's printed (8)-(16)
faithfully (independent reproduction, also without the bound on N). The
printed system with (16) has exactly four solutions of maximal degree < 100,
as Orevkov says, but two of them have degrees (72,48) and (96,72) instead of
Moh's (75,50) and (84,56). Either the correspondence on p. 13 is not by
degrees, or (16) or the system as printed differs from what Orevkov's program
solved." The consequence also changes. The census numbers are correct counts
of the printed system. What fails is the use of the printed system as a list
of the one-dicritical cases with given degrees, so the "(140,56) is an Orevkov
solution" uses stay unsupported, now for that reason.

## 4. F9 (3,5) system (C7)

The following were checked by hand.

- 140 = sum over i = 2..9 of (3i+1).
- The edge-limit condition [x^9 y^3, f x^{-7}] = x(9y^3 f' + 21 y^2 f) = x gives
  f = y^{-2}/3. The j = 0 analogue 6y^2 f' + 8 y f = 1 gives y^{-1}/2, which is
  GGHV22's F_{-4} (p. 23).
- With D(x,y) = y^2 C(x/y, y), (D^r)_{-k} = y^{2r+k} (C^r)_{-k}. This gives the
  weights y^2, y^8, y^12, y^14 for r = 4, 1, -1, -2, and y^{17} F_{-7} = y^15/3.
- w_i = y^{i-3} P_{9-i} gives deg_y w_i <= 3i from the upper edge
  (9,3)-(0,21) of 3 Delta.
- phi3 ∘ phi2 ∘ phi1 maps the GGHV22 polygon to
  Delta = conv{(0,0),(2,0),(3,1),(0,7)}.

Repair: the 7 identities are necessary conditions only. GGHV22 also defines
F-hat to absorb the remaining negative powers without imposing the Jacobian
condition beyond the edge term. The stated problem also keeps only the upper
bounds deg_y w_i <= 3i and drops the lower edges of 3 Delta (before the shift,
y^{i-3} divides w_i for i >= 4) and the vertex conditions. An inconsistent
relaxed system would exclude F9 (3,5), given the assumed extension of
Proposition 4.4. A solution of the relaxed system would decide nothing. The
system was not decided here either; it is far beyond 2 minutes.

## 5. C8 and C2

C8: from GGHV22 pp. 4-5, I_M = 7 (2m)(1/7) = 2(j+2), which is 6 at j = 1, and
I_m = 1 - (-3+1) - 7(-9/7+1) = 5. The value delta = -3 of the single final
minor root is stated there with "one verifies" for j = 0. Its independence of
j was not checked, so the CONJECTURE label is right.

C2: the restriction-library rows say what the packet reports. GGV16
Remark 3.31 (p. 17) reads "B0 = (8,28) and B1 = (8,40) lead to A'0 = (8,4),
which is impossible", with no argument and no perfect-cube case. The same
remark does state an exception, "18 + 6k not a multiple of 30", for the
parallel (6,15) case, which supports the packet's point that a perfect-power
case needs separate treatment.

## Reproduce

```
python3 -I review_computation_rows.py      # 0.03 s
python3 -I review_computation_pllc.py      # 2.7 s
python3 -I review_computation_orevkov.py   # 1.4 s (N <= 300 and N-free, max deg <= 150)
python3 -I review_computation_orevkov_relax.py   # 0.4 s
python3 -B review_computation_census.py    # < 1 s
```

All computations are exact integer and rational arithmetic, so there is no
prime to vary. Independence comes from the separate transcription, the
N-free second enumeration and the literature controls.
