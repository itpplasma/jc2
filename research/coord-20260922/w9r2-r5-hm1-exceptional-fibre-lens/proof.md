# R5(ii), hM=1, t<=1, D>=2: lens match gives e = |x| (mod g); with Sigma it cuts 672 survivors to 177

- CLAIM (Theorem L, and Corollary S). Cell of w9r1 s.4: t<=1, D=|beta.h|>=2, x<0, |x|D=gA-1, Y singular at z_s on M, type 1/g(1,-e). (L) Matching L_1 = P_M(m_M) against the link of z_s gives, oriented and with the core fixed, x = -e (mod g). Equivalently e = |x| (mod g). With B3 (g<=e-1) and Lemma C, |x|<=g forces e = g+|x|, so Lemma C is an equality, and then |x|(r+s-A-D) = 2. (S) By Sigma and R1_NODE_FREE_EXCLUSION, mu >= 2e. The flagship (1,3,2,1,2,3,4,6) is EXCLUDED: it has mu=6 < 2e=8. Of w9r1's 672 survivors, 206 pass B3, 189 pass the oriented lens test (unoriented: 198), and 177 pass mu>=2e. No tuple is excluded in general. The first survivor is (A,g,D,|x|,r,s,e,mu) = (2,2,3,1,3,4,3,6): an A_1 point at the EDGE M = mu/2 = d = 3.
- STATUS: (L) AUTHOR-PROOF, with a numerical orientation oracle. (S) AUTHOR-PROOF on top of Sigma (AP) and NODE_FREE (IPWS). The survivor filter is EXACT-COMPUTATION-SCOPED to w9r1's window. The t<=1, D>=2 cell stays OPEN. No reviewer.
- BASE: c8dd0e09a223aba5590ba1a025ee1dcfd5ae5f4e. Author Claude Opus, w9r2. Script check_lens_match.py (sha256 5969507419e86151), log check_lens_match.log, exit 0, runs in seconds.
- DEPENDS ON: w9r1 T2 s.2 sign lemma det=+1 and s.4 setup (IPWS for the conditional implication). w8r3 s.2 (P_M = V_c/Z_g, AP). ADM B2/B3 (review COND). gluing-two-branch Sigma (AP). C_20260921_R1_NODE_FREE_EXCLUSION (IPWS). w9r1 Lemma C / RH (3.2) (COND / IPWS).
- PLANE: dW_X = S^3 (s.1: the knot convention beta.lambda'=+1 and the orientation of P_M), the target T(r,s) fibration (RH, E2), and chi(C^2)=1 inside Sigma (s.3).
- CONTROL local quotient C^2 -> C^2/Z_g: (L) holds, since it is local. There is no V_0 and no T(r,s) end, so there is no x, no E1 and no RH. It fails at s.2, first line.
- CONTROL Danielewski A^2 -> Y_(ell+1): the target is not A^2 and there is no T(r,s) exterior, so RH (3.2) and Sigma (chi(target curve complement)) are absent. It fails at s.2 and s.3.
- CONTROL C*xC: dW_X = S^1xS^2 and there is no S^3 knot convention (s.1). Sigma reads sum Delta = d, not d-1 (gluing-two-branch). It fails at s.1 and at s.3, line 1.
- CONTROL C3 (docs/control-normalization.md): dW_X = S^5, so there is no genus-one splitting and no lattice. It fails at s.1. RK factory (unconventional s.3): the source is not A^2 and there is no S^3. It fails at s.1.
- CONTROL Briancon: no mate and no Y, so it fails at setup. Henon: mu=1, M is empty, so the claim is vacuous.
- FIRST GAP: the 177 survivors with mu >= 2e, the first being (2,2,3,1,3,4,3,6). The next step is to test the local cover germ at z* = pi(z_s): the RP^3 = L(2,1) link as a branched cover of the link of a (3,4)-curve cusp.

## 1. Source side: L_1 = P_M(m_M) in the lattice of the Z_g quotient (AUTHOR-PROOF)

Local model (B2, quoted from 02-result.md l.183: "(Y_j, M_j, z_s) = (C^2_{c,u}, {u=0}, 0) / (Z/g), generator (u,c) -> (eps u, eps^{-e} c)").
On S^3 in C^2, write u = cos t e^{i th_u} and c = sin t e^{i th_c}. Set V_u = {t >= pi/4}, which is a neighbourhood of {u=0}, and V_c = {t <= pi/4}, and T = {t = pi/4}.
Following w8r3 s.2, N(K_1) = V_u/Z_g has meridian m_M, and P_M = V_c/Z_g has meridian beta. Working in (th_u, th_c) units:
upstairs H_1(T) = Z^2, and H_1(T/Z_g) = L = Z^2 + Z a with a = (1/g, -e/g). A basis of L is (a, b) with b = (0,1). Here m_M = (1,0) = g a + e b, and beta = b.
(i) Orientation. On S^3 = dB^4 (complex orientation, outward normal first), the frame (d_t, d_th_c, d_th_u) is positive (oracle 1a).
    V_c has outward normal +d_t, so th_c . th_u = +1 on T = dV_c. On L, the intersection is u.v = -g det(u,v).
    Cross-check (oracle 1b): lk_{S^3}(th_c-loop, {c=0} oriented by th_u) = +1, the positive Hopf link. So th_c is the positive meridian and th_u the longitude
    of {c=0}, and the standard knot convention mu.lambda = +1 on dN(K) coincides with the boundary orientation. This is the convention of
    w8r3/w9r1 (beta.lambda'=+1, lk(h,h')=cd).
(ii) P_M sits in two oriented manifolds. W_X = W_Y \ N, where N is a neighbourhood of the disc M n W_Y, and N is a cone on L_1. So
    dW_X = V_0 u P_M, and P_M carries the orientation of -dN = -L_1. Hence beta.lambda' = +1 in dW_X means b.lambda' = -1 in the L_1 orientation.
(iii) Since b.a = -g det(b,a) = +1, we get lambda' = -a + k b. Then m_M = g a + e b = -g lambda' + (gk+e) b. Flipping the orientation of m_M to make y = g > 0 gives
    m_M = g lambda' - (gk+e) beta, so   x = -e (mod g).                                            (L)
x mod g does not depend on the choice of lambda' (lambda' -> lambda' + k beta shifts x by -gk), nor on the joint flip (beta, lambda', m_M) -> -(...).
So (L) is an invariant of the oriented pair (L_1, K_1).
Oracle 2 checks (L) by exact rational lattice arithmetic for all 2<=g<40 and gcd(g,e)=1, g<e<=3g+2: 1003 cases, 0 failures.

## 2. B2 side and the task's unoriented form

Plumbing route (independent of s.1). The link of 1/p(1,q) is the boundary of the -b_i chain with p/q = [b_1,...,b_s] (HJ), which is S^3_{-p/q}(U) (slam dunk).
For 1/g(1,-e) this gives L_1 = S^3_{g/e}(U). This agrees with the chart-tail dictionary (1f64c43f): beta_tail = (-e)^(-1) mod g, and g/beta_tail is the arm fraction.
On the source side, the core of V_0 (for t<=1, K' is unknotted) is the dual unknot with (mu'', lambda'') = (lambda', beta). Then m_M = g mu'' + x lambda'',
so -L_1 = P_M(m_M) = S^3_{g/x}(U), i.e. L_1 = S^3_{g/(-x)}(U). By the oriented classification (q' = q^{+-1}), this forces -x = e^{+-1} (mod g).
The exact-core version (L) picks the exponent +1. The task's unoriented form, L(p,q) = L(p,q') iff q' = +-q^{+-1}, is the weaker test
x = +-e^{+-1} (mod g). Both are enumerated.
In the t<=1 cell, |x| D = gA - 1 gives x D = 1 (mod g), so x = D^{-1}. So (L) reads e D = -1 (mod g), i.e. e = |x| (mod g).
Consequence. B3 gives e >= g+1, and Lemma C (w9r1 s.4) gives e <= g+|x|. If |x| <= g, then e = |x| (mod g) leaves only e = g+|x|, so Lemma C holds with equality.
Substituting this and gA = |x|D + 1 into RH, |x|(r+s) = eA+1 becomes |x|(r+s-A-D) = 2. Hence |x| is 1 or 2, and r+s = A+D+2/|x|.
(The log confirms that every oriented survivor in the window has |x| <= 2 and e = g+|x|.)

## 3. Budget (B) / Sigma: mu >= 2e (AUTHOR-PROOF on reviewed inputs)

Sigma (gluing-two-branch s.2) states sum_z Delta_z = d-1, with Delta_z = mu - n_z - b_z M >= 0, M = e (one prime, f=1), and d = mu - e. It is (B) localized.
C = pi(M) is complete and irreducible, and its normalization is A^1 (f=1, and M = A^1 by BGV). If every finite point of C were unibranch, then
C_20260921_R1_NODE_FREE_EXCLUSION (IPWS; its boundary does not require smooth Y) would exclude the pair. So C has a point z with b_z >= 2.
Then 0 <= Delta_z <= mu - 2e, so mu >= 2e, i.e. d >= e.
Via E2 and RH this reads |x|((r-2)(s-2)-4) >= -2, so r=2 is always excluded. In particular the flagship (1,3,2,1,2,3,4,6) is EXCLUDED:
mu = 6 < 8 = 2e. Directly: (2,3) forces delta(C) = 1, and C is a node (Delta = 6-n-8 < 0) or a cusp (NODE_FREE).
Counts (oracle 3-4, window A<=7, 2<=g<=8, 2<=r<s<60): my enumeration uses its own loop order, with A from RH and D from E1, and reproduces w9r1's 672 (0 with D=1).
- After B3: 206 remain. B3 kills 207 by g > e-1 and 259 by gcd(g,e) > 1.
- After the oriented lens test (L): 189 remain (unoriented: 198).
- After mu >= 2e: 177 remain (unoriented: 182; with no lens test at all: 188).
The lens test is a genuine constraint (it removes 17 tuples), but it is not decisive.

## 4. The first survivor of all three filters (counterexample-side datum)

By mu, the first survivor is (A,g,D,|x|,r,s,e,mu) = (2,2,3,1,3,4,3,6). Its data:
- g=2, e=3: z_s is an A_1 point, and L_1 = RP^3.
- (r,s) = (3,4) with A=2 | s. E1: 1*3 = 2*2-1. RH: 1*7 = 3*2+1. Lemma C: 3 <= 2+1 holds with equality.
- Lens: 3 = 1 (mod 2). And mu = 2e = 6: M = mu/2 = d = 3 is the EDGE of gluing-two-branch Cor. EDGE.
This (mu,e,g) = (6,3,2) matches ADM S2's smallest singular-Y survivor (02-result.md l.444-452: A_1 over a (2,3) branch, mu=6). Here, however, the infinity type is (3,4) and V_0 is a solid torus with one cone order 2.
Forecast, not claimed. By EDGE, every multibranch point is an edge point (b=2, n=Delta=0), and the cusps carry sum Delta = 2. If z* = pi(z_s) were an
edge point, LM(iii) would make its branch singular (Y is singular at z_s). Then delta_{z*} >= 1+2 = 3 = delta(C), so no cusp would remain, contradicting sum Delta = 2.
So z* would be a cusp with a nonabelian local image (EDGE (d)). The decisive local test is next: the 3-sheeted germ at z_s, which is RP^3 branched over the cusp link
with index 3 along K_1.

## 5. Novelty, non-claims

Grep and the atlas show the following. B2 gives the type. w8r3 and w9r1 forecast the lens comparison but never computed it, and the oriented congruence x = -e and the
Lemma C equality e = g+|x| are new. Sigma and NODE_FREE are reused unchanged. Non-claims: I exclude no class beyond mu < 2e and the lens/B3
failures. Those are exclusions only within the conditional w9r1 cell, i.e. they inherit inputs (i)-(iii) of T2. hM >= 2 and t = 2 are untouched. No review exists.
