# Source Torus Compression at one JSJ torus (w9r2, checkpoint 1)

- CLAIM: For one JSJ torus T of E=S3_R\N(L_inf) in sector (a) R7 separated k=2 or (b) R6 depth-2 end, with S3=dW_X cut by pi^-1(T):
  (L1) every lift separates and the pieces form a bipartite tree Gamma; (L2) each filled piece P~ has ONE fibre degree o(P~) on all its tori, and on a
  missing torus (f=1) o=e_j/gcd(e_j,k_j-beta), base degree eps_j=gcd(e_j,k_j-beta); (L3) the compressing side of each lift contains a LEAF piece that is a solid
  torus (base disk, <=1 cone) or has a fibre-slope filling; every leaf is a solid torus, a torus-knot exterior, or fibre-slope filled; (L4) across each lift
  d_1 | Delta o_2 and d_2 | Delta o_1. The task's literal step "the piece ADJACENT to T~_c on the compressing side is a solid torus" is FALSE (s.3, witness Z),
  and L1-L4 do NOT force e_j | k_j: solid-torus conditions are invariant under fibre-direction covers (s.4).
- STATUS: OPEN. L1-L4 AUTHOR-PROOF (standard 3-manifold topology + lattice arithmetic). L2/L4 arithmetic EXACT-COMPUTATION-SCOPED (check_lattice.py, check.log, two code paths).
- BASE: c8dd0e09 (dirty tree, only this directory written).
- DEPENDS-ON: w9r1-R7 s.2(iii)-(iv) (pieces, Delta=s1s2-r1r2); Theorem E (IPWS) for the depth-2 marking; w7r3 audit row D1 (orbit-wise centrality, BB s.3 IPWS);
  Alexander torus theorem, loop theorem, Burde-Zieschang/Moser (Seifert knot exteriors in S3 are torus/unknot exteriors) - QUOTED, standard.
- CONTROLS (failing line): C*xC: dW=S1xS2, L1 fails at "H_1(S3;Z/2)=0" (S1xS2 has nonseparating tori) and L3 fact (i) fails. Danielewski A2->Y_(l+1): target not A2, no plane link,
  no cable-space JSJ tree: s.1 setup fails. RK factory: source not A2, so dW_X!=S3: L1/L3 fail at "S3 has no incompressible torus". C3: no 3-manifold at
  infinity, s.1 void. Briancon: no mate, no cover. Henon: mu=1, D empty, vacuous. Witness W (w8r3): END-level only, no closed source S3, no second
  target piece; L3 is a closed-source statement, so W is outside its hypotheses and cannot contradict it (s.5).
- PLANE: S3=dW_X (chi(A2)=1 via W_X=B4) enters in L1 and L3 only. Budget (B)/(F): NOT used; s.4 names where it must enter.
- FIRST GAP: a per-SIDE Euler/budget identity (sum over the pieces lying over V_1, not over all of E) whose terms are all divisible by o(P~),
  or an explicit formula for the missing filling slope lambda_j at o_j>1 that makes the L3 leaf condition fail. Neither is supplied; e_j | k_j stays open.

## 1. Setting and L1 (separation, tree)
E=P_1 u_T P_2. (a): P_i=V_i\N(K_i) cable spaces, fibres h_1=s_1 l_y+r_1 l_x, h_2=r_2 l_y+s_2 l_x on T, h_1.h_2=Delta=s_1s_2-r_1r_2 (w9r1 s.2(iii)).
(b): depth-2 end (Theorem E): E(K_2)=E(K_0) u_{T_0} C(p_1,a_1) u_{T_1} C(p_2,a_2); fix one of T_0,T_1. On T_0 in (l_0,m_0): h=l_0+beta_0 m_0,
h'=p_1 l_0+a_1 m_0, Delta_0=a_1-p_1 beta_0=-t_1. On T_1: h=l_1+p_1a_1 m_1 (inner fibre of C(p_1,a_1)), h'=p_2 l_1+a_2 m_1, Delta_1=p_2 t_1-t_2.
S3=dW_X = pi^-1(E) u (solid-torus fillings over N(L_inf)): retained tori filled along the lifted meridian, missing tori along the cap slope lambda_j.
L1. Each component T~_c of pi^-1(T) is a closed surface in S3; a nonseparating one has a dual loop meeting it once, impossible as H_1(S3;Z/2)=0. So it separates. Cutting S3 along
all T~_c gives pieces whose adjacency graph Gamma is connected with every edge separating: a tree. Each piece lies over exactly one P_i, and across
T~_c the two sides lie over different P_i (T is two-sided with P_1, P_2 on its sides): Gamma is bipartite. QED.

## 2. L2 (orbit-wise centrality) and the missing-torus fibre degree
h_i is central in pi_1(P_i) and pi_1(P_i) acts transitively on the sheets of a component P~ of pi^-1(P_i); so every <rho(h_i)>-orbit in P~ has the same
length o(P~) (row D1, IPWS). A boundary torus of P~ with stabilizer lattice Lambda (index n) has fibre degree o=order of h in Z^2/Lambda, and base
degree eps=n/o. Retained torus: Lambda=<m, t l>, so o=t, eps=1 (regular filling). Missing torus, f_j=1: Lambda_j=<e_j m, l+k_j m> (w9r1 row 7e,
u-loop->l+km, w-loop->em); with h=l+beta m: o_j=e_j/gcd(e_j,k_j-beta), eps_j=gcd(e_j,k_j-beta). (check.log: 11532 cases, two code paths.)
Consequence: the target e_j | k_j (normalised beta=0) is EQUIVALENT to o(P~_j)=1 for the piece containing M_j, hence to o=1 on every torus of that
piece, in particular every retained torus of that piece has degree 1 and every adjacent lift T~_c has n_c=d(P~_j) (pure base cover).
Cone order of a filling slope lambda=x(l+km)+y(em) (x,y coprime): c=|xk+ye|/eps (beta=0); c=0 iff lambda=o h (fibre-slope filling).

## 3. L3 (compression) and why the ADJACENT piece need not be a solid torus
Facts: (i) S3 contains no incompressible torus (pi_1 S3=1, loop theorem), and the side of a torus containing a compressing disk is a solid torus
(compress to a sphere, Alexander). (ii) A Seifert fibred space with nonempty boundary has incompressible boundary unless it is a solid torus.
(iii) If a 3-manifold is glued from pieces along tori incompressible in both adjacent pieces, the tori are incompressible in the union (innermost-disk).
L3. Let S be the compressing side of T~_c (a solid torus) and Gamma_S its subtree. If no piece of Gamma_S is a solid torus or fibre-slope filled, every
piece is Seifert with incompressible boundary (ii), so T~_c is incompressible in S (iii), contradicting (i). A solid-torus piece has one torus, so it is
a leaf of Gamma. Every leaf L has one torus and L c S3, so L is a solid torus or a knot exterior; if Seifert, Burde-Zieschang gives base disk with <=1
cone, or <=2 coprime cones (torus-knot exterior). H_1(L)=Z excludes base genus>0 (rank>=2g+1). QED.
Leaf arithmetic (Riemann-Hurwitz for the base cover of A(s_i), degree d): 2g=2-b_out-b_in-N_core+d; a leaf solid torus has g=0, b_out=1, so
b_in+N_core=d+1, with cone orders s_i/delta_k (sum delta_k=d) over the core and c_j at missing fillings, at most one >1.
Witness Z against the literal step (b), exact: take the trivial cover of the depth-2 end P=t^8+t^6+t^5, Q=t^12 (recursive-end-descent s.5) with the
regular filling of N(K_2). S3=E(T(2,3)) u_{T_0} C(2,11) u_{T_1} C(2,43) u N(K_2). The compressing side of T_0 is V_0=C(2,11)uC(2,43)uN(K_2); the
piece adjacent to T_0 there is C(2,11), with two boundary tori, not a solid torus. Only the leaf C(2,43)uN(K_2) is one. Fibres never match
(Delta_0=Delta_1=-1 != 0, check.log). So any proof of "adjacent piece compresses" must use Keller data beyond S3 topology. In (a) at the trivial cover the
two filled pieces are solid tori with cones s_1, s_2 (lens-free S3=V_1uV_2), consistent with L3 and not with a general "adjacent" claim at depth.

## 4. L4 (gluing divisibility) and why L1-L4 do not force e_j | k_j
L4. On T~_c (index n_c, degrees d_i,o_i from side i, n_c=d_1o_1=d_2o_2): <o_1h_1,o_2h_2> c Lambda_c has index |Delta|o_1o_2, so n_c | Delta o_1o_2, i.e.
d_1 | Delta o_2 and d_2 | Delta o_1, and the lifted fibres meet Delta o_1 o_2/n_c != 0 times. (check.log: all 1342 sublattices of index<=40 for
(2,3|2,5) Delta=11, (2,3|2,3) Delta=5, depth-2 T_0, T_1 Delta=-1; brute-force order vs adjugate formula.)
At |Delta|=1 (both depth-2 tori of Z): d_1 | o_2 and d_2 | o_1. So a nontrivial BASE degree on one side FORCES fibre degree >1 on the other. L4 pushes
toward o>1, not o=1: if P~_j has o=1 and d>1, every neighbour across its outer tori has o'>=d/gcd(d,Delta)>1.
Invariance. Let V be a leaf solid torus with core cone order alpha and fibre degree o. Its o'-fold cover along the fibre direction is again a solid
torus with the same base (disk, cone alpha); L3 sees only base data (g, b, cone orders). So L3 is blind to o on leaves, and o(P~_j) enters only
through L4 and through lambda_j. With the cap slope lambda_j unknown at o_j>1 (w9r1 derives it only at o_j=1: lambda_j=a_j m_j-h, c_j=a_j),
L1-L4 give no contradiction with o_j>1. NOT REFUTED either: no cover of E with Keller fillings and o_j>1 closing to S3 was constructed.
Where (B)/(F) must enter: the irreducible row 8c gets o=1 from o | every term of (F) (C/31) because o is GLOBAL. Here o is per piece (L2). One needs the
Euler identity restricted to the source over one side, sum over P~ over P_1 of [chi-terms of P~], with each term divisible by o(P~): e.g. a
decomposition of chi(A2)=1 along the 3-dimensional tori T~_c extended into W_X as solid tori (they bound on one side, L3) - this is the exact spot
where budget (B) or (F) would convert per-piece o_c into a global statement. Not supplied.

## 5. Witness W and the other controls
W (w8r3) is an A_8 action of the end group of C_(2,3)(T(2,3)) with f=2, e=3. It is END-level: no second piece of E, no closure of pi^-1(E) to a
closed S3, and f=2 lies outside L2's f=1 lattice. L1/L3 require dW_X=S3, which W does not carry, so W does not contradict L1-L4. Conversely, L1-L4
would not exclude W even if closed, by s.4 (they do not force o=1). C*xC fails at L1 (dW=S1xS2, H_1=Z: a lifted torus may be nonseparating and the
dual graph may have a cycle). RK factory: source not A2, dW_X need not be S3 or even have H_1=0; fails L1 and fact (i). Danielewski: L_inf not a plane-
curve link, so no bipartite cable-space tree (s.1). C3: no dW 3-manifold of this kind. Henon: D empty. Briancon: no mate.

## 6. Checkpoint verdict
Proved (AP): L1 separation/bipartite tree; L2 per-piece fibre degree with o_j=e_j/gcd(e_j,k_j-beta) and "e_j|k_j <=> o(P~_j)=1"; L3 compression side
contains a leaf solid torus (or fibre-slope filling), leaves are solid tori/torus-knot exteriors/fibre-slope filled; L4 d_1|Delta o_2, d_2|Delta o_1.
Failed step (exact, witness Z): "the piece adjacent to T~_c on the compressing side is a solid torus" at depth 2. Not derived: e_j | k_j, and the
depth-2 replacement of the Seifert-exterior clause (the companion side is a graph manifold; only its leaf compresses).
Next decisive test: compute lambda_j for o_j>1 from the corner chart (P=u^-r(A0+u^k w^e), with the cap in dW_X), then apply the leaf
condition b_in+N_core=d+1, <=1 cone >1, to the piece containing M_j; or prove the per-side Euler identity of s.4.
Non-claims: no exclusion, no review, no graph change. JC2 remains OPEN.
