# R6 depth g>=2: descent of the Bridge-B skeleton (recursive star) and the B=0 reduction

- CLAIM: under the literal SP1/SP3 marked-cap contract, Theorem E and (S), at every depth g>=1 the source S3 splits along the lifted cable tori into a rooted tree of Seifert pieces, one non-solid child subtree per edge (Thm D). For B_g=0: n+e=t-1+sum_j w_j, w_j=(delta_j-x_j)/p_g (Prop F). So B_g=0 is excluded iff sum_j(w_j+1-2tau(K_j))>0; g=1 is the reviewed B0 exclusion.
- STATUS: AUTHOR-PROOF (Thm D, Prop F, Cor B); EXACT-COMPUTATION-SCOPED identities (check_descent_identities.py, check.log). No exclusion at g>=2 yet. JC2 OPEN.
- BASE: 15837cbd (frozen inputs are unchanged since ecc349be: git diff --stat is empty on them).
- CELL: FA/08 s.4 R6(a'), deeper iterated cables (gcd(m',j)>1). The first gap of w9r1 review s.7(i) is the all-depth consumers.
- MECHANISM: lower the cable depth. Descend the one-level star of Bridge B s.4 through the tori T_{g-1},...,T_0. Every piece is Seifert, so no piece needs a Seifert companion EXTERIOR.
- DEPENDS-ON: recursive-end-descent proof.md Thm E + source_lift.md (S) (IPWS, w9r1); Bridge B s.1,3,4,5 (IPWS); B0-continuation s.2-5 (IPWS); w7r3 CAP-SI contract.
- CONTROLS: C*xC: fails at D(ii) (the source boundary is not S3, W_X!=B^4). Danielewski A^2->Y_(l+1): the target is not A^2, so no end chart; fails at the Setting line (Thm E input).
  Fold cusp W=(z^3+wz,w): proper, no nonproper end; vacuous at the Setting line. Briancon: no mate, no end; vacuous there.
  3D control: no S3 face, and tori in S5 bound nothing; fails at D(ii). RK: Omega!=C^2, fails SP1 at the Setting line.
  Nine-sheet (C_..._NINE_SHEET_END_ACTION_CONTROL): g=1 and B!=0. D holds (it is the reviewed star); Prop F is not triggered.
- FIRST GAP: the level-(g-1) per-piece inequality Pi(K_j): w_j+1>2tau(K_j), for the subtree Q_j=Z_j u star(Q'_jk).
  At g=2 it needs the Euler equation of the filled C_1-lift Z_j(mu_j) with t_j>=1 torus-knot or solid children
  (B0-continuation (4.1) has t_j=0), and the chirality of K_j. See s.3.
- PLANE: the source S3 (every torus separates; b1 = number of boundary tori) and the target S3 face (cable decomposition).
- NON-CLAIMS: no R6 closure; SP1/SP3 producers, R6(b),(c) and the B!=0 branch at g>=2 remain open.

## 0. Setting (the contract; all controls fail here unless noted)

Keep R=C[P,Q] in S=C[x,y], A the integral closure, and X in Y -> Spec R of degree mu>1. Assume the literal
smooth one-prime, residue-one marked-cap contract (w7r3 s.2 = CAP-SI, with SP1 and SP3). Assume the actual end is
primitive of depth g>=1, as in Theorem E. Write K_0=T(M/d_0,N/d_0) and K_i=C_(p_i,a_i)(K_{i-1}) with J=K_g.
Put T_i=boundary tube(K_i). The target S3 face then splits as

    S3 = E(K_0) u_{T_0} C_1 u_{T_1} C_2 ... u_{T_{g-1}} C_g u_{T_g} tube(J),  C_i = tube(K_{i-1}) \ tube(K_i).

Each C_i is a cable space: Seifert, base an annulus with one cone of order p_i, fibre on T_i equal to h_{C_i}=ell_i+p_i a_i m_i.
The fibre of C_{i+1} on T_i is p_{i+1}ell_i+a_{i+1}m_i. The fibre of E(K_0) on T_0 is ell_0+beta_0 m_0.
Z -> S3 is the actual boundary cover, branched over J; N=E(K_cap); m_M=ell_K+n lambda; (S) gives h_*=A_*m_M-N_*lambda
with A_*=B_g/gamma and N_*=e/gamma.

**Lemma 0 (edge distances; exact).** On T_i the two adjacent fibres have determinant Delta_{i+1}=t_{i+1}-p_{i+1}t_i
=(j_{i+1}-j_i)/d_{i+1}>0 for i>=1, and Delta_1=t_1>0 at T_0. Proof: substitute a_{i+1}=p_{i+1}beta_i-t_{i+1} and
beta_i=p_i a_i+t_i into p_{i+1}p_i a_i-a_{i+1}; also use j_i<j_{i+1} (E1). At g=1 this is Delta=ms-beta of Bridge B (2.3).
check (2) recomputes the determinant from the (a_i,beta_i) recursion against the exponent formula: 7583 edges, 0 mismatches.
All edges are therefore coherently positive, and every cable-lift filling below is at distance >=1 from its fibre.

## 1. Theorem D (recursive star, every depth)

Cut the actual S3_source (after the retained fillings and the cap lambda) along the full preimage of T_0,...,T_{g-1}.
(i) Level g. Bridge B s.3 and s.4 hold verbatim with (m,a,B) -> (p_g,a_g,B_g). They use only the cable space C_g,
    centrality of its fibre in pi1(C_g), and the source S3. Their B=p_g a_g-c_inf, with c_inf=2g(J), equals (S)'s
    B_g=M+N-1-j_g: check (4) tests this on 2991 positive chains, using the cable genus formula. Hence there is a unique distinguished C_g-lift C_*
    (the one containing the missing orbit), with d_* <= (p_g-1)e. Every other C_g-lift is a solid-torus leaf. The
    components over E(K_{g-1}) together with their leaves are pieces Q_1..Q_t, and each has exactly one edge T_j to C_*.
(ii) Descent. Fix j. Tori in S3 separate, so the dual graph of any family of disjoint tori in S3_source is a tree.
    This is the step where C*xC and the 3D control fail. Let Z_j be the C_{g-1}-lift containing T_j. It is unique:
    two such lifts would give a cycle through C_*. Any other C_{g-1}-lift Z' in Q_j has only leaves on its inner boundary.
    The leaves are connected unbranched covers of tube(K_{g-1}), with meridian cycles of length one. So Z' u leaves is a
    connected unbranched cover of tube(K_{g-1}) u C_{g-1} = tube(K_{g-2}): a solid torus, i.e. again a leaf. Q_j is
    connected and the graph is a tree. Hence every E(K_{g-2})-lift in Q_j has exactly one edge to Z_j:
        Q_j = Z_j(leaves) u_{T_jk} (Q'_j1 u ... u Q'_jt_j),                                   (D.1)
    where Q'_jk is an E(K_{g-2})-lift with its restored leaves. Iterate down to E(K_0).
(iii) Pieces. Every node is a finite cover of C_i or of E(K_0) with regular leaf fillings. A leaf meridian maps with
    degree one to m_i and meets the lifted fibre once. So every node is Seifert. A subtree is embedded in S3 with
    one boundary torus, so it is a rational homology solid torus. A node with k boundary tori has b1=k, so its base
    is planar (b1=2g_b+k for a Seifert space with k>=1 boundary tori).
Conclusion: the clause "V has Seifert-fibred exterior" is not needed as a hypothesis. It is replaced by a rooted tree of
Seifert pieces with the actual edge maps. The companion exterior E(K_{g-1}) is never used as one Seifert piece.
For g=1, D is exactly Bridge B s.4.

## 2. Proposition F (the depth-free framing identity when B_g=0)

Assume B_g=0. Then (S) gives N_*=1 and h_*=-lambda. Bridge B s.5 uses only C_* Seifert, so it holds at depth g:
C_* is cone-free over a planar base, pi1(Q_j(h_*))=1, and D_*=sum_j delta_j=p_g(e-t+1). B0-continuation s.3 uses
only that C_* is a product, so it also holds: K_cap=K_1#...#K_t with E(K_j)=Q_j and meridian mu_j=h_* on T_j.
The following also hold at depth g:
(a) Transfer [m_{g-1}]=p_g[m_g] in H1(C_g) to C_*, then fill: sum_j f_j[M_0j]=p_g[m_M], with f_j=delta_j/rho_j.
(b) In H1(Q_j)=Z mu_j: [M_0j]=r_j mu_j, where r_j=lk(M_0j,K_j). Also [m_M]=n[lambda]=-n[h_*].
Hence n=-(1/p_g) sum_j f_j r_j and e=t-1+(1/p_g)sum_j delta_j. Write pi_*(mu_j)=a_g m+p_g ell and
pi_*(ell_j)=y_j m+x_j ell on T_j -> T_{g-1}, with delta_j=a_g x_j-p_g y_j. Solving m=alpha pi_*mu_j+beta pi_*ell_j
gives lk(m~,K_j)=r_j/rho_j=x_j/delta_j. Therefore

    n+e = t-1 + sum_j w_j,     w_j=(delta_j/p_g)(1-x_j/delta_j)=(delta_j-x_j)/p_g.            (F)

Checks. check (1) is symbolic: at g=1, with the reviewed relations (2.4), [H]=F mu and delta=nu Delta/a, the term w_j
equals (nu L-F)/a, the reviewed B0-continuation (5.3) term (difference 0). check (3) enumerates edge maps
(888 cases) and confirms w=(delta/p)(1-lk)=(delta-x)/p.

**Corollary B (reduction).** With tau additive (OS03 Prop 3.2, as used in B0-continuation (4.5)) and the reviewed
consumer n+e<=2tau(K_cap)-1, a depth-g source with B_g=0 is impossible iff

    Sigma := sum_j ( w_j + 1 - 2 tau(K_j) ) > 0.                                                (Pi)

At g=1 the reviewed values are w_j+1-2tau(K_j)=2 for a solid-torus piece and 4g_j for T(A,-C). So (Pi) holds and B0 is
the g=1 instance. The quantities w_j, tau(K_j) depend only on the level-(g-1) subtree Q_j and its marked slope mu_j.
This is the inductive consumer: a statement about marked subtrees with one fewer cable level.

## 3. Checkpoint g=2 (the inductive step)

Here Q_j=Z_j(leaves) u star(Q'_jk). Z_j is a cover of the cable space C_1 of K_0=T(r,s) with regular leaf fillings.
Each Q'_jk is a one-boundary Seifert cover of E(T(r,s)) with leaves. These are exactly the depth-1 pieces of B0-continuation s.2.
The slope mu_j maps with degree one to the C_2-fibre. By Lemma 0 its distance from the Z_j-fibre on T_j is
a_j=nu_j Delta_2/delta_j>=1. So Z_j(mu_j) is Seifert over a planar base with t_j boundaries. It has a cone of order a_j
(if a_j>1) and cones dividing p_1, and it embeds in Q_j(mu_j)=S3 with the Q'_jk as complementary pieces.
- t_j>=1. Z_j covers C_1, so it has outer boundary tori over T_0. The only pieces over the other side of T_0 are
  E(K_0)-lifts. By (D.1) each is a child Q'_jk.
- Satellite form. In Q_j(mu_j)=S3 each child Q'_jk has one boundary torus. It is either a solid torus or (Alexander) the
  exterior of the core of its complementary solid torus. In the second case it is a planar-base Seifert knot exterior,
  hence a torus-knot exterior. That step needs the Seifert-classification-of-S3 QC receipt still pending in FA/08 s.4(ii).
  So K_j is a satellite. Its companions are torus knots (one per non-solid child), and its pattern space is Z_j(mu_j)
  with the solid children restored. The chirality of those torus knots is not yet fixed: the depth-1 sign argument
  (B0-continuation (4.4)) used the filling mu_j of Q_j itself, while here the child is filled from Z_j's side.
What remains for (Pi) at g=2 is the FIRST GAP: the Euler equation of Z_j with t_j>=1 outer boundaries, replacing
B0-continuation (4.1), which has one boundary. The transfer (2.1) must now be taken over the C_1-lift, with each child's
rational longitude (2.2) inserted for its boundary term. After that come the classification of Z_j(mu_j) in S3
(composing space, cable space or torus-knot type) and the chirality of K_j. Lemma 0 gives positive target edge signs.
Coherent signs are necessary for tau(K_j)=-g(K_j) (Hom's cable formula; cited from memory, not QC).
They are not yet shown for the lifted pieces.

## 4. B!=0 (recorded, unchecked)
The same transfer with [M_0j]=s_j[h_*] in H1(Q_j;Q) (h_* not the rational longitude) gives n=N_*S/(A_*S-p_g), with
S=sum_j f_j s_j. The zero-edge alternative is h_*=0 in H1(Q_j;Q). This is the depth-free form of (2.5). It has not
been checked against (2.5). It excludes nothing at g>=2.

## 5. Next step
Prove (Pi) at g=2: derive the Euler equation for Z_j(mu_j) with t_j children from (D.1) and Lemma 0. Then show each
term w_j+1-2tau(K_j)>0 by the same three-case analysis, now over a planar base with t_j extra boundaries.
Falsifier first: search small covers of E(C_(2,a_1)(T(2,3))) with t_j=1 for a subtree with Q_j(mu_j)=S3 and w_j+1<=2tau.
