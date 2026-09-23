# R7(v) A_6 datum: the rational-fibre route (Step A verdict + fibre pinning Lemma RF)

MECHANISM: the rational-generic-fibre Keller theorem (Step A: does not exist) replaced by its adapter,
polar-branch counting + the horizontal-component count + Riemann-Hurwitz on fibre components of P=x.F.

- CLAIM. (A) No primary text proves "Keller pair with rational P is invertible" without irreducible
  fibres. Chau (arXiv:0804.3172v3, VJM 2014) p.5 states the question OPEN; the only claim of it
  (arXiv:0801.4138v1) is withdrawn (quotes.md Q1, Q2). (RF) In the A_6 datum at every d, the only
  reducible fibres of P are P=2 and P=-2 (the cusp values of x|W). Each is C1 u C5, two components.
  C5 carries the Q-degree-5 polar branch and both local-degree-3 ends. C1 carries the Q-degree-1
  polar branch, and Q|C1 is injective. Either (i) C1 = A^1, a coordinate line mapped by F
  isomorphically onto {x=c}, or (ii) C1 = C*, mapped isomorphically onto {x=c} minus the cusp.
- STATUS: (A) QUOTED-CHECKED (Chau p.1, p.5; arXiv withdrawal). (RF) AUTHOR-PROOF, unreviewed. The
  cusp line loop has cycle type (1,3) on its orbit: proved algebraically (s.2 Step 4) and checked
  exactly (cusp_line_loop.py, n=3,9,15). Two independent routes give the Euler value.
- BASE: 0e45682c7cd22def94ad3639b283b066cdb3e710 (main). Writes only this directory.
- CELL: FA/08 R7(v), audit hole H3. Datum of Thm PIN (bl1-r7v-sole-active-a6-curve, Opus IPWS):
  sole W=(t^3-3t,q), r=3, mu=6, image A_6, rho(g1g2g3) a 5-cycle, 5|d, d>=10.
- DEPENDS-ON: PIN (P0)-(P2) (IPWS) and bb7 Cor. SA3 (u=0, so A_F=W, |O_beta| data). Keller
  étaleness and quasi-finiteness (standard). Ramanujam: the components of D=Xbar\C^2 form a basis of
  H_2(Xbar) (standard). The fibre count of a P^1-fibration, b_2=2+sum(n_c-1) (standard).
  Abhyankar-Moh-Suzuki, for (i) only. No use of Razar, Friedland or Kaliman.
- CONTROLS (first failing line): C x C* maps pi_m and (x^2,y/x): source is not C^2, so RF2's Picard
  count fails (H_2 is not spanned by D), and so do PIN (chi) and Thm A. Fold W=(z^3+wz,w): not étale
  on the fold, so RF3's "Q|C unramified on fibre components" fails. 3D control
  (control-normalization.md): the fibres of P are surfaces; RF2/RF3 (curve fibres, P^1-fibration,
  RH) have no analogue. Danielewski A^2->Y_(l+1): target not A^2, so there is no line pencil and no
  V(c,R) in RF1. Briancon: no mate Q, so RF1/RF3 are undefined. RK maps: source not C^2 (RF2).
  P-only control: x+x^2y is rational without critical points, and its fibre 0 is C u C*, disjoint.
  So no P-level argument can work: the mate Q (RF1, RF3) is essential.
- FIRST GAP: exclude cases (i) and (ii) at c=+-2. Nothing forbids them yet at the fibre level.
- NON-CLAIMS: no exclusion of the datum at any d; nothing about the d=10 census; no use of Chau's
  unproved p.5 claims (they agree with RF1 here: two polar branches).

## 1. Step A verdict (first checkpoint)

Chau p.1 lists Razar 1979 Thm, Heitmann, Lê-Weber 1995, Friedland and Némethi-Sigray as proofs of
the ALL-FIBRES-IRREDUCIBLE statement. It lists Lê 2007 as needing P simple as well, and Chau 2008
(repo CHAU08-SIMPLE) as dropping rationality but keeping simplicity. Chau's own theorem needs P and Q
both rational. Its proof makes {lambda P + Q} a P^1-fibration (p.4), which needs g_Q=0. In the datum
g_Q>0: along {y=c}, W meets the line in d transverse points with local 3-cycles, so
2-2g_Q = 6-2d+c'_inf <= 12-2d < 0 for d>=10. Chau p.5 explicitly leaves the rational-P-only case OPEN.
The arXiv claim of it (0801.4138v1) was withdrawn for "a crucial error [...] Lemma 3.3". Verdict: the
cheapest falsifier fires. The datum does not fall to a literature theorem. Step B is required.
Primary texts of Razar, Heitmann, Lê-Weber and Kaliman were not read (access gap, quotes.md). The
verdict rests on Chau's explicit open statement, which postdates all of them.

## 2. Lemma RF (Step B), AUTHOR-PROOF

Setting: the PIN datum. F étale of geometric degree 6. A_F=W (u=0). L_c={x=c}. X_c=P^-1(c).
Generic X_c = P^1 minus 5 points (PIN P0). It has 2 polar ends, where Q->oo, and 3 Z-ends, where F->W.

RF1 (polar branches). W has no vertical asymptote (deg q = d > 3 = deg p). So for each c0 there
are a disc Delta about c0 and an R with (Delta x {|y|>R}) disjoint from W. F is an unramified
6-sheeted cover over that set. Hence for EVERY c the polar ends of X_c are the cycles of the loop
|y|=R' in L_c, i.e. of rho(g1g2g3), of type (1,5). Every fibre has exactly two polar branches, with
Q-local degrees 1 and 5 (this is Chau's Thm 4, reproved directly). If a component C of X_c had no
polar end, Q|C would be bounded, hence constant, and F(C) would be a point. That contradicts
quasi-finiteness. So a_c := #components of X_c <= 2 for all c. For a component C, deg(Q|Cbar) is
the sum of its polar local degrees.
RF2 (horizontal count). Resolve P to p: Xbar -> P^1 with Xbar smooth, D = Xbar \ C^2 SNC. The
generic fibre is P^1. By Ramanujam, b_2(Xbar) = #D. The fibration gives b_2 = 2 + sum_c (n_c - 1).
Write n_c = a_c + v_c (v_c = D-components in the fibre, a_oo = 0), and let h be the number of
horizontal D-components. Then h = 1 + sum over finite c of (a_c - 1). The horizontal components are
the monodromy orbits on the 5 ends. The two polar ends have different Q-degrees, so each is fixed.
The 3 Z-ends follow the points of W n L_c, which are permuted transitively (W irreducible). So h = 3
and sum_c (a_c - 1) = 2. With RF1, EXACTLY two fibres are reducible, each with two components C1
(polar degree 1, deg Q|C1 = 1) and C5 (polar degree 5).
RF3 (RH on C5). dP and dQ are independent everywhere, so Q|C has nowhere-zero differential on every
fibre component C. Q: C5bar -> P^1 has degree 5, e = 5 at its pole, e = 1 at points of C5, and at a
Z-end the local degree e = the cycle length of the L_c-loop around w on the Z-orbit. RH gives
sum over Z-ends of C5 of (e - 1) = 8 - 4 = 4. On C1 (degree 1) every end has e = 1.
Step 4 (end types). If c is not +-2: three Z-ends, each over a transverse point, with orbit size 3 and
e = 3 (PIN P2). None of them lies on C1, so all lie on C5, and sum (e-1) = 6 != 4. So such fibres are
irreducible. The two reducible fibres are therefore exactly c = 2 and c = -2. At c = +-2: the
w_2-end has e = 3. At the cusp w (A_2m, PIN P2), L_c is not tangent (x-order 2), so its loop is ab.
Here (a,b) are the two local meridians, 3-cycles on O (|O| = 4), satisfying the sigma^(2m+1)
relation. In A_4 -> A_4/V = C_3, that relation forces a-bar = b-bar. So ab has image a-bar^2 != 1,
and ab is a 3-cycle on O, with ends e = 3 and e = 1. (Exact check: cusp_line_loop.py, all 24
transitive fixed pairs for n = 3, 9, 15 give type (1,3). No pair exists for n = 5, 7, which agrees
with PIN's table.) The e = 3 ends give (3-1) + (3-1) = 4, so both lie on C5. The e = 1 end lies on
C5 (case i) or on C1 (case ii).
Conclusion. (i) C1 = A^1 and Q|C1 is an isomorphism onto C, so F: C1 -> L_c is bijective. By AMS,
C1 is a coordinate line, and P - c = u(1 + u h) in coordinates (u, s) (C1 and C5 are disjoint).
(ii) C1 = C* maps isomorphically onto L_c \ {w}, and C5 = P^1 minus 3 points.
Independent checks. Euler, via PIN s.1: chi(X_+-2) = chi(Y_+-2) - #Z = 1 - 2 = -1. RF gives
1 + (-2) (case i) or 0 + (-1) (case ii). Suzuki-Hà-Lê: sum over c of (chi(X_c) + 3) = 2 + 2 = 4
= chi(C^2) - chi(X_gen). Fibre sums over the cusp value: C1 + C5 = 1 + (3 + 1 + 1) (i) or
1 + (3 + 2) (ii) = 6 = mu, using the 2 X-points over the cusp (n_w = 3).

## 3. What this retires, no-go content, and uniformity

- Retires: "the datum dies by a literature rational-fibre theorem" (Step A). Also retires "reducible
  fibres can sit at node values or at generic values" (RF Step 4). Kaliman's target change is not
  needed: RF works in the given frame.
- No-go (partial): (i) and (ii) survive every fibre-level test used here (RF1-RF3, Euler, the
  degree sums). A route that uses only the fibre topology of P plus the Q-degree data on fibre
  components cannot finish. The next input must be global (Xbar dual tree, or Y as a C*-fibration
  with the trisection Z = A^1).
- Uniformity. The general genus equality is 2 - 2g = mu + c_inf - r(s - c). So g = 0 exactly when
  c_inf = r(s - c) - mu + 2, i.e. at MG equality plus slack c_inf - 1. RF1-RF3 hold verbatim for any
  R7 cell with g = 0: a_c <= c_inf, h - 1 = sum (a_c - 1), and RH per component. Within the cells
  read here, only the r=3, mu=6 A_6 datum is known to have g = 0. The census of other open R7 cells
  against this criterion was not done: the coordinator should grep FA/16 R7 rows for (r, s, c, mu).
- Next decisive test (first gap). Case (i): P = 2 + u + u^2 h, and similarly at -2 with a second
  coordinate u'. Test against the dual tree of D. H_Z is a trisection with H_Z . F_oo = 3, so in the
  SNC tree it meets one multiplicity-3 component of F_oo. H_1 and H_5 are sections. Then combine with
  the ramification of H_Z -> P^1 at the cusps (index 2) inside the fibres over +-2.

## 4. Files

quotes.md (Step A quotes, access gaps), cusp_line_loop.py (exact, python3, < 1 s).
proposed-yaml.md (literature entry proposal).
