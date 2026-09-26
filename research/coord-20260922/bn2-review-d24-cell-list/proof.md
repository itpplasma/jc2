# Independent review: bn1 d=24 cell list of the exact common TD/T chart

| Card | |
|---|---|
| Claim reviewed | bn1 s.1: in the exact common TD/T chart at d=24 (g=12, 16<=G<=49) the only cells are C42 A0=(12,30), C45 A0=(12,33), C48 A0=(12,36) (five printed chains); M=N=1, (p,q)=(1,0), G=G0; every other G in [16,49] is removed. |
| Verdict | INDEPENDENT-PASS-WITH-SCOPE (cell list, s.1 and s.2 arithmetic). Secondary s.1/s.4 items: arithmetic PASS, imported theorem applications NOT reviewed (see s.4). |
| Evidence status | AUTHOR-PROOF composition + EXACT-COMPUTATION-SCOPED, now with this fresh independent pass. Reviewer does not change any status file. |
| Base commit | frozen 94a2552d; HEAD at review 7a64bc9b (`git diff 94a2552d HEAD` empty on the packet). Packet card's base 18ce45e3 differs; all dependency dirs are unchanged 18ce45e3 -> 94a2552d (checked), so harmless. |
| sha256 | proof.md 24a04bbab8c1a6784fadb5c2145d7edf481cb15b3b31237f70beacc66cd51f91; cells.py 3bc81b85c5e8b399737ce7341e0b3a24ebeeba5215ab51825c96942fd6951165; edges.py 2ee6f8283d96b9e191f2f5d5b199738ab01ab23547e3bc1e3760c89da5fa525b; aux.py c15619ae15aeaf647951bba0ae420df7ce69bc285dcd41fd479d21caba505be1; aux2.py 33a4e688111d9783d951b63c6f29bfe872f9b080ac45936390092b9e44294661 |
| Cell | FA/08 row 8c (b2), exact common chart, d=24. |
| Mechanism | [ALG] (GGHV arXiv:1708.07936v1) printed sec.5/sec.6 corners + reviewed u-degree transport G=aM+bN, g=ap+bq; corner rule A0=(d/2,G-d/2) as second route for 46<=G<=49. |
| Depends on | C_20260923_ROW8C_COMMON_CHART_D22_FIRST_CELL (method); gghv-u-degree-transport-low (Luna IPWS, formulas d-uniform); gghv-per-pair-scope-repair-low; C_20260923_ROW8C_D22_STANDARD_CORNER_FILTER (IPWS per adjudication-20260923 s.(3)); Theorem T (G<=4g+1). |
| Trust scope | Imported as printed-table trust: completeness and correctness of the [ALG] sec.6 list (34 rows, max degree<=150) and sec.5 families; Algorithm 8 not replicated (only the G16 row / sec.5 family step independently replicated elsewhere). The transport review checked census completeness only for G0<=45; rows G0=48,49 ((8,40),(12,36),(7,42)) rest on the printed table alone. |
| First bad bridge | None found in s.1. |
| Controls | C*xC, Danielewski A^2->Y_(l+1), RK maps: fail at the carrier (P,Q polynomial on A^2 with J in C*; no GGV Def 4.3 (m,n)-pair). Fold cusp: fails J in C* (J=3z^2+w). Briancon: no mate Q, no (2,3)-pair. 3D control: no two-variable Newton polygon for Thm 2.20. All fail at the carrier/Thm 2.20 entrance line of s.1, before the census. |
| Non-claims | No d=24 cell is excluded by this list; per-cell E1 return is OPEN for C42, C45, C48a-e; no chart admission; no JC2. |
| Consumer | Chart floor (even d>=26 if all three cells fall); d=26 needs a census beyond max degree 150 (G=51..53). |
| Next | Per-cell E1 return (bn1 s.4 first gaps stand as stated); Algorithm 8 replication to v11<=53 for d=26. |

## 1. Independent reconstruction (written before reading cells.py)

`enum.py` (this directory) hand-transcribes from the pinned text extraction
(`bm2-r8c-b2-d10-corner-transfer/alg-sec{5,6}-*.txt`, hashes match `sha256.txt`):
all 24 sec.5 families with their (m(j),n(j)) formulas, and ALL 34 sec.6 rows (not only
ratio 2:3). Internal oracles asserted by the script:

- row count = 34 = the printed "34 possible counterexamples" (p.27);
- every printed max degree equals max(m,n)*v11(A0) (34/34);
- every sec.5 family member with {m,n}={2,3} at ANY j (scanned j<200) is j=0 of
  F2,F3,F9,F17,F22, exactly the five family rows in sec.6's first table
  (F18-F21 are not ratio 2:3 anyway).

Independent source cross-check: a fresh `helpy pdf read` text extraction of the pinned
PDF `gghv-per-pair-scope-repair-low/sources/1708.07936v1.pdf`
(sha256 e04e3bfd88c62346c467ec7c32f5bb236cdcb2ee4796525408c0c8d68632fcdb), pp.27-28,
agrees row by row with the pinned text on all 34 table rows (diff empty).

Ratio-2:3 corners (a,b), a<b, G0=a+b<=50: (5,20),(7,21),(7,35),(7,42),(8,24),(8,28),
(8,32),(8,40),(9,24),(9,27),(9,36),(10,40),(11,33),(12,30),(12,33),(12,36).

Filters applied (exactly those stated): g=d/2, 16<=G<=4g+1; G=aM+bN, M,N>=1;
g=ap+bq with 0<=p<=M, 0<=q<=N, (p,q)!=(0,0); admissible iff p,q>0 or (p,q) in
{(1,0),(0,1)} (zero-weight Jacobian clause: q=0 forces B=beta f+gamma, A=alpha u+h(f),
per the transport review). A superset run drops the clause.

Output (`enum.log`), d=8..26:

| d | cells (G, A0, M, N, p, q) | superset-only |
|---|---|---|
| 8,10,12 | none | none |
| 14 | (28,(7,21),1,1,1,0) | none |
| 16 | (32,(8,24),1,1,1,0) | none |
| 18 | (33,(9,24)), (36,(9,27)), both 1,1,1,0 | none |
| 20 | none | (5,20),(p,q)=(2,0) at G=30,35,40 |
| 22 | (44,(11,33),1,1,1,0) | none |
| 24 | (42,(12,30)), (45,(12,33)), (48,(12,36)), all 1,1,1,0 | none |
| 26 | none within G<=50; G=51..53 outside table scope | none |

The d<=22 rows reproduce the reviewed C_20260923_ROW8C_COMMON_CHART_D22_FIRST_CELL
table exactly (d14 G28, d16 G32, d18 G33/G36, d22 G44, others empty; the d20 superset
entry is removed by the zero-weight clause, as in the reviewed transport). At d=24 the
superset adds nothing, so the list does not depend on the zero-weight clause.

Hand proof (agrees): every ratio-2:3 G0>=25>12, so p,q>0 is impossible; no corner has
b=12; a=12 gives exactly (12,30),(12,33),(12,36); then 12M+bN<=49 with b>=30 forces
M=N=1, G=G0. Table scope: 3G0<=3G<=147<=150.

Second route (corner rule, IPWS per adjudication s.(3), general even d): G=46..49 needs
A0=(12,34),(12,35),(12,36),(12,37); only (12,36) is listed. Agrees; also reproduces the
d10 packet's survivor (24,48) and the d22 filter (only (11,33) at G=42..45).

## 2. Comparison with the packet

After my run I read `cells.log`, `regression.log`, `edges.log`: identical survivor
sets, (M,N,p,q), corner-filter lines, superset NOTE lines and d=26 scope flags. My chain
table (first direction, den A1, length) matches bn1 s.1 for all seven chains:
C42 (3,-1)/3/len 2; C45 (3,-1)/3/len 1; C48a (1,0)/1/2; C48b (4,-1)/1/2;
C48c,d (4,-1)/4/2 ((12/4,5)=(3,5) as printed); C48e (1,0)/1/3. Printed (m,n) match.

## 3. Chart-side consistency (t_24)

The u^24 column of P=sum b_j(f)L^j, L=f^3u+f^-2 beta(f), comes only from j=24:
f^72 b_24(f), so en10(P)=(24,72+t_24). With (p,q)=(1,0) the inverse is triangular
(A=alpha u+h(f), B=beta f+gamma), and the transport review shows the top u-column of
R(A,B) is alpha^c r_c(beta f+gamma): its top f-exponent is preserved. With Thm 2.20
item 6, 2A0=en10, hence t_24=2G0-96=2G-4d = -12,-6,0 for G=42,45,48. PASS; it is also
consistent with the chart bound t_24<=min(2,2G-4d) (equality).

## 4. Secondary claims (s.4)

- C45 A0'=(1,0): lattice points (12-k,33-3k) on the (3,-1) edge with v_{1,-1}=2k-21>0
  and nonnegative y force k=11. Arithmetic PASS; consistent with the printed A1=(11/3,8)
  on the same line. Thm 2.20 clause (13) applicability: not reviewed (packet flags it).
- C45 auxiliary: `auxcheck.py` plugs the printed h (deg 7) into F=UV h(UV^3),
  R=U^2(UV^3-1)^22 and verifies F_U R_V - F_V R_U = R exactly (sign -R fails); the G44
  oracle h=-(t-1)(11t-13)/52 passes the same plug-in. Uniqueness (reviewer argument):
  two solutions differ by a quasi-homogeneous F' of (3,-1)-weight 2 with [F',R]=0, so
  F'^3=cR, i.e. F'=c'U^(2/3)(t-1)^(22/3), not polynomial; hence F is unique. PASS.
  Swapped start (22,8)=(2/3)(33,12): arithmetic PASS; the Cor 7.4 "power 6" remark is a
  hint, not reviewed.
- C48 slope-one step: 72*35-24*108=-72 PASS (arithmetic); t_24=0 at G48 PASS. The
  imported forbidden slope-one theorem at d=24 scope: not reviewed (packet says so).
- s.4 first-gap statements (C45 s.3: u^22 f^68 top monomial allowed since the square
  form u^22 f^66(alpha f+beta u)^2 with t_24=-6 forces beta!=0 and leaves alpha free;
  C42/C48 s.1: chains of length >=2) are correctly stated as non-transfers, not claims.

## 5. Minor provenance notes (not bridges)

The packet's Base line (18ce45e3/edefa694) does not name the frozen 94a2552d; no
dependency file changed in between. The "Trust points" row should add that the
transport review's census-completeness check stopped at G0<=45, so G0=48,49 rows are
printed-table trust only.

## 6. Files

`enum.py`/`enum.log` (independent enumeration, table oracles, chains, t_24, bracket),
`auxcheck.py`/`auxcheck.log` (auxiliary plug-in). All under `timeout 120`, < 5 s each.
Reviewer wrote only in this directory (harness-assigned; the task text named
`bn1-.../review-opus/`, not used to respect the single assigned directory).
