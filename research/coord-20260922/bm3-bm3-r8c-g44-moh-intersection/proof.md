# bm3: G44 (11,33) chain, Moh-type IM/Im test and the Prop 6.1 k-test (first checkpoint)

CLAIM (checkpoint): [ALG]'s printed census has exactly one complete chain with A0=(11,33): (11,33) -> A1=(19/4,8),
  (m,n)=(2,3), max degree 132. Its forced face is x^3y(xy^4-alpha)^8 per m, A0'=(3,1). On it IM=8m=16 exactly.
  The k-test at (19/4,8) is satisfied (k=1 with n=3), so it cannot exclude G44. Im is SILENT at chain level.
STATUS: OPEN for the G44 exclusion. EXACT-COMPUTATION-SCOPED for chain data, IM and the k-test (two engines,
  calibrated on F9/F22). AUTHOR-PROOF (no-go, scoped) that both tests are silent on the chain-level data.
BASE: main@cb36594a (clean for the files read; this directory is new and untracked).
CELL: row 8c, (b1)/(b2) shared, d=22, G44, (88,132), u-degrees (22,33), predecessor corner (11,33), A1=(19/4,8).
MECHANISM: GGHV22 s.3 major/minor intersection test IM>=Im ([6]=GGHV19 Thm 7.3), plus [ALG] Prop 6.1 k-test.
DEPENDS-ON: [ALG] arXiv:1708.07936v1 pp.25,27-29 (research/coord-20260922/bl3-r8c-b2-g16-minimal-by-heitmann/sources/);
  GGHV22 literature/gghv-2022-degree.pdf pp.3-5; row8c-g44-original-frame-low/proof.md s.1 (A0'=(3,1), faces).
CONTROLS: 3D control fails at s.1 line 1 (no two-variable Newton polygon or standard (m,n)-pair); see s.6.
FIRST GAP: Im needs P's support below A0'=(3,1) and the GGHV19 definitions of P_m and delta_tau. Neither is in any
  reviewed input, and the GGHV19 paper is not in the repository.
NON-CLAIMS: no G44 exclusion; no refutation of the IM route; printed-table completeness stays imported.

## 0. Provenance corrections found while reading (for the coordinator)

1. GGHV22 cites the inequality as "[6, Theorem 7.3]" (p.4, lines "We will use [6, Theorem 7.3]"). In GGHV22's
   bibliography (p.24) [6] is Guccione-Guccione-Horruitiner-Valqui, "The Jacobian Conjecture: Approximate roots
   and intersection numbers", Pro Mathematica 30 (2019) 51-89 (arXiv:1708.09367v2). Moh 1983 is GGHV22's [10].
   Moh 1983 is [6] only in [ALG]'s bibliography (p.29). The task brief and
   common-chart-first-d22-low/proof.md line 141 ("Moh Theorem7.3") therefore mislabel the source. The imported
   d14 result is unaffected, since it is imported at GGHV22's own scope. But the definitions of IM, Im, P_M, P_m,
   delta_tau and lambda^Q_tau live in GGHV19, which the repository holds as ABSTRACT ONLY
   (research/counterexample-target-20260910/literature/report.md:670-675). Its v1 equality was withdrawn in v2
   (report.md:866-872).
2. [ALG] (arXiv:1708.07936v1) IS in the repository, at the path in DEPENDS-ON. Its section 6 (pp.27-28), not the
   p.25 tables (which stop at v11(A0)<=35), is where the (11,33) row appears.

## 1. Complete chain list at A0=(11,33) (step (a))

[ALG] p.27 heading: "Possible counterexamples with max(deg(P),deg(Q)) <= 150 ... We only list the cases satisfying
equality (3.17). The other cases (satisfying (3.18)) can be obtained by swapping m with n." Its length-1 table,
quoted row: "(11,33) (19/4,8) (2,3) 132". The p.28 length-2 table (11 rows) and length-3 table (1 row) have A0 in
{(8,32),(8,40),(9,27),(9,36),(10,40),(12,30),(12,36)}, and the p.25 tables have v11(A0)<=33. So no other
chain has A0=(11,33), and no other row has v11(A0)=44 (script line 1 output). The (11,33) row appears once, with
(2,3). Its swap (3,2) is the same cell after exchanging outputs. Any (m,n) other than {2,3} gives degree >=176>150,
outside the census, and outside this cell since the chart fixes 2:3. **Exactly one chain.** The completeness of
the printed enumeration (Algorithm 8, unreplicated) is the explicit trust point.

The chain's unprinted A0' is forced (two engines, script chain_im_ktest.py):
- Engine A (lattice): A0-A1=(25/4,25) gives direction (rho,sigma)=(4,-1). Lattice points on that line with height
  <=8 are (4,5),(3,1). The root multiplicity 8 must be at most deg_{z^4}p=(33-b')/4, which forces b'=1.
  So A0'=(3,1) and p=(z^4-alpha)^8 per m, a single factor. This agrees with the reviewed
  row8c-g44-original-frame-low s.1 ("k=8 and A0'=(3,1)", face U^6V^2(UV^4-alpha)^16 = (U^3V(UV^4-alpha)^8)^2).
- Engine B (sympy): shift y -> y+beta x^{-1/4}, reduce beta^4=alpha, read the new start: (19/4,8).
  Calibration on F9: the face x(z^7-a1)^2(z^7-a2), z^7=x^2y^7, gives major start (11/7,2) and minor start (9/7,1).
  These are exactly GGHV22 p.4's A1=(11/7,2) and "seven final minor roots at A1=(9/7,1)".

## 2. IM exactly as GGHV22 s.3 (step (b), IM)

GGHV22 p.4: IM = sum over final major pi-roots of |D^P_tau xi| lambda^Q_tau, with |D^P_tau xi| = mb
([6] Prop 6.6(2)) and lambda^Q_tau = 1/7 "since k=1 and l=7", that is, lambda^Q_tau = k/l. The number of major
roots is l times the number of major factors. Script: F9 gives 7*(2m)*(1/7)=2m=4 at j=0, matching the printed IM=4
and 2(j+2). G44: l=4, one factor, so 4 major roots, b=8, k=1 (s.4), m=2, and IM = 4*16*(1/4) = **16**.
Scope: the formula is transcribed from GGHV22's F9 computation. It is not re-derived from GGHV19.

## 3. Im: where the test goes silent (step (b), Im)

GGHV22 p.5: Im = 1 - sum_{tau in P_m}(delta_tau+1). F9: seven minor roots from the SECOND factor (z^7-a2) of the
same (7,-2) face, each delta=-9/7, plus one final minor pi-root with delta=-3. The last is found by "one verifies
that there exist lambda0, lambda-2 such that tau = -x+lambda0+lambda-2 x^-2+pi x^-3" ([6] Prop 6.4, Example 6.7).
The script reproduces 1-(-2)-7(-2/7) = 5 from the printed deltas. This checks the arithmetic only, not the deltas.

At G44 the (4,-1) face is a single factor (s.1), and its four roots are Galois conjugates of equal multiplicity 8m.
So **every root on the chain's face is major. The chain-level minor set is empty**, and F9's 7*(2/7)
contribution has no analogue. All of Im comes from roots of P below A0'=(3,1), that is, from the m=2 y-roots on
edges of P below (3,1), and from any final minor pi-root with its GGHV19 delta. The reviewed G44 edge theorem says
explicitly "additional edges below the lower endpoint remain undetermined" (original-frame proof, line 22). A
contradiction needs Im >= 17, i.e. sum over those roots of (|delta|-1) >= 16.
**First silent step: the value of Im is not determined by any available datum.**

## 4. The GGV17/[ALG] Prop 6.1 k-test (step (b), k-test)

[ALG] p.29 (Prop 6.1) tests a corner (a/l,b) with 1 = (m+n)b - (m e_k/k)(bl-a)/e_k, or the same with n,
{m,n}={2,3}. Script calibration: F22's (11/16,1) has no solution with k in {1,..,4}, as printed.
- G44 final corner (19/4,8): bl-a=13, and 40 - 3*13/k = 1 at **k=1 (n=3)**. The test is satisfied, so no contradiction.
  F9's (11/7,2) is satisfied the same way (k=1, n=3).
- No-go (AUTHOR-PROOF, scoped): the direct test at a printed final corner can never exclude. [ALG] p.27 lists
  only rows satisfying (3.17) (or (3.18) after the swap). Prop 6.1 succeeded because F22 is a LENGTH-2 chain.
  Its last edge (A1,A1')=((14/4,6),(5/4,2)) with gap(16,4)=4 forced p=(z^4-lambda')^m, a root of multiplicity m,
  and hence a NEW corner (11/16,1) below the final corner. The (11,33) chain has length 1. Its only face is the
  (4,-1) face, and shifting at any of its four conjugate roots returns the same corner (19/4,8) (engine B). Below
  that corner the shifted pair's polygon is unconstrained by the chain. So the Prop 6.1 mechanism has no forced
  second corner at G44. It retires "k-test at (11,33) from chain data alone"; it does not retire a k-test at a
  corner produced from additional (e.g. lower-side or NQ twig) data.

## 5. Uniform family A0=(g,3g), g odd (step (c))

- No uniform structure. (7,21) [F9]: face direction (7,-2), A0'=(1,0), TWO factors (multiplicities 2m, m). The
  second factor is the source of the minor contribution in Im. (11,33): direction (4,-1), A0'=(3,1), ONE factor
  of multiplicity 8m. Also F10/F11 share A0=(7,21) with other final corners (13/7,3), which GGHV22 s.3 does not
  treat, but they are not (2,3) at j=0 and do not enter the d14 cell.
- IM grows: F9 gives IM=2(j+2), and GGHV22 excludes only j=0 ("Since we consider the case j=0 we obtain IM=4").
  G44 has IM=16 against F9's 4. The d14 contradiction relied on a small IM (4 < 5), and at G44 the chain-level Im is 1.
- d>=24: d=24 has g=12, even, not in this family (its A0=(12,36) chains are on [ALG] p.28). The next odd member
  (13,39), d=26, has max degree 3*52=156 > 150. It lies OUTSIDE the printed census, so no printed chain exists to
  test. Any chart statement at d>=26 needs Algorithm 8 re-run beyond 150. This is a scope fact, relevant to
  coverage attack 4.
- Conclusion (c): neither IM<Im nor a failing k-test is available uniformly. At G44 both are silent at chain
  level for the reasons in s.3-4.

## 6. Controls

- 3D control (docs/control-normalization.md): fails at the first line of s.1. There is no two-variable Newton
  polygon, standard (m,n)-pair or Puiseux y-root system. The plane-polynomial steps are [ALG] Thm 2.20 (the chain),
  GGV Prop 4.7 (the standard normalization) and GGHV19 Thm 7.3 (the intersection of the plane curves P_xi and Q).
  Nothing here is dimension-free.
- Punctured-plane C*xC pairs: Laurent, not in K[x,y]. They fail the standard-pair normalization (s.1 input).
- Danielewski etale A^2 -> Y_(l+1): the target is not A^2, so there is no pair (P,Q). This fails before s.1.
- Fold cusp W=(z^3+wz,w): its Jacobian vanishes on a curve, so it fails [P,Q] in K^x, which Thm 2.20 needs.
- Briancon (no mate): there is no Q, so it fails at pair existence. RK maps: not plane Keller pairs over C, so
  they fail at the same input.
- The silence result (s.3-4) is not refuted by any control. It only records that the chain data do not decide the test.

## 7. Files

- chain_im_ktest.py: exact script (engines A, B, IM, Im arithmetic, k-test). It runs in about 2s under timeout 120.

---
CLAIM: [ALG] prints exactly one complete chain at A0=(11,33): (19/4,8), (2,3), with A0'=(3,1) and a single face
  factor (z^4-alpha)^{8m}. On it IM=16 and the k-test holds with k=1. Im and the Prop 6.1 extension are silent.
STATUS: OPEN (G44 not excluded); chain data/IM/k-test EXACT-COMPUTATION-SCOPED; s.4 no-go AUTHOR-PROOF (scoped).
BASE: main@cb36594a.
CELL: row 8c (b1)/(b2) d=22, G44, (88,132), corner (11,33), A1=(19/4,8).
MECHANISM: GGHV22 s.3 IM>=Im (GGHV19 Thm 7.3, not Moh) and [ALG] Prop 6.1 k-test.
DEPENDS-ON: [ALG] 1708.07936v1 pp.25, 27-29; GGHV22 pp.3-5 and p.24 bibliography;
  research/autonomous-20260923/row8c-g44-original-frame-low/proof.md s.1; common-chart-first-d22-low s.3-4.
CONTROLS: 3D control fails at s.1 line 1 (no plane Newton polygon/standard pair). Others are listed in s.6.
FIRST GAP: Im needs P below A0'=(3,1) and GGHV19's definitions of P_m and delta_tau. GGHV19 is abstract-only in
  the repo. A contradiction needs Im>=17.
NON-CLAIMS: no G44 exclusion; IM route not refuted, only silent on chain data; table completeness imported;
  IM formula transcribed from GGHV22 F9, not re-derived from GGHV19.
