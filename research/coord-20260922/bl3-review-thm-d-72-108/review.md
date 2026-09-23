# Fresh review (bl3, Opus): Theorem D / Cor D of bl2-r8c-72-108-leading-form

Reviewer: fresh Opus agent, not an author of Thm D. Base origin/main 6f745727. Frozen inputs (sha256 prefix):
proof.md 288e8ba9, check_leading.py 49322c75, GGHV22 pdf ac18e80c, GGV17 pdf 8b426751, and [5]=arXiv:1708.07936
(latest arXiv version, fetched by me, copied to sources/, e04e3bfd). Written here, not in bl2-.../review-opus-bl3/,
because the harness assigned this directory. Oracle: oracle_leading.gp (PARI/gp, symbolic) and oracle_leading.log (exit 0).

## 1. Dictionary from the chart contract (task 1): PASS
- Contract: TD(iv) (IPWS) at bb2 chart scope gives deg_u P=18, deg_u Q=27 and [u^top] = c phi^2, c' phi^3. The bl2 review s.1
  shows that TD(iv)'s contract implies T's: same (f,u), normalized beta of degree <=4, and E1 poles p1=2, q1=3. Transfer
  eq. (3) is P = sum_{j<=18} b_j(f) lam^j with lam = f^3u + f^-2 beta and Laurent b_j of top f-exponent <=2. The cell
  input deg P=72 is a hypothesis of Thm D. It holds only under (H5) (FA/17 s.1); Thm D itself does not use it otherwise.
- Hand check of s.2(a): the weight-74 term is only [f^2]b_18 f^56u^18 and the weight-73 term only [f^1]b_18 f^55u^18. Weight 72
  is then only [f^0]b_18 f^54u^18; the competitor j=18, k=17 with beta_4 reaches 72 only through [f^2]b_18, which is already
  killed. Oracle A/B reproduces exactly this with symbolic b_16..b_18 and symbolic beta_3, beta_4. j<=15 cannot reach weight 72 (<=62)
  or the line v_{-1,1}=36 (<=32).
- s.2(c): oracle F solves the linear system. J(x^18y^54, G)=0 for G homogeneous of degree 108 leaves only x^27y^81 free (108 of
  109 coefficients are forced to 0). So l_11(Q) = b' f^81u^27. Lemma S applies because 72+108 > 2.
- s.2(d): [u^18]P = b_18 f^54 has degree 54 (oracle E), so deg phi = 27 and deg q = 81. The envelope is i <= 36+k (oracle C: the max
  of v_{-1,1} is exactly 36).

## 2. GGV17 Def 4.3 and orientation (task 2): PASS, frame x=u, y=f legitimate
- Def 4.3 (pdf p.15), read by me. It asks for m,n coprime and >1, P,Q in L(l) (or L), [P,Q] in K^x, v11(P)/v11(Q) =
  v10(P)/v10(Q) = m/n, and v_{1,-1}(en_10(P)) < 0. Standard additionally means P,Q in L(1) and v_{1,-1}(st_10(P)) < 0.
- Orientation. Notation 1.6 and Remark 1.8 (p.4) give, for (rho,sigma) in V>0, st = Supp l_{1,-1}(l_{rho,sigma}) and
  en = Supp l_{-1,1}(l_{rho,sigma}). So en_10(P) is the TOP point (18, deg A) = (18,54) and st_10(P) = (18, ord_0 A). This is the
  author's reading. The frame x=u, y=f is a K-algebra isomorphism C[f,u] -> K[x,y]; it only flips the sign of J.
- Clauses: (2,3) coprime and >1; 72/108 = 18/27 = 2/3; v_{1,-1}(18,54) = -36 < 0. So (P,Q) is a (2,3)-pair in L.
  The swapped frame gives (54,18), with value +36: not a pair. Prop 5.20 (p.29, read) needs no minimality. y -> y+lambda
  (f -> f+lambda) gives a standard pair with the same v11 and en_10. The standard clause then forces ord A >= 19 at the new
  origin, so phi has a root of multiplicity >= 10 (proof s.2(f), correct).
- Not automatic. The normalisation clauses of Cor 5.21 hold only partly. (3) st_11 = en_10 holds by the chart (unique v11-max). (2) minimality
  is unknown. (4) (-1,1) < Succ_P(1,0) < (-1,0) is NOT automatic; see s.5 (G3). It comes from Prop 4.7 (minimal pairs, (4.5)),
  and Prop 5.20 states it only as a "Moreover, if ...".

## 3. A0 = (9,27) and the GGHV22 row (task 3): PASS (reading), with a correction
- [5] s.2 (p.4) and Thm 2.20(6) define A0 = (1/m) en_10(P). Ours: (1/2)(18,54) = (9,27) = (1/3)(27,81). The degrees are
  (2*36, 3*36) = (72,108).
- The GGHV22 table (p.3, read) has the row "(9,27) (2,3) 108 -". [5] s.6, p.28 (read) has the length-2 chain
  "(9,27) (9,24) (11/3,8) (2,3) 108". Prop 4.1 -> Thm 5.1 -> Cor 5.7 are quoted correctly in proof s.1 (spot-checked p.5).
  The open row (8,28),(3,2) matches [5] s.6 p.27 "(8,28) (11/4,7) (3,2) 108". Its degree-72 member has en_10 = (16,56) on the
  top line. So its top form is divisible by y^56, and no affine map sends it to b x^18y^54, whose linear factors have
  multiplicities {18,54}. This argument is sturdier than the author's: it does not need l_11 to be a monomial.
- Correction to the author's G1 framing. In [5], minimality appears only in the set-up (s.2, p.4 and p.19: existence via
  GGV Cor 5.21, and gcd = v11(A0)). The chain theorem is stated "For each standard (m,n)-pair" (Thm 2.20, p.12).
  Admissibility is stated for "every complete chain arising from a standard (m,n)-pair" (p.17, using GGV Thm 7.6, which is
  stated for every (m,n)-pair in L(l)). So the [5] chain tables need no minimality as stated. Their degree reading
  v11(P) = m v11(A0) holds for our pair directly, by st_11 = en_10. I did not audit the proofs of Thm 2.20 or of [2]'s PLLC.

## 4. Controls (task 4 context)
- Morrow-shaped: g = u^9f^27 + f^18 + u, P = g^2, Q = g^3 (oracle G1). It has deg 72 and a top-f [u^18] column of degree 54, but J = 0,
  so it fails at Def 4.3's first clause [P,Q] in K^x (proof s.2(c)/Lemma S premise). The leading data exclude nothing.
- Graded C x C*: P0 = u^2, Q0 = u^3 + lam f/u, J = -2lam (oracle G2: -14/3). Q0 IS in L(1) = K[x^{+-1},y], so the fail line is
  NOT polynomiality in GGV's setting. It is Def 4.3's last clause: en_10(P0) = (2,0), v_{1,-1} = +2 > 0. For the chart, it fails at
  s.2(a) line 1 (S0 polynomial). The author's s.4 is right on both; I only sharpen which line bites in GGV.
- Danielewski, fold cusp: [P,Q] is not in K^x (Def 4.3, first clause). Briancon: no Q (s.2(c)). 3D control and RK: no plane polygon (s.2(a)).

## 5. What Cor D needs beyond (G1) (task 5)
(G1') Refined. What Cor D needs is not minimality in [5]'s tables but the transfer of GGHV22 Prop 4.1's full corner set
  2*{(0,0),(1,0),(9,24),(9,27),(0,9)} to our standard pair. [5] s.6 lists only the lower chain (9,27) -> (9,24) -> (11/3,8).
  The upper corner (0,9), the edge y^9(xy^2 - alpha1)^9 (via GGV Cor 7.4) and the corner (1,0) are GGHV22's own additions.
  Their hypotheses are not visible in [5]'s tables.
(G3) NEW, exact. The upper edge from A0 needs Succ_P(1,0) in ((-1,1),(-1,0)) (Cor 5.21(4)). In the chart, the set
  {(1,0) < dir < (-1,1)} has no edge of P, so Succ_P(1,0) >= (-1,1), with equality iff l_{-1,1}(P) is not a monomial. Oracle
  C/D: the coefficient of f^{36+k}u^k is C(17,k)[f^2]b_17 beta_4^{17-k} + C(18,k) b beta_4^{18-k} (k = 0..18). If beta_4 != 0,
  then k=0 forces [f^2]b_17 = -b beta_4, and k=1 then leaves b beta_4^17 != 0. Hence
    Cor 5.21(4) for the chart pair  <=>  beta_4 = 0 and [f^2]b_17 = 0.
  (Q follows P: l_{-1,1}(P)^3 ~ l_{-1,1}(Q)^2, since 36+54 > 0.) Nothing here proves these two equalities. GGHV's
  polygon also requires deg_f P(f,0) = 18 < 36 (proof S4).
(G4) Cor 5.7/Thm 5.1 are used as QUOTED (GGHV's own computations). The cell input deg P = 72 needs (H5), per FA/17.
Consumer (row 8c b2, FA/17 s.1/s.3). Under (H5), the (72,108) cell is discarded if (G1') and (G3) hold. (G3) is decidable
inside the chart: it is two coefficient equalities. If Prop 4.1 held for every standard pair, (G3) would follow from it,
so (G3) is a necessary local consequence of (G1') for this cell.

## Card
VERDICT: Thm D INDEPENDENT-PASS-WITH-SCOPE; Cor D CONDITIONAL (not FAIL).
SCOPE: exact bb2 E1 p1=2 chart under TD(iv) with d=18 and deg P=72 assumed (H5). Then l_11 = b f^54u^18 and b' f^81u^27,
  deg phi=27 and i<=36+k. The pair is a GGV17 (2,3)-pair in the frame x=u, y=f, standard after f->f+lambda, with A0=(9,27): GGHV22's discarded row, not (8,28) in any affine frame.
FIRST BAD BRIDGE: none in Thm D. In Cor D, the transfer of GGHV22 Prop 4.1's corner set (upper edge to (0,9)) to this pair
  is unproved. It needs (G1') and (G3), the Succ window, which in the chart is beta_4=0 and [f^2]b_17=0.
ORACLE: oracle_leading.gp (PARI/gp symbolic), log exit 0: weights, envelope/line, (G3) equivalence, Jacobian lemma, controls.
DEFECTS: G1 misframed: [5]'s Thm 2.20 and admissibility are stated for every standard pair. The Succ-window clause is unaddressed.
  check_leading.py builds non-polynomial P. The C x C* control lies in L(1) and fails the v_{1,-1} clause.
NON-CLAIMS: no exclusion of (72,108), no audit of the proofs of [5] Thm 2.20 or [2] PLLC, no JC2, no status change.
