# Proof review: GGHV survivors with maximal degree 125 to 150

2026-11-11. Independent hostile review (proof lens) of `result.md`, `triage.py`,
`triage.log` in this folder. Reviewer files: `review_proof_orevkov.py` (+ `.log`),
`review_proof_L3.py` (+ `.log`). Nothing else was edited.

## Verdict: REPAIR

| claim | verdict | one line |
|---|---|---|
| C1 | REPAIR | data correct; the claim's own row breakdown sums to 27, not 24 |
| C2 | PASS | no exclusion found; GGV16 Rem. 3.31 quote checked |
| C3 | PASS (conditional) | re-derived; H1 can be dropped (GGV17 Thm 7.11) |
| C4 | PASS (conditional) | re-derived; H1 really needed for the quartic pattern |
| C5 | REPAIR | the stated L3 survivor is excluded one level deeper: row L3 closes; control mislabelled |
| C6 | INVALID | the enumerator is faithful; the localisation of the defect is refuted |
| C7 | REPAIR | "equivalently" unsupported; the stated system drops the lower-edge constraints |
| C8 | PASS | correctly labelled inference |

Corrected AFTER (same imports, see C3 and C5): rows L2 (8,40) and L3 (12,36) are both
removed, and neither removal needs H1 (completeness of the GGHV17a tables). Row L2 (9,36)
is narrowed as stated, and its quartic case still needs H1. That leaves 21 rows and
still 12 degree pairs, because {96,144} keeps the four L2 (12,36) rows. The L3
closure does not appear in GGV16 Rem. 3.31, GGHV17a or GGHV22. It is new as far as the
literature read here goes, and it needs its own independent reconstruction before
promotion.

## C1 (COMPUTED): REPAIR

Checked against GGHV17a pp. 25-28 (text) and GGHV22 p. 3: there are 34 rows, the 10 rows
below 125 are exactly GGHV22's table, the 12 unordered pairs are correct, and the gcds
are 21 to 50, none of them p or 2p. The error is in the
breakdown, "nine length-1 chains; eleven length-2 chains with max >= 125", which uses the
table sizes. In [125,150] there are **8** length-1 rows ((8,28)(11/4,7) (3,2) has max 108)
and **9** length-2 rows ((8,32) and (9,27) are below 125): 6 + 8 + 9 + 1 = 24.
Also state that GGHV17a p. 27 lists only the (m,n) satisfying their (3.17); the swapped
(n,m) case of every row is implied, not printed. Unordered degree pairs are unaffected.

## C2 (OPEN): PASS

GGV16 p. 17 reads "B0 = (8,28) and B1 = (8,40) lead to A'0 = (8,4), which is
impossible". It gives no proof and does not mention the cube case. Library F18/F19/Ac1/B7
and the archived graph (`c63b7036`) contain nothing that excludes a row in [125,150].

## C3 (PROVED, conditional): PASS

The argument was re-derived step by step from the primary statements:
- GGV17 Thm 7.6(3),(7),(8): q = 4 at the starting corner (8,28) in direction (4,-1),
  4 | d, and d | gcd(8,40,8,28) = 4, so d = 4, R = c x^2 y^7 r(y), deg r = 3 and r(0) != 0.
- Simple root: the shifted pair is an (m,n)-pair (GGV17 Def. 4.3). Its corner
  st_{1,0}/m = (8,4) = 4(2,1) lies below the diagonal, so GGV16 Rem. 3.20 makes it a
  possible last lower corner, which Prop. 3.29 (p ≥ 1, n' ≥ 2) forbids. This is the
  same step as GGHV22 p. 4 for (8,32).
- Cube: the shifted pair is standard (GGV17 Def. 4.3), so ((8,40),(1,0)) is a regular
  corner (GGV17 Def. 5.5) and GGHV17a Thm 2.20(6),(13) give a chain starting
  (8,40) -> (8,12). No such chain is printed, for either (m,n) orientation.

Two improvements:
1. **H1 is avoidable.** The starting corner A of the shifted pair lies on the lower
   boundary at or below (8,12), where x+y strictly decreases, so v11(A) ≤ 20. GGV17
   Thm 7.11 then forces A = (4,12) with direction (4,-1). That is impossible, because
   points strictly below (8,12) have y < 12, and A = (8,12) has v11 = 20, which is not
   > 20. This is the route GGHV17a p. 26 takes for (6,9), using Prop. 6.5 in place of
   Thm 7.11.
2. The implied swapped (2,3) row is closed by the same argument, since m enters only as a
   factor.

## C4 (PROVED, conditional): PASS

Re-derived: q = 3, d = 3, R = x^3 y^8 r with deg r = 4. All five root patterns were
checked; (9,6) = 3(3,2) is excluded by Prop. 3.29. In the quartic case the shift gives
(9,12) with v11 = 21 > 20, so Thm 7.11 does not apply and H1 is genuinely used. The
surviving patterns are as stated. The extra divisibility used for C5 gives nothing here,
because j = 1.

## C5 (PROVED): REPAIR

The claimed survivor "d = 3, r with two simple roots" for row L3
(12,36) -> (12,30) -> (16/3,10) -> (11/6,3) is excluded by the imports the packet
already uses, applied one level deeper (`review_proof_L3.log`):
- This chain has j = 2. GGHV17a Thm 2.20(3),(5),(6) gives an (m,n)-pair (P2,Q2) in
  L^(3) with regular corners A0 (1,0), A1 (3,-1) and A2 (2,-1), A2 of type II.
- GGHV17a Rem. 2.24, which is GGV17 Thm 7.6(5),(8) applied to (P2,Q2), gives
  q1 = 3 | d_0^(2) and q2 = 2 | d_0^(2). By (2.9), d_0^(2) divides
  gcd(36-30, 36, 30, 12·3, 12·3) = 6. Hence d_0^(2) = 6 (also forced by (2.8), Ω ≥ 2).
- Thm 2.20(4) gives l_{1,0}(P2) = l_{1,0}(P). From l_{1,0}(P) = R^18 with R ∈ L^(3)
  (1,0)-homogeneous, 18·deg_x R = 36 gives deg_x R = 2, so R = x^2 y^5 s(y) ∈ L with
  deg s = 1. Hence d = 6 in L as well.
- The shift by the root of s gives st_{1,0}/m = (12,6) = 6(2,1), excluded by Prop. 3.29.

So **row L3 is closed** under H2 (extended to Thm 2.20 items 3-6, Rem. 2.22/2.24 and
GGV17 Thm 7.6 in L^(3)) together with H3, and without H1.

The control is also mislabelled. The text says "the open (72,108) row (9,27) is not
closed, as it must not be", but GGHV22 Thm 5.1 (section 5) discards (9,27). The case
GGHV22 leave open is (8,28), Prop. 4.3; compare library B7. The negative control is
therefore vacuous. It does no harm, but it should be relabelled.

## C6 (REFUTED-BRIDGE): INVALID

I re-ran `triage.py` and its output is identical. I then re-enumerated Orevkov's
system (8)-(16) without `family.py`, working from the rendered pp. 12-13: equation (10)
reads -x Q~2 = S~1 - S~2 D~1 D~2, and (11) includes S~2 = n2/m = n/m'2. Every printed
relation is checked literally, including both halves of (14).
Result (`review_proof_orevkov.log`, 0.3 s):
- Below 100 there are **exactly four** solutions, which matches Orevkov's printed count:
  (64,48), (72,48), (96,72), (99,66). These are the same as `family.py`.
- Up to max degree 150 the two solution sets are identical (17 ordered, 15 unordered
  pairs), and k'1 ≥ 1 throughout.
- (140,56) is a solution with N = 12, a = 1, n = 2.

The enumerator is therefore a faithful census of the printed system. The diagnosis "it
misses solutions, or its transcription is wrong where S2 > 1" is refuted, and so is
"census unreliable", insofar as it blames the enumerator. What survives is narrower:
on the degree reading, Orevkov's sentence that the four solutions "correspond exactly"
to Moh's cases (max 64, 75, 84, 99) conflicts with his own printed system, since
(72,48) and (96,72) are solutions while (75,50) and (84,56) are not. Either the
correspondence is not by degrees, or that sentence is wrong. The open point for
downstream users is scope: what a solution of this system means for a Keller pair. It
is not the reliability of the enumerator.

Repair text: "The printed system has exactly the four sub-100 solutions Orevkov counts,
but two have degrees that are not Moh's cases. The enumerator is faithful (independent
re-enumeration, identical up to degree 150). Using its census as a list of JC-possible
one-dicritical degrees needs a separate justification."

## C7 (OPEN): REPAIR

F_{-7} = y^{-2}/3 checks out: [x^9 y^3, c y^-2 x^-7] = 3c·x. The count
Σ_{k=2..9}(3k+1) = 140 is also right for the stated ansatz. But "Equivalently" is not
supported. With D(x,y) = y^2 C(x/y, y), the coefficients before the x-shift are
w_k = y^{k-3} P_{9-k}(y). The lower edge of 3Δ (exponent pairs (i,j) with j ≥ i-6)
therefore forces y^{k-3} | w_k for k = 4..9, and the vertices of 3Δ force some
coefficients to be nonzero. The stated system keeps only deg_y w_k ≤ 3k. It is a
relaxation (necessary conditions), not an equivalent problem; with the divisibility
imposed, the count for k = 2..9 before the shift is 119. After the shift
x -> x - D2/3 these constraints become conditions that are not recorded. Keep the
status OPEN, call the system a relaxation, and add the transported support
constraints before anyone attempts to decide it.

## C8 (CONJECTURE): PASS

I_M = 2(j+2) as in GGHV22 p. 4, and I_m = 5 is taken from their j = 0 count. Whether
I_m is independent of j is unverified, as the claim itself says.

## Reproduced

- `triage.py` re-run (identical log).
- `review_proof_orevkov.py 100` and `151`: independent enumeration of Orevkov (8)-(16).
- `review_proof_L3.py`: q, D and d data at levels i ≤ j for the four vertical-first-edge
  rows.

Primary sources read: GGHV17a pp. 1-4, 11-17, 19-21, 25-28; GGV16 pp. 12-17; GGV17
pp. 15-17, 20-21, 41-42, 45-47; GGHV22 pp. 2-5, 8-14; Orevkov jci-e pp. 12-13 (rendered).
