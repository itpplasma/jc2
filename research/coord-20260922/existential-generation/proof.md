# Existential generation is frame-blind: the frame-free defect, G = Z controls, and the thimble obstruction

| Card | |
|---|---|
| Claim | (E) For an irreducible S_F = C (A^1 normalization, ordinary nodes, unibranch points) and any transitive rho with the node rule (*), define the defect D(rho) = d - sum_p delta_p, delta_p = \|supp rho(K_p)\| - \|supp rho(m)\|. If rho(<m, K_p^{g_p}>) is transitive for ONE tube frame (any whiskers, base point or chamber), then D <= 0. An actual Keller rho has D = 1+u >= 1, so EVERY frame and EVERY chamber is intransitive for it. Existential generation for an actual source is therefore equivalent to the nonexistence of that source; its only provable content is the frame-free inequality FF(C): D(rho) <= 0 for all transitive (*)-actions. FF(C) excludes C in every cell (singular Y, any residue degree, any infinity, inactive decorations). (G) The four STRAIGHT-ARM countercontrols N37, N49, N411s2, N413s8 have pi_1(C^2 - C) = Z, so every chamber is G-clean and FF holds trivially. (O) Checkpoint: FF for the class is OPEN. Exact first obstruction: neighbourhood-group models (w5r3 N1, w6r1 E6 family F_s) satisfy (*), the count and transitivity with D = 1, so node commutation cannot prove FF and chamber choice helps only as a G-level (braid-monodromy) certificate; the thimble relations are necessary. |
| Status | (E): AUTHOR-PROOF (unreviewed), 12 lines, union bound + the IPWS saturated Euler identity. (G), S46 and the one-E6 samples: EXACT-COMPUTATION-SCOPED (sirocco braid monodromy + GAP Tietze; two oracles per control). FF scans: EXACT-COMPUTATION-SCOPED to the stated index; not a proof for all mu. Class claim: OPEN. |
| Base | 21e466b8. Writes only this directory. No git writes. |
| Depends on | C/284 Thm 4.1 and tube lemma (IPWS via C/285); C_20260923_SATURATED_MULTI_ACTIVE_WEIGHTED_CORE and C_20260923_MULTI_ACTIVE_FIXED_CORE (Luna IPWS: identity (4) and the disjoint local branch factors); C126 (node rule); w5r2 Thm R(i) and Lemma D (AP; used only to identify chambers with tube frames); W/R1-straight-arm Thm C (data files only); w5r3, w6r1 NG models (ECS). |
| Novelty | grep "frame-free", "defect", "G(N37)", "N37.*Z": no prior statement that the dirty-basis curves have abelian complement, nor that the frame choice is logically idle at rho level. The count itself is C/284 (4.2) and note 19's T2; not claimed new. |
| Controls | Fold W: D = 0 <= 0 (FF holds with equality); W fails at identity (4) (source not etale). C*xC pairs: k = 0 and chi = 0; fails at (4) (budget (B) line). Danielewski: target not A^2, no G; fails at s.1. 3D control: no plane curve, no rho; fails at s.1. N37/N49/N411s2/N413s8: G = Z; the argument needs no chamber at all (s.3). |
| First gap | FF(C) for class curves with nonabelian G at unbounded mu. Local (NG) data provably cannot give it (s.4). Needed: a use of the thimble relations, e.g. a G-level generating frame per equisingular stratum (as W2 Thm T does for 19 no-fold types). |
| Files | proof.md; bm2gap.sage, words2gap.sage (sirocco -> GAP), scan.g (FF scan), pres.g, groups.g (group replay), fg_check.sage (Sage oracle), run_curve.sh, k1_sample.sh; logs/*.log. |

## 1. Setting

F: A^2 -> A^2 is a noninvertible Keller map. Its complete active branch support C is irreducible, has normalization
A^1 (G0), N ordinary nodes and unibranch singular points p_1..p_k (k >= 1), with arbitrary inactive decorations.
G = pi_1(C^2 - C), rho: G -> Sym(Omega), |Omega| = mu, the transitive monodromy (it factors through G by
multi-active fixed core s.1). M = rho(m) for a meridian m, w = |supp M|, d = |Fix M| = mu - w, R = Fix M.
K_p is the local group at p. Since all meridians are conjugate, delta_p := |supp rho(K_p)| - w is independent of
the whisker; for a unibranch point K_p contains a meridian, so delta_p >= 0 counts sheets of R moved by K_p in any
frame whose whisker makes m lie in K_p. (*) is the node rule: at each node the two branch meridians of one local
frame have disjoint supports (multi-active fixed core s.2, C126). A TUBE FRAME is a base point b_0 on the normal
circle bundle P over C_reg and whiskers g_p in P (C/284 s.2); H_T = <m, K_p^{g_p} : p unibranch>.
By w5r2 Thm R(i) (AP) every straight-arm chamber, arm, lasso or node-lasso basis gives such an H_T at G level.

## 2. Theorem E (frame blindness)

(E1) For every tube frame, if rho(H_T) is transitive and mu > 1, then D(rho) := d - sum_p delta_p <= 0.
Proof. Each K_p^{g_p} contains the tube meridian m (P is a trivial circle bundle: w5r2 Lemma D(1); C/284 s.3),
so supp rho(K_p^{g_p}) contains supp M and meets R in exactly delta_p sheets. A sheet of R outside all these
supports is fixed by M and by every K_p^{g_p}, hence by rho(H_T). Transitivity on mu > 1 sheets leaves no fixed
sheet, so R is covered by the sets of size delta_p: d <= sum delta_p. QED. Conjugating the whole frame (other base
point) changes neither transitivity nor supports, so (E1) covers every chamber of Theorem C.
(E2) For the actual rho, (*) holds and D(rho) = 1 + u >= 1, u = number of index-one missing primes.
Proof. Identity (4) of the saturated multi-active core (IPWS) reads w + sum_{p,beta} delta_{p,beta} = mu - 1 - u.
Node branches are smooth, so their delta vanish; unibranch points contribute delta_p. Hence
sum_p delta_p = d - 1 - u. (*) is the disjoint branch-factor decomposition at a node. QED.
(E3) Consequences. (a) For an actual source EVERY tube frame, hence every chamber, every connector class and
every Gamma-rewhiskering, is rho-intransitive; this is C/284 (4.1) seen as a count that no frame can evade.
(b) "Some frame generates" for an actual source is equivalent to "no such source". Dirtiness of every chamber
is automatic for an actual rho, so an argument "the budget forbids every chamber being dirty" must in fact
prove D <= 0 or the absence of rho; the frame freedom adds nothing. (c) The only frame-free content is
    FF(C): every transitive rho of G with M != 1 and (*) at every node has D(rho) <= 0.
FF(C) excludes C as the irreducible active support of any noninvertible Keller map. The proof uses only (E2),
so it holds with singular Y, any residue degrees, special or generic infinity and inactive components.
(d) Producers of FF(C): one G-generating tube frame (a clean chamber; W2 Thm T strata; C/284 consumer);
the pure-power fibre of Theorem A (the single local group generates G); G = Z (then M is a mu-cycle, d = 0).
Each gives D <= 0 for all mu at once. A finite scan gives FF only up to its index.
(e) Geometric reading: under (*), D(rho) = chi(X_rho), X_rho the etale locus of the normal closure of rho
(C/284 Euler stratification with n_node = 2d - mu, n_p = d - delta_p). FF says chi(X_rho) <= 0; T2 of
torsion note 19 asks chi = 1 for the retained subset. The fold W has X_rho = C^2 minus its smooth critical parabola, chi = 0.

## 3. Mechanism (a), chamber adaptivity: idle at rho level, and the controls are abelian

By (E3a), for an admissible rho all chambers are dirty; "adaptive chamber choice" cannot find a clean one.
A chamber matters only at G level (topology of C, independent of rho), where one clean chamber proves FF.
The STRAIGHT-ARM countercontrols are dirty only in the fibre free group F_n. Their complement groups are
cyclic (groups.g -> logs/groups_controls.log; Tietze simplification to <x | >, abelian invariants [0]):

    curve   braid data used (sirocco, same x-projection)              G
    N37     fresh braid_monodromy; W2 N37_words; straight-arm dirtyA  Z (three bases)
    N49     fresh braid_monodromy; W2 N49_words; straight-arm dirtyA  Z (three bases)
    N411s2  straight-arm in; nearc                                    Z (two bases)
    N413s8  straight-arm lean_in; g2                                  Z (two bases)
    N37     Sage's own zariski_vankampen.fundamental_group           Z (fg_check.sage)

So at G level every chamber of these curves is clean (m alone generates), and FF holds for all mu (d = 0).
The argument does not "pick another chamber": it never needs one. W2's F_n-level chain test is strictly
stronger than what the consumer uses; the 46 dirty chambers are irrelevant to exclusion.

## 4. Mechanism (b), node commutation: vacuous and insufficient; the exact first obstruction

(b1) Lemma G needs two components with commuting normal closures. For irreducible C, N_C = G, so Lemma G
and Theorem SE are vacuous; Theorem V's pigeonhole needs two components meeting at three nodes.
(b2) The only nodal commutation available for one component is (*) itself ([M, M'_x] = 1, supp M'_x in R,
M'_x = l_x m l_x^-1 the node term of w5r2 Lemma D). (*) is already a hypothesis of FF.
(b3) No-go at neighbourhood level. Let NG = pi_1(N(C) - C) = (*_m K_p) * <l_x> / <<[m, l_x m l_x^-1]>>.
w5r3 model N1 (mu=4, M=(34), K_1 = S_3 on {2,3,4}, L=(13)(24)) and w6r1's E6 family F_s (mu = 4s+1, s <= 6
checked, admissibility (a)-(h) including (*) and (4.2)) are transitive NG-actions with (*) and D = 1.
For N1: d = 2, delta_1 = 3 - 2 = 1, D = 1. In them every tube frame is intransitive while NG acts
transitively: the stable letters l_x alone join the fixed core to the rest. Hence any argument using only
NG relations (local groups, tube, node commutation, dual-graph letters), with any frame or chamber, proves
nothing: it would give D <= 0 on these models. The thimble relations v_j of r2-r5 Lemma P (G = NG/<<v_j>>),
i.e. the global braid monodromy, are necessary. N1 is dead classically (mu = 4, Domrina; W/R1 T1); the F_s
family is the live NG-level witness.
(b4) The budget (B) is identity (4) again (D = 1 + u) and adds nothing to (b3).

## 5. Exact computations (all under timeout 120)

Pipeline. bm2gap.sage: C = image of (p,q), F = Res_t(p-x, q-y) (monic in y, checked irreducible), Sage
braid_monodromy (sirocco), relators x^beta x^-1, and each braid split by conjugate_positive_form into
gamma alpha gamma^-1; the local generators are x_j gamma^-1 for the strands of alpha. words2gap.sage does
the same from frozen straight-arm/W2 braid words. scan.g: LowIndexSubgroupsFpGroup on the simplified
presentation; for each transitive action it validates every local relation (fold: equal; node: commute;
A_2: braid relation; 0 failures in every run), tests (*) and computes D. Independent oracles: Sage's own
fundamental_group, a second base point, and for S46 the swapped projection (logs/oracles.log).

    curve (class member)          G        scan index   transitive  max D   (*)-actions [mu,d,sum delta]
    d_T34 (3,4), 2 A2 + 1 node    3 gens   <= 9          66          0       [4,2,2], [8,4,4]
    A1, A2, A3, c295, F4 (4,5)    4 gens   <= 9          10 each     0       [5,3,3] (natural) each
    H3 (5,6); C25 (3,5)           5; 3     <= 7          8; 12       0       [6,4,4]; [6,3,3]
    H5 (5,7), N57 (5,7)           5 gens   <= 7          6 each      0       none

No transitive action of any scanned curve has D >= 1; every (*)-action has D = 0 exactly, the fold-type
equality (logs/ff_certified_*.log). This is evidence for FF, not a proof beyond the index.
Further exact outputs (logs/groups_controls.log, logs/k1_sample.log, logs/e6_first.log):
* S46 = the special (4,6), I=2 calibration curve p = t^4-2t^2, q = t^6-3t^4+3t^2+t^3-3t of
  autonomous-20260923/r6-i2-sp-producer-low (2 cusps, 4 nodes, 1 fold): G = Z by both projections. Its
  complement therefore carries no transitive action with a fixed sheet; the scalar survivor e=4, c=2, mu=9
  cannot live on this curve. This answers that packet's "complement may supply a decisive obstruction".
* One E6 point + one fold + nodes (w6r1's open E6 case): E6a (p=t^3+t^4, q=t^4+2t^5), E6b (q=t^4-t^5+3t^7),
  E6c (p=t^3+2t^4, q=t^4+t^5+t^6+2t^7), E6e (q=t^4-2t^5+t^6): G = Z in each. The NG family F_s does not
  lift to these curves. Any one-E6 curve of x-degree 3 is a pure power (Theorem A), so x-degree 4 with one
  fold is the first case; all samples are abelian.
* C1, C2, A2a, A2b, A2c (one A_2 cusp + folds + nodes; already excluded by w6r1 Prop A): G = Z. E6f timed out.

## 6. Controls (line where each fails)

* Fold cusp W = (z^3+wz, w): G = B_3, natural rho, d = 1, delta = 1, D = 0. FF holds; generation even holds
  (K = G). W is not excluded by (E) because it fails (E2): its source is ramified, identity (4) is false
  (chi(X_rho) = 0, not 1 + u). The same equality D = 0 is what every natural (*)-action above attains.
* C*xC pairs: branch curve smooth (k = 0, outside the class); chi(source) = 0 turns (4) into D = u, so (E2)
  fails at the chi(A^2) = 1 input, i.e. at the budget (B) line.
* Danielewski A^2 -> Y_(l+1): target not A^2, no plane-curve complement; fails at s.1.
* 3D control (docs/control-normalization.md): the branch locus is a surface in C^3; there is no G, no node rule
  and no identity (4); fails at s.1. The decisive dimension-two input is (E2): chi(A^2) = 1 in (4) and the
  plane local product (*) at nodes.
* N37, N49, N411s2, N413s8: G = Z (s.3); no chamber is chosen. RK maps: Omega != A^2, fails at (E2).

## 7. Checkpoint verdict

Existential generation for the class "irreducible S_F with only ordinary nodes and unibranch singular points":
NOT PROVED. What is proved:
1. (E) It is equivalent, for actual sources, to their nonexistence; the frame and chamber freedom is idle at rho
   level. Every producer of it (clean chamber, Theorem T transport, Theorem A fibre, G = Z) produces the
   frame-free FF(C), and FF(C) alone closes C in every cell whose active support is C (R4-R7, Y singular or not).
2. The dirty-basis controls are abelian, so the STRAIGHT-ARM refutation never obstructed the rho-level route.
3. Exact first obstruction (no-go model): the NG-level actions of s.4 (N1; the E6 family F_s, mu = 4s+1)
   satisfy (*), identity (4) with u = 0, transitivity, and every local count, with D = 1. Mechanism (b)
   (node commutation) lives in NG and cannot exclude them; mechanism (a) is idle at rho level and, at G level,
   is itself a use of the braid monodromy. Any proof of FF must use the thimble relations of the actual G.

First open implication. For every curve C of the class with nonabelian G: every transitive (*)-action of G has
D <= 0. Decisive next tests: (i) a G-level generating tube frame per equisingular stratum (Theorem T transports
it; FF is an invariant of the topological pair (C^2, C)); (ii) the first nonabelian one-E6 or one-A_{2h} curve
(all samples so far have G = Z), scanned for (*)-actions with D = 1 at mu = 4s+1 (w6r1 family) on HPC.

Non-claims. No exclusion beyond curves with G = Z (S46 and samples, all mu; sirocco-certified braid monodromy
plus GAP Tietze) and scanned curves up to their index. (E) is unreviewed. No registry change. JC2 OPEN.
