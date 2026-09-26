# Nodal line, global geometry of V(H): degree, places at infinity, and a counting no-go

| card | |
|---|---|
| claim | (D) exact degree and points at infinity of V(H) for (deg P,deg Q)=(2G,3G), in four cases fixed by deg A and c0=alpha^3/beta^2. (E) each component T of the normalization of V(H) satisfies n_T+r_T+2g_T-2=sum_{b in B_T}(e_b-1), so every component that is not birational onto C forces a ramified crossing of C with pi(Z). (NG-B) budget (B), Theorem A with the self-node rule, N(i)-(iv), degree d-1 and (D) have a common numerical solution M_d for every d>=4, so they cannot exclude the nodal form |
| status | D: AUTHOR-PROOF; its line-data identities are EXACT-COMPUTATION-SCOPED (sympy 7/7, PARI/GP 7/7, independent random data). E, NG-B: AUTHOR-PROOF, not reviewed. Nodal exclusion (target): OPEN |
| base commit | 18ce45e3 (origin/main); read at HEAD edefa694, which touches no dependency |
| cell | FA/08 row 8c (b1), nodal normal form F\|L0=(u^2,u^3+eta u), eta!=0; consumer: NQ nodal contract at every h_N, row-8c carriers whose M or line restriction is the nodal (2,3) immersion |
| mechanism | intrinsic pullback g o F=fH; top forms of Keller pairs; Riemann-Hurwitz for V(H)->A^1_t; finite normalizer X=C^2 u Z with (B) |
| exact implication | (D), (E) as stated. Retired: "(B)+Theorem A+self-node rule+N(i)-(iv)+deg(V(H)/C)=d-1+(D) imply a contradiction" (s.4) |
| removed hypothesis | none for D/E. NG-B keeps the plane source (budget (B)), which the Luna C* x A1 control lacks |
| depends-on | bm1 Props U, N (Opus IPWS, bm2); (B)=C_20260922_KELLER_GENUS_DROP_BUDGET; Theorem A (registry l.201, 435); Luna chi formula (registry l.380) |
| control C x C* (u^2,u^3+lam f/u) | fails at s.1 line "H in C[f,u]": g o F is not polynomial, and the restriction is the cusp (eta=0) |
| control formal h19 | fails at s.1 line "H in C[f,u]": H is only in C[[f]][u], so it has no projective degree (D) and no closed curve (E) |
| Morrow J=0 / fold W | Morrow fails at N(ii) (H(0,u)=0) and at (D3) "r>=G+2", which uses J=kappa. W fails at (E), "T unramified" (V->C ramifies on the fold) |
| Luna etale C* x A1 map | satisfies (E) (n=2,r=2,g=0, two e=2: 2=2). Fails at (B) and (D): its source is not A^2 |
| Danielewski A^2->Y_(l+1), RK, 3D, Briancon | Danielewski: target not A^2, so the plane cubic g, (B) and N(iv) are unavailable. RK: (B) and Theorem A fail (registry l.217). 3D: fails at N(ii), no hypersurface. Briancon: no mate |
| first gap | no bound on the number of ramified crossings of C with pi(Z) (points of Z over C with nu*d_x>beta_x). Neither (B) nor the self-node rule controls them |

## 1. Setup: H is intrinsic

Let F=(P,Q) be Keller on C[f,u] with J=kappa, generic degree d>=2, and F|L0 nodal after Prop U. Write X=C^2 u Z for the normalization of the target in C(f,u). Here pi:X->C^2 is finite of degree d, Z is a disjoint union of Z_i≅A^1 with generic ramification m_i, and d_x is the local degree (Theorem A, (B)). For every target automorphism phi, the pair phi o F with curve phi(C) and equation g o phi^{-1} gives the same polynomial g o F. So fH:=g o F depends only on F and C, up to a scalar. "H in C[f,u]" is where both the C x C* control and the formal control fail.

## 2. Proposition D (first checkpoint): degree and points at infinity

Hypotheses: in some target coordinates, deg P=2G and deg Q=3G with G>=2. By Keller, the top forms are dependent, so P_top=alpha S^2 and Q_top=beta S^3 for a form S of degree G. Prop U's normalization is P^=aP+b, Q^=c(Q-A(P)) with deg A<=2, taking F|L0 to gamma=(u^2,u^3+eta u). Then fH=Q^^2-P^(P^+eta)^2.

(a) f | S. Proof: P^(0,u)=u^2 has degree 2<2G, so (P_top)(0,u)=0.
(D1) deg A=2 (A=a2x^2+...). Then deg Q^=4G, deg fH=8G and (fH)_top=c^2 a2^2 alpha^4 S^8.
(D2) deg A<=1 and c0:=alpha^^3/beta^^2 !=1, where alpha^=a alpha and beta^=c beta. Then deg fH=6G and (fH)_top=(beta^^2-alpha^^3)S^6.
(D3) deg A<=1 and c0=1. Then fH=-(R+2eta P^^2+eta^2 P^) with R=P^^3-Q^^2 of degree r>=G+2. If r<4G: deg fH=4G, top -2eta alpha^^2 S^4. If r>4G: deg fH=r, top -R_top, and R_top has the same zero set as S. If r=4G: deg fH<=4G, and cancellation is possible, so the top form is not fixed by these data.
(b) Except in the tie r=4G of D3, the points of the closure of V(H) on the line at infinity are exactly the zeros of S, i.e. the points at infinity of a generic fibre of P. They include p_inf=[0:1:0] of L0, with I(V(H)bar,L0bar;p_inf)=deg H-2.
(c) Hence deg H=8G-1, 6G-1, 4G-1 or r-1 (r>4G). Outside the tie, deg H>=4G-1, and the closure of V(H) meets the closure of L0 at p_inf with multiplicity at least 4G-3.

Proof. D1 and D2 follow by expanding the top degree, since the lower terms of P^ and Q^ have degree <2G and <3G.
- D3, r>=G+2: J(P^,R)=-2Q^ J(P^,Q^)=-2ac kappa Q^ has degree 3G, and deg J(A,B)<=deg A+deg B-2.
- If r>G+2, the inequality is strict, so the degree-(2G+r-2) part J(P_top,R_top) vanishes. So R_top is dependent on S^2 and has the same zeros. This covers r>4G.
- (b): H_top=(fH)_top/f, whose zeros are the zeros of S, and f|S by (a).
- (c): intersect with L0bar. The affine part gives deg_u H(0,u)=2 (N(ii)), and the rest lies at p_inf. QED.

The line-data identities (every case except the Keller inequality r>=G+2) were checked on random pairs with the prescribed top forms and restriction, G=2,3,4 (case II needs G=4 to get r<4G). Engines: check.py (sympy) and check.gp (PARI/GP), with separate random data. Logs: check.log (ALL PASS 7) and check_gp.log (7/7). Keller is not imposed there. Its only input is r>=G+2, which is proved by hand above.

Scope note. The NQ contract uses the v_N weight, not the ordinary degree. The NQ leading forms are u^2 and u^3 only at h_N=19, where c0=1 in v_N weight. Which of D1-D3 occurs at a given h_N is left to the consumer.

## 3. Proposition E: the cover identity and where B lives

Let Vt=u T be the normalization of V(H). By N(iv) each t_T:T->A^1_t is unramified of degree n_T. Let r_T be the number of places over t=inf and B_T the finite-target missing places, with indices e_b. Then:

(E1) n_T+r_T+2g_T-2 = sum_{b in B_T}(e_b-1).
(E2) sum_T n_T = d-1-lambda. Here lambda=0 iff C is not contained in S_F. If C=pi(Z_j) with Z_j->C birational, then lambda=m_j, and the self-node rule of Theorem A (registry l.435) gives m_j=1.
(E3) Let C not be contained in S_F, and let x in Z with pi(x)=s in C. Let nu(s) be the number of branches of C at s (2 at the node n0, else 1), and beta_x the number of branches of the closure of V at x. Then sum_{b at x} e_b = nu(s) d_x. Every b lies at such an x, and L0 acquires no point of Z.

Proof.
- (E1): Riemann-Hurwitz for bar t_T of degree n_T gives 2-2g_T = 2n_T-(n_T-r_T)-sum_B(e_b-1). There is no ramification inside T (N(iv)).
- (E2): generic fibre count over C.
- (E3): the closure of V in X is finite over C. A missing place over finite t is not in C^2, because V is closed there, so it lies in Z. pi has local degree d_x, so the preimage of each branch of C at s has total degree d_x near x. L0->C is finite, so L0 is closed in X. QED.

Corollary E4.
- If n_T=1, then T≅A^1 minus B_T, birational onto C, and every e_b=1.
- If n_T>=2, then sum_{B_T}(e_b-1)>=n_T+r_T-2>=n_T-1>=1. So C passes through pi(x) for some x in Z with nu d_x>beta_x, a ramified crossing.
- In total, sum_x(nu d_x-beta_x) = d-1-lambda+sum_T(r_T+2g_T-2).
A degree-(d-1) cover needs only r_T>=1 per component, so the question is not a lack of branches at infinity. The real requirement is enough ramified crossings.

## 4. Decision at the checkpoint, and no-go NG-B

Question: do (B) and the self-node rule bound the branches of V(H) at infinity below what the cover needs? No.
- (E1) is satisfied by any number of places at infinity, r_T>=1 per component.
- The required ramification sum_B(e_b-1) is paid for by crossings C∩pi(Z_i) at general points x of Z_i. There d_x=m_i and beta_x=1, so the contribution is m_i-1.
- (B), mu-1=sum m_i+sum_x(d_x-m_i), bounds the m_i and the excess points but not the number of crossings. That number is an intersection count of C with pi(Z_i), which grows with deg pi(Z_i).
- The self-node rule constrains only components of pi(Z) with a self-node. It is vacuous when C is not in S_F.

Model M_d (d>=4), a common solution of every identity used:
- Z=Z_1≅A^1 with m_1=2 and one excess point x* with d_{x*}=d-1, pi(x*) not on C. (B) reads d-1=2+(d-3). The Euler check is chi(X)=d-[(m_1-1)+(d-3)]=2=chi(C^2)+chi(Z_1).
- pi(Z_1) is smooth, not contained in C, and meets C transversally at d-2 smooth points s_k of C, all at general points of Z_1 and away from the node.
- V(H) is irreducible with T of genus 0, n=d-1, r=1 (index d-1) and B={b_1..b_{d-2}}, all e_b=2.
- (E1): (d-1)+1+0-2 = d-2 = sum(e_b-1). chi(T) = 2-1-(d-2) = n-sum e_b = (d-1)-2(d-2).
- Fibre over s_k: 1 point on L0, (d-1)-2 points of V, and d_x=2 in Z, total d. Over n0: 2 points on L0 and d-2 nodes of V. The branches split as N(iii) requires, (0,u+) on the t=u- sheet and conversely, giving n=d-1 on each sheet.
- (D): the single place over t=inf, and every B place, can lie at zeros of S, with contact deg H-2 at p_inf. (D) restricts only the total degree and the directions.
This model is a numerical solution, not a Keller map. It shows that no argument using only these linear and Euler identities can exclude the nodal form. It retires the implication in the card, which strengthens the retired Luna Euler count (route ledger 7897) by adding the plane budget (B), Theorem A and (D). Not claimed: equivalence with JC2, or any h_N exclusion.

## 5. Towards (4): places at infinity against the NQ boundary

Lemma P (AUTHOR-PROOF). Along a place of T over t=inf with index k, the pole orders of (P^,Q^) are exactly (2k,3k), because P^=t^2 and Q^=t^3+eta t. A place of T in B lies on a horizontal (dicritical) boundary divisor or at a point of indeterminacy. Suppose V(H) meets a boundary divisor E of a compactification transversally at a general point, as a place over t=inf. Then (ord_E P^,ord_E Q^)=(-2,-3) and k=1. More generally, a divisor E carrying such a transverse place needs (ord_E P^,ord_E Q^)=(-2k,-3k). E1 of the NQ completion, with pole orders (2,3), is one such divisor, with k=1. The pole orders of the other marked divisors are not checked here.
- If ord_E1(R)>-4, then at general points of E1, g o F ~ -2eta P^2 has exact pole order 4. So V(H) avoids general points of E1, and its places over t=inf all sit at special points (corners, zeros of the E1 coefficient of P).
- Then the ramified-crossing requirement E4 becomes a condition on how C meets pi(M) and the other horizontal images.
The sign of ord_E1(R)+4 on the actual carrier is not computed here. The E1 transport gives deg R<=p+4 deg_u R, which is not this order.

## 6. First gap and next step

- Gap: an upper bound, from the actual plane source, on the number of ramified crossings C∩pi(Z) (the sum in E4), or on the index of the t=inf places. (B) and Theorem A give neither.
- Next decisive test: on the E1-transport carrier, compute ord_E1(R) and the horizontal divisors with their images pi(E_h). Then count C∩pi(E_h) against E4. If there are fewer than n_T-1 ramified crossings, (E1) fails. A single crossing count exceeding the need is the obstruction model.

## Files

- check.py and check.log (sympy, 7 PASS); check.gp and check_gp.log (PARI/GP, 7/7). Each runs in under 5 s under timeout 120.
