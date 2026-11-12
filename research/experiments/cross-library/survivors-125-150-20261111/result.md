# The GGHV survivors with maximal degree 125 to 150: triage

2026-11-11. Read base: `51d06110a`. Two independent reviews, [proof](review-proof.md) and
[computation](review-computation.md), both REPAIR; their repairs are not yet applied
to this text.
Script: `triage.py` (exact integer and rational arithmetic, 0.8 s), output
`triage.log`.

## Verdict

1. **List.** Guccione, Guccione, Horruitiner, Valqui (GGHV17a,
   arXiv:1708.07936v1, section 6, pp. 27-28) leave 34 rows with maximal
   degree at most 150. Ten have maximum below 125 (exactly the ten cases of
   GGHV22, arXiv:2204.14178v1, section 2, checked in `triage.log`). The other
   24 rows have maximum in [125,150]; one of them, family F11 with (m,n) =
   (2,5), degrees (56,140), belongs to another front. The remaining **23
   rows** form 12 unordered degree pairs (table in section 1).
2. **Existing exclusions.** None of the 12 degree pairs is excluded in the
   literature read or in the restriction library. One single row, the chain
   (8,40) -> (8,28) -> (11/4,7) with (m,n) = (3,2), degrees (144,96), is
   declared impossible in GGV16 (arXiv:1605.09430v2, Remark 3.31, p. 17;
   ledger entry GGV16-CORNERS-DISCARDED), without proof, and is nevertheless
   still printed in GGHV17a's list.
3. **New in this packet.** A written argument (section 4) that closes this row
   completely, including the case in which the cubic factor r of the
   (1,0)-leading form of P is a perfect cube. That case leads to the point
   (8,12), not to the point (8,4) that GGV16 name, and it needs one more
   input: the GGHV17a tables are complete. The
   same test narrows two further rows and is silent on a third. PROVED,
   conditional on the imported statements H1-H3 of section 4.
4. **Boundary structure.** The sources determine only the Newton-polygon
   chain of each row. They do not determine the number of dicritical
   components, missing primes or their indices. The one-dicritical census
   from Orevkov's equations, which the earlier packets used for this, fails a
   control against Orevkov's own count (section 3) and is not used here. No
   row is known to have one missing prime with a simple coordinate pole and
   index 2, so the method of the series-A packet (Wright's ring) does not
   apply to any row as it stands.
5. **Cheapest open row.** F9 with (m,n) = (3,5), degrees (84,140): the next
   member of the family whose first member (56,84) GGHV22 exclude. Their
   reduction gives a finite system: 140 polynomial coefficients, 4 constants
   and 7 polynomial identities in one variable (section 5). It was not decided
   here. The intersection-number test that excludes (56,84) does not exclude
   (84,140) (inference).

**Win gate.** Not met in substance. No degree pair leaves the list. The one
row that is closed was already claimed in GGV16. The two narrowings remove
sub-configurations of single rows, conditional on unreviewed imported
machinery. The control failure of section 3 refutes a bridge that the
one-dicritical census of the series-A scope notes and the census of the
(140,56) front rely on; this is the most useful output for other fronts.

## BEFORE / AFTER

Rows are complete chains of standard (m,n)-pairs in GGHV's sense; a
counterexample of given degrees normalizes to a standard pair whose degrees
need not be the same (repository note
`research/autonomous-20260923/gghv-corrected-scoped-results-low/proof.md`,
section 1). The rows below therefore classify standard pairs.

- BEFORE: 23 rows with maximum in [125,150] (F11 (2,5) excluded from this
  front), 12 unordered degree pairs.
- AFTER (conditional on H1-H3):
  - row L2 (8,40) -> (8,28) -> (11/4,7), (3,2) is removed;
  - row L2 (9,36) -> (9,24) -> (11/3,8), (2,3) survives only if the factor r
    of degree 4 of the (1,0)-leading form (section 4) is squarefree or has root
    pattern (3,1);
  - row L3 (12,36) -> (12,30) -> (16/3,10) -> (11/6,3), (3,2) survives only
    with d = 3 and r a product of two distinct linear factors;
  - 22 rows, still 12 degree pairs ({96,144} keeps five other rows).

## 1. The survivor rows

A0 is the corner (GGHV's v11(A0) = a+b equals the gcd of the degrees for
coprime (m,n)); further entries are the next corners of the complete chain as
printed, with a/l written as a fraction. Degrees are (m,n) times a+b. "GS"
means: reduce the row to a normal form with small Newton polygons and decide
the resulting polynomial system, as GGHV22 sections 4-6 and GGV
arXiv:1406.0886 section 5 do for the smaller cases. "VS" is the test of
section 4.

| row | chain | (m,n) | degrees | gcd | prior status | method | cost |
|---|---|---|---|---|---|---|---|
| F2 | (5,20), (1,0), (7/5,2) | (3,5) | (75,125) | 25 | none; first member (50,75) excluded by GGV arXiv:1406.0886 sect. 5 (as cited in GGHV22); archived attempt R26 (author-only, library rows Ac2, Cc6, Oc6) reached normal forms, no closure | GS | high: archived attempt ran to depth-36 endpoint systems |
| F7 | (6,15), (1,0), (7/3,4) | (2,7) | (42,147) | 21 | none | GS, no template | high |
| F8 | (6,15), (1,0), (8/3,5) | (3,7) | (63,147) | 21 | none | GS, no template | high |
| F9 | (7,21), (1,0), (11/7,2) | (3,5) | (84,140) | 28 | none; first member (56,84) excluded by GGHV22 sect. 3 and 6 | GS with GGHV22 Prop. 4.4 and sect. 6 as template | medium; section 5 |
| F24 | (8,24), (2,0), (14/4,6), (5/4,0), (19/8,3) | (3,4) | (96,128) | 32 | none; F22, same first corners, excluded by GGHV17a Prop. 6.1 | check whether a Prop. 6.1-type corner argument applies | unknown, not attempted |
| L1 | (7,35), (19/7,5) | (2,3) | (84,126) | 42 | none | GS | high |
| L1 | (7,42), (13/7,6) | (3,2) and (2,3) | (147,98), (98,147) | 49 | none | GS | high |
| L1 | (8,28), (7/4,3) | (3,4) | (108,144) | 36 | none | GS | high |
| L1 | (9,36), (17/9,4) | (3,2) and (2,3) | (135,90), (90,135) | 45 | none | GS | high |
| L1 | (11,33), (19/4,8) as printed | (2,3) | (88,132) | 44 | profile only: library row F18 excludes the G=44 cell on the common TD(iv)/T chart, chart admission open | GS | high |
| L1 | (12,33), (11/3,8) | (2,3) | (90,135) | 45 | none | GS | high |
| L2 | (8,40), (8,28), (11/4,7) | (3,2) | (144,96) | 48 | GGV16 Rem. 3.31, no proof | VS | **closed here** |
| L2 | (9,36), (9,24), (11/3,8) | (2,3) | (90,135) | 45 | none | VS narrows; then GS with GGHV22 Prop. 4.1 and Thm. 5.1 (row (9,27)) as template | medium-high |
| L2 | (10,40), (16/5,6), (23/10,3) | (3,2) | (150,100) | 50 | none | GS | high |
| L2 | (10,40), (18/5,8), (8/5,3) | (3,2) | (150,100) | 50 | none | GS | high |
| L2 | (12,30), (16/3,10), (11/6,3) | (3,2) | (126,84) | 42 | none | GS | high |
| L2 | (12,36), (12,33), (11/3,8) | (2,3) | (96,144) | 48 | none | VS silent | high |
| L2 | (12,36), (9,24), (11/3,8) | (2,3) | (96,144) | 48 | none | GS | high |
| L2 | (12,36), (21/4,9), (19/4,8) | (2,3) | (96,144) | 48 | none | GS | high |
| L2 | (12,36), (21/4,9), (12/4,5) | (2,3) | (96,144) | 48 | none | GS | high |
| L3 | (12,36), (12,30), (16/3,10), (11/6,3) | (3,2) | (144,96) | 48 | none | VS narrows | high |

"High" means no normal form exists yet; each would be a derivation of the
size of a section of GGHV22, followed by a system larger than theirs.

## 2. Search for existing exclusions

- Literature read (local PDFs): GGHV17a (section 1, section 2.1, Theorem
  2.20, sections 5-6), GGHV22 (sections 1-3, Propositions 4.1 and 4.4,
  section 6), GGV16 (Definitions 3.15-3.21, Propositions 3.26 and 3.29,
  Remark 3.31), GGV17 (Definition 6.2,
  Remark 6.3, Proposition 6.5, Theorem 7.6), GGHV 2018 v2 (introduction),
  Ramirez-Valqui 2025, Santibanez-Leal 2026 (abstract). arXiv API search for
  author Valqui (10 hits, newest 2025) and for degree-related JC abstracts:
  NOT FOUND, any exclusion of a pair with maximum at least 125.
- Restriction library: B7 (bound 125) and the gcd rows (g >= 16, g not prime,
  not 2p) hold for every row (gcds 21 to 50). Ac1 (ratio (2,3): g = 36 or
  g >= 42, author-only) is consistent with all (2,3) rows. F19 excludes all
  degrees (2h,3h) with h <= 58, hence every (2,3) row here, but only on the
  exact bb2 chart, whose admission is open. F18 excludes (88,132) only on the
  common chart.
- Proof graphs: the live graph has no GGHV node. The archive (`c63b7036`) has
  the R26 F2 nodes (no closure) and the chart-scoped G=44 nodes behind
  library F18; nothing on the other rows. Idea reservoir: no match beyond the
  Moh-bound entry.
- GGV16 Remark 3.31 (p. 17) also discards B0 = (6,15), B1 = (6,18+6k) and
  B0 = (9,21), B1 = (9,27); none of these is a row here.

## 3. Boundary structure, and a failed control

GGHV's chain gives, for one Newton-Puiseux branch at infinity, the corners and
the denominators l of the final corner. It does not count dicritical
components or missing primes, and no source read gives these numbers for any
row.

The earlier packets obtained one-dicritical data from an enumerator of the
integer solutions of Orevkov's equations (8)-(15) with degrees from (16)
(`../orevkov-family-pole-count-20261110/family.py`; Orevkov, jci-e.pdf,
section 2.4, p. 13). Orevkov states there that exactly four solutions have
maximal degree below 100 and that they correspond exactly to Moh's four
difficult cases, which are (64,48), (75,50), (84,56), (99,66) (GGV16, p. 1;
Heitmann, Cor. 2.26). COMPUTED (`triage.log`, part 4): the enumerator gives
(64,48), (72,48), (96,72), (99,66) below 100. It never produces (75,50) or
(84,56) for N <= 300. The solution it gives for (96,72) has k0 D~1 D~2 = 84
already, so no reading of (16) with a positive second term turns it into
(84,56).

REFUTED-BRIDGE, on the reading that Orevkov's correspondence is by degrees:
the enumerator is not a faithful list of Orevkov's solutions. It misses
solutions, or its transcription of (8)-(16) is wrong where S2 > 1 (both
deviating solutions have S2 = 2 or 3). Consequences outside this folder,
not acted on: the census "227 solutions, 124 with a = 1, 67 with
(a,n) = (1,2)" of the series-A scope notes, section 1, and every use of
"(140,56) is an Orevkov solution with (a,n) = (1,2)" inherit this defect.
For the record, the enumerator's matches in [125,150] are in `triage.log`,
part 2; all lie outside the shape its tree builder handles, and none has
(a,n) = (1,2) except (140,56).

## 4. The vertical-shift test

Notation (GGV17 = J. Algebra 471 (2017), read as arXiv:1401.1784v3). For a
direction (rho,sigma), l_{rho,sigma}(P) is the leading form, st and en its
first and last support points; (P,Q) is a standard (m,n)-pair in the sense of
GGV17 Def. 4.3; A0 = en_{1,0}(P)/m. Imported statements:

- H1. GGHV17a, section 6 tables are complete: every standard (m,n)-pair with
  max degree <= 150 has its complete chain of GGHV17a Theorem 2.20 among the
  printed rows. (This is the premise that makes the list a list of survivors;
  the algorithms were not rerun.)
- H2. GGV17 Theorem 7.6 (2), (3), (7), (8); Def. 6.2, Remark 6.3 and the
  inclusion Dir(P) in ](rho,sigma),(1,0)] contained in A(P) (proof on p. 31);
  GGHV17a Theorem 2.20 (items 7, 13) and Def. 2.2(3); the fact used in
  GGHV17a section 5 that y -> y + c preserves the leading forms of all
  directions strictly between (1,0) and (-1,0).
- H3. GGV16 Remark 3.20 (the polygon of an (m,n)-pair in L, read from (t,0)
  to its last corner below the diagonal, is an admissible chain) and
  Proposition 3.29 (no point p(n',n'-1), n' >= 2, is a possible last lower
  corner).

**Proposition (row L2 (8,40)).** Under H1-H3 no standard (3,2)-pair has the
complete chain (8,40) -> (8,28) -> (11/4,7).

*Proof.* At l = 1 the regular corners are ((8,40),(1,0)), of type II.a with
A'0 = st_{1,0}(P)/3 = (8,28), and ((8,28),(4,-1)), the starting triple: the
next corner (11/4,7) has denominator 4 and lies on the same (4,-1)-line,
v_{4,-1}(8,28) = 4 = v_{4,-1}(11/4,7).

Step 1. By Theorem 7.6(2), l_{1,0}(P) = R^{3d} with d maximal. For the
starting corner, en(F0) = (p0/q0)(8,28) with v_{4,-1}(en F0) = 4 - 1 = 3,
so p0/q0 = 3/4 and q0 = 4. By 7.6(8), q0 divides d; by 7.6(7), d divides
gcd(8,40,8,28) = 4. Hence d = 4 and R = c x^2 y^7 r(y) with r(0) != 0 and
deg r = (40 - 28)/4 = 3.

Step 2. Let c' be a root of r of multiplicity e and phi(x,y) = (x, y + c').
Then phi(P), phi(Q) have the same degrees and Jacobian, the same leading
forms in all directions strictly between (1,0) and (-1,0), hence the same
A0 = (8,40), and l_{1,0}(phi P) = phi(l_{1,0} P), whose first point divided
by 3 is (8, 4e).

- e = 1. The vertical edge of phi(P) now runs from 3(8,4), below the
  diagonal, to 3(8,40), above it, so (8,4) is the end point of the
  admissible chain of H3 (Remark 3.20), a possible last lower corner. But
  (8,4) = 4(2,1) is excluded by Proposition 3.29. This is GGHV22's argument
  for the row (8,32).
- r = (y - c')^3, e = 3. The first point is (8,12), above the diagonal, so
  (phi P, phi Q) is a standard (3,2)-pair (as in GGHV17a, section 5, for
  (6,9)). Its starting direction is not (1,0), since by Remark 6.3 the start
  of the starting edge lies below the diagonal; so (1,0) lies in A(phi P),
  ((8,40),(1,0)) is a regular corner of type II.a with A'0 = (8,12), and by
  Theorem 2.20 its complete chain starts (8,40) -> (8,12). Its degrees are
  (144,96), so by H1 that chain is printed. The only printed chain with
  A0 = (8,40) has second corner (8,28). Contradiction.
- r with root pattern (2,1) or (1,1,1) has a simple root: case e = 1.

QED. The pattern (3) is the case GGV16 Remark 3.31 does not mention: there
the shift leads to (8,12), not to (8,4), and only H1 closes it.

**The same test on the other rows with a vertical first edge** (all in
`triage.log`, part 3, with a faithful implementation of GGHV17a Algorithm 1
for the possible last lower corners, PLLC, up to x = 60; controls: (2,1),
(3,2), (6,3), (8,4) are not in PLLC as GGV16 Remark 3.31 states, no point
p(n',n'-1) is in PLLC, the row (8,32) is closed as in GGHV22, the open
(72,108) row (9,27) is not closed, as it must not be):

- L2 (9,36) -> (9,24) -> (11/3,8): q0 = 3, d = 3, r of degree 4. A double
  root shifts to (9,6) = 3(3,2), excluded by Proposition 3.29; r = (y-c')^4
  shifts to (9,12), not printed, excluded by H1. Survivors: r squarefree
  (shift gives (9,3), which is in PLLC) or r of pattern (3,1) (shifts give
  (9,3) and the diagonal point (9,9), not decided).
- L3 (12,36) -> (12,30) -> ...: q0 = 3, d in {3,6}. d = 6 gives r linear and
  the shift (12,6) = 6(2,1), excluded. d = 3 with r a square would make R a
  square, contradicting maximality of d. Survivor: d = 3, r with two simple
  roots (shift gives (12,3), in PLLC).
- L2 (12,36) -> (12,33) -> (11/3,8): q0 = 3, d = 3, r linear, shift
  (12,3) in PLLC: silent.

Status: PROVED (argument above), conditional on H1-H3; the arithmetic is
COMPUTED (`triage.py`). Not independently reviewed.

## 5. The cheapest open row: F9 with (m,n) = (3,5), degrees (84,140)

GGHV22 exclude the first member (56,84) of family F9 twice. The first proof
(section 3) uses I_M >= I_m from GGHV 2018, Theorem 7.3; their count gives
I_M = 2m with m = j + 2 and I_m = 5 with no dependence on j that I can see,
so for j = 1 the inequality reads 6 >= 5 and decides nothing (INFERENCE from
their computation, not recomputed). The second proof (Prop. 4.4 and
section 6) reduces to P, Q with [P,Q] = x and N(P) = 2 Delta,
N(Q) = 3 Delta, Delta = conv{(0,0),(2,0),(3,1),(0,7)}, and to a system for
the expansion P = C^2.

The same steps for j = 1, assuming that Prop. 4.4 holds for (m,n) = (3,5)
(its proof uses only q = 7 for the edge of direction (7,-2), which does not
depend on m, but its claim about the upper-left corner (0,7) was not
checked): P, Q in C[x,y] with [P,Q] = x, N(P) = 3 Delta, N(Q) = 5 Delta. Then
P = C^3 with l_{1,0}(C) = x^3 y, v_{2,1}(C) = 7, v_{1,-1}(C) = 2 (the
valuation induction of their Prop. 6.2 goes through with 3y^2 in place of
2y; checked by hand), and

    Q = C^5 + a4 C^4 + a1 C + a_{-1} C^{-1} + a_{-2} C^{-2} + F,   v_{1,0}(F) = -7,

after removing C^3 and C^0 by Q - a3 P - a0 and C^2 by P + const;
F_{-7} = y^{-2}/3 from [x^9 y^3, F_{-7} x^{-7}] = x (normalized Jacobian;
the j = 0 analogue gives their F_{-4} = y^{-1}/2). With D_k = C_k y^{2-k},
which lies in C[y] with deg D_k <= 9 - 3k, and the shift x -> x - D_2/3, the
conditions become: W := (x^{-3} D)^3 in z = 1/x is a polynomial
1 + w_2 z^2 + ... + w_9 z^9 with deg_y w_i <= 3i (140 coefficients), and
for k = 1, ..., 7 the coefficient of z^(15+k) in

    W^(5/3) + a4 y^2 z^3 W^(4/3) + a1 y^8 z^12 W^(1/3)
      + a_{-1} y^12 z^18 W^(-1/3) + a_{-2} y^14 z^21 W^(-2/3)

plus y^15/3 for k = 7 vanishes. Over C(y) these are 7 equations in 8
unknown polynomials, so, as for j = 0, the obstruction must come from
polynomiality and the exact degrees (vertex conditions), not from
elimination alone. A direct Groebner basis in the 144 unknowns is far beyond
the 2-minute limit; GGHV's route for j = 0 (eliminate to one identity in
K[y], then a divisibility and square argument) is the realistic one. Not
carried out.

## 6. Limits

- Everything rests on GGHV17a's tables and the GGV/GGHV machinery, imported
  and not re-proved (H1-H3); the repository's earlier scope note on
  normalization applies (rows classify standard pairs, not degree pairs of
  arbitrary counterexamples).
- Table entries "high" and "medium" are judgements from the size of the
  existing templates, not measurements, except for the system size in
  section 5, which is counted.
- The diagonal case (9,9) in row L2 (9,36) was not decided; a regular corner
  should not end on the diagonal (GGHV17a Prop. 2.5(2) gives
  v_{1,-1}(A') != 0 for regular corners), but I did not check that the
  shifted pair satisfies its hypotheses.
- F24 was not examined beyond noting the shared first corners with F22.
- The enumerator defect of section 3 was located (missing (75,50), (84,56)),
  not repaired.

## Files

| file | content |
|---|---|
| `result.md` | this report |
| `triage.py` | rows of GGHV17a section 6 with degrees and gcd; checks against GGHV22's ten cases; enumerator matches; PLLC (GGHV17a Algorithm 1) with controls; vertical-shift test; enumerator control against Orevkov's count |
| `triage.log` | output of `python3 triage.py` (0.8 s) |
