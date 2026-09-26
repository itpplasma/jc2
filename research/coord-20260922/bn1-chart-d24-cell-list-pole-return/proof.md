# bn1: the d=24 cells of the exact common TD/T chart, and where the G44 return stops

| Card | |
|---|---|
| Claim | In the exact original-plane common TD/T chart (row 8c (b2), same contract as C_20260923_ROW8C_COMMON_CHART_D22_FIRST_CELL) with d=deg_u P=24, the only cells are G=42 (A0=(12,30)), G=45 (A0=(12,33)), G=48 (A0=(12,36), five printed chains); in each, the normalizing inverse is affine (M=N=1, (p,q)=(1,0)) and G=G0. No cell is excluded here. |
| Status | Cell list: AUTHOR-PROOF composition of reviewed pieces plus finite arithmetic, EXACT-COMPUTATION-SCOPED (two table transcriptions agree; brute-force superset oracle; d<=22 regression reproduces the reviewed table). Per-cell E1 return: OPEN for all three G (section 4). Not reviewed. |
| Base | assigned origin/main 18ce45e3; read at local HEAD edefa694 (child of 18ce45e3, adds only stray packets). No git writes. |
| Cell | FA/08 row 8c (b2), exact common chart, d=24, g=12, u-degrees (24,36), 16<=G<=49. |
| Mechanism | [ALG] (arXiv:1708.07936v1) sec.5/6 raw corners + reviewed original u-degree transport G=aM+bN, g=ap+bq; standard-corner filter as a second route for 46<=G<=49. |
| Depends on | gghv-u-degree-transport-low (Luna IPWS); gghv-per-pair-scope-repair-low (normalization); row8c-d22-corner-low (C_20260923_ROW8C_D22_STANDARD_CORNER_FILTER, IPWS, general even d); common-chart-first-d22-low (method); ABH94 (prime G), Thm G16 (redundant here). |
| Trust points | Completeness of the printed [ALG] tables through max degree 150 (Algorithm 8 not replicated; bl4 replicates only the sec.5 family step). Text extraction pinned by sha256 in bm2-r8c-b2-d10-corner-transfer/sha256.txt. |
| Consumer | Chart floor: if all three cells fall, even d>=26; NQ carrier via d=2+2m1, h_N=3+7m1+4m2+m3 would give m1>=12, h_N>=87. Neither follows yet. |
| Control: C*xC pairs | Fail at the carrier line (P,Q in C[f,u], J in C*): they are not polynomial on A^2, so no standard pair / Thm 2.20. |
| Control: Danielewski A^2->Y_(l+1) | Fail at the same line: the target is not A^2, there is no output pair (P,Q) whose Newton data feed GGV Def 4.3. |
| Control: fold cusp W=(z^3+wz,w) | Fails J in C* (Jacobian 3z^2+w); Thm 2.20 needs [P,Q] in K^x. |
| Control: Briancon (no mate), RK maps | Briancon: no Q, no (2,3)-pair. RK (rational Keller maps on Omega subset C^2, r1-rk-controls-t123): not polynomial, fail at carrier. |
| Control: 3D (control-normalization.md) | Fails at GGV Def 4.3: no two-variable Newton polygon / (m,n)-pair; the census is plane-specific. |
| Controls (pole-return line) | multichart, formal nonstub, G44 face-only: not reached, since no d=24 return is claimed (section 4). |
| First gap | G45: the E1 w-top vertex is not 2A0 (2G=90<4d=96), so G44 original-frame s.3-4 does not give the upper face. G42 and all G48 chains: length>=2, so s.1's last-lower-corner clause (13) does not apply. |

## 1. Cell-list theorem and proof

Carrier and inputs exactly as in common-chart-first-d22-low s.1-2: TD(iv)+T give d=2g, deg_u Q=3g,
deg(P,Q)=(2G,3G), 16<=G<=4g+1; the reviewed normalization gives a standard (2,3)-pair with initial
corner (a,b), 0<a<b, G0=a+b, and inverse (A,B) with G=aM+bN, g=ap+bq in the ORIGINAL C[f,u], where
g>=G0 if p,q>0, g=a if (p,q)=(1,0), g=b if (p,q)=(0,1).

At d=24: g=12, G<=49, so 3G0<=3G<=147<=150 and every corner lies inside the [ALG] section 6 scope
("34 possible counterexamples with max(deg P, deg Q)<=150", p.27; swapped (m,n) retained, as there).
The ratio-2:3 raw rows with G0<=49 are (both orientations kept):

| G0 | 25 | 28 | 32 | 33 | 36 | 40 | 42 | 44 | 45 | 48 | 49 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A0 | (5,20) | (7,21) | (8,24) | (9,24) | (8,28),(9,27) | (8,32) | (7,35),(12,30) | (11,33) | (9,36),(12,33) | (8,40),(12,36) | (7,42) |

(The only other row with a (2,3)/(3,2) ratio, (10,40), has G0=50>49.) Every G0>=25>12=g, so
p,q>0 is impossible and g=12 is a corner coordinate. No corner has b=12; a=12 gives exactly
(12,30),(12,33),(12,36). Then G=12M+bN<=49 with b>=30 forces M=N=1, G=G0 in {42,45,48}.
This proves the list. Every other G in [16,49] is removed by the census + transport alone;
ABH (prime G) and Thm G16 are consistent but not needed at d=24.

Second route for 46<=G<=49 (row8c-d22-corner-low, IPWS for general even d): A0=(12,G-12), i.e.
(12,34),(12,35),(12,36),(12,37); only (12,36) is listed. It agrees with the census on G46-49.
The d10 packet's corollary (survivor (24,48) for 2d-2<=G<=2d+1) is reproduced.
H5-std and R-NM are not used.

Surviving cells (chains after A0 as printed, p.27-28; first transition computed in `edges.log`):

| cell | G | A0 | rest of chain | printed (m,n) | length | first direction | den of A1 |
|---|---|---|---|---|---|---|---|
| C42 | 42 | (12,30) | (16/3,10),(11/6,3) | (3,2) | 2 | (3,-1) | 3 |
| C45 | 45 | (12,33) | (11/3,8) | (2,3) | 1 | (3,-1) | 3 |
| C48a | 48 | (12,36) | (12,33),(11/3,8) | (2,3) | 2 | (1,0) | 1 |
| C48b | 48 | (12,36) | (9,24),(11/3,8) | (2,3) | 2 | (4,-1) | 1 |
| C48c | 48 | (12,36) | (21/4,9),(19/4,8) | (2,3) | 2 | (4,-1) | 4 |
| C48d | 48 | (12,36) | (21/4,9),(12/4,5) | (2,3) | 2 | (4,-1) | 4 |
| C48e | 48 | (12,36) | (12,30),(16/3,10),(11/6,3) | (3,2) | 3 | (1,0) | 1 |

Chart-side consistency: the u^24 column of P is f^72 b_24(f), so en10(P)=(24,72+t_24) and
2A0=(24,60),(24,66),(24,72): t_24=-12,-6,0, matching 2G=4d+t_24.

## 2. Scope of [ALG]; what d=26 needs

d=24 is the LAST even d whose whole chart range stays inside [ALG]: its G<=4g+1=49 gives 3G<=147<=150.
At d=26 (g=13, 16<=G<=53) the printed tables still decide G0<=50: no listed corner has a coordinate 13,
so every G<=50 is empty (and G50's forced corner (13,37) is absent). But G=51,52,53 have
3G=153,156,159>150, and the transport would only need corners (13,38),(13,39),(13,40) with M=N=1.
d=26 therefore needs a standard (2,3)-pair enumeration up to max degree 159 (an Algorithm 8 run with
v11(A0)<=53, or Astra Low's independent replication extended to that bound) or a d-uniform return lemma.
`cells.log` prints this (G in [51,53] flagged OUTSIDE table scope).

## 3. Computation and oracles (all under timeout 120, seconds)

`cells.py`: engine A = hand transcription of every ratio-2:3 row of sec.6; engine B = regex parse of
the pinned text extraction (sec.5 family A0 + sec.6 rows); the script asserts A=B and deg=max(m,n)*G0.
Oracle for the arithmetic: brute force over M,N>=1, 0<=p<=M, 0<=q<=N, (p,q)!=(0,0), WITHOUT the
three alternatives; at d=24 it returns exactly the same three cells (0 NOTE lines in `cells.log`), so the list
does not depend on the zero-weight Jacobian clause. Regression (`regression.log`): d=8..22 reproduce the
reviewed table (d14 G28, d16 G32, d18 G33/G36, d22 G44, others empty); at d=20 the superset shows
(5,20) with (p,q)=(2,0), correctly removed by that clause (the reviewed d20 = none).

## 4. Step 2: per-cell transfer of the G44 E1 return (no exclusion claimed)

G44 chain: original-frame s.1 (length-1 chain, clause (13), A0'), s.2 (auxiliary), s.3 (E1 w-top vertex
= 2A0 because 2G=4d), s.4 (Cor 7.4 propagation to the (1,-2) upper face X(X^2Y-r))^D), then the
polynomial consumer and the pole-return lemma (s=2, 0<p=2<D).

C48a-e (2G=4d, like G44). s.3 transfers arithmetically (scope of the imported forbidden slope-one theorem not rechecked): maxexp b_24=0, in_w(P)=b f^72 u^24 after the
forbidden slope-one theorem, and the f^3-part of c_35 dies by the bracket coefficient 72*35-24*108=-72!=0,
giving in_w(Q)=c f^108 u^36. FIRST NON-TRANSFERRING STEP: s.1. Every chain has length >=2, so A0'
is not the last lower corner and clause (13) with t=0 does not identify it; C48a/C48e start with a
(1,0) transition (a two-point top u-column after standardization), which the E1 chart does not
forbid (the column f^72 b_24(f) is unconstrained below f^72). The upper face, and hence D, is unknown.

C45 (length 1). s.1 transfers numerically (clause check against Thm 2.20 NOT redone here): direction
(3,-1), den(A1)=3, A0'=(12-k,33-3k) with 2k-21>0, k<=11 gives k=11, A0'=(1,0) (also with half-integral
k); the G44 multiplicity rule gives ell_(3,-1)(P)=c U^2(UV^3-alpha)^22. s.2 transfers
(`aux.log`, G44 oracle reproduced exactly): the unique polynomial auxiliary is F=UV h(t),
h=(t-1)(6561t^6-41553t^5+110808t^4-160056t^3+133380t^2-62244t+13832)/27664 (alpha=1), deg h=7; the
fractional-ring solve (`aux2.py`) returns the same F, so no auxiliary obstruction. Swapped starts: P (33,12),
F (22,8)=(2/3)(33,12), so q=3 and Cor 7.4 would propagate powers 6 (not 22-type).
FIRST NON-TRANSFERRING STEP: s.3. Here t_24=-6, the E1 w-top is contributed by j=22 (weight <=46) and
can sit at u^22 f^68, strictly above 2A0=(24,66) (42); the top form is c u^22 f^66(alpha f+beta u)^2
with beta!=0. So s.4's premise "2A0 uniquely maximizes every normal between (0,1) and (1,-1)" fails.

C42 (length 2, t_24=-12). Fails at s.1 (length 2) and s.3 (w-top ties j=20,21 at weight 42).

Remarks (hints, not claims). (i) For C45, if Cor 7.4's interval reached the (1,1)-face, power 6 would force
(alpha f+beta u)^2 to be a cube up to monomials, i.e. alpha=0 and a monomial top form u^24 f^66; this is
unverified. (ii) The residue step of the pole-return lemma is d-uniform: whenever nu(P)=-2 and D=v_(1,-2)(Pbar)>2,
the (1,-2)-face polynomial of Pbar in X^2Y vanishes at res(X^2Y)=-b3. What does not transfer is the
reciprocal polynomiality, which in G44 needed a single-root face; this is the connector team's uniform lemma.
Hostile controls (multichart family, formal nonstub, G44 face-only) are untouched because no return line is run.

## 5. Files

`cells.py`/`cells.log` (d=22,24,26), `regression.log` (d=8..20), `edges.py`/`edges.log` (first
transitions), `aux.py`/`aux.log` and `aux2.py` (auxiliary solves, G44 oracle). Written only in this directory.
Non-claims: no exclusion of any d=24 cell, no chart admission for arbitrary row-8c sources, no JC2.
