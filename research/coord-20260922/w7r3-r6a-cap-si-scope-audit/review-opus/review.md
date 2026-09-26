# Review: CAP-SI scope audit and Lemma A' (fresh independent reviewer, Opus)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE (Lemma A', rows M2, M4, M7, M8, M10 and the gcd-freeness of rows A1-A6 were rebuilt; no bad bridge found).
- SCOPE: SP1 and SP3 are hypotheses, not produced here. The contract clauses need no two-pair hypothesis. The cable-end discharge needs gcd(m',j)=1. The B=0 consequence inherits 2<=r<s from companion-b0 and a>0 from BB s.0.
- FROZEN INPUTS: base 827092b8. sha256 prefixes: proof.md 20cbeb70aa677dd3, check_corner_cable.py b4d34979a2c99c1c, receipt.txt bfa8e0a9b7bea7e9. The author's checker reproduces receipt.txt byte for byte.
- DEPENDENCIES READ: 03-marked-collar-repair.md (lines 14-232), R2 review s.1-2, s.5-6 and its reopen clause, BB proof.md s.0-3, graph nodes SI_CHART_TRACE_IDENTITY, SI_BRIDGE_B, SI_B0 (all IPWS).
- ORACLE: review-opus/oracle.py and oracle-receipt.txt. It uses a different code path. (1) An Abhyankar-Moh approximate-root reduction in C[t] computes delta2=deg_t G(p,q). (2) j comes from a fixed-point inversion. (3) A termwise numeric test checks that the separation is uniform in t. Result: delta2=m'rs-j on 7 curves, with m' in {2,3,4} and (r,s) in {(2,3),(3,5)}.
- CONTROLS: the contract fails at row 0 for Briancon, Henon and the SI nine-sheet control. It fails at A4 and W_X=B^4 for C*xC. It fails at A2 and A4 for C3. It fails at SP1 and A4 for RK. Lemma A' is a statement about plane curves and excludes nothing, so no control has to fail there.
- FIRST GAP (unchanged from author): producers of SP1 and SP3 at special infinity (item ii), the deeper cables gcd(m',j)>1 (item iii), and R6(b).
- NOVELTY: Bridge-B assumed the cable end as input. Lemma A' proves it for two-pair ends in the literal marked frame, which is new.
- MINOR: see section 4. There are two wording repairs and two inherited hypotheses to state. None of them changes the claim.
- AUTHOR != REVIEWER: this reviewer wrote none of the reviewed files.

## 1. Lemma A' reconstructed

Write A0=sum a_k u^k. Here A0(0)!=0 is the exact pole order n1 (R2 s.2, degree-one end). j is the first k with a_k!=0 and m' not dividing k. j exists because otherwise the unique place at infinity would be parametrized m'-to-1, which contradicts birationality.
Injectivity of T_t on |u|=eps, |eta|<=delta_+: equal Q forces u'=zeta u with zeta^n2=1.
(a) If zeta^n1!=1, then zeta is not in mu_gcd(n1,n2)=mu_m'. The centres differ by |A0(0)(1-zeta^-n1)|+O(eps), because A_t(0)=A0(0) for every t.
(b) If zeta is in mu_m'\{1}, then zeta^-n1=1. The terms with m'|k cancel, which leaves a_j(zeta^j-1)u^j+(1-t)O(u^(j+1)). The O-constant is uniform because A0 is analytic.
Both bounds are uniform in t, so the moving disks of radius delta_+<|a_j|min|zeta^j-1|eps^j/8 are disjoint.
03's field (2) is defined in the moving frame: its cutoff is in |eta| about the moving centre A_t(u). The displacement O(eps^min(m',j)) may be much larger than delta_+. That does no harm, because 03's construction never needs the displacement to be below the radius. ODE uniqueness then gives Phi_t(T_0)=T_t exactly.
The numeric oracle confirms the uniform bound. For example, C/280 gives min 0.0833, against 0.0833 predicted.
Endpoint: v=u^m', xi=a_j u^j+eta. V={|xi|<=delta_V} is 03 Lemma A's coprime (r,s) monomial tube, which is embedded, and its exterior is fibred by (P,Q)->(e^{ir}P,e^{is}Q). The whole family lies in int V, since |A_t-A0(0)|=O(eps^min(m',j)).
The action (v,xi)->(e^{-im'th}v,e^{-ijth}xi) is effective because gcd(m',j)=1. Its core has isotropy Z/m', and {eta=0} is one free orbit.
Signs: xi and eta are holomorphic normal coordinates, because d/dxi=v^-r d/dP. So the positive meridians are the counterclockwise xi- and eta-circles, and the knot direction is u clockwise (t=1/u runs counterclockwise on a large circle).
Orbit on T1: one negative u-turn together with j clockwise eta-turns, that is h_C=h_eta-j m_1. This is the author's claim.
Orbit on dV: m'h_0-j m_0 with h_0=ell_0+rs m_0, so a=m'rs-j.
Independent sign check (reviewer): h_0's rs follows from I_0(x^s=y^r, x^s=c y^r)=rs. The closed-braid linking of the constant-eta parallel with K is lk(h_eta,K)=m'^2 rs-(m'-1)j. Therefore lk(h_C,K)=m'(m'rs-j)=m'a, the cabling-annulus slope of C_{m',a}. BB (2.2) states the same slope: h_C|T1=ma m_1+ell_1.
Hand algebra: ma-w_Q-n1=beta-n2 with BB's w_Q. The symbolic line in the receipt shows the same identity.

## 2. Coprime-frame audit (rows A1-A7, M1-M10)

gcd(r,s) or T(r,s) appears only in the following places: 03 line 16 (hypothesis) and line 55 (Lemma A, D>0); 03 line 217 (trivial monodromy, via SP4); R2 lines 75, 287 and 348 (scope labels). R2 s.2 (Hodge index, tree, one edge, "exactly r,s" from degree one) and R2 s.5 (P/Q regular because s>r) hold verbatim for (n1,n2).
M4: 03 needs 3*delta<delta_+ with delta=eps^(k+em). Choosing m with k+em>j makes delta/eps^j tend to 0, so the choice works. m is fixed before eps.
M7/M8/M10: lift x h0+y d0 onto N h_C, using pi(h0)=e m_1 and pi(d0)=-h_eta+k m_1 (BB (1.2), literal). This gives y=-N and x=N(k-j)/e. The minimal N is e/gcd(e,k-j). By the exact identity k-j=eb+B, this equals e/gcd(e,B).
Then h_*=N((k-j)/e-b)m_M-N lambda=A_* m_M-N_* lambda. This is (0.3) on T_M. It agrees with BB (3.2), which uses the centrality argument inside pi1 of the cable space.
M5: when a retained component has degree >1, the construction of the missing solid torus (6) is unaffected. BB s.0 already allows such components.
Consumers: the framed-pair adapter s.0 and BB s.0-1 use only V, B, Mbar, D, N_Delta, lambda, the corner (1.1) and a tube embedded by actual separation. A grep finds no use of SP4, 03 (7) or (9), or r+s-1, except BB line 386, which is marked "control only".

## 3. Oracle (review-opus/oracle-receipt.txt, under 2 minutes)

delta2 is the t-degree of P^s-cQ^r after subtracting leading monomials P^al Q^be (al<s) until the degree is prime to m'. This is the Abhyankar-Moh second generator, a = I(C, approximate root), so it is independent of Puiseux inversion.
Results: C/280 gives j=9 and delta2=3. The generic (4,6) curve gives 1 and 11. Curve 46b gives 3 and 9. The m'=3 curves give 4 and 14, and 5 and 13. (6,10) gives 5 and 25. (8,12) with m'=4 gives 7 and 17. Every row satisfies delta2=m'rs-j.
Caution found: for C/280 the linking of K_inf with the naive core {P^3=Q^2} is 6, not a=3. So during the isotopy the strands cross that core. This is harmless, since the isotopy is ambient in V. It does mean that a must be read from the endpoint action or from the approximate root, not from the naive core.
Development note: the reviewer's first run of the oracle had a sign error in the inversion, which gave a false j=3 for C/280. It was corrected before the receipt was recorded.

## 4. Minor repairs (non-blocking)

(i) Replace "the flow is supported in the thin tube" (s.3) with "supported in the moving disks of radius delta_+ about A_t(u)".
(ii) CLAIM and s.5 should state 2<=r (companion-b0 hypothesis). For r=1 the companion is trivial, so the B=0 consequence is not covered.
(iii) a>0 is a hypothesis of BB s.0 and is not proved in s.3. For polynomial curves it is Abhyankar-Moh's delta2>0, as the oracle illustrates. State it as QUOTED-CHECKED or prove it.
(iv) For item (ii) of FIRST GAP, the (4,6) I=1 consequence still needs the SP1+SP3 producer, 01-source-extension s.2-3. This review did not audit it.
