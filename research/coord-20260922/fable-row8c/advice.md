# Row 8c consultation (Fable, 23 Sep 2026): what can force o = 1, and what cannot

- BASE: 4b13d585 (untracked w11r3 row-8c cards present, read only their headers). Read: frontier top block; 08 s.2-3; w9r2, w9r3, w10r2, w10r3, w11r1 (both) cards;
  recursive-end-descent proof/scope/review; Lemma U; Theorem K and sole-active headers. Registry/atlas grep: no entries for plumbing calculus, Morrow/Ramanujam boundary
  trees, Seifert-fibration uniqueness, chain determinants, or a monodromy-at-infinity identity. Everything below is AUTHOR-READING (no proof, no status change).
- VERDICT: pure 3-manifold topology cannot force o = 1 (s.1.1). Two exact reformulations move the blocker into the ball (s.1.2). Bypass (a) is not a bypass and
  is false in general; bypass (b) is doomed by the packet's own scope (s.2). Task: s.3.

## 1. Question 1

1.1 Why no covering theorem does it. A finite cover of a Seifert piece factors as (base cover) o (fibre-direction cyclic cover), P~ -> P~/<h~> -> P_1, because h is
central; every pair (d, o) compatible with the boundary lattices occurs (Neumann, Topology 36 (1997) 355-378; Luecke-Wu, "Relative Euler number and finite covers of
graph manifolds", AMS/IP Stud. Adv. Math. 2.1 (1997) 80-103: RECALLED). The only global input is S^3 closure, and its leaf-level content is exactly L1-L4 + (T): EN's
S^3 criterion for splice diagrams (Eisenbud-Neumann, Ann. Math. Studies 110 (1985), Ch. I s.9: splices along unknots, <= 2 non-unit weights per node after arrow
deletion; theorem number RECALLED) is L3/L4 in other words. The (N) leaf with partner (1,9), mu >= 27, survives all of it (w10r3, w11r1). I expect a topological,
non-Keller realisation of o > 1 with S^3 total space to exist; nobody should spend another round looking for a 3-manifold obstruction.

1.2 Two exact reformulations (author reading; each is a 30-line lemma, s.3 checks the first).
(A) Source plumbing = covering JSJ. E~ = S^3 \ N(L~), L~ = retained cores u cap cores, is at once (i) the lifted JSJ tree (every P~ is large: chi_orb(base P~) =
d chi_orb(base P_i) < 0, so its Seifert fibration is unique, Waldhausen, Invent. Math. 3/4 (1967/68); lifted tori never match by L4), and (ii) the normal-form
plumbing (Neumann, Trans. AMS 268 (1981) 299-344) of the SNC compactification divisor E_full = B u U Mbar_j of the SOURCE plane, with arrows = branches of F^-1(D) at B
and cap core J_j = fibre of the Mbar_j-bundle. JSJ uniqueness identifies the two node by node. Let [E_1,...,E_n] (weights -a_i) be the B-chain from Mbar_j to the nearest
node N; transporting N's fibre through the chain to T_M in the corner basis (nu, m) and equating it with h~ = (k/g) m - o nu (w9r3 (S)) gives
    o_j = det[a_1..a_n],   k_j/g_j = det[a_2..a_n],   c_j = det[b_j, a_1..a_n] = (r+s-1)/g_j.
Checks done by hand: corner blow-up (k -> k+e, b -> b+1) is invariant; the (N) leaf is realised by [1,2,4], b = 1: (o,k,c) = (3,7,4); adjunction along the chain with
ord_Mbar(omega) = e-1, ord_E1(omega) = k-r-s-1 (this IS CAP_hM rows 5-6: k = eb+r+s-1 is adjunction on Mbar_j) gives ord_N(omega) = -o(r+s)-1, i.e. pole orders
(r_N, s_N) = o (r, s) along N, o = s_N/s_1. Consequences: o_j = 1 iff the chain is contractible (det 1); contracting it puts Mbar_j on the node with Mbar_j^2 = +a_j and
k = 0. Row 8c = "no Hirzebruch-Jung chain of order o > 1 separates a missing leaf from its nearest node", a predicate on the source compactification tree, which
Morrow (Rice Univ. Studies 59 (1973): RECALLED) and Ramanujam (Ann. Math. 94 (1971)) confine to blow-up trees of a linear chain. Retained cores in P~ are arrows at N
with degree t = o_N over K_1; the base degree d(P~) is the degree of P^s/Q^r restricted to N.
(B) o as ramification at infinity of curve covers (depth-independent, ball-level). Gamma_1 = F^-1(C_1) n X -> C_1^sm is a d_1-sheeted topological covering (etale,
constant fibre count, 08). Its places at infinity are the retained cores, with local degree t = o(P~) (L2). So rho(l_1)|retained = monodromy at infinity of the
branched cover Gammabar_1 -> Cbar_1, branched only over Sing(C_1) and infinity. For rational cuspidal C_1 (one place at infinity, unibranch singularities),
pi_1(C_1^sm) is free on the cusp loops and the loop at infinity is their product, so
    rho(l_1)|retained = prod_{p in Sing C_1} gamma_p,   gamma_p fixes exactly the n_p sheets of X-points over p,
and every t > 1 retained core is a branch of Gammabar_1 of local degree t at the M_j-point over some cusp p (the point exists and is unique: M_j is the normalisation).
Sharper and fully global: O_c = {P^s = c Q^r} is topologically C with link at infinity h_1, and F^-1(O_c) -> O_c is etale with constant count mu off O_c n D, hence
    rho(h_1) = prod_{q in O_c n D} gamma_q   exactly (no commutators),   #(O_c n C_1) = rs,  #(O_c n C_2) = lk(h_1, K_2),
each gamma_q a Keller meridian cycle type at a transverse smooth point (generic c). Its orbit lengths on P~ are o(P~). The reviewed irreducible row 8c says: a product of
rs meridian conjugates is the identity. In R6 the same holds with h_g and the sibling curve of the last characteristic term (recursive-end-descent (E4)).
Recommended tool: (B) is the dimension-two input the per-side Euler card asked for (a rational curve with one place at infinity whose link is the fibre; no analogue
in the C3 control), and the concurrent w11r3 cusp-orbit lemmas are exactly its local factors gamma_p; (B) is the global glue they lack: it says WHICH product of the
local orbit data must equal the fibre monodromy, and (A) says what o > 1 costs on the source side (a chain of order o, hence s_N = o s_1, hence all retained cores at
that node have degree o over K_1). For smooth genus-g C_1, rho(l_1)|retained is a product of g commutators and (B) is silent; positive genus C_1 needs (A).

## 2. Question 2: the bypass plan
(a) R7 product route: not a bypass, unsound as stated. (i) The product statement is false in general: parallel parabolas give F_2 (w3/w4 controls), the tacnode
local group <a,b | (ab)^2 = (ba)^2> is nonabelian, bitangent conics are non-product. (ii) Even granting a product, "one active component remains" is Lemma U (AP,
unreviewed), whose proof needs a TRANSVERSE mutual node; the non-transverse cells have none, so the payoff clause fails exactly where the extension is wanted.
(iii) Row 8c needs far less than a product: centrality of rho(h_1) in Im(rho), and even that yields only o | gcd(1+u_C, e_j) (Theorem O). The sound remnant is a
theorem-sized open statement: rho(h_1) = prod gamma_q commutes with the C_2-meridians at O_c n C_2. That is (B), not a product theorem.
(b) R6 recursive descent: doomed as a bypass. Theorem E (IPWS) is a marked END description at every depth; proof.md s.6, descent_scope.md s.1-4 and the review's
FIRST GAP say it does not identify the companion K_{g-1} with a Seifert manifold and that no consumer applies at g >= 2. The recursion terminates in the gcd chain
d_0 > ... > d_g = 1, not in the cable depth; source automorphisms preserve the defects (Lemma I), target automorphisms only move the pair between cells. R6 depth >= 2
IS row 8c at the torus T_{g-1}. Nothing is descended to. Use (B) with h_g instead: it never sees the JSJ tree.

## 3. Question 3: next task (30 min, exact)
Task: check (A) on the reviewed w9r3 grid, two independent paths. Path 1: continued-fraction determinants D_n = a_n D_{n-1} - D_{n-2}. Path 2: 2x2 plumbing
matrices [[a_i,-1],[1,0]] applied to (nu, m) coordinates, signs fixed by the (N) leaf and by the o = 1 corner h = (k/e) m - nu. For every (r,s,e,b) of
check_slope.py (12792 cases) and every chain [a_1..a_n], n <= 4, 1 <= a_i <= 12: assert (det[a_1..a_n], det[a_2..a_n]) = (o, k/g) iff both paths transport N's fibre
to +-h~; assert c = det[b,a_1..a_n]; assert blow-up invariance (a_1 -> [1, a_1+1], b -> b+1, k -> k+e). Then confirm [1,2,4], b = 1 gives (3,7,4), and that every
o = 1 case admits a det-1 chain ([1,2,...,2] with k/e - 1 twos) whose contraction ends at Mbar^2 = +a, k = 0.
Implication if it passes: row 8c <=> contractibility of the Mbar_j-to-node chain <=> s_N = s_1 (pole orders of Q), an exact source-side predicate with two consumers:
a Morrow-tree argument, and (B) via "all retained cores at a node of order o have degree o". If it fails (a reviewed o = 1 corner admits no chain, or the two paths
disagree), (A) is wrong and the report names the line. First checkpoint: both paths agree on all 12792 cases and reproduce (3,7,4) on the (N) leaf.
Second task (next 30 min): state (B) as a lemma with the covering-space proof (10 lines) and run its first checkpoint on the (N)/(1,9) datum with single-cusp C_1:
#{t = 1 retained cores} = n_cusp, two t = 3 cores force deg_local(F, y_j) >= e_j + 6 = 9 at the missing point over the cusp; compare with the w11r3 (LC) orbit data.
Non-claims: no exclusion, no review, no graph change; JC2 remains OPEN.
