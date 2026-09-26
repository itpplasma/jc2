# R5(ii) singular corners: the lens-filled cap slope a_j=(g_j L0-1)/e_j; hM=2 statement; hM=1 t<=1 closed

- CLAIM. (S) Lemma S, per-corner lens slope. Let M_j carry a singular point of Y of type 1/g_j(1,-w) (ADM B2), with g_j>=2. Then the cap meridian is beta_j = a_j m_j - g_j h, where a_j = (g_j L0 - 1)/e_j is in Z_{>0} and L0=r+s. At g_j=1 this is CAP_hM row 7e. (H2) At hM=2 with only corner 1 singular, the Seifert, Euler and lattice data are those of P2 with a_1 replaced as in (S). This gives L0 = Pi(t - sum 1/A_i + 1/a_1 + 1/a_2) (g drops out), Q = diag(g_j/a_j) - Pi v v^T with v=(g/a_1, 1/a_2), and c=(1-e_1, 1-e_2). (H1) Corollary at hM=1: t<=1 is impossible. So R5(ii) at hM=1 reduces to the t=2 cell of w9r1 T2, and all 672 of w9r1's t<=1 survivors fail (S).
- STATUS: (S), (H2) and (H1) are AUTHOR-PROOF, CONDITIONAL on the inputs in s.1. The hM=2 exclusion is OPEN: 1587 arithmetic survivors, ECS in enum_hm2.log. The survivor cross-check is ECS (check_slope_hm1.log). No reviewer.
- BASE: ecc349be (HEAD at write time). Author Claude Opus, bb1. Files: check_slope_hm1.py/.log, enum_hm2.py/.log (each runs in seconds, exit 0).
- CELL: FA/08 s.4 R5 (Y singular on a missing prime), sub-cells hM=2 (checkpoint) and hM=1 t<=1 (w9r1 s.4, w9r2).
- MECHANISM: a per-corner lens-filled cap. At a singular corner, the solid-torus cap of CAP_hM is replaced by P_j = L_j \ N(K_j), a solid torus (w8r3 s.2). Its meridian slope comes from the Q-adjunction with the different 1-1/g_j, plus Mumford self-intersection = orbifold Euler number.
- DEPENDS ON: CAP_hM rows 5, 6, 7e and 8c at the corner (IPWS, smooth Y; the corner is at infinity, away from z_s: s.1 (iii)); ADM B2 (IPWS, COND on the BGV adapter) and B3 g<=e-1 (COND); w8r3 s.2 (AP); T_hM s.1-2 / P2 (IPWS scope); w9r1 s.3 cone orders divide r or s (AP); classical: Kollar's adjunction with different, Mumford intersection, Seifert |H_1| and Euler formula.
- CONTROL local quotient C^2/Z_g: step (iv) holds. There is no compact Mbar, no corner and no L0, so it fails at s.1 step (i).
- CONTROL Danielewski A^2->Y_(l+1) (danielewski-general/review-luna): the target is not A^2, and there is no polynomial corner P=u^-r(A0+u^k w^e), Q=u^-s. It fails at s.1 step (iii) (k=A+L0+1) and at the base relation (s.2).
- CONTROL fold cusp W=(z^3+wz,w): W is finite, so hM=0 and the claim is vacuous. Jac is not constant, so it would fail at s.1 step (ii) (div omega is not supported on the M_j).
- CONTROL punctured plane C*xC: Lemma S is corner-local and survives. The source boundary is S^1xS^2, not S^3, so it fails at s.2 (the Seifert structure of S^3 and |H_1|=1).
- CONTROL Briancon: no mate, so no Y. It fails at setup. RK maps: the source is not A^2 and has no S^3, so they fail at s.2.
- CONTROL 3D (docs/control-normalization.md): Mbar would be a divisor in a 3-fold, with no curve adjunction with different and no Seifert S^3. It fails at s.1 step (i).
- FIRST GAP: an independent review of Lemma S, above all step (iv) (the sign convention matches row 7e at g>=2) and rows 7e/8c (e|k, o=1) with Y singular. Then, for hM=2: the P2 lattice/adjunction step with the cable handle K_cap,1 (1587 survivors).

## 1. Lemma S (per-corner lens slope) -- AUTHOR-PROOF modulo the named inputs

Setting: V is the completion of CAP_hM, now singular at z_s in M_1. At z_s, (Y,M_1) = (C^2_{u,c},{u=0})/Z_g with generator (u,c)->(eps u, eps^-w c) and gcd(g,w)=1 (ADM B2).
Mbar = Mbar_1 = P^1 meets the SNC boundary B once, at the corner (rows 2c, 3); V is smooth near B.
(i) Q-adjunction (Kollar, Flips and Abundance 16.6; classical). Mbar passes through z_s as the image of an axis, so
    K_V.Mbar + Mbar^2 = -2 + (1 - 1/g),  in Mumford's intersection theory.
(ii) Row 5 does not depend on smoothness of Y: omega = pi^*(dx^dy) has Weil divisor sum_j (e_j-1)M_j on Y.
At the corner, omega = u^A w^(e-1)(unit) du^dw, and E1 is the only boundary curve meeting Mbar. Mbar_2 is disjoint from Mbar_1 (C/126).
So K_V.Mbar = (e-1)Mbar^2 + A. Write Mbar^2 = -b with b in Q. Then (i) gives b = (A + 1 + 1/g)/e.
(iii) The corner is at infinity, in the smooth part of V, so rows 6 and 7e hold verbatim there. P = u^-r(A0 + u^k w^e) and Q = u^-s
give A = k - L0 - 1. The lift of h closes (o=1, row 8c), so e | k, and h = (k/e) m - d0 (paper 03 (7)).
Hence b = (k - L0 + 1/g)/e.
(iv) Cap slope. The boundary of a tube around Mbar is Seifert over Mbar = S^2, fibred by normal circles m. It has
one exceptional fibre, of order g, at z_s: the circle {c=0} of V_c/Z_g, with stabiliser Z_g. It is split
into the corner solid torus, whose meridian is d0 in the corner trivialisation, and P_1 = V_c/Z_g (w8r3 s.2).
The orbifold Euler number of this Seifert space equals the Mumford self-intersection Mbar^2: for the plumbing of the strict transform
with the Hirzebruch-Jung chain, pi^*Mbar = Mbar' + sum x_i E_i and Mbar^2 = Mbar'^2 + x_1 = -b0 + beta'/g (classical).
So the meridian of P_1 is beta = g d0 + g Mbar^2 m = g d0 - g b m. It is integral with Delta(beta,m) = g (w8r3 s.2).
The sign is the one that gives row 7e's lambda = d0 - b m at g=1. A check: in P^2 (line) and in P(1,1,g) (line through the
1/g(1,1) point, Mbar^2 = 1/g), the local computation gives meridians d0 - m and g d0 - m in one and the same orientation
convention. The rule is therefore "meridian = g(d0 -+ Mbar^2 m)" with a g-independent sign.
Combining (ii)-(iv): beta = (g k/e - g b) m - g h = ((g L0 - 1)/e) m - g h. Since beta is integral, a := (gL0-1)/e is in Z,
and a > 0. Automatically gcd(a,g) = 1, because a e = -1 (mod g). This is consistent with the primitivity of beta, and a != 0 because g>=2.
So the Seifert fibration of the exterior cover extends over P_1, with exceptional fibre order a.

## 2. The hM=2 statement with corner 1 singular (checkpoint) -- AUTHOR-PROOF (conditional on s.1)

Data: corner 1 has (g>=2, a_1=(gL0-1)/e_1), and corner 2 has (g_2=1, a_2=(L0-1)/e_2). There are t cones A_i | r or s (w9r1 s.3), with D = prod A_i.
(4.2'') Filling the retained tori by m and the caps by beta_j gives a Seifert S^3, so t + [a_1>1] + [a_2>1] <= 2.
Base: 2 - d - 2 - t + sum 1/A_i = mu(1/r + 1/s - 1) with d = mu - e_1 - e_2, which gives mu L0/(rs) = e_1 + e_2 - t + sum 1/A_i.
Euler: the slope a m - g h contributes -g/a (T_hM convention; at g=1 this is T_hM's -1/a). Then
    E_fill = mu/(rs) - g/a_1 - 1/a_2,   L0 E_fill = -t + sum 1/A_i - 1/a_1 - 1/a_2 < 0,
because e_1 - gL0/a_1 = -1/a_1 and e_2 - L0/a_2 = -1/a_2. With Pi = D a_1 a_2 and Pi|E_fill| = |H_1(S^3)| = 1:
    L0 = Pi (t - sum 1/A_i + 1/a_1 + 1/a_2),                         (4.4'')
which is the same as P2/T_hM (4.4') at hM=2. The singularity enters only through e_1 a_1 = g L0 - 1.
Transfer (4.5') is unchanged: [h] = -Pi (beta_1/a_1 + beta_2/a_2) in H_1(S^3 - K_1 - K_2), with K_j = core(P_j).
Handles. H_2 is attached along K_2 = core(P_2) with parallel m_2, exactly as in T_hM. H_1 is attached along
K_cap,1 = m_1 pushed into P_1, which is the (g, q)-cable of K_1 with q = lk(m_1, K_1) (w8r3 s.3), with torus framing g q.
From m_1 = (beta_1 + g h)/a_1:
    q = (1 - g Pi/a_1)/a_1,  n_1 = g q,  Q_12 = -g Pi/(a_1 a_2) = -g D,  n_2 = (1 - Pi/a_2)/a_2,
that is, Q = diag(g_j/a_j) - Pi v v^T, v = (g/a_1, 1/a_2), and c_j = <c1, Sigma_j> = 1 - e_j.
The Stein carrier is Prop. D of w8r2 (BdO, AP): the handle cores sit at smooth points of Delta_j, so W' is smooth Stein.
Integrality: a_1 | 1 - g D a_2 and a_2 | 1 - D a_1.
Status of hM=2: every clause of P2 s.1-3 has a replacement above. P2's exclusion (the annulus sphere (S) for two
regular caps, and e-integrality for exceptional pairs) does NOT transfer. The (S) sphere needs the handle along the
regular fibre K_1, but H_1 is attached along a g-cable of K_1. And a_1 | gL0-1 is weaker than a_1 | L0-1.
enum_hm2.py (a_j<=40, cones<=13, g<=12, with B3, cone divisibility, gcd(r,s)=1 and framing integrality) leaves
1587 survivors. They occur in every pattern (t, [a1>1], [a2>1]); the first is (t=0, a_1=1, a_2=4, g=2, L0=5, e_1=9, e_2=1).
No hM=2 sub-cell is excluded here.

## 3. Corollary H1: hM=1, t<=1 is impossible -- AUTHOR-PROOF (conditional on s.1, B3, w9r1 s.3)

At hM=1 the base relation is mu L0/(rs) = 1 + e - t + [t=1]/A, and E_fill = mu/(rs) - g/a with a e = gL0 - 1, so
L0 E_fill = 1 - t + [t=1]/A - 1/a, and Pi = A^[t=1] a with Pi|E_fill| = 1:
* t=0: (a-1)/L0 = 1, so a = L0+1 and e = (gL0-1)/(L0+1) < g. This contradicts B3 (g <= e-1).
* t=1: |a-A| = L0. If A = a+L0 > s, then A does not divide r or s (w9r1 s.3). If a = A+L0, then e = (gL0-1)/(A+L0) < g, against B3.
* t=2: a=1, L0 = 2AB-A-B and e = gL0-1. This agrees with w8r3 (3.1) exactly at its sign s=-1
  (AB(e-1)+A+B = (ABg+s)L0 forces s=-1). This is the T2 cell, which is excluded by w9r1 T2 (COND).
Here D := |beta.h| of w9r1 s.4 equals a. check_slope_hm1.py re-runs w9r2's own enumeration and tests
e D = g(r+s) - 1. It holds for none of the 672 Lemma-C survivors, none of the 189 lens survivors and none of the 177
mu>=2e survivors (edge flagship (2,2,3,1,3,4,3,6): eD=9, gL0-1=13). As an independent cross-check of the Euler
contribution -g/a: all 177 tuples, which were derived from w9r1's E1/E2 and not from (S), satisfy the base relation
and Pi|mu/(rs) - g/D| = 1 exactly (0 failures). So (S) is the only new input, and it removes the whole t<=1 cell.
Consequence (conditional): R5(ii) at hM=1 is closed by (S) + B3 + w9r1 s.3 + T2.

## 4. Novelty, non-claims, next

A grep of docs/results-registry.md and research/coord-20260922 (lens slope, "gL0-1", "Mbar^2" with different) found
no prior Lemma S. w8r3 s.3 left beta.h free, and w9r1/w9r2 enumerated D freely. Non-claims: no hM=2 exclusion,
no review, and nothing for two singular corners (at hM=2 both corners may be singular: (S) applies per corner,
and L0 E_fill is again g-free). No claim for residue degree >=2 or special infinity. JC2 stays OPEN.
Next: (1) a fresh review of Lemma S (step iv sign; rows 7e/8c with z_s present) and of Corollary H1.
(2) For hM=2, a sphere or lattice obstruction for the cable handle, e.g. a surface representing Sigma_1 - g Sigma_2 built from the
cabling cobordism in P_1 and fibre annuli, tested against the 1587 survivors.
