# Theorem G16: a gcd-16 Keller counterexample is a GGV17 minimal pair, so min degree >= 48

CLAIM. Let (P,Q) in C[x,y] have J(P,Q) in C^x, C[P,Q] != C[x,y], gcd(deg P,deg Q)=16. Then
  {deg P, deg Q} = {16(2j+3), 16(3j+4)} for some j >= 0. In particular min deg >= 48 and neither
  degree is 32. Chart consequences (sec. 3): the whole d=8, G=16 branch of
  C_20260923_ROW8C_D8_REFINED_DEGREE_FLOOR is empty for EVERY odd s (not only s=3,5,7), without (H5);
  with G=17 (ABH) the exact TD/T chart has no d=8 pair; on the (2G,3G) combination chart G=16 is
  excluded and the first cell is d=10, G in {18,20,21}.
STATUS. AUTHOR-PROOF of the bridge (sec. 2, step 1, elementary) over QUOTED-CHECKED imports read
  by this author alone (quotes.md Q1-Q5); the [ALG] section-5 table is a NEW import, single-read.
  Needs a fresh independent review before promotion.
BASE. origin/main 6f7457273d3d3a637288bb9f4e9ca7e8e2fbcf12; no repo file outside this dir changed.
CELL. FA/17 s.3 row 8c (b2), exact bb2 E1 p1=2 chart: d=8, G=16, (deg_u)=(8,12), (deg)=(32,48);
  same defect at (32,80), (32,112) of the D8 refined floor.
MECHANISM. Per-pair B >= 16 plus gcd = 16 forces B = 16 = gcd, which is VERBATIM GGV17's
  definition of a minimal pair; then GGV17 Prop 4.7 (its only minimality use is legitimate),
  Prop 5.20, and the per-standard-pair enumeration of arXiv:1708.07936 apply to (P,Q) itself.
DEPENDS-ON. GGV17 Cor 6.6, Def. of B/minimal pair (p.14), Prop 4.7, Prop 5.20, Cor 5.21(3);
  [ALG]=arXiv:1708.07936v1 Thm 2.20, Rem 2.22/2.24, Prop 3.2, Def 3.3, sec.5 table (F1 only row
  with v11(A0)=16); chart inputs TD(iv)+Theorem T (reviewed) as used in bl2 s.2 and d8-g16 proof.
CONTROLS. shear (108,108): fails step 1. G=18: fails step 1 PROVABLY. 3D control, C*xC,
  Danielewski, fold, Briancon, RK: fail the hypothesis before step 1 (sec. 4).
FIRST GAP. The completeness of [ALG]'s computer table at v11(A0)=16 (Algorithms 8/9, v1
  preprint) is imported, not reproduced; statements read once (quotes.md Q5).
NON-CLAIMS. No d>=10 exclusion; no G != 16 result; no JC2; no claim about [ALG] v2+; the GGHV22
  discard of (48,64),(80,112) (its ref [4]) is not read and not used.

## 1. First checkpoint answers (quotes.md)
(i) GGV17 p.14: "A minimal pair is a counterexample (P,Q) to JC such that B = gcd(v1,1(P),v1,1(Q))."
Exactly gcd = B; no standard form, no minimal total degree (Q1). [ALG] p.4 repeats it (Q1).
(ii) Prop 4.7 has ONE hypothesis, "(P,Q) a minimal pair" (Q3). Its proof uses minimality once, p.18:
"Since (psi(Pbar),psi(Qbar)) = (P,Q) is a minimal pair, equality must hold", plus Remark 4.2 (m,n>1).
(iii) GGHV22 Thm 2.1 rests on "the tables obtained in sections 5 and 6 of [5]" (Q5). [5]=[ALG]
enters minimality ONLY via GGV17 Cor 5.21 = Props 3.7+4.7+5.20 applied to a minimal pair; every
other [ALG] ingredient (Thm 2.20, Rem 2.22, 2.24, Prop 3.2, Def 3.3) is stated "for each standard
(m,n)-pair", and gcd = v11(A0) comes from GGV17 Prop 5.2 + Cor 5.21(3). No other normal form.
Decision: gcd = 16 implies minimal, and the chain closes. No extra condition appears.
Side finding (Q2): Heitmann's Thm 2.23 is proved for his fixed degree-minimal counterexample (p.49,
p.65); yaml "no minimality hypothesis is used" is inaccurate. Per-pair bound here: GGV17 Cor 6.6.

## 2. Proof
Step 1 (minimality). Take K=C. (P,Q) is a GGV17 counterexample ([P,Q] in K^x, not an automorphism).
B is a minimum over counterexamples, so B <= 16; GGV17 Cor 6.6 gives B >= 16. So B = 16 =
gcd(v11 P, v11 Q) (v11 = total degree on K[x,y]): (P,Q) is a minimal pair by definition (Q1).
Step 2. Prop 4.7: phi in Aut(L) with (P1,Q1)=(phi P,phi Q) an (m,n)-pair, v11 preserved, m,n coprime,
m,n > 1, m/n = deg P/deg Q, and (4.5). Prop 5.20 (P1,Q1 in L, so phi' in Aut(L)): (P2,Q2) a standard
(m,n)-pair in L, v11 and en10 preserved, (4.5) preserved. (P2,Q2) is an automorphic image of a
counterexample, hence a counterexample with gcd 16 = B, hence minimal; the proof of Cor 5.21 is
exactly this construction, so (P2,Q2) satisfies Cor 5.21(1)-(4).
Step 3. [ALG] p.4/p.19: A0 = en10(P2)/m and gcd(v11 P2, v11 Q2) = v11(A0) = 16, and A0 heads an
admissible complete chain of Algorithm 8 with M >= 16, whose final corner fixes (m,n) in
MN_k(A_{j+1}) or its swap (Prop 3.2, Def 3.3). Sec.5 table: the only chain with v11(A0)=16 is F1,
A0=(4,12), A1=(7|4,3), k=1, (m,n)=(2j+3,3j+4), swaps via (3.18). As v11(P2)=16m, v11(Q2)=16n and
phi, phi' preserve v11, {deg P, deg Q} = {16(2j+3),16(3j+4)}. QED (modulo imports).
Cross-check (arithmetic only; mn_family_check.py/.log): brute force of (m+n)bk-n(bl-a)=k at
(a,l,b)=(7,4,3), I(A)={1}, m,n<400 equals printed F1; GGHV22 p.3 rows at A0=(4,12) are (3,4),(5,7);
no pair has min(m,n)=2, so (32,48), (32,80), (32,112), (32,144) are all non-admissible.
## 3. Consumers
(a) D8 refined floor: TD/T gives deg P = 32 = 2G, deg Qtilde = 16s, s odd, gcd 16; (P,Qtilde) is
a Keller counterexample in global coordinates (d8-g16 proof, sec. "Proof of the adapter").
Theorem G16 forces min(m,n) >= 3, but deg P = 32 gives m = 2: every odd s is excluded,
superseding "s odd >= 9" and the (H5) caveat of bl2 review s.6. G=17 falls to ABH (bl2 s.4).
(b) (2G,3G) combination chart (bl2 s.2, s.5): (32,48) excluded at G=16, so no-GGHV survivors
are d=10, G in {18,20,21}; d=12, G in {18,20,21,22,24,25}; odd d and d<10 empty.
(c) Retires bl2 s.3.4/s.6 "(32,48) falls under (H5)": it falls without (H5).

## 4. Controls (line where each fails)
- bl2 shear (P0+Q0,Q0), degrees (108,108): gcd 108 != 16, and if a (72,108) pair existed then
  B <= 36 < 108, so it is not minimal: fails Step 1 (the equality B = gcd).
- Hypothetical G=18 pair (36,54): GGV17 "B = 16 or B > 20" with 18 >= B forces B = 16 != 18, so
  such a pair is NEVER minimal; Step 1 fails provably and the argument does not apply. Same for
  G in {17,...,20}; for G > 20, Step 1 needs B = G, unknown. This is why only G = 16 closes.
- 3D control (docs/control-normalization.md, Theorem C, three-variable map): no pair (P,Q) in
  K[x,y], so B, v11-gcd and the Newton-polygon Prop 4.7 ([14, Cor 10.2.21], (4.6)) do not exist:
  fails the hypothesis/Step 1. Dimension-two input: similar Newton polygons of a plane pair.
- C* x C pairs: Laurent support, not in L = K[x,y]; phi in Aut(L) of Prop 4.7 unavailable: hypothesis.
- Danielewski A^2 -> Y_(l+1) (review-luna): target not A^2, no Keller pair: hypothesis.
- Fold W=(z^3+wz,w): J=3z^2+w not constant. Briancon: no mate. RK maps: source not A^2. All: hypothesis.
No control realises "Keller counterexample on A^2 with gcd 16"; none tests Step 3's import.
Files: quotes.md (Q1-Q6), mn_family_check.py/.log, sources/1708.07936v1.pdf (sha256 e04e3bfd...).
