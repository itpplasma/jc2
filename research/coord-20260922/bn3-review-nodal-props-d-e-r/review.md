# bn3: fresh review of bn1 Props D/E/NG-B and bn2 R/R'/T/NG-C. First checkpoint: Prop D

| card | |
|---|---|
| claim reviewed | bn1 Prop D: exact degree and places at infinity of V(H) for (deg P,deg Q)=(2G,3G), G>=2, in cases D1 (deg A=2), D2 (deg A<=1, c0!=1), D3 (deg A<=1, c0=1; r<4G, r>4G, tie r=4G) |
| verdict (checkpoint) | Prop D: INDEPENDENT-PASS-WITH-SCOPE (scope in s.3). No bad bridge. One presentation gap in (b) for D3 r>4G ("p_inf lies on the closure" needs f^2 \| R_top, not only V(R_top)=V(S)); repaired in s.2 (f^3 \| R_top) |
| evidence status | Prop D: AUTHOR-PROOF, now independently reconstructed by hand (s.2). Line data EXACT-COMPUTATION-SCOPED on a third engine (Macaulay2 1.26.06, oracle_d.m2, 11/11 true, all five sub-cases D1 G=2,3; D2 G=2,3; D3 r<4G G=4), plus a non-Keller control showing the D3 r>4G clause really uses J=kappa |
| not yet reviewed | Prop E, NG-B (bn1); R, R', Lemma T, NG-C/M'_d (bn2). Stopped at the first checkpoint; preliminary notes only in s.5, no verdicts |
| base commit | 21e466b8 (HEAD = base; frozen inputs unchanged, git status clean on them) |
| frozen inputs (git blob at 21e466b8) | bn1 proof.md 5d5a6830; bn1 check.py 2f44672d; bn1 check.gp 0c447862; bn2 proof.md cab76cbc; bn2 check.py 7325024d; bn2 oracle.gp 2beb1897; bm1 proof.md c9843d53; genus-drop-attack proof.md 5cec797e |
| cell | FA/08 row 8c (b1), nodal normal form F\|L0=(u^2,u^3+eta u), eta!=0 |
| mechanism | Keller top-form dependence P_top=alpha S^2, Q_top=beta S^3; expansion of fH=Q^^2-P^(P^+eta)^2; Keller degree inequality r>=G+2 via J(P^,R)=-2ac kappa Q^; Bezout with L0 bar |
| depends-on | J=kappa (top forms; D3 r>=G+2); bm1 Prop U normalization (deg A<=2) and N(ii) H(0,u)=-kappa(u^2+eta) (IPWS, bm2-review-r8c-b1-props-uns). D uses neither Theorem A nor (B) |
| control C* x C (u^2,u^3+lam f/u) | fails at D's first line: Q is not in C[f,u], so no top forms/degree; also eta=0 (cusp) violates U |
| control Danielewski A^2->Y_(l+1) (review-luna) | fails at the hypothesis "target A^2 with coordinates (P,Q)": no plane cubic g, no fH, no (P_top,Q_top) |
| control fold cusp W=(z^3+wz,w) | fails at "P_top=alpha S^2, Q_top=beta S^3" (J=3z^2+w not constant, and degrees (3,1) are not (2G,3G)); also fails N(ii) |
| control 3D (docs/control-normalization.md), Briancon, RK | 3D: fails at "g o F=fH" (line image codim 2). Briancon: no mate Q, D has no Q. RK (registry l.217): rational on Omega!=C^2, fails at D's first line (no polynomial top forms) |
| first gap | none inside D. Applicability gap: D's hypothesis "(deg P,deg Q)=(2G,3G) in the Prop U target coordinates" is not supplied by NQ/TD or Prop U (bn1 scope note); each consumer must supply it |

## 1. Frozen inputs and method

I read bn1 proof.md and bn2 proof.md in full, the Prop U/N statements in bm1 (s.2-3) and the head of their IPWS review (bm2-review-r8c-b1-props-uns), and Theorems A/B of genus-drop-attack (s.1-3). I did not run or read the authors' check scripts. The oracle is my own Macaulay2 script `oracle_d.m2` (sha256 prefix 76686074e263100e), log `oracle_d.log`, run under `timeout 120` (< 10 s).

## 2. Prop D reconstructed

Setting. F=(P,Q) on C[f,u], J(P,Q)=kappa!=0, deg P=2G, deg Q=3G, G>=2. After Prop U: P^=aP+b, Q^=c(Q-A(P)) (A composed with the affine x-change is again a polynomial of the same degree, so writing A(P) or A(P^) is only a renaming), F^|L0=gamma=(u^2,u^3+eta u), g=y^2-x(x+eta)^2 (check: g(gamma(t))=t^2(t^2+eta)^2-t^2(t^2+eta)^2=0), fH=g(F^).

Top forms. deg P+deg Q-2=5G-2>0, so the top part J(P_top,Q_top) of J vanishes; two dependent forms are c1 h^i, c2 h^j for one form h. From 2G:3G one gets i:j=2:3, so P_top=alpha S^2, Q_top=beta S^3 with S=h^{i/2}, deg S=G. c0=alpha^^3/beta^^2 is invariant under S -> lambda S. Correct.

(a) P^(0,u)=u^2 has degree 2<2G, so S(0,u)=0 and f | S. Correct (needs G>=2, stated).

D1 (a2!=0). deg A(P)=4G>3G, so Q^_top=-c a2 alpha^2 S^4 and deg Q^=4G; Q^^2 has degree 8G, P^(P^+eta)^2 degree 6G. (fH)_top=c^2 a2^2 alpha^4 S^8 (bn1 writes it for A in the P variable; identical up to the renaming above). Correct.

D2. deg A(P)<=2G<3G, so Q^_top=beta^ S^3; the 6G part of fH is (beta^^2-alpha^^3)S^6, nonzero iff c0!=1. Correct.

D3. fH=Q^^2-P^^3-2eta P^^2-eta^2 P^=-(R+2eta P^^2+eta^2 P^). R!=0, since J(P^,R)=-2Q^ J(P^,Q^)=-2ac kappa Q^!=0 (J(P,A(P))=0). deg J(P^,R)=3G<=2G+r-2 gives r>=G+2. For r<4G the top is -2eta alpha^^2 S^4 (eta!=0); for r>4G it is -R_top; tie undetermined. Correct.

r>4G, zero set. r>G+2 makes the degree-(2G+r-2) part J(P^_top,R_top) vanish, so S^2=c1 h^i, R_top=c2 h^j for one form h. Correct as written.

(b) Places at infinity. H_top=(fH)_top/f. For D1, D2, D3 r<4G, (fH)_top is a constant times S^k with k in {8,6,4}, and f|S, so f^{k-1} | H_top with k-1>=3: V(H_top)=V(S) and p_inf=[0:1:0] is on the closure.
PRESENTATION GAP (D3, r>4G). "R_top has the same zero set as S" gives V(H_top) contained in V(S), but p_inf lies on the closure only if f^2 | R_top, and bn1 does not show this. REPAIR: 2G=i deg h and r=j deg h, so r>4G forces j>2i>=2, hence j>=3. f | S^2=c1 h^i with f irreducible gives f | h, so f^3 | R_top and f^2 | H_top. Then V(H_top)=V(S) and p_inf is on the closure. The claim holds as stated.

(c) Bezout with L0 bar (f=0): L0 is not a component (f does not divide H by N(ii)). The affine part is dim C[u]/(H(0,u))=2 (two simple roots u+- with eta!=0), and L0 bar meets the line at infinity only at p_inf, so I(p_inf)=deg H-2. deg H=deg(fH)-1 gives 8G-1, 6G-1, 4G-1, r-1; outside the tie deg H>=4G-1 and I(p_inf)>=4G-3. Correct.

Keller inputs actually used: J(P_top,Q_top)=0 (J constant, nonzero degree sum), r>=G+2 and the dependence for r>4G (J=kappa globally), and N(ii) (J=kappa on L0). Theorem A, (B), E and U beyond the normal form with deg A<=2 are not used.

## 3. Verdict on Prop D, with exact scope

INDEPENDENT-PASS-WITH-SCOPE: let F be a plane Keller pair on C[f,u] (J=kappa in C*) with F|L0 in Prop U normal form after P^=aP+b, Q^=c(Q-A(P)), deg A<=2, eta!=0, and with (deg P, deg Q)=(2G,3G), G>=2, in the coordinates BEFORE that normalization (ordinary total degree in the source coordinates (f,u) in which L0={f=0}). Then D1-D3 and (a)-(c) hold as stated, with the (b) repair f^3 | R_top in D3 r>4G. In the tie r=4G only deg H<=4G-1 is asserted.

Scope limits for consumers (not defects):
- The (2G,3G) ordinary-degree hypothesis is an input. NQ/TD gives v_N weights (p_N,q_N)=(2h_N,3h_N), not ordinary degrees (bn1 scope note). If the (2G,3G) coordinates differ from the Prop U target by more than (affine x, y -> y-A(x) with deg A<=2), D does not apply as written.
- deg A<=2 comes from Prop U (deg Q(0,u)<=4 at 19<=h_N<=28). For deg A=k>=2 the D1 computation gives deg fH=4kG, not 8G.
- The D1/D2/D3 split is decided by the carrier; D does not say which case occurs.
- bn2's "(R) ... D2: <= 6G-2" is deg H-c<=6G-1-1 with c>=1: consistent with D.

## 4. Independent replay (Macaulay2, oracle_d.log)

Construction, not copied from bn1. Random rational forms, seed 20260923, eta=3/5, kappa=2/3. S=f*(random form) (D1, D2) or S=f^2*(random quadric) (D3). P=alpha S^2+f p(u)+f^2*(random, deg<=2G-3)+u^2, with p(0)=kappa/eta. Q=beta S^3+f q(u)+f^2*(random, deg<=3G-3)+u^3+eta u+A(u^2), with q=(p Q_u(0,u)-kappa)/(2u), so that J(P,Q)|_{f=0}=kappa exactly (N(ii) then holds). Q^=Q-A(P). D3: P=S^2+p1, Q=S^3+(3/2)S p1+q1, deg p1, deg q1<=3, G=4, so r=15<16. Full Keller is not imposed and is not needed for these cases.

Checks per case: deg H; the exact top form of fH; V(H_top)=V(S) (radical equality); p_inf on the closure; I(p_inf)=ord_w H^h(0,1,w) against deg H-2; H(0,u)=-kappa(u^2+eta).

| case | deg H (expected) | (fH)_top identity | V(H_top)=V(S) | I(p_inf)=deg H-2 |
|---|---|---|---|---|
| D1 G=2 | 15 (15) | a2^2 alpha^4 S^8 true | true | 13=13 |
| D1 G=3 | 23 (23) | true | true | 21=21 |
| D2 G=2 (c0=(5/2)^3/(7/3)^2!=1) | 11 (11) | (beta^2-alpha^3)S^6 true | true | 9=9 |
| D2 G=3 | 17 (17) | true | true | 15=15 |
| D3 r<4G G=4 (r=15) | 15 (15) | -2 eta S^4 true | true | 13=13 |
| CONTROL D3, r=17>4G, J=kappa on L0 only | 16 | n/a | FALSE | 14=14 |

The control keeps J|L0=kappa and N(ii), but not global Keller. It has r=17>4G and V(H_top)!=V(S). This confirms that D3's r>4G clause uses the global inequality r>=G+2 and the J(P_top,R_top)=0 step, as bn1 says, and is not a line-data identity. The D3 r>4G branch therefore rests on the hand proof in s.2, which I pass.

Hostile controls for D: see the card. Each fails at the hypothesis line named there. None satisfies "Keller on C[f,u] with nodal L0 restriction", so none tests D's conclusion. D is an unconditional computation inside its hypotheses.

## 5. Remaining items: preliminary notes only (no verdicts; reviewed after the checkpoint)

- Theorem A and (B), as used by E/R/NG-B/NG-C. I checked the hypotheses in genus-drop-attack s.1-3. Both need only a Keller (etale) map on C^2 with finite normalizer X. The Kaliman-direction fibre hypothesis in s.1 is not used in the proofs of A or B. So they apply to the nodal carrier. D uses neither.
- Citation drift. bn1 E2 cites "self-node rule of Theorem A (registry l.435)". At base 21e466b8, l.201 is Theorem A, but l.435 is the R7 attached-collapse corridor. The self-node rule is quoted at l.440 (nodal III*: "reviewed Theorem A makes a self-node component unramified"). The rule itself still needs to be located and checked before I give a verdict on E2 with lambda=m_j=1.
- M'_d (bn2 s.4), local realizability at x*. Here is a constraint that none of the listed identities records. X is normal at x*, so pi is a connected (d-1)-sheeted cover of (small ball minus Gamma), with Gamma=pi(Z_1) near s. If Gamma were smooth at s, then pi_1=Z is generated by the meridian, which would have to be a (d-1)-cycle. That gives m_1=d-1, contradicting m_1=2 once d>=4. So in M'_d (and at x* in M_d), pi(Z_1) must be singular at s. This does not refute M'_d, whose claims are numerical and silent on Gamma. The d=4 case is at least locally consistent: take Gamma a cusp germ, meridians a=(12), b=(23) (type 2^1 1^1, so one Z_1 point with m=2 plus one unramified sheet), and C a smooth germ transverse to the cusp tangent. The loop of C around s is ab=(123), a single 3-cycle, so beta_{x*}=1 and e_b=3=d-1. This is a hand argument, not yet checked by computation. The consequence to test: NG-C retires only inequalities in the listed inputs. A route using local fundamental groups at excess points is not retired by M'_d.
- A non-pullback datum not used by NG-C. At the place of T over t=inf with index n=d-1, P^ has pole order 2(d-1), and this pole order is at most 2G rho_inf. So rho_inf>=(d-1)/G, and Bezout with L_inf (sum rho=deg H, two places) gives d<=G(deg H-1)+1. That is an upper bound on d, so not a contradiction. It is recorded as an unverified candidate input for the weight gap.

## 6. First gap and next step

- Prop D passes (s.3). D is not the gap. The gap it leaves to consumers is the (2G,3G) ordinary-degree hypothesis.
- Next, in order: E1-E4 line by line, including locating and checking the self-node rule; R/R' (Bezout over places at infinity, E3's "missing places lie in Z"); Lemma T (principal-divisor argument), with an independent replay of bn2 s.5A in Macaulay2 or Singular; then M'_d against every claimed hypothesis, with the local pi_1 constraint above made rigorous.

## Files

- review.md (this file); oracle_d.m2 (Macaulay2 oracle, sha256 prefix 76686074e263100e); oracle_d.log (11 checks true, plus the control FALSE as intended). Reproduce: `timeout 120 M2 --script oracle_d.m2`.
