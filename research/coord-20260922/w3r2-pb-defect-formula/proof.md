# PB defect over the graph of covers: exact formula, u>0 cusp classification, and a PB pass at d=5, u=1

Card (Opus author, 23 Sep 2026, base e9067c9a; writes only this directory)
- Claim: (F) For every action, b1(dW~) = b1(Graph~) + sum_v b1(V~) - rank(delta), and Delta_PB = 3 - c + omega - #Q_c - #Q_inf + delta_c + delta_inf + dim ker(delta), eq. (2.3). The nodes cancel exactly. (U) For u>0, Theorem A + (4.2) + C126 leave exactly one cusp class for all d: d=5, u=1, with U a 5-cycle and V of type (2)(3) on Q_0. Every other u>0 case is excluded at the cusp, for every d. (D) Decision (ii): at d=5, u=1 (mu=7, |R|=4, c=1), with the model infinity type (X of type (1,6), Y a 7-cycle), Delta_PB = 0. So PB does NOT exclude this class. At d=2,3, (i) holds, and the defect sits in the global term ker(delta) - c.
- Status: (F) AUTHOR-PROOF (Mayer-Vietoris) plus EXACT-COMPUTATION-SCOPED: it reproduces 36 / 37896 and the full oracle histogram, with 0 PB passes. (U) AUTHOR-PROOF (section 3), with an exact search for d<=9. (D) EXACT-COMPUTATION-SCOPED: random actions only, not exhaustive; reviewed oracle agrees 30/30, with 29 PB passes. d=4, u=0 is a SAMPLE: 27639 reps, 0 passes. Not exhaustive.
- Depends on: review-opus (A) graph of spaces + PB (IPWS); C/284 (4.2) (IPWS via C/285); C126; Theorem A (Z disjoint, unibranch; genus-drop-attack, AP); (B) (AP). Its use here is automatic (section 3).
- Controls (failing line):
  - Fold cusp W: chi(source)=0 gives n_c=0, which fails the cusp filter |R ∩ Fix K| = 1 ((4.2), section 3, line "n_c=1").
  - RK G1: no polynomial plane curve with this profile (S_G smooth, Omega != A^2), so it fails at H0/(4.2) before (2.3). No exclusion is claimed at d=5, so G1 is not over-excluded.
  - C3: no plane-curve boundary, so the graph of spaces (section 1) has no analogue.
  - PP C*xC: fails PB and (4.2).
  - Briancon: no mate, no rho.
  - Henon: mu=1, S_F empty.
- First gap: at d=5, u=1, PB is satisfied. Excluding this class needs a test beyond PB: T1 (extension of rho over C^2 minus Gamma), the node/infinity QHS, or existence of a (6,7) curve with T(5,6) + 5 nodes. At u=0 for d>=4, the question "ker(delta) = c + #Q_inf - 1 ever?" is open; the d=4 sample found none.
- Directory note: the harness named w3r2-w3r2-pb-defect-formula/, and the task body named w3r2-pb-defect-formula/. I used the latter, matching the sibling w3r2-* directories.

## 1. Graph of covers and the MV formula (F)

The review's graph of spaces for dW has these vertices: P = S^1 x Nbar (chi(Nbar) = -2N), the T(d,d+1) exterior E_c, the T(d+1,d+2) exterior E_inf, and N Hopf pieces H_j = T^2 x I. Its edges are the cusp torus, the infinity torus and 2N node tori. Pull back along rho: pi_1(dW) -> S_mu (right actions, P-frame labels). The pieces then split into orbit components:
- P~_O = S^1 x Sigma_O, over the orbits O of G_P = <m, L_c, a_j, b_j>. Here m is central in pi_1 P, so it has uniform cycle length l_O on O.
  b1(P~_O) = 2 + 2N|O|/l_O.
- E~_Q, over the orbits Q of K = <U,V>. Each is Seifert fibred over a cover of D(d,d+1). The fibre h = U^d is central, with uniform cycle length l_Q.
  b1(E~_Q) = 2 + |Q|/l_Q - cyc_Q(U) - cyc_Q(V) (Riemann-Hurwitz on the base; b1 = 1 + b1(base) for nonempty boundary). The same formula holds at infinity with X, Y and h = X^(d+1).
- H~_j: nu_j = #orb<m,a_j> components, with b1 = 2 each.
- Edge tori: kappa_c = #orb<m,L_c>, kappa_inf = #orb<m,L_inf>, and nu_j twice per node. Each has b1 = 2.

The Mayer-Vietoris sequence of the graph of covers gives
  b1(dW~) = b1(Graph~) + sum_v b1(V~) - rank(delta),  delta: ⊕_e H_1(E~) -> ⊕_v H_1(V~),   (2.1)
where b1(Graph~) = #edge components - #vertex components + 1. After substituting,
  b1(dW~) = 1 + sum_O(1 + 2N|O|/l_O) - sum_j nu_j + L_c + L_inf + dim ker(delta),               (2.2)
with L_c = sum_Q (b1(E~_Q) - 1) - kappa_c, and similarly for L_inf.
mv.py implements (2.1) as its own code path. Each piece gets a local presentation complex (P: Z x F_{2N+1}; torus-knot groups; Z^2). Edge cycles are closed lifts of mu^k1 and lambda^k2, glued into both neighbours. The (j,2) Hopf edge carries the sheet map y -> y s_j^-1, and each gluing is checked for frame consistency. No global Fox matrix is built. The closed forms above are asserted equal to the local ranks on every action.

## 2. The PB defect as local terms plus one global term

Let R ⊂ Fix(m) be the retained set, U1 = Fix(m) \ R with |U1| = u, and omega = #orbits of G_P on U1. G_P preserves R and U1 (transport lemma, C/284 section 3), and a_j is a transposition inside R (C126). So sum_O(...) = c + 1 + 2N(mu-1) + omega and sum_j nu_j = N(mu-2). The node and P terms against the PB target mu*N - 1 + 2c cancel identically. With delta_Q := b1(E~_Q) - beta_Q >= 0 (beta_Q = number of boundary tori of E~_Q; half-lives-half-dies),
  Delta_PB = 3 - c + omega - #Q_c - #Q_inf + delta_c + delta_inf + dim ker(delta).                (2.3)
The local defects are delta_c, delta_inf and the orbit counts. The single global term is dim ker(delta): torus classes that bound on both sides. (2.3) is asserted per action in decomp.py (decomp.log).
Structure seen in every case computed: delta_c = delta_inf = 0, and dim ker(delta) ∈ {1,2}. Section 3 gives #Q_c = 2 + u and omega = u, so (2.3) collapses to
  Delta_PB = 1 - c - #Q_inf + dim ker(delta);   PB  <=>  dim ker(delta) = c + #Q_inf - 1.          (2.4)

## 3. Classification of the cusp for u>0 (U), all d

(a) Suppose K acts trivially on some K-orbit Q, so m is trivial there. Then U = V on Q, U^d = U^(d+1), so U = 1 and |Q| = 1. Hence there is exactly one nontrivial orbit Q_0, and it contains supp m.
(b) Theorem A says the Z-curves are disjoint and unibranch. Sheets of U1 carry ramification 1 and supp m carries ramification 2, so they lie on different Z-curves. A U1 sheet in Q_0 would put two Z-curves through the same point over the cusp. So U1 ⊂ Fix K.
(c) (4.2) gives n_c = 1: exactly one retained K-fixed sheet. A retained orbit of size >1 without a nonretained sheet cannot exist. So Q_0 = supp m ∪ (R minus r_0), and k := |Q_0| = |R| + 1 = d+1-u.
(d) C126 requires n_node = 2|R| - mu = d-2-2u >= 0, so k >= (d+4)/2.
(e) K = <m,V> is transitive, and m is a transposition, so V has at most 2 cycles. h is central in K. There are two cases.
- A: V is a k-cycle. Then h = V^j with h ∈ {1, V^(k/2)}. If h = V^(k/2), then U = mV splits V into two k/2-cycles that separate the two points of m, so U^d cannot equal V^(k/2). If h = 1, then k | d+1, so for u >= 1, k <= (d+1)/2 < (d+4)/2. This contradicts (d).
- B: V has two cycles a + b = k and U is a k-cycle. h = U^j cannot swap the two points of m, since those lie in different V-cycles. So h = 1, which gives k | d, and with (d) this forces k = d and u = 1. Also a, b | d+1 with a + b = d, so gcd(a,b) = 1 and ab <= d+1 = a+b+1. Then (a-1)(b-1) <= 2, which leaves {a,b} = {2,3}, d = 5 (the case {1,2}, d = 3 is removed by (d)).
So for u>0 exactly one cusp class survives: d=5, u=1, U a 5-cycle, V = (2)(3) on Q_0. Budget (B) is automatic: the cusp excess is |Q_0| - 2 = |R| - 1, and nodes have excess 0. cusp_u.log gives the exact search for d<=9, agreeing with this. The branched local link has b1 = 0, so the Theorem A QHS test passes. For u = 0 the same analysis gives the model cusp (U of type (1,d), V a (d+1)-cycle) only.
Uses of the plane: Theorem A (H^*_c of source = that of C^2) in (b), (4.2) (chi(source)=1) in (c), C126 in (d). Group theory alone admits u>0 everywhere (count4.py: 36 cusps at d=4, u=1 before (b)).

## 4. Checks and results

| case | actions | Delta_PB (c, ker) | PB passes | evidence |
|---|---|---|---|---|
| d=2, u=0 | 36 | +1 (1,2):16; -1 (1,1):16; -2 (1,1):4 | 0 | mv_d2.log = oracle.log |
| d=3, u=0 | 37896 | +1 (1,2):34560; -1 (2,1):432; -3:2880; -4:24 | 0 | mv_d3.log = oracle.log (exhaustive, 73 s) |
| d=4, u=1 | 0 | excluded at the cusp by (b) | - | d4.py: all rejected; section 3 |
| d=4, u=0 | sample 1.33M weighted | +1 (1,2), -1, -2, -3 | 0 | d4_u0_sample.log (NOT exhaustive) |
| d=5, u=1 | random sample | **0 (c=1, ker=1)**: 10816/10996; -1 (c=2); -5 | 10816 | d5_u1_sample.log; xcheck_d5 (oracle 30/30) |

The first three rows use exhaustive enumeration. The d=3 reduced run (d4.py 3 0, cusp modulo Cent(m) ∩ Stab(R), orbit-weighted) also reproduces 37896 exactly. Per-action agreement with review-opus/oracle.b1_cover: 36/36 (d=2), 300/300 (d=3 sample), 30/30 (d=5, u=1). The extra (Z)/(B) filter of section 3 rejects none of the d=2,3 actions.
Structural statement for d=2,3 (i): the model infinity class has Delta_PB = ker - c, with (c,ker) ∈ {(1,2),(2,1)}, so Delta_PB = ±1. The non-model infinity classes have #Q_inf >= 2 and ker = 1, so they are negative. The sign sits in the global term ker(delta) - c, together with -#Q_inf.
PB-passing representative: rep_d5_u1_pass.json. There m=(01), U fixes {2,4}, sheet 2 is unramified removed, sheet 4 is the source point, c=1, omega=1, #Q_c=3, #Q_inf=1, ker=1.

## 5. Stop (first checkpoint)

Decision (ii). The first class where the formula does not exclude Delta_PB = 0 is d=5, u=1, mu=7, rho(m) a transposition, cusp (5)|(2)(3), model infinity type, c=1. Its boundary action passes PB, (4.2), C126, Theorem A unibranch/disjointness at the cusp, (B) and the cusp QHS. Consequently no PB-only proof of (i) for all d exists within the round-1 scope with u allowed. This does not assert that the action extends over C^2 minus Gamma, that the curve exists, or anything about the u=0 classes at d>=4.
Files: mv.py (formula), xcheck.py, xcheck_d5.py (oracle side), terms.py, decomp.py/.log, zb.py, cusp_u.py/.log, count4.py, d4.py, sample.py, mv_d2.log, mv_d3.log, d4_u0_sample.log, d4_u1_sample.log, d5_u1_sample.log, rep_d5_u1_pass.json.
