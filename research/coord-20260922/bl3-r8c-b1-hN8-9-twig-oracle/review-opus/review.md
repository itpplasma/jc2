# Fresh review of bl3-r8c-b1-hN8-9-twig-oracle (row 8c (b1), twig data at h_N=8,9)

CARD
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE. At the reviewed TD/NQ contract (K7's scope) no Keller realisation of the (N) leaf (3,7,4) has h_N=8 or 9; (b1) floor -> h_N>=10.
- SCOPE: Keller P,Q in C[f,u] at the NQ/TD contract (bb2 plane coords (f,u), chart (0), twig Mbar-E1-E2-E3-N, -1,-1,-2,-4, L0={f=0}); no v_E2=-deg_u, no Lemma L0.
- DECISIVE (reviewer form, stronger): NQ(i) monomiality gives p_N<=4p_3-ceil(p_3/5) for every polynomial (s.2). m2=1 datum: p_3=4, p_N=2h>=16>15
  (and q_3=6, q_N>=24>22); m2=0 datum fails (Q1) and the bound. The author's square/UFD worry (FIRST GAP (b)) is not needed.
- DEPENDENCIES: TD(ii)-(iii) Opus IPWS; NQ(i)-(iii),(Q1)-(Q2) Opus IPWS; chart (0) IPWS. Nothing beyond K7's reviewed inputs.
- COMPUTATION: author logs reproduce; own arc oracle over GF(1000003) (oracle.py/.log, oracle_mateless.py/.log, exit 0), (z,z') enumeration, agrees fully.
- CONTROLS: C x C* fails at s.1 (Q0 not in C[f,u]); f invertible (no plane) admits p_N=16, so h=8 uses i>=0; no mate: P alone reaches p_N=18
  (z=(0,3,0)), so h=9 needs TD's z=2m (the mate). 3D control: no twig, never starts.
- NOT EXCLUDED: h_N>=10 (h=10 m=(1,0,0) survives the bound), the (N) leaf, row 8c, NQ production from an arbitrary source.

## 1. Inputs checked (base 6f745727; sha256 prefixes proof 167c2f90, part1 b98f62a5, part2 ed190201, part3 235e3b78)
- NQ(i): v_N(f^i u^j)=4i-19j and v_E3=i-5j are monomial on C[f,u]. p_D:=-v_D(P) exactly, so p_3 IS the E3 pole number.
  NQ(iii): p_3=2+2z1+z2, p_N=6+7z1+4z2+z3, q_3=3+2z1'+z2', q_N=9+7z1'+4z2'+z3'. The author's p_2=2+z1 and p_3=2p_2-2+z2 match.
- TD(iii): (p_D,q_D)=h_D(2,3) and z=2m, z'=3m. Hence 7m1+4m2+m3=h-3, p_3=2+4m1+2m2 and q_3=3+6m1+3m2. For h<=9, m1=0.
  Data: h=8 gives {(0,0,5),(0,1,1)}, h=9 gives {(0,0,6),(0,1,2)}, h=7 gives {(0,0,4),(0,1,0)} (calibration). The author's three routes agree.
  My enumeration over pairs (z,z') with 3p_D=2q_D at E2 and E3 gives the same sets (oracle.log, block A). Note the author's routes A and B
  are the same loop in different notation, and route C only counts. My (z,z') scan supplies the independent check.
- (Q1)-(Q2): deg P(0,u)=d>=1 puts the monomial u^d in P, so p_3>=5d. At (p_3,q_3)=(2,3), P and Q are constant on L0, which is excluded. This is correct and independent of h.

## 2. The E3 leading-form step, reconstructed
Author: the weight -h monomials are f^i u^j with i=-5h+19s, j=-h+4s, and v_E3=-s. The minimal s is 2 at h=7 and 3 at h=8,9.
So v_E3(m)<=-3 and v_E3(in_N P)=2v_E3(m)<=-6<-4=-p_3. Every monomial of in_N P is a monomial of P, and v_E3 is monomial, so this is a contradiction.
I checked it: the arithmetic holds and the step is valid. Monomial valuations are multiplicative, so v_E3(m^2)=2v_E3(m) even when m has several monomials.
The author's "FIRST GAP (b)" is not needed. The contradiction does not use the square structure, as the following stronger lemma shows.
Lemma B. For every nonzero P in C[f,u], p_N<=4p_3-ceil(p_3/5).
Proof. Take a monomial f^i u^j of P with 4i-19j=-p_N, and put e=i-5j. Then e>=-p_3. Also -v_N=-4e-j, and i>=0 gives j>=-e/5.
So p_N=-4e-j<=-4e-max(0,ceil(-e/5)). The right side increases as e decreases, so it is at most 4p_3-ceil(p_3/5). QED.
It is attained by f^(5c-p_3)u^c with c=ceil(p_3/5). Block C' of oracle.log confirms the maximum exactly for p_3=1..12, and 300 random polynomials never exceed it.
Application: the m2=1 datum has (p_3,p_N)=(4,2h), and 2h<=15 fails for h>=8. The same holds for Q: (q_3,q_N)=(6,3h), and 3h<=22 fails for h>=8.
The m2=0 datum has (2,2h), and 2h<=7 fails. At h=7 the m2=1 datum satisfies both bounds (14<=15, 21<=22), which is consistent with K7 being needed there.
So the exclusion at h=8,9 holds at the contract. It is a short proof, not only an oracle.

## 3. Applicability and dependency closure
- Keller enters only through TD(iii) (via (V) and the mate) and (Q1) (etale implies quasi-finite). Lemma B is plain monomial arithmetic.
  NQ(i) is the plane-specific input: (f,u) are coordinates on X=A^2, and L0 lies over the same point as N.
- No unreviewed dependency is added beyond those of K7, and those passed Opus review at this scope. The author's remark that TD/NQ are "AUTHOR-PROOF"
  understates their status: both are Opus IPWS (bl1 review-opus, bb3 review-opus).
- Section 3's claim about the Lemma L0 window (19*2>5h iff h<=7) is correct arithmetic but moot at h=8,9, because no datum exists there.
- Registry: grep for h_N and "twig data" in docs/results-registry.md finds no prior h_N=8,9 result. The result is new at this contract.

## 4. Controls
- Graded C x C* (P0=u^2, Q0=u^3+lam f/u): Q0 has the term f/u, so it is not in C[f,u]. NQ s.1 and the twig do not exist. This matches the K7 and TD
  failure lines. Reproduced.
- Plane removed (block D, f invertible, i>=-6): Lemma B weakens to p_N<=4p_3, and (p_3,p_N)=(4,16) becomes feasible. The h=8 exclusion therefore
  fails exactly when L0 is not polynomial-regular. (4,18) stays infeasible even then, so at h=9 the plane is not the operative hypothesis;
  the next item gives the operative one.
- Mate removed (oracle_mateless.log E): a single polynomial P on the anchored twig cannot have p_N=16 for any z, but can have p_N=18 via z=(0,3,0) or (1,1,1).
  The h=9 exclusion therefore needs TD's z=2m (z2 even), that is, the Keller mate. Morrow (J=0) fails at TD and (Q1), as already reviewed.
- 3D control: there is no twig, no L0 and no node grading, so the argument never starts. The dimension-two content is NQ(i)+(Q1), as in K7.

## 5. Minor and remarks
- proof.md s.2 says in_N P needs "v_E3>=-p_3" for its square. The precise statement is "every monomial of in_N P has v_E3>=-p_3". The author uses it correctly.
- The "proper power (f^4u)^3" remark at h=9 is irrelevant, as the author notes.
- Reviewer side remark (formula only, oracle_mateless.log F; not reviewed): Lemma B for P and Q, together with (Q1), leaves at h<=16 only
  h=7 (0,1,0); h=10 (1,0,0); h=11 (0,2,0), (1,0,1); h=14 (1,1,0); and h=15 (0,3,0), (1,1,1).
  So the next checkpoint is h_N=10, m=(1,0,0), with (p_3,q_3)=(6,9), and there both P and Q may be nonconstant on L0 (d<=1).
  The general implication z3<=p_2-ceil(p_3/5) (and its q-analogue) is a candidate filter for all h. It needs its own author and review before use.
