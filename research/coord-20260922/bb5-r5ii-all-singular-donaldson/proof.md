# R5(ii) all-singular H>=3: the lens-space filling argument extends; the Donaldson route cannot

- CLAIM. (A) R5(ii) all-singular is excluded at every H>=2, checkpoint H=3: no actual plane Keller normalization with irreducible, non-special coprime (r,s) marked end has H>=3 missing primes all singular in Y. (B) No-go: Donaldson diagonalization cannot give this. The actual trace form has signature (H-1,1), so every closed 4-manifold containing it is indefinite.
- STATUS. (A) AUTHOR-PROOF, by composing reviewed inputs. The new work is the whole-boundary lens identification at H>=3 and the explicit class; it needs a fresh Luna review. (B) AUTHOR-PROOF, elementary. check_h3.py/.log: EXACT-COMPUTATION-SCOPED cross-check of the form only, not of the proof.
- BASE. 3a5be80d, clean tree; new files only in this directory.
- CELL. FA/08 s.4 R5 (Y singular on a missing prime); RED item R5(ii) in FA/12 s.3; attack 3 in FA/12 s.5.
- MECHANISM. Planned: Donaldson diagonalization. It retires in s.2. Used instead: the H=2 Ozsvath--Szabo L-space filling argument, extended. Each normal-meridian filling has distance one from h, so quotient points never become boundary cone points and the outer boundary has at most t<=2 cone points.
- DEPENDS ON. r5-hmge3-smooth-cap-low s.2-3, the Luna IPWS all-H source (arbitrary quotient/smooth pattern), equations (1),(3),(4),(5); r5-two-singular-trace-low s.2-5 and its Luna IPWS; bb1 Lemma S (scoped review); Theorem R; BdO Thm (2'), Prop (2); OS 2004 Thm 1.4. All quote-checks are inherited from those reviews (s.4).
- CONTROL C*xC punctured plane: the source boundary is S1xS2, not S3. It fails at s.3 step (a), the S3 Seifert count t+#{a_i>1}<=2 and Pi|E|=1.
- CONTROL Danielewski A^2->Y_(l+1) (danielewski-general/review-luna): the target is not A^2 and there is no Keller corner. It fails at s.3 (1), the slope a_i e_i=g_i L-1, and at (5). Its trace form is negative definite, so s.3 step (c) fails.
- CONTROL fold cusp W=(z^3+wz,w): finite, so H=0 and the claim is vacuous. Jac is nonconstant, so it would fail at s.3 (1), the Jacobian corner order.
- CONTROL Briancon: no mate, hence no Y; fails at setup. RK maps: the source is not A^2 and has no B4/S3; they fail at s.3 (a).
- CONTROL 3D (docs/control-normalization.md): no real-4-dim source trace, no Seifert S3 and no L-space filling theorem. It fails at s.3 step (a), and the dimension-two input is s.3 (d).
- FIRST GAP. Fresh independent review of the composition in s.3: step (b), the whole boundary V0(m_1..m_H) is a lens space at H>=3; and step (c), all-singular framings. No gap is known.
- NON-CLAIMS. Special or reducible ends; other RED cells; unrestricted JC2.
- FLAG: claimed-exclusion (conditional only on the reviewed inputs).

## 1. Setting (verbatim from the reviewed all-H source)

X=C^2 -> Y -> C^2 is the actual finite normalization, and Y\X has H missing primes M_1..M_H. They are disjoint A1s (BGV/ADM). Each carries exactly one quotient point z_i of type 1/g_i(1,-e_i), with g_i>=2 (all-singular) and gcd(g_i,e_i)=1. Theorem R gives residue degree one and rho(h)=id for the marked outer fibre h. The reviewed mixed H>=3 packet builds one source S3=dB4, cut as S3=V0 u (u_i P_i) (its s.2). Its review reconstructs the construction for "any allowed pattern of quotient and smooth caps"; smoothness enters only its consumer (its s.4-5). With L=r+s, A_1..A_t the genuine cone orders of V0, D=prod A_l and Pi=D prod a_i, the reviewed equations are:

    (1) beta_i=a_i m_i-g_i h,  a_i e_i=g_i L-1,  a_i>0;   h=(k_i/e_i)m_i-d0_i, Delta(m_i,h)=1
    (3) t+#{i: a_i>1}<=2
    (4) L=Pi(H-2+t-sum_l 1/A_l+sum_i 1/a_i),  E_source=-1/Pi
    (5) h=-Pi sum_i beta_i/a_i   (in H1 of the core-link exterior)

## 2. Why Donaldson's theorem is the wrong tool here (no-go, part B)

Donaldson's diagonalization theorem says a DEFINITE intersection form of a closed smooth oriented 4-manifold is diagonal over Z. It is NOT imported and NOT quote-checked; nothing below uses it. Its hypothesis can never be met by a closed manifold containing the actual trace:

The trace matrix (s.3 (c)) is Q=Dg-Pi v v^T, with Dg=diag(g_i/a_i) positive definite and v_i=g_i/a_i. A rank-one negative perturbation of a positive definite matrix has at most one negative eigenvalue. The matrix determinant lemma gives

    det Q = det Dg * (1-Pi v^T Dg^{-1} v) = prod(g_i/a_i) * (1-Pi sum_i g_i/a_i).

Pi/a_1 is a positive integer, so Pi sum g_i/a_i >= g_1 >= 2. Hence det Q<0 and sign(Q)=(H-1,1). The class Z of s.3 is a nonzero class of positive square, and the rank-one direction gives a class of negative square. Every closed 4-manifold containing W, with either orientation, has b+>=1 and b->=1. Donaldson therefore constrains none of them. The task's goal, "positive subspace H-1 but not diagonalizable", is also moot: an odd indefinite unimodular form is diagonalizable by the classification of unimodular forms, and an even one is not definite. RETIRED IMPLICATION: "Donaldson diagonalization applied to a closure of the actual trace or core excludes R5(ii) all-singular". The obstruction comes from b2+ of a Stein filling, which is a Floer-theoretic statement, not from definiteness.

## 3. Proof of (A), checkpoint H=3 (the argument is uniform in H>=2)

(a) Cone count on the ORIGINAL S3. Filling V0 along every beta_i gives the source S3, fibred over S2. The core K_i of P_i has order Delta(beta_i,h)=a_i. A Seifert fibration of S3 has at most two exceptional fibres, which is (3). This is the reviewed step; it holds at any H.

(b) The outer boundary is a lens space. As in the H=2 packet (its (3)): dW_Y=V0(m_1,...,m_H), and each quotient point z_i lies INSIDE W_Y. Its lens link is not a boundary component. By (1), Delta(m_i,h)=1, so each normal filling adds a REGULAR fibre. dW_Y is therefore Seifert over S2 with only the t cone points of V0, and t<=2 by (3). The number of primes H plays no role. A Seifert space over S2 with <=2 cone points is a union of two solid tori, hence a lens space, S3 or S1xS2. Its Euler number is E_Y=E_source+sum_i g_i/a_i=mu/(rs), nonzero, by the reviewed fibre-degree-one pullback. So |H1|=D|E_Y|, the space is a rational homology sphere, and it is a lens space (S3 allowed). The FA/12 phrase "three cone points" counted the three quotient points z_i as boundary cone points. They are interior (H=2 packet eq. (3), reviewed), and that phrase is corrected here.

(c) Trace form and explicit class. Attach one normal 2-handle at a regular point of each M_i to the same W_X=B4. Its attaching knot C_i is m_i pushed into P_i: a winding-g_i cable of K_i with torus (normal product) framing. From (1) and (5), in the core-link exterior,

    m_i = q_i beta_i - sum_{j!=i} (g_i Pi/(a_i a_j)) beta_j,   q_i=(1-g_i Pi/a_i)/a_i.

Here beta_j is the meridian of K_j, so lk(m_i,K_i)=q_i and lk(m_i,K_j)=-g_i Pi/(a_i a_j). Winding g_j gives

    Q_ii = g_i q_i = g_i/a_i - Pi g_i^2/a_i^2,   Q_ij = -Pi g_i g_j/(a_i a_j),   Q = Dg - Pi v v^T.

This is the reviewed H=2 formula (10), and at a smooth prime (g_j=1) the reviewed mixed formula (7). The pairings are integers: Pi/(a_i a_j)=D prod_{l!=i,j} a_l, and the log confirms Q_ii integral on all data. The capped pushed-in Seifert surfaces Sigma_i lie in the regular part of W_Y and avoid the resolution chains. At H=3 set

    Z = g_2 a_1 Sigma_1 - g_1 a_2 Sigma_2,   Z^2 = g_1 g_2^2 a_1 + g_1^2 g_2 a_2 > 0.

Expansion: g_2^2 a_1^2 Q_11 = g_1 g_2^2 a_1 - Pi g_1^2 g_2^2; g_1^2 a_2^2 Q_22 = g_1^2 g_2 a_2 - Pi g_1^2 g_2^2; -2 g_1 g_2 a_1 a_2 Q_12 = +2 Pi g_1^2 g_2^2. Pi and Sigma_3 drop out, so the framing-sign-sensitive Pi terms cancel. Only the sign of the reviewed diagonal term g_i/a_i>0 is used, and it is fixed by Lemma S (beta_i=a_i m_i-g_i h, a_i>0) exactly as at H=2. Every nonzero x in ker v^T (dimension H-1) has x^T Q x=sum g_i x_i^2/a_i>0. A class of positive square is nonzero, so no relation in the resolved core kills it; injectivity of the trace homology is not needed.

(d) Stein filling of the whole boundary, and the contradiction. Resolve all H quotient points minimally inside a slightly larger strictly pseudoconvex normal core. The exceptional set is H disjoint minimal cyclic chains with no (-1)-curve, and every compact curve is exceptional because its image in affine Y is a point. BdO Thm (2') and Prop (2) apply to a disconnected exceptional set; this is verified in the mixed-packet Luna review, whose proof reduces to one component. The differentiably trivial deformation carries the whole inner resolved core with its collar to a compact Stein domain W. W has boundary dW_Y, a lens space by (b), in its inherited orientation, and it contains Z with Z^2>0, so b2+(W)>=1. Ozsvath--Szabo (G&T 8 (2004)) Theorem 1.4 says symplectic fillings of L-spaces have b2+=0, and lens spaces are L-spaces. The quote was checked in the H=2 packet s.5 and confirmed by its Luna review. Contradiction. QED (A).

This is the H=2 packet s.4-5 word for word, with "two chains" replaced by "H chains". The only H-dependent inputs are (3)-(5), all reviewed at arbitrary H and arbitrary g_i.

Dimension-two content: a source B4 with boundary S3 and its Seifert fibrations, and Stein surfaces with the L-space filling theorem in real dimension four. The C3 control has none of these.

## 4. Imports (all inherited; nothing new quoted)

OS Theorem 1.4 (printed p.315; proof pp.328-329); BdO Theorem (2') (p.2) and Proposition (2) (pp.6-7). Both were read in primary PDFs by the H=2 author and re-read by its Luna reviewer (review lines 12, 38-40). I did not re-open the PDFs in this session. Donaldson: not used (s.2).

## 5. Computation (cross-check only; not load-bearing)

check_h3.py enumerates H=3 all-singular arithmetic data from (1),(3),(4). It uses no r,s,mu filters, with t<=2, a_i<=9, A_l<=7, L<=40 and the first three g_i per slot. The run (check_h3.log, exit 0) found 648 cases, 621 of them with L>=5 across 23 distinct (t,A,a,L); arithmetic alone does not close the cell. Oracle A is the closed formula Q=Dg-Pi v v^T in exact Fractions. Oracle B is independent: sympy builds m_i in the meridian basis from (1),(5), reads off the linking numbers and forms the Gram matrix. Results: 0 mismatches between A and B; 0 nonintegral Gram entries; Z^2 equals g1 g2^2 a1+g1^2 g2 a2 >0 in all cases; numpy signature (2,1) in all cases.

## 6. What review should reconstruct

(i) The claim that dW_Y=V0(m_1..m_H) with all quotient points interior, at H>=3 (the H=2 reviewed statement with more patches). (ii) Distance one Delta(m_i,h)=1 at every singular corner, which is reviewed eq. (1). (iii) The diagonal sign g_i/a_i>0 at singular caps, the only sign Z^2 uses. (iv) BdO on H disjoint chains, and OS applied to the whole core. If (i) fails, s.3 (c) still gives the positive class in the resolved core, but the filling needs another L-space adapter.
