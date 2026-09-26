# R7 III* stratum (L): the cusp fibre is empty, so the budget excludes C u D_L at every mu

MECHANISM (one line): the y->-y deck quotient plus Reidemeister-Schreier gives the relation b0^a0 = b1^a1 (the D-meridian at the fixed-line point (a,0) is deck-fixed); together with (*) at the D-node, this forces every sheet to move under the local cusp group, so F^{-1}(cusp) is empty and the budget fails.

| Card | |
|---|---|
| CLAIM | **Theorem L.** Let C={y^2=x^3} and D_a={y^2=(x-a)(x+a/2)^2}={y^2=x^3-3a^2x/4-a^3/4}, a!=0 (the whole stratum (L), a single scaling orbit). No Keller map C^2->C^2, of any degree mu>=2, any excess and any Y, has ramified (non-proper) part exactly C u D_a, or any affine image of it. **Lemma D** (group lemma): if rho: pi_L -> Sym(Omega) is transitive, mu>=2, and supp rho(b0) n supp rho(b1) is empty, then the local cusp group <rho(a0), rho(a1)> has no fixed point. |
| STATUS | AUTHOR-PROOF (unreviewed), all mu. The presentation P_L (s.2) is derived by hand from a numerical braid monodromy (bm_quot.py). It is cross-checked EXACT against bb6's two independent Sage projections: the index profile matches to index 9 (L_c2) and index 7 (L_c1). The Lemma-D statistics match on all three presentations at mu<=9, and the K0-K3 filter counts reproduce VL8 and bb7 at mu<=10. Negative controls: a wrong tangent relation changes the profile, and dropping the D-node hypothesis gives classes that have fixed points. |
| BASE | dd735ccc (origin/main has c492bd5b on top, which does not touch these files). No git writes. Written only in research/coord-20260922/bl1-r7-L-deck-budget-lemma/ (the harness directory; the task text said bb8-...; nothing was written there). |
| CELL | FA/08 R7(i)/(ii), equal-kappa III* stratum (L) (FA/15 s.3 R7(i), s.5 attack 3). The same orbit is the R4 f=2 mu=11 (L)-subcase. |
| DEPENDS-ON | [TA] Theorem A (IPWS): Z = Xbar - C^2 is a disjoint union of unibranch curves, so (*) holds at every transverse node and E_node>=0. [B] Budget (B) (IPWS, genus-drop-attack Thm B), used in the target form (B_W) of s.1. [S6] rho factors through pi_1(C^2 - C u D) (IPWS). [ZvK] classical Zariski-van Kampen for the quotient curve Y(Y-x^3)(Y-g)=0. [bb6 s.1] (L) is one scaling orbit (IPWS normal form). NOT used: (*) at the mutual nodes (except through E>=0), K2, T1, F1-F3, QC, Lemma G, or any commutation. |
| CONTROLS | degree-48 survivors (mu=6), and all 33 K1-survivors with mu<=13: they pass (*) at all three nodes and fail at s.4 line (B_W) "mu-1 >= m_cusp + m_D", since m_cusp = mu. C*xC: chi=0 and Theorem A fails, so the proof fails at s.1 "E_n>=0" and at s.3 hypothesis "T0 n T1 empty". Danielewski A^2->Y_(l+1): the target is not C^2, so s.2 does not exist and the proof fails at the hypothesis line. Fold cusp W=(z^3+wz,w): it is not etale, so the proof fails at s.4 "a point over p gives a fixed sheet" (its fibre over the cusp is one ramified point); it also has no D. Briancon: no mate, so no rho. 3D control: there is no plane pair and no P_L, and it fails at s.1 [TA] (a surface statement about missing curves). RK: Theorem A and (B) fail (registry l.217), so the proof fails at s.1. Tacnode D8 (bb2): the D-node becomes the tacnode (ge)^2=(eg)^2 in the quotient, but its D8 quotients have e of order 2 and are not upstairs data. Upstairs the node is transverse, and only [TA] is applied there. |
| FIRST GAP | A fresh review of s.2, namely the three local identifications: (f, efe) is the cusp pair, (g, ege) is conjugate to the D-node pair, and the relation R_T. The exact checks in s.5 corroborate them but do not prove the isomorphism; the proof uses only the relations, the generation and the local pairs. Nodal III*, the other shared ends, and three or more components are untouched. |
| NON-CLAIMS | This does not prove JC2. It says nothing about stratum (V) (Theorem V) or about a nodal C. The R4 consumer holds only when the ramified part is exactly the two curves. |

## 1. Setting and the target form (B_W) of the budget
F: C^2 -> C^2 is Keller, with non-proper set W = C u D (D = D_a, a=2 w.l.o.g.: D: y^2=(x+1)^2(x-2)).
Over C^2-W, F is a covering of degree mu with transitive monodromy rho [S6].
The special points of W are the cusp p=(0,0) (not on D), the node n_D=(-1,0) of D (not on C), and the two transverse mutual nodes n_+-=(-2/3, +-sqrt(-8/27)), which are swapped by tau:(x,y)->(x,-y). There are also finitely many extra points where the fibre count jumps.
For a point w put m_w = mu - #F^{-1}(w). For K = C, D, m_K is the value at a generic point of K.
Integrate #F^{-1} against chi over the strata: C^2-W, C°, D°, and the points. Over each stratum F is a finite covering (etale, with constant fibre count). With chi(C^2)=1, chi(C)=1, chi(D)=0 and chi(W)=-1:
  (B_W)  mu - 1 = m_C + m_D + sum_w E_w,   E_w = m_w - sum_{branches beta of W at w} m_{K(beta)}.
E_w >= 0 at a unibranch point: an X-point over w maps a neighbourhood isomorphically onto a ball, so it gives an X-point over every nearby point.
E_w >= 0 at a node follows from [TA]. Every local orbit O without an X-point over w has one Xbar-point z over w (conic structure). z lies on a single missing unibranch curve, over one branch. So Xbar near z over the other branch lies in X and contributes |O| sheets there. This is (B) pushed to the target.
Consequence used below: **mu - 1 >= m_C + E_p + m_D = m_p + m_D**, where p is the cusp.

## 2. The deck presentation P_L (bm_quot.py, words.g; hand-reduced)
Put Y = y^2. tau-quotient: C -> Gf={Y=x^3}, D -> Gg={Y=(x+1)^2(x-2)}, and the fixed line {y=0} -> L0={Y=0}. Three graphs over C_x.
Bad x: 0 (Gf tangent to L0 to order 3: the cusp), -1 (Gg tangent to L0 to order 2: the D-node), 2 (Gg crosses L0: D has a vertical tangent at (2,0)), -2/3 (Gf crosses Gg: the pair n_+-).
Fibre generators g, f, e around Gg, Gf, L0. ZvK (bm_quot.log; local pairs from the braid prefixes, words.log):
  c=0: (fe)^3=(ef)^3;  c=-1: (ge)^2=(eg)^2;  c=2: [g, f e f^-1]=1;  c=-2/3: [e f e, g]=1.
(x,y)->(x,Y) is an unramified double cover of the complements off {y=0}. Refilling {y=0} kills e^2 (as in Thm V, c commutes with c^2). So pi_L = ker(Gamma/<<e^2>> -> Z/2), e -> 1.
RS transversal {1,e}: the generators are a0=f, a1=efe, b0=g, b1=ege, and tau is conjugation by e (it swaps a0<->a1 and b0<->b1). Each relator R and eRe gives:
  **P_L = < a0,a1,b0,b1 | a0a1a0=a1a0a1, [b0,b1]=1, a0^-1 b0 a0 = a1^-1 b1 a1 (R_T), [a1,b0]=1, [a0,b1]=1 >.**
Local pairs: the c=0 prefix is empty, so the local cusp group at p is <a0,a1> (upstairs B_3).
The D-node pair from the prefix is (e f^-1) (g, e) (e f^-1)^-1, so upstairs it is a tau-twist of the conjugate by a0^-1 of (b0,b1). Since tau swaps b0 and b1, (*) there is equivalent to supp b0 n supp b1 = empty.
The mutual nodes are (a1,b0) and (a0,b1), one tau-orbit (not used below).
R_T in words: f^-1 g f = e(f^-1 g f)e. The D-meridian at (2,0) on the fixed line is deck-invariant.

## 3. Lemma D (proof)
Let F0 = Fix(a0) n Fix(a1) (write a_i for rho(a_i)). Let T_i = supp b_i, with T0 n T1 empty.
Take q in F0 n T0. Then q is not in T1. Evaluate R_T at q:
the RHS gives a1^-1 b1 a1 (q) = a1^-1 b1 (q) = a1^-1 (q) = q;
the LHS gives a0^-1 b0 a0 (q) = a0^-1 (b0 q).
So b0 q = a0 q = q, which contradicts q in T0. Hence F0 n T0 is empty.
P_L and F0 are tau-symmetric (swap indices 0,1), so F0 n T1 is also empty.
So every point of F0 is fixed by a0, a1, b0, b1, which generate pi_L. Transitivity with mu >= 2 then forces F0 = empty. QED.
Remark: the proof survives any convention change of R_T to u^-1 b0 u = v^-1 b1 v with u, v in <a0,a1>. The only inputs are the D-node disjointness and that one relation.

## 4. Theorem L (proof)
By [TA] at the transverse D-node, (*) holds there, so T0 n T1 is empty (s.2).
By Lemma D, every sheet over a point near p lies in a nontrivial orbit of the local cusp group <a0,a1>.
An X-point over p would map a neighbourhood isomorphically onto a ball, and its sheet would be a fixed point of that group. So **F^{-1}(p) = empty and m_p = mu.**
D is ramified, so m_D >= 1 (in fact m_D >= supp b0 >= 2).
(B_W) then gives mu - 1 >= m_p + m_D >= mu + 1. This is a contradiction. QED, uniformly in mu.
Affine images and all a != 0 follow from the (l^2 x, l^3 y) scaling orbit and from the affine invariance of the Keller property.

## 5. Checkpoint: the survivors, and the exact checks (GAP 4, each under timeout 120)
Survivor anatomy (run13.log, deckfilter.g on the RS-kernel of Gamma-bar). The K1 survivors occur only at mu = 6, 9, 12 (2, 6 and 25 classes; none at mu = 7, 8, 10, 11, 13).
**Every one** has the orbits of <a0,a1> with no 1's, for example [3,3] and [6] at mu=6 (|G|=48), [6,3], [9] and [3,3,3] at mu=9.
Every one is deck-stable (rho∘tau ≅ rho, by RepresentativeAction), with |T0 n T1| = 0, |S0 n S1| = mu/3 and cusp excess ex = mu/3.
The invariant that fails is m_p = mu, i.e. |supp<a0,a1>| = mu. It is tau-invariant, because tau swaps a0 and a1. So "budget + Z/2 orbit" is uniform, as s.3 proves.
The filter's K3 fails for the same reason: supp a + ex >= |supp<a0,a1>| = mu.
Exact checks:
- conv7.log: the RS kernel of Gamma-bar (two Hurwitz conventions) and bb6 L_c1.g have the same profile [1,3,5,11,7,36,14] to index 7.
- plcheck.log: the 4-generator P_L and bb6 L_c2.g have profile [1,3,5,11,7,36,14,39,77] to index 9. H_1 = Z^2.
- plneg.log (negative control): four wrong R_T variants give profiles [..,9,..] or [..,16] at index 7, so the profile discriminates.
- run8.log / run10.log: K0-K3 counts on the kernel with my local pairs are [115,75,2,2,0] (mu<=8) and [239,151,8,8,0] (mu<=10). These equal VL8 and bb7 on bb6's LOC pairs. This is a second, independent-presentation oracle for bb7's mu=9,10 (L) exclusion, and run13 extends it to mu<=13: [868,528,33,33,0].
- lemmaD9/10/13.log (P_L): [all, S!=Omega, Dnode(*), Dnode(*)&S!=Omega] = [192,11,69,0] (mu<=9), [239,12,97,0] (mu<=10), [868,16,417,0] (mu<=13).
- lemmaD_L_c1.log / lemmaD_L_c2.log: bb6's Sage presentations with their own LOC D-node and cusp pairs give [192,11,69,0] at mu<=9, identical to P_L. This is an independent-presentation replay of Lemma D's conclusion. The 11 classes with a fixed point all violate (*) at the D-node, which is the negative control for the hypothesis.
sha256 (12 chars): PL.g 8768e49389e4, bm_quot.py f573963f858e, conv.g f2bbd503a575, deckfilter.g aac978aab28f, lemmaD.g 32a50c431445, lemmaD_bb6.g 482e3d312cc6, plcheck.g 3e7c3634f3b2, plneg.g 64dcc6cf2f42.

## 6. Dimension two, what is retired, consumers
- Where the plane enters: [TA] (source C^2: disjoint unibranch missing curves) gives both (*) at the D-node and E_node>=0. chi(C^2)=1 gives (B_W). Plane ZvK gives R_T.
  C*xC and RK have Keller-type etale maps where [TA] fails, so disjointness and E>=0 both fail. The 3D control has no plane curve pair.
- Why (L) differs from (V): (*) at the two mutual nodes is too weak (bb7 no-go, confirmed: 33 K1-survivors to mu=13). The decisive relation is R_T at the fixed-line point (2,0) of D, which (V) does not have. The Theorem V pigeonhole is not needed.
- Retires, for (L): "needs budget + fibre count Lemma F" (bb6 s.4) and "(*)-only is insufficient" (bb7). The latter stays true, but it is now superseded by Lemma D + (B_W).
- Consumers: FA/15 R7(i) "(L) mu>=9" is excluded at all mu (AP, pending review). R4 f=2 mu=11: the (L)-orbit D' against the cusp {x^2=y^3} (swap x,y) is excluded, provided the ramified part is exactly those two curves.
- Registry grep ("deck involution", "y->-y", "cusp fibre", "(L)"): no prior claim. Owed: a fresh independent review of s.1 (B_W, E_node>=0 from [TA]) and s.2.
