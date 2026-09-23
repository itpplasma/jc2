# Fresh independent review of Theorem TD (bl1-r8c-b1-valuative-adjacency)

CARD
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE. TD (i)-(iii) and the no-go hold at the reviewed NQ contract; (iv) holds at the bb2 chart contract.
- SCOPE: an actual Keller pair on X=A^2 realising the (N) leaf (3,7,4) as in NQ: chart (0) at Mbar n E1 (A0(0)!=0, ord_Mbar=0), twig Mbar-E1-E2-E3-N
  with self-intersections -1,-1,-2,-4 and E1-E3 of boundary valence 2. All z, z', p_N. (iv) additionally needs v_E2=-deg_u (chart) and the two-output box.
- EXCLUDED (new, unconditional on that contract): every Keller realisation with 3p_D!=2q_D at some twig vertex, equivalently with 3z_i!=2z'_i for some i.
- NOT EXCLUDED: the (2:3)-proportional residual (p_D,q_D)=h_D(2,3), in_N P=c m^2, in_N Q=c' m^3, h_N>=7 (h_N>=59 in the chart). The (N) leaf stays OPEN.
- DEPENDENCIES: chart (0) (IPWS, 03 marked-collar review), NQ (i)-(iii) (Opus IPWS), two-output box (Luna IPWS), (V) (QUOTED-CHECKED; re-derived here).
  Thm OC is NOT used (its N-vertex content is NQ(ii)+(V)). Standard valuation theory only otherwise.
- COMPUTATION: own oracle review-opus/oracle.py (oracle.log, exit 0), dict-based Laurent code, no reuse of check_td helpers. It agrees with every checked claim.
- CONTROLS: a sharp new plane control WITHOUT a mate (P=t^2+u^3, Q=t^3) leaves T_1 on the open edge [E1,E2] at a point lying over 12 v_c, and escapes
  exactly at Step 2 via ord_w J=-51. The Keller input is decisive there, and the plane input is decisive at the anchor and Step 1.
- MINOR: a mislabelled step in the 3D control line; a message in check_td Part A; the Part A box is finite (closed form below covers all z).

## 1. Reconstruction
Target. e=P/Q, x=P^3/Q^2 are toric coordinates on the target (exponent det 1). v_c=ord_{e=0}, since v_c(e)=1 and v_c(x)=0. dP^dQ=x e^-6 de^dx, so a(v_c)=-5.
(V), re-derived: if F_*ord_D=o v_c, then e=t^o*unit and x|_D is transcendental. So ord_D(de^dx)=o-1 (char 0), hence ord_D(dP^dQ)=-5o-1.
With J constant this gives a(D)=-5o and delta(D)=0.
Anchor. In chart (0), x|_{E1}=(A0(0))^3 near the corner, so x is constant on E1. Hence v_E1(e)=1>0 and v_E1(x-lambda)>0.
This agrees with the reviewed E1-face result (residues p=A h^2, q=B h^3).
Step 1. From (div P).E_i=0: p2=2+z1, p3=2p2-2+z2, pN=4p3-p2+z3, the same as NQ(iii). At the corner xi=E_i n E_(i+1), g|E_i contains t2^m with
m=(H_P.E_i)_xi<=z_i, so the monomial valuation gives w(P)<=-s p_i-t(p_(i+1)-z_i)<0 (p_(i+1)-z_i>=2, resp. >=6). Correct, and it uses only P in O(Y) and the twig.
Step 2. The irrational (s:t) case is correct: the value groups of w and F_*w have the same rational rank (e<=[C(X):C(P,Q)]), while v_c has rank 1.
For the divisorial case, a(w)=s a_i+t a_(i+1) is the standard linear log discrepancy. I obtained a=(3,2,-1,-4,-15) from dP^dQ=9uw^2 du^dw in the chart
(not from adjunction), and adjunction at E1-E3 agrees. The edges are infeasible in closed form (O2):
L=(2/5)a(w)+s p_i+t(p_(i+1)-z_i) is a nonnegative-coefficient form in (s,t) for all z>=0.
It vanishes only for s=0, z1=z2=0, i.e. at the vertex N with o=3, (p_N,q_N)=(6,9), and NQ(ii) excludes that. So no point of the closed segment lies over v_c.
Step 3 (crossing lemma). Checked line by line. B is closed because the conditions are strict inequalities between continuous
piecewise-linear functions of tau (Newton polyhedron minima), and the families agree at the vertices.
At tau*: nu(x)=0 by continuity, and nu(e)=0 would force nu(P)=0, contrary to Step 1. The primes of C[e,x] containing e are (e) and (e,x-x0).
- Centre (e): nu dominates a DVR, and a DVR is a maximal proper subring of its field, so nu=c v_c, contrary to Step 2.
- Centre (e,x-x0) with x0!=lambda: w_tau(P^3-x0Q^2)-2w_tau(Q) jumps from 0 to a positive value, which is impossible.
So (ii) holds, (i) is Step 2, and the no-go is a correct logical restatement of (i).
(iii). The vertex ratios 3p_D=2q_D together with the identities for p and q give 3z_i=2z'_i (O3, solved symbolically).
in_N P^3=lambda in_N Q^2 holds in the UFD graded ring of the monomial v_N (NQ(i)). So in_N P=c m^2 and in_N Q=c' m^3, and NQ(ii) gives h_N>=7.
(iv) is correct at chart scope: a_d^3=lambda b_n^2 in C[f], d=2h_2, n=3h_2 and g=d/2. At h<=58 the pair (2h,3h) lies inside the box (3h<=174<=176), so h_N>=59.

## 2. Dimension two and the controls
Plane input: the anchor (chart (0)), Step 1 (surface intersection numbers on the twig) and NQ(ii) (quasi-finiteness on L0 and u-weight -19).
Mate input: (V) at Step 2 and NQ(ii). The claim is dimension-specific at Step 3: E_c is a curve, so the only centres are its generic point and closed points.
On a 3-fold the exit could pass to a curve centre through (0,lambda), so the continuity contradiction is lost. The control line calls this "Step 1"; it is Step 3.
- Plane pair without a mate (reviewed E1-face falsifier, beta=0, l=2/3). E1 and E2 are adjacent toric rays (1,2),(1,1) in the bb2 (a,t) chart, so the
  corner segment is (f,u)-monomial from (-1,3) to (0,-1). The anchor and Step 1 hold. The path leaves T_1 at tau*=11/12, weight (-1,-8).
  There F_*w=12 v_c (in P=f^8u^2+u^3 and in Q=f^12u^3, so x has a nonconstant residue and the centre is generic), as the crossing lemma predicts.
  a(w)=-9=-5o-w(J) with w(J)=-51, not -60. It is non-proportional at E2 (3,3). So without the mate, (ii)-(iii) fail, and they fail exactly at Step 2.
- Formal toric chart model (O4, z=0, 3 random A0): the path first leaves T_lambda exactly at N=(3,-7), with (w(P),w(Q))=(-6,-9) and a=-15.
  This is the unique Step-2 survivor, and it needs NQ(ii), which uses the plane and the mate.
- Graded C x C* control (O5, bisection, a different code path): the exit on (a,-1) is at a=-4, with (-2,-3) and a=-5. This matches check_td Part B.
  There is no Mbar/E1 anchor and no twig. It satisfies the conclusion at its twig analogues, so it is consistent with TD but is not a sharp test.
- Morrow model: J=0, F is not dominant, so the conclusion is vacuous. The author's Danielewski, fold, Briancon and RK lines are correct and void at the anchor.

## 3. Computation
check_td.py: I read it in full. Part A is a finite brute force (z<=6, s,t<=40). My O2 closed form covers all z, s and t.
Its survivor message says "excluded by OC(c)"; the proof correctly uses NQ(ii). Parts B and C agree with O5 and with the definition of the Morrow model.
My oracle.py covers O1 (2-form a-values and chain self-intersections), O2, O3, O4, O5 and O6 (the no-mate plane control). It is exact rational, runs under 2 s, and exits 0.

## 4. Requested edits (non-blocking)
1. In the 3D-control line, replace "Step 1" by "Step 3 (centre classification on the curve E_c)".
2. Add the no-mate plane control (O6) as the sharp mate control. Morrow is degenerate (J=0 and not dominant).
3. Change the survivor message in check_td Part A to NQ(ii). State the registry consumer as "non-proportional (N)-leaf realisations excluded at NQ scope".
