# Review: bb1 R5(ii) Lemma S (per-corner lens slope), Corollary H1 (hM=1, t<=1) and statement H2 (hM=2)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for the conditional implication. Lemma S (beta = a m - g h, a e = g L0 - 1) is correct from its inputs, and so is Corollary H1 (hM=1, t<=1 impossible). No bad bridge. The result's own status stays CONDITIONAL on the inputs named below. H2 is a correct restatement of the P2 data (no exclusion is claimed, and I pass none). hM=2 stays OPEN.
- REVIEWED BYTES (untracked, base 15837cbd): proof.md sha256 64be9bf92c1a5df6, check_slope_hm1.py 4dff78eba572e2d9, .log 7945ec6be61e8361, enum_hm2.py ce7ca7e0ee02b57e, .log 61a8e4c95aca2bff. Both author scripts replay byte-identically. Reviewer Claude Opus, fresh (not the author), 23 Sep 2026.
- DECISIVE STEP: the exact value of the cap slope. The Q-adjunction with different 1-1/g gives b = (k-L0+1/g)/e. Additivity of the orbifold Euler number gives beta = g(d0 + Mbar^2 m). The mod-g residue of a is confirmed twice, independently of the exact value: by the B2 local lattice and by w9r2 Theorem L (IPWS). The exact value is what kills the survivors, and it rests on (i)-(iv) below.
- DEPENDS ON: IPWS: ADM B2/B3 (scope: the BGV Thm 11.2 adapter); CAP_hM rows 5, 7e (corner-local); w9r1 T2, s.3 (cone | r or s) and s.4 Euler setup (IPWS for the conditional implication; the Seifert pull-back rule (ii) is not QC'd); w9r2 Theorem L; the paper-03 E1 with fibre degree 1 (row 8c, o=1, e|k), imported at hM=1 exactly as in w9r1. AP, unreviewed: w8r3 s.2 (P_M = V_c/Z_g a solid torus), w8r3 s.3 (cable, used only in H2). COND: T2's tau and Lemma C inputs (only for the t=2 tail).
- PLANE: dW_X = S^3 (|H_1| = 1, at most two exceptional fibres) in H1/H2. Target: the T(r,s) end (base relation, e_t). MATE: div omega = (e-1)M (Keller) in step (ii), and B3 (Jacobian monomial) in H1.
- CONTROLS: I agree with the author's fail lines (s.4). Lemma S is local to Mbar plus the Keller divisor. C*xC keeps Lemma S and fails at |H_1| = 1. C3 has no curve adjunction. The fold cusp fails at div omega. The local quotient has no compact Mbar and no corner.
- ORACLE: review_oracle.py and review_oracle2.py (logs next to them, exit 0, each under 10 s). The code path is independent: plumbing determinants, direct (r,s,g,a,A) enumeration without the case split, and a lattice residue (s.3).
- SCOPE NOTES: (1) Step (iii) says rows 6 and 7e hold "verbatim". Only the corner-local identity A = k-L0-1 transfers (row 6's smooth adjunction half is replaced by (i)); this is harmless. (2) Integrality of a needs e | k (row 8c). Without o=1 the lemma does not start. (3) The name "Lemma S" clashes with registry line 237 (universal space); rename, e.g. "Lemma LS".
- FIRST GAP: hM=2 (1587 survivors, reproduced). Then QC of the Seifert pull-back rule and of the w8r3 s.2 AP input. Note: with Lemma S, t=2 at hM=1 is already forced into s=-1, L0 = 2AB-A-B, e = gL0-1 (O3), which may shorten T2.

## 1. Lemma S reconstructed
(i) B2 gives (Y,M,z_s) = (C^2,{u=0})/Z_g, and M is the image of an axis. So (V,Mbar) is plt at z_s, with Diff = (1-1/g)z_s, and Mbar is P^1 (M = A^1, one place at infinity).
Hence (K_V+Mbar).Mbar = -1-1/g in Mumford's pairing. V is Q-factorial (a cyclic quotient point), and K_V ~ div(omega) as Weil divisors.
(ii) omega is nowhere zero on X = A^2 (Keller), has order e-1 along M (ADM), and has order A along E1. No other component of div omega meets Mbar.
Row 2c holds with Y singular: after resolving z_s the boundary of A^2 is still a tree. So K_V.Mbar = -(e-1)b + A, and b = (A+1+1/g)/e.
(iii) The corner lies in smooth V. I recomputed the corner identity directly: P = u^-r(A0 + u^k w^e) and Q = u^-s give dP^dQ = -se u^(k-L0-1) w^(e-1) dw^du, so A = k-L0-1.
At g=1, b = (A+2)/e is row 6. Together with h = (k/e)m - d0, the formula gives row 7e's a = (L0-1)/e.
(iv) dN(Mbar) is Seifert over S^2, with fibre m and one exceptional fibre of order g, the core {c=0} of P_1 = (S^1_u x C_c)/Z_g.
Its meridian is the image of {u=eps, |c|=R}. The meridian is injective, since Z_g moves u. Additivity gives e_orb = nu/g for beta = g d0 + nu m, and e_orb = Mbar^2. The g=1 case fixes the sign, and it cannot depend on g.
(|H_1(dN)| = |det plumbing| = g|Mbar^2| by the Schur complement. The sign is checked on P(1,1,g) via F_g: L'^2 = 0 and x = 1/g give L^2 = 1/g.)
So beta = g(k/e - b)m - g h = ((gL0-1)/e) m - g h. Then a is an integer iff e | gk, iff e | k (by B3(iii)). Also gcd(a,g) = 1.

## 2. Consistency and orientation
B2 lattice: H_1(T) = Z^2 + Z(1/g,-w/g). Take beta = (0,1) and m = (1,0). The D_s-side section is sigma = (i/g, 1/g) with i = -w^-1 (mod g), and d0 = -sigma + jm (opposite side).
This gives nu = -w^-1 (mod g). Lemma S says nu e = -g(k-L0)-1 = -1 (mod g). The two agree iff w = e (mod g), which is exactly B2's type 1/g(1,-e) (O5, every g<30).
Against w8r3/w9r1: m = x beta + g lambda' and h = c beta + d lambda'. Lemma S then forces d = a and ax - gc = 1, which is E1 with det = +1 (the w9r1 sign lemma).
With w9r2 Theorem L (x = -e mod g), this gives a e = -1 (mod g) again. So the residue is triple-checked. The exact value is new, and it is what excludes w9r2's flagship (2,2,3,1,3,4,3,6): (2*7-1)/3 is not an integer.

## 3. Corollary H1 and computations
Base relation: mu L0/(rs) = 1+e-t+[t=1]/A. With g L0/a = e + 1/a, this gives L0 E_fill = 1-t+[t=1]/A-1/a, and Pi|E_fill| = 1 with Pi = A^[t=1] a.
t=0: a = L0+1, so e < g, which contradicts B3(iv). t=1: |a-A| = L0. Either A > L0 > s > r, so A divides neither r nor s (w9r1 s.3), or e = (gL0-1)/(A+L0) < g. t=2: a = 1 (at most two exceptional fibres), so L0 = 2AB-A-B. I checked all of this by hand.
O2 is a direct enumeration: L0 <= 160, g <= 25, every divisor a of gL0-1, A up to 4L0, with mu from the base relation. It found 0 survivors for t=0 and for t=1.
Dropping B3 leaves 4 (t=0) and 149 (t=1) survivors, and dropping cone divisibility leaves 275 (t=1). Both inputs are therefore load-bearing.
O1: 400 random stars. Schur complement = -b0+q/g = e_orb, and |det| = g|e_orb|, with 0 failures. O3: every t=2 solution (114) has L0 = 2AB-A-B. O4: the Lemma S algebra, with the g=1 row-7e reduction, holds symbolically.
H2: I rechecked L0 = Pi(t - sum 1/A + 1/a1 + 1/a2), Q = diag(g/a)-Pi vv^T, q = lk(m_1,K_1) = (1-gPi/a1)/a1 and n_1 = gq by hand.
O6 recounts the hM=2 filter in a different loop order. It gets 1587, all of which also admit an integral mu with d >= 0. So the count is not inflated by that omission.
Non-claims: nothing for two singular corners, residue degree >= 2 or special infinity. No graph status is changed. JC2 stays OPEN.
