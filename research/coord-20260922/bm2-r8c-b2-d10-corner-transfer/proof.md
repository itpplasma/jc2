# Theorem D10: the exact d=10 E1 chart is empty (corner lookup, no G3/G1' port needed)

CLAIM. No plane Keller pair (invertible or not) lies in the exact original-plane TD/T E1 chart
  with d=deg_u P=10, u-degrees (10,15), total degrees (2G,3G), G in {18,20,21}. With G16 (G=16)
  and ABH94 (G=17,19 prime) the whole exact d=10 chart is empty. Uniform corollary (sec.4): for
  even d, 2d-2<=G<=2d+1, 16<=G<=50, the cell survives only at (d,G) in {(14,28),(22,44),(24,48)}.
STATUS. AUTHOR-PROOF (a composition of reviewed pieces plus a two-engine exact table lookup);
  fresh independent review required. Trust point: completeness of the imported [ALG] tables.
BASE. befbc3aa (origin/main after git fetch). No file outside this directory touched.
CELL. FA/08 row 8c (b2): exact E1 chart, reduced ratio (2,3); reviewed floor d=10 (adjudication).
MECHANISM. Reviewed d22 leading-form lemma (general even d) gives the standard (2,3)-corner
  A0=(d/2,G-d/2); [ALG] sec.5/6 list every admissible A0; (5,13),(5,15),(5,16) are absent.
DEPENDS. C_20260923_ROW8C_D22_STANDARD_CORNER_FILTER (IPWS, general even d); GGV17 Def 4.3,
  Prop 5.20; [ALG]=arXiv:1708.07936v1 Thm 2.20, sec.5 (p.24-25), sec.6 (p.27-28) tables.
CONTROLS. Non-Keller chart pairs C1, C2 (sec.5): fail at [P,Q] in K^x (Def 4.3). 3D, C*xC,
  Danielewski, fold, Briancon, RK: fail before step 1 (sec.5). No control reaches the lookup.
FIRST GAP. Cells with 16<=G<2d-2 (first: d=12, G in {18,20,21}), where the top form of P is
  not forced to be the single monomial u^d f^(2G-d); and chart admission for arbitrary row 8c.

## 1. Checkpoint: the chart, the weight-(1,-1) face and A0 at d=10, G=18

Chart (Thm D / d22 sec.1): P=sum_{j<=10} b_j(f)L^j, Q=sum_{j<=15} c_j(f)L^j, L=f^3u+f^-2 beta(f),
deg beta<=4, maxexp_f b_j<=2, maxexp_f c_j<=3, in C[f,f^-1,u], with P,Q in C[f,u], J(P,Q) in C*.

(a) Ordinary top form. Summand j has top form (scalar) f^(t_j+3j)u^j of degree t_j+4j, t_j<=2;
distinct j do not cancel. So t_j<=min(2,36-4j), and the degree-36 form uses only j with
4j+2>=36, i.e. j in {9,10}. The d22 square lemma (J constant, 5G-2>0: F dH-type Euler identity,
H^2/F^3 constant, F=cR^2) makes the least u-exponent even, hence 10. Thus
    P_top = c f^26 u^10,  Q_top = c' f^39 u^15,  t_10=-4, c_15 has top exponent -6.
At G=20, 21 only j=10 is allowed by degree: P_top = c f^30 u^10, c f^32 u^10 (Q: f^45u^15, f^48u^15).

(b) Weight-(1,-1) face (w(f)=1, w(u)=-1). L has weight-2 face f^2(fu+beta4). Summand j has weight
<= t'_j+2j with t'_j=maxexp b_j: j=10 gives exactly -4+20=16; j=9 gives <=0+18=18 (t_9<=0 from
(a)); j=8 gives <=2+16=18; j<=7 gives <=16. So the weight face is supplied by the FREE lower
summands j=8,9 (or drops to weight 16), not by the chart top as at d=18 (where j=18 had weight 36
and dominated). Hence step (i) of the D18 route (G3) does not transfer verbatim: the slope-one
theorem (GGV Cor 1.6) still forbids a nonmonomial exposed slope-one face, but that face no
longer has the form f^k H(fu) with H determined by b_10. This observation is recorded; it is
not needed, because (c) closes the cell directly.

(c) Corner. Put x=u, y=f (Jacobian changes sign only). v10(P)/v10(Q)=10/15, v11(P)/v11(Q)=36/54,
en10(P)=(10,26), v_{1,-1}(en10 P)=-16<0: a (2,3)-pair (GGV17 Def 4.3). Prop 5.20: a translation
y->y+lambda (a polynomial automorphism) makes it standard, preserving en10 and v11. [ALG] Thm
2.20(6): A0=(1/2)en10(P)=(5,13), v11(A0)=18. Same at G=20,21: A0=(5,15), (5,16).
All of this is the reviewed d22 adapter specialised to d=10 (its hypothesis 2d-2<=G<=2d+1 holds:
18<=G<=21); the Luna review states the lemma "is valid for ... even d in the claimed interval".

(d) Table rows following A0. [ALG] sec.5 (p.24): "Applying Algorithm 8 with M = 35 we obtain the
admissible complete chains ... with v11(A0) <= 35". Its A0 set is exactly
{(4,12),(5,20),(6,15),(6,18),(6,24),(7,21),(8,24),(9,21),(9,24)}, v11 in {16,21,24,25,28,30,32,33}.
v11=18,20 do not occur; v11=21 occurs only as (6,15) (F7, F8: (m,n)=(j+2,4j+7),(2j+3,5j+7), never
{2,3}). Independently, sec.6 (p.27-28) lists all 34 possible pairs with max deg <=150; for {m,n}=
{2,3} the max degrees are 75,84,96,99,108,120,126,132,135,144,147,150 -- none of 54,60,63.
So NO table row follows A0 in any of the three cells: the table removes A0. That is the exclusion.

## 2. Proof of the claim

Let (P,Q) be a Keller pair in the cell. By 1(a),(c) a polynomial translation turns it into a
standard (2,3)-pair (P',Q') with A0 in {(5,13),(5,15),(5,16)} and max degree 3G <= 63 <= 150.
[ALG] Thm 2.20 applies to every standard (m,n)-pair (d22 review; adjudication item 8: no
minimality is used on this route) and produces an admissible complete chain headed by A0, whose
final corner yields (m,n) (or its swap, (3.18); swapping P,Q keeps A0=(1/m)en10 P=(1/n)en10 Q).
By 1(d) no such chain exists at these A0, in either table. Contradiction. Invertible pairs are
also impossible (Jung-van der Kulk: one degree divides the other; 2G does not divide 3G). QED.

The noninvertibility hypothesis is thus not used; the decisive plane-specific input is the
Newton-polygon standard-pair theory of a pair in K[x,y] with constant Jacobian (GGV17/[ALG]).

## 3. Replay on two engines (exact; logs on disk)

- engine1_lookup.py / engine1.log: hand transcription of all 24 sec.5 family rows and all 34
  sec.6 rows; internal check max deg = max(m,n) v11(A0) on all 34 rows; d=10 lookups empty;
  top-u-range {9,10} at G=18 and {10} at G=20,21.
- engine2_textparse.sh / engine2.log: awk parse of the helpy-extracted PDF text (alg-sec5-pp24-25.txt,
  alg-sec6-pp26-29.txt; sha256 in sha256.txt), independent of engine 1's transcription. Parses
  58 table rows (24 sec.5 + 13 sec.6 family + 21 sec.6 chain rows, matching the printed counts
  17+7 and 34). (5,13),(5,15),(5,16): ABSENT, zero raw occurrences. Positive controls: (9,27)
  [D18], (11,33) [d22 G44], (4,12) [F1, d8 G16] PRESENT; (11,31),(11,34) [d22 G42,G45] ABSENT,
  reproducing the reviewed d22 verdicts.
- PDF: research/autonomous-20260923/gghv-per-pair-scope-repair-low/sources/1708.07936v1.pdf,
  sha256 e04e3bfd..., the same file used by the reviewed d22 packet and G16.

## 4. Uniform exact-cell corollary (engine 1 scan)

For even d and 2d-2<=G<=2d+1, 16<=G<=50 (max deg 3G<=150), the lookup leaves exactly:
  (d,G)=(14,28), A0=(7,21): [ALG] F9 j=0, (m,n)=(2,3), degrees (56,84)          -- OPEN;
  (16,32), A0=(8,24): F22 j=0, (2,3), max 96 -- removed by [ALG] Prop 6.1 (p.28-29, import);
  (18,36), A0=(9,27): removed by the reviewed D18 exact-cell exclusion (IPWS);
  (22,44), A0=(11,33) and (24,48), A0=(12,36)                                      -- OPEN.
Every other cell of the scan is empty, e.g. d=8,G=16: A0=(4,12)=F1 but (m,n)=(2j+3,3j+4) is never
{2,3} (this reproves G16's chart consequence without the minimality step); d=12, G=22,24,25:
A0=(6,16),(6,18),(6,19) -- (6,18) is F18/F19 with (m,n) never {2,3}. G>50 is beyond the tables.
So the lemma targeted by the task ("every even d with 2d-2<=G<=2d+1") holds up to G<=50 except
at the three named OPEN cells; the smallest in-range survivor is (56,84) at d=14, G=28, the
F9 case (m,n)=(2,3) of max degree 84 (Moh's list). Its discard needs a separate argument.
Consequence for the floor: the exact d=10 chart is empty; at d=12 the residue is G in {18,20,21}
(G=16 G16, G=17,19,23 prime, G=22,24,25 by sec.4). Those three sit below 2d-2=22.

## 5. Controls (line where each fails)

- C1 (non-Keller, same chart envelope and leading forms): P=f^(2G-10)u^10+f^2, Q=f^(3G-15)u^15,
  i.e. b_10=f^(2G-40), b_0=f^2, c_15=f^(3G-60), beta=0 (bounds 2,3 respected). J=30 f^(3G-14)u^14
  (G=18,20,21; sympy and a dict-polynomial engine agree, controls.log). Top forms and A0 equal
  ours. Fails exactly at [P,Q] in K^x in Def 4.3, so Thm 2.20 / the lookup never applies.
- C2 (the D18 G3 control rechecked at d=10): beta=beta4 f^4, beta4=-7/3, P=f^(2G-40)L^10=
  f^(2G-20)(fu+beta4)^10, Q=f^(3G-60)L^15. P^3=Q^2, J=0 (both engines). Same leading forms and A0;
  fails at the Keller step. As at d=18 it shows the square/cube identity alone forces nothing.
- 3D control (docs/control-normalization.md): no pair in K[x,y], no Newton polygon, no en10 or
  (m,n)-pair: fails at 1(c) (Def 4.3). The argument is not dimension-free: the chain table is a
  classification of plane Newton polygons of Jacobian pairs.
- C*xC pairs: Laurent support, not in L=K[x,y]; the translation of Prop 5.20 and Thm 2.20 are
  stated in L: fails at 1(c). Danielewski etale A^2->Y_(l+1) (review-luna): target not A^2, no
  polynomial Keller pair: fails at 1(a). Fold W=(z^3+wz,w): J=3z^2+w nonconstant: fails 1(a)
  (the square lemma needs J constant). Briancon: no Keller mate Q: fails 1(a). RK maps: source
  not A^2: fails at the chart hypothesis.

## 6. Non-claims and scope

- The [ALG] Algorithm 8/9 enumeration and its completeness are imported (the same trust point
  as the reviewed d22 filter and G16; bl4-r8c-b2-alg8-replication replicated the sec.5 families
  only, not Algorithm 8). GGV17 Prop 6.1/6.5 read (ggv17-pp30-45.txt): stated for every standard
  (m,n)-pair, no minimality. GGHV22 Thm 2.1 and (H5-std) are NOT used.
- The G3/G1'/Prop 4.1 route of the task is not needed and was not ported; 1(b) shows its G3
  step does not transfer verbatim at d=10 (the weight face comes from free lower summands).
- No claim on G<2d-2 cells, on (14,28), (22,44), (24,48), on G>50, on chart admission, or JC2.
