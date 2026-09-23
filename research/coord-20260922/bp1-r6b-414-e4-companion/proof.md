# Actual (4,14), I=1: the eleven e>=5 residual cells

**Superseded, 24 September 2026.** The same eleven cells and the full actual
`(4,14), I=1` profile are closed by the independently reviewed
`C_20260923_R6_414_FULL_I1_EXCLUSION` at
`research/autonomous-20260923/astra-r6-414-ege5-uniform/`. This packet is
retained as an earlier author proof and computation record; its separate
Lemma N has not been independently reviewed and supplies no additional
frontier claim.

| field | value |
|---|---|
| CLAIM | No actual complete irreducible (4,14), I=1 Keller source exists in any of the 11 cells (j,e)=(1,8),(1,12),(3,7),(5,6),(5,8),(5,9),(7,5),(11,6),(17,5),(17,6),(17,7). With the reviewed e=4 result (7fd12672) this empties the 17-cell FA/24 G>=3 residue, so the actual (4,14), I=1 R6(b) sector is closed at every level j. |
| STATUS | AUTHOR-PROOF (hand proof for every cell, s.3-4) + EXACT-COMPUTATION-SCOPED (two engines, s.5). Unreviewed. New ingredient: Lemma N (N divides every outer edge degree), used only at (5,8). |
| BASE | assigned e7880e11; origin/main read at 7fd12672 (adds the reviewed e=4 packet, which already closes the six e=4 cells this task named first). |
| CELL | FA/24 s.3 R6(b): (4,14), I=1, the 11 G>=3 cells with e>=5 left after C_20260923_R6_414_E4_ACTUAL_SOURCE_EXCLUSION. |
| MECHANISM | Same actual S3 source star as e=3/e=4: cap equation, T(2,7) companion Euler equation, ordinary parity, plus (U2) D<=7L/4, (U3) the reviewed N=1 same-edge lattice lemma q_i|j, (U4) Lemma N. |
| DEPENDS | C414 s.1-3 (Opus IPWS); C_..._R6_414_SMALL_GCD_... (Luna IPWS); C_..._R6_414_E3_... (Luna IPWS); C_..._R6_414_E4_... (Astra IPWS; its review line 127 scopes the lattice lemma to every N=1 same-edge case); source bridge Theorem A + CAP-SI + Bridge B (reviewed, all odd j<28 at s=7). C414 s.4 NOT used. |
| CONTROLS | C*xC pairs: no A1-normalized (4,14) nonproper component; fail at s.1 (source-bridge entrance). Danielewski A2->Y_(l+1): target not Spec C[P,Q], no plane end link / S3 source filling; fail at s.1 (Bridge B). Fold W=(z^3+wz,w): proper, empty nonproper divisor; fails the hypothesis. Briancon (no mate): no Keller cover of the end link, no star; fails at s.1. 3D control: no plane curve, no S3 boundary; fails at s.2 (S3 homology b=0, v<=1) and s.4 (splice lattice). RK/Kulikov-type sources: boundary not S3; fail at s.2. |
| FIRST GAP | None inside scope (pending fresh review). Lemma N is new (s.4) and is the only step not covered by an existing review. |
| DIM-2 INPUT | The original source boundary S3: torsion-free H1 of each embedded piece (b=0, v<=1) and the marked torus-splice lattice. |

## 1. Carrier and cell data

Carrier: the original finite normalizer A2 -> Y -> Spec C[P,Q] and its
source S3, with the literal cap C_(2,a)(T(2,7)) and full retained
cable/companion star supplied, for every odd j<28 at s=7, by the reviewed
SP1/SP3 -> CAP-SI -> Bridge B chain (as in the e=3, e=4 packets). Data:
a=28-j, B=17-j, G=gcd(e,B) (G=e if B=0), N=e/G, A=B/G.

| (j,e) | B | G | N | A | route |
|---|---:|---:|---:|---:|---|
| (1,8) | 16 | 8 | 1 | 2 | U3 |
| (3,7) | 14 | 7 | 1 | 2 | U3 |
| (7,5) | 10 | 5 | 1 | 2 | U3 |
| (11,6) | 6 | 6 | 1 | 1 | U3 |
| (5,6) | 12 | 6 | 1 | 2 | U3 + parity of k |
| (1,12) | 16 | 4 | 3 | 4 | U2 + records |
| (5,9) | 12 | 3 | 3 | 4 | records |
| (5,8) | 12 | 4 | 2 | 3 | Lemma N |
| (17,5),(17,6),(17,7) | 0 | e | 1 | 0 | fibre filling, s.3.4 |

## 2. Equations used (all from reviewed packets)

(1) cap, B!=0: 4b+2(t-1)+v = G-k, 0<=k<=G, t>=1 outer boundaries (one
    companion per outer boundary); S3 homology gives b=0, v<=1, v=0 if |A|
    is even. B=0 (Bridge B fibre filling): b=v=0, k=e-2t+2.
(2) companions: L_i=n_i q_i, D_i=n_i(q_i+r_i), sum L_i=N(G+k),
    sum D_i=2e, 9r_i=5q_i+E_i, E_i in {14,7,2,-5}.
(3) ordinary parity: r_i=0 forces q_i=1, D_i=L_i=n_i odd (x^2=h0).

Records. 5q+E = 0 mod 9 gives q = 1,4,5,8 mod 9. Nonordinary records
(r>0) with D<=24: (q,r)=(4,3),(5,3),(8,6),(10,5),(13,8),(14,8); q=1
forces r=0. So every nonordinary companion has q_i>=4 and n_i r_i>=3.

(U1) Some companion is nonordinary. Else sum D=sum L, so N(G+k)=2NG,
     k=G, t=1 and v=0 by (1) (B=0: k=e gives t=1): one ordinary companion
     of even degree 2e, contradicting (3). (This is the reviewed e=3 step.)
(U2) D_i <= 7L_i/4: r/q=(5q+E)/(9q)<=3/4 iff E<=7q/4, true on each
     residue class (equality only at (4,3),(8,6)). Hence 8G<=7(G+k).
(U3) N=1, B!=0: q_i | j for every companion (reviewed e=4 lattice
     lemma: h_C and n_i h_0 lie in the edge lattice, det = n_i j).

## 3. Hand proofs, cells not needing Lemma N

3.1 N=1, j in {1,3,7,11}: (1,8),(3,7),(7,5),(11,6). By U3 q_i | j. The
odd divisors of 1,3,7,11 are 1,3,7,11; none is = 4,5,8 mod 9 except 1.
So every q_i=1, r_i=0: all companions ordinary, contradicting U1.

3.2 (5,6). A=2 so v=0, 2(t-1)=6-k, k even. U3: q_i in {1,5}; q=5 records
have D=8n<=12, so n=1, (L,D)=(5,8), at most one such companion. By U1
exactly one; the ordinary rest has sum L = sum D = 12-8 = 4. Then
sum L = 5+4 = 9 = 6+k, k=3 odd. Contradiction.

3.3 (5,9): G=3, N=3, A=4, v=0, (k,t) in {(3,1),(1,2)}. (3,1) is the U1
case. (1,2): sum L=12, sum D=18, sum n r=6, two companions. One
nonordinary with n r=6 is (4,3,n=2) (L,D)=(8,14), (5,3,2) (10,16) or
(8,6,1) (8,14); the ordinary partner would have L=D=4,2,4: even. Two
nonordinary with n r=3 each have (L,D) in {(4,7),(5,8)}: sum L<=10!=12.
(1,12): G=4, N=3, v=0, (k,t) in {(4,1),(2,2),(0,3)}. (4,1): U1. (0,3):
U2 needs 8G<=7G, false. (2,2): sum L=18, sum D=24, sum n r=6; the
nonordinary+ordinary options leave ordinary (L,D)=(10,10) or (8,8):
even; two n r=3 records give sum D<=16!=24.

3.4 j=17, B=0, e in {5,6,7}: N=1, sum L=2e-2t+2, sum D=2e, so
sum n_i r_i = 2t-2. A record with n r>=5 has D>=14=2e_max, forcing t=1
and sum n r=0: impossible. So s nonordinary companions have n r=3,
D in {7,8}, and with o ordinary ones 3s=2(s+o)-2, s=2o-2. U1 needs s>=1,
so o>=2, s>=2, and sum D >= 7s+o = 15o-14 >= 16 > 14 >= 2e. Contradiction.
No division by B and no lattice step is used here.

## 4. Lemma N and the cell (5,8)

**Lemma N.** On the actual source star with B!=0, every outer edge degree
of the distinguished cable lift C_* satisfies N | L_i; more precisely h_C
has order exactly N in the edge quotient Z^2/Lambda_i.

*Proof.* Bridge B gives rho(h_C)=rho(m_1)^B on the missing orbit of size
e, where rho(m_1) is an e-cycle; its cycles there have length
e/gcd(e,B)=N. The missing sheets are sheets of the connected lift C_*
(the same fact the reviewed e=4 lemma uses at N=1). h_C is central in the
cable-space group and that group acts transitively on the sheets of C_*;
a central element of a transitive permutation group has all cycles of
equal length, so h_C has cycle length N on every sheet of C_*. The sheets
of the i-th outer torus lift are sheets of C_*, and pi_1(T_0)=Z^2 acts on
them transitively through the abelian quotient Z^2/Lambda_i of order L_i,
where the cycle length of an element equals its order. So ord(h_C)=N
divides L_i. (Equivalently: a boundary torus of a Seifert cover of fibre
degree N covers T_0 with degree divisible by N.) QED.

At N=1 this is vacuous; it is the natural N>1 companion of the reviewed
lattice lemma. It uses no property of h_0.

**(5,8).** G=4, N=2, A=3 odd, so v<=1 and (k,t,v) in {(4,1,0),(3,1,1),
(2,2,0),(1,2,1),(0,3,0)}; sum L=2(4+k), sum D=16. By Lemma N every L_i is
even. An ordinary companion has L_i=D_i odd by (3): none exists. Nonordinary
records with even L and D<=16: (4,3,n) (4n,7n) n=1,2; (5,3,2) (10,16);
(8,6,1) (8,14); (10,5,1) (10,15). One companion (t=1): D=16 gives
(10,16), but t=1 needs sum L in {16,14}. Two or three companions: D
values from {7,14,15,16} never sum to 16. Contradiction. (Without Lemma N
the census leaves exactly two (q,r,n)=(5,3,1) companions, (L,D)=(5,8)
each, at (k,t,v)=(1,2,1); Lemma N kills it since 2 does not divide 5.)

Hostile check of Lemma N: the reviewed (4,10) j=1, e=9 (N=3) companion
record (L,D,n,q,r)=(9,15,3,3,2) of the bm2 control has 3 | 9 and survives
Lemma N, so the lemma does not over-kill a reviewed valid record.

## 5. Two engines (exact integer arithmetic, calibrated)

- `engine_a.py` (Python): records from 9r=5q+E, cap profiles from (1),
  combinations with replacement, lattice by enumerating all HNF index-L
  sublattices and requiring ord(h_C)=N, ord(h_0)=n exactly (this contains
  both U3 and Lemma N). Logs: `engine_a_nolat.log`, `engine_a.log`.
- `engine_b.gp` (PARI/gp): companion via the orbifold Euler form
  1-e2/2-6e7/7=(q+r)(2-7)/14+r in rationals, (L,D) pairs with n | gcd,
  genus/cone scan b<=2, v<=3 filtered by the S3 homology rule, recursive
  partition of the sums, lattice by matsolve membership. Log: `engine_b.log`.

Calibration (both engines, lattice off): e=3 cells give 0 survivors
(reviewed: only t=1,2, L_i<=3, all killed); e=4 gives exactly the
reviewed sole profile (k,t,v)=(1,2,1) with (L,D)=(1,1),(4,7) at j=5,13,21
and nothing at j=1,9,17. On the 11 cells, lattice off: survivors only at
(1,8) [(1,1)^2,(4,7)^2 at (2,4,0)], (5,8) [(5,8)^2 at (1,2,1)], (11,6)
[(5,5),(4,7) at (3,2,1)]; lattice on: 0 survivors in all 20 cells.
The engines agree line by line. Commands:
`timeout 120 python3 engine_a.py [--nolattice]`, `timeout 120 gp -q engine_b.gp`.
The hand proofs of s.3-4 are the independent oracle for the engines; the
engines share the reviewed premises (1)-(3), not the case analysis.

## 6. Scope, consumer, handoff

Exact implication: no actual complete irreducible Keller source with
finite birational normalization degrees (4,14), I=1, lies in any of the
eleven cells. Combined with C414 s.1-3, small-gcd (G<=2), the prime bridge
(j=15,19), e=3 and e=4 (all reviewed), the (4,14), I=1 R6(b) residue is
EMPTY. Beyond the closest reviewed result it adds: the e>=5 census, the
use of the reviewed N=1 lattice suffix at e=8,6, and Lemma N for N>1.
Consumer: FA/24 s.3 R6(b) row; frontier R6(b) (4,14) line.
First checkpoint for the reviewer: Lemma N (s.4) and the (5,8) case;
then the hand cases s.3. Not claimed: I>=2, other degree types (e.g.
(6,9), (4,2s) s>=11), reducible support, general R6, JC2.

No-go remark: none needed; the route succeeded. The 3D control has no S3
source boundary, so (1)'s homology rule and the splice lattice are not
available there; nothing transfers.

Files (sha256 in `hashes.txt`): proof.md, engine_a.py, engine_a.log,
engine_a_nolat.log, engine_b.gp, engine_b.log.
