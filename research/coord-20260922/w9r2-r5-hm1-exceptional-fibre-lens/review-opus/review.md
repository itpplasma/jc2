# Review: w9r2 R5(ii) hM=1, t<=1, D>=2 lens match (Theorem L) and mu>=2e (Corollary S)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE. (L) x = -e (mod g) is correct, with the core fixed and in the complex boundary orientation of dW_X. (S) mu >= 2e is correct. The flagship (1,3,2,1,2,3,4,6) is excluded. The counts 672/206/189/198/177 reproduce. No bad bridge. The t<=1, D>=2 cell stays OPEN.
- REVIEWED BYTES: proof.md sha256 de4496efe313bce0, check_lens_match.py 5969507419e86151, check_lens_match.log 98c23c5868cad53e (all untracked), base c8dd0e09. Reviewer Claude Opus, fresh (not the author), 23 Sep 2026.
- DECISIVE STEPS: (L) P_M carries the orientation -dN inside dW_X, and x = lk(m_M, K') for K' oriented so that m_M ~ gK' in P_M. (S) the local count mu = n_z + b_z e + Delta_z at a multibranch point, with f=1.
- DEPENDS ON: IPWS: ADM B2 local model and B3 (scope: the BGV adapter); NODE_FREE; S1 Lemma 1.1 (dW_X = S^3); the w9r1 conditional implication. AP, unreviewed: w8r3 s.2 (P_M a solid torus, meridians beta and m_M). COND: Lemma C, which is used only in the counts and in e = g+|x|.
- PLANE: dW_X = S^3 gives a Seifert longitude and x = lk(m_M, K'), used in (L). chi(C^2) = 1 enters through NODE_FREE's n_a = 1, used in (S). E2 and (3.2) carry the target T(r,s) end.
- CONTROLS: all hold (s.4). One correction: for C*xC, (S) first fails at the NODE_FREE sentence (s.3 line 3), not at Sigma's -1, because (S) never uses the Sigma sum.
- ORACLE: review_oracle.py (sha256 37c967bdb21a7075), log review_oracle.log, exit 0, under 2 minutes. It uses a different code path (s.3).
- SCOPE NOTES: (S) needs only identity (1) and NODE_FREE, not Sigma (AP). mu >= 2e is the known node bound d >= e, so it is not new. Its use to exclude r=2 in this cell is new. e = g+|x| needs |x| <= g. That is not automatic (D < A allows |x| > g), but it holds in the window.
- FIRST GAP: the author's gap, the 177 window survivors, the first being (2,2,3,1,3,4,3,6). The s.4 edge forecast (LM(iii), EDGE(d)) is not claimed and was not reviewed.

## 1. Theorem L, reconstructed independently

Local model (B2): (Y,M,z_s) = (C^2_{u,c}, {u=0}, 0)/Z_g, with generator (u,c) -> (eps u, eps^-e c) and gcd(g,e) = 1. N = B^4/Z_g, with dN = L_1 = N(K_1) u P_M, where N(K_1) = V_u/Z_g
(the side of {u=0}) and P_M = V_c/Z_g. On the torus, in (th_u, th_c) units, the quotient lattice is L = Z^2 + Z a, with a = (1/g, -e/g).
The meridian discs {c = c0} and {u = u0} have pairwise disjoint Z_g-translates (because gcd(e,g) = 1), so they embed downstairs.
Hence m_M = (1,0) = g a + e b and beta = +-b, with b = (0,1), both primitive in L.
Orientation. Take T = d(V_c/Z_g) in L_1 with the complex boundary orientation. The downstairs pairing is u.v = -g det_(th_u,th_c)(u,v), so b.a = +1.
W_Y = W_X u N is glued along P_M, so P_M inside dW_X carries the reversed orientation.
I did not reuse the author's flip of m_M. Instead I put beta = s b. Then beta.lambda' = +1 in dW_X forces lambda' = -s a + k b and m_M = -y s a + ..., so y = -s g.
Setting y = g > 0 forces s = -1, and then x = gk - e. So x = -e (mod g).
Key invariance, which the author states only implicitly: x = lk(m_M, K') with K' oriented by m_M ~ gK'. Reversing m_M reverses K' and leaves x unchanged,
so x depends only on the orientation of dW_X. That is the complex boundary orientation used upstream for tau, e(S^3) = -1/lk and E2.
The convention beta.lambda' = +1 on d(N(K')) matches lk(beta, K') = +1 (the positive Hopf link). This is the w9r1 convention lk(h,h') = cd.
Plumbing cross-check (independent standard fact): link(1/p(1,q)) = S^3_{-p/q}(U) gives L_1 = S^3_{g/e}(U). The source side gives
-L_1 = S^3_{g/x}(U), which already forces -x = e^{+-1} (mod g). The sign therefore does not rest on the lattice orientation alone; the lattice fixes only the exponent.
Translation to the cell: x < 0 and c = -A, and det = +1 gives |x| D = gA-1. So (L) says e = |x| (mod g). The filter uses (L) directly, not det = +1.
Lemma C for x < 0: -g|x| + e - 1 <= -(g-1)(|x|-1), i.e. e <= g+|x|. With B3 (e >= g+1) and |x| <= g, this forces e = g+|x|.
RH (t=1) with e = g+|x| and gA = |x|D+1 gives |x|(r+s) = gA + |x|A + 1 = |x|(A+D) + 2, i.e. |x|(r+s-A-D) = 2. Checked.

## 2. Corollary S, reconstructed

The cell gives S_F = C irreducible, f = 1, hM = 1 (so Z = M) and M = A^1 (BGV Cor 11.4(1)). Then M -> C is finite and birational from a smooth curve, so it is the
normalization, and the normalization of C is A^1. If every finite point of C were unibranch, NODE_FREE would apply: its boundary
(complete irreducible support, A^1 normalization, unibranch; no smoothness of Y) is met. So some z has b_z >= 2.
Local count: pi is finite of degree mu. The n_z source points over z are etale. With f = 1, each branch of C at z has exactly one point x of M over it.
Near x the local degree of pi is at least e, because pi is ramified of index e along M (ord_M Jac = e-1, B-series). This holds even at the
singular point z_s, since only the local degree of a finite map of normal germs is used. So mu >= n_z + b_z e >= 2e.
E2 gives mu = rs|x|/A, and (3.2) gives |x|(r+s) = eA+1, so the condition reads |x|((r-2)(s-2)-4) >= -2. For r = 2 it is violated. Checked.
Flagship: mu = 6 < 8 = 2e. The exclusion needs only (mu, e) and the cell hypotheses, not Lemma C.

## 3. Oracle (different code path)

(1) Orientation from numpy det(n, nu, T_u, T_c), where nu is the gradient of |c|^2 - |u|^2 rather than d_t. Then an explicit lattice search for lambda',
a Fraction solve of m_M = x beta + y lambda', and a reorientation of K' (not of m_M). Over 1892 coprime pairs (g < 40, e < 4g): x = -e (mod g), 0 failures.
(2) Enumeration from the original forms: det x d - g c = 1 with c = -A, E2 as mu = rs x/c, (3.2) in Fractions, and Lemma C as n+e-1 <= 2 tau(T(g,x)).
The lens test calls the function from (1), not the congruence. Results: 672 (D=1: 0) -> B3 206 -> oriented 189 (unoriented 198) -> mu >= 2e 177
(unoriented 182; B3 only 188). Lens survivors have |x| in {1,2}, all satisfy e = g+|x| and |x|(r+s-A-D) = 2, and no r=2 tuple survives.
First by mu: (2,2,3,1,3,4,3,6). The flagship survives the lens test and fails mu >= 2e. All of this agrees with the author's log.

## 4. Controls

- Local quotient C^2/Z_g: (L) holds as a local lattice fact, but there is no V_0 and no T(r,s) end, hence no integer x, E1 or RH. It fails at s.2 line 1. Correct.
- C*xC: dW_X = S^1xS^2, with no Seifert longitude, so x = lk(m_M, K') is undefined in s.1(ii). In (S), identity (1) is local and survives.
  NODE_FREE's n_a = 1 needs chi(source) = 1, so (S) fails at the NODE_FREE sentence (s.3 line 3).
- C3: dW_X = S^5, with no torus splitting or lattice. It fails at s.1. RK factory: the source is not A^2 and there is no S^3. It fails at s.1.
- Briancon: no mate, so there is no Y and no e. It fails at setup. Henon: mu = 1 and M is empty, so the claim is vacuous.
- Dimension-two content: the genus-one splitting of L_1 and the linking in S^3 (L), and Lin-Zaidenberg in NODE_FREE (S).

## 5. Scope and non-promotion

Pass scope:
- (L) holds unconditionally on the B2 model and the w8r3 s.2 setup, which is AP and is re-derived above.
- (S) holds on NODE_FREE plus the cell hypotheses.
- The counts are ECS in w9r1's window and inherit Lemma C (COND), B3 and (3.2).

Nothing excludes the cell, and the 177 survivors remain. The coordinator decides the status change.
