# Fresh independent review: Lemma SF (A_4 cusp link is a lens space, all n) and Cor. EX-all

## Card
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for Lemma SF (every n = 3 mod 6, every transitive rho with 3-cycle meridians) and Cor. EX-all.
- Scope: an actual plane Keller map in the bb7 SA3 datum pinned by Thm PIN (r=3, mu=6, image A_6), at EVERY reduced d (5 | d, 3 not dividing d).
- Scope correction (non-blocking): this closes the sole-active A_6 PIN datum (frontier item "open reduced d>=25"), not all of R7(v)/H3. Other sole-active supports outside SA3 (r=3 with mu>=7, r>=4; bb7 Cor. SA) stay OPEN.
- No bad bridge found. Lemma SF was reconstructed independently by Seifert pull-back (s.1). Cor. EX-all is bookkeeping on reviewed inputs (s.2).
- Dependencies, all reviewed: LAT (general), EX germ identification (bl3 review-opus IPWS), PIN (P2)-(P3) at every d (IPWS), SA3/MG (IPWS), Thm A (IPWS). The rest is standard Seifert theory (Neumann-Raymond), and I rederived each formula used.
- Computation: my own oracle on a different code path (orbifold group + LowIndexSubgroups + filled pi_1, GAP). It gives pi_1(M_n) cyclic of order 2n/3 for n <= 33 (so M_n is a lens space, which is stronger than the H_1 claim), and H_1 = Z/(2n/3) for all 167 values n = 3 mod 6, 3..999, with 0 mismatches. EXACT-COMPUTATION-SCOPED.
- Plane-specific input: (U), Ramanujam's unimodular lattice of C^2, inside LAT, plus PIN's plane-pencil cusp monodromy. Lemma SF is local and plane-free. The controls fail at LAT/PIN, not at SF.
- Base: author cd38ce69; reviewed at HEAD 7343ea8f (directory untracked). sha256/16: proof 3def2675cf5d9d30, fox_xy_pari.py aac7a928796325f9, small.log 0308cdbc5a86ba48, big_63 c265150646db3d5a, big_351 98fcb387f0319354, big_669 2968f792eb0f49c6, big_987 5e5267b2f2764db5.
- Novelty: the registry grep finds no all-n record of this lemma. Not certified.

## 1. Lemma SF, reconstructed
Group: G = <x,y | x^2 = y^n>, with h = x^2 = y^n central (the regular fibre of the (2,n) Seifert fibration of S^3; K = T(2,n) is a regular fibre).
The meridian is mu = y^-k x (abelianization: x -> n, y -> 2, mu -> n-2k = 1). rho(a), rho(b) are 3-cycles, so Im rho <= A_4. Transitivity forces Im = A_4.
In A_4, ord(ab) is 1, 2 or 3. Orders 1 and 2 are intransitive (the author's case split is correct, and every enumeration confirms it). So rho(y) is a 3-cycle.
Then rho(h) = rho(y)^n = 1 because 3 | n. rho(x)^2 = 1, and rho(x) = 1 would give b = a, so rho(x) is a double transposition.
Base cover: rho(h) = 1, so the unbranched cover N~ of N = S^3 - nu K is Seifert with fibre degree 1, over a degree-4 cover of the base orbifold D(2,n).
The cone loop at an exceptional point with invariants (alpha,beta) is core^(-beta) with gcd(alpha,beta) = 1, so its local monodromy has the cycle type of rho(x) (2,2) or rho(y) (3,1). At K the loop is mu (section chosen with s_K = mu, since mu.h = 1), giving (3,1).
RH: chi = 8 - 2 - 2 - 2 = 2, so the base is S^2 and it is connected.
Filling: over K with orbit length e, s~ -> e s_K and h~ -> h. The filling curve is the lift of mu^e, which is s~. So (alpha~,beta~) = (1,0): a regular fibre, and the fibration extends.
Local invariants: q over p with local degree r. The meridian of the covering solid torus is the primitive multiple c*m_p in the sublattice <r s, h>, with c = r/gcd(r,alpha).
So alpha~ = alpha/g and beta~ = r beta/g (g = gcd(r,alpha)). These are coprime. Hence beta~/alpha~ = r beta/alpha, and e(M_n) = sum_q r_q (...) = 4 e(S^3).
Explicitly: e(M_n) = -(2 beta_x/2 + 3 beta_y/n + beta_y/n) = 4(-(beta_x/2 + beta_y/n)).
|e(S^3)| = 1/(2n) from |H_1| = |e| prod alpha = 1 (e = 0 would give b_1 = 1). So |e(M_n)| = 2/n.
Exceptional fibres: over x, alpha~ = 1, 1. Over y, n/3 (r=3) and n (r=1). Over K, regular.
Base S^2 with at most 2 exceptional fibres and e != 0 gives a lens space. |H_1| = |e| (n/3) n = 2n/3, and it is cyclic. Since n is odd, n/3 is odd and 2n/3 = 2 mod 4. PASS.
Consequence: H_1(link) is finite, so H_1(Gamma) = 0 and A(z) = coker G_Gamma = H_1(link) (the sequence was reviewed in the bl3 review, s.1). PASS.

## 2. Cor. EX-all, reconstructed
PIN (P2) (IPWS, no restriction on d): x|W^nu is a cubic with two simple critical places, and each is a unibranch A_2m cusp, n = 2m+1 = 0 mod 3, with local A_4 image on |O| = 4.
There are no smooth vertical tangencies. u = 0, and with SA3 f = 1, so Y \ X = Z.
Two critical points t1 != t2 of a cubic have distinct critical values: x(t)-x(t1) has a double root at t1, so a double root at t2 would give degree >= 4.
So z_+ != z_- on Z, and both always exist. The germ (Y,z) is the connected branched cover of the ball fixed by O (Grauert-Remmert; bl3 review s.2 PASS), so its link is M_n.
LAT on the subset {z_+, z_-} (allowed, bl3 review s.1): Z/(2n_+/3) + Z/(2n_-/3) embeds in Q/Z. It contains (Z/2)^2, which is not cyclic. Contradiction.
The cusp bound n <= 2d-3 is no longer used, so the exclusion holds at every reduced d, including d = 5 (already dead by PIN) and d = 10, 20 (EX). PASS.

## 3. Computation: independent oracle (review-opus/)
orbifold_lowindex.g does not enumerate S_4 pairs, does not use Fox columns or PARI, and does not start from the bl3 rep list.
It takes the orbifold group P = pi_1(S^3 - K)/<<mu^3>>, in both the <x,y> and the Wirtinger <a,b> presentations.
It finds all index-4 subgroups H by LowIndexSubgroupsFpGroup, keeps those with coset image of order 12 and mu a 3-cycle, and adds the lift g mu g^-1 at the single mu-fixed coset (the e=1 torus; the e=3 torus is filled by mu^3 = 1 already).
pi_1(M_n) = H/<<g mu g^-1>> is then computed by GAP's Reidemeister-Schreier.
Calibration (calib.log), same pipeline: 2-fold -> Z/n = L(n,1); dihedral 3-fold -> trivial (S^3); cyclic 3-fold of the trefoil -> (Z/2)^2; of T(2,5) -> 0 (Poincare sphere). All four are correct.
run_small.log: n = 5, 7, 11 have no such subgroup. For n = 3, 9, 15, 21, 27, 33 there is exactly one conjugacy class in both presentations, and pi_1(M_n) is cyclic of order 2n/3.
rb_3_999.log: every n = 3 mod 6 in 3..999 (167 values) has exactly one class, with H_1 = Z/(2n/3), 0 mismatches, 53 s under timeout 120. This agrees with the author's logs, which I re-parsed: all 167 values match with b_1 = 0.
Status: EXACT-COMPUTATION-SCOPED corroboration only. The proof is s.1.

## 4. Controls
fold (z^3+wz,w): the monodromy is S_3 by transpositions, so hypothesis (H) fails. My calibration also gives S^3 (H_1 = 0) there, with no contradiction.
C x C* and RK maps: LAT fails at (U) because H^1(X) != 0. SF holds but has no consumer.
Danielewski: the target is not A^2, so there is no PIN pencil and no A_4 cusp.
Briancon: there is no mate, so no Y.
3D control: the normalization is smooth (control-normalization.md), with no singular points and no curve lattice. EX-all is vacuous there.
No control is proved invertible. The decisive step fails exactly where the plane source (U) or the plane target pencil (PIN) is missing.

## 5. Notes (non-blocking)
(a) The claim line "so R7(v) (audit hole H3) closes" should read: "the sole-active A_6 PIN datum (bb7 SA3 first gap) is excluded at every reduced d". The body's "closed at its reviewed PIN scope" is correct.
(b) Update the frontier-index R7 item "open reduced d>=25" to CLOSED at this scope. Lemma SF also supersedes the bl3 all-d k-fold pull-back sketch, which was never used.
(c) The citations (Neumann-Raymond, Jankins-Neumann) are standard and not quote-checked. Every formula used is rederived in s.1, so none of them carries load.
