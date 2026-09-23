# R7 reducible Stein trace: clause table and first obstruction (w9r1, checkpoint 1)

- CLAIM (checkpoint only, no exclusion claimed): for D=C_1 u ... u C_k (k>=2, coprime types (r_i,s_i), one place each, Y smooth, M_j=A1, f_j=1),
  CAP_hM rows 0-6, 7b, 7d and S1 s.1 (pair-level B4), s.3 (Stein core, K_Y) hold per component. Rows 7a, 7c need a per-component replacement, proved here when the C_i are separated at infinity.
  Row 8c (o=1: the fibre h is central) is FALSE as stated for separated D: the complement of L_inf(D) has a JSJ torus, so it has trivial centre. T_hM s.1-2 and S1 (0.1), (2.2)-(2.4) (one global Seifert fibration of the source S3) fail with it.
- STATUS: OPEN (the reducible Stein trace is not proved). Table s.1: AUTHOR reading. Linking data s.2: EXACT-COMPUTATION-SCOPED (exact resultant degree, cross-checked by a numerical Gauss linking integral; run.txt ALL PASS).
- BASE: 140b10f5 (dirty tree; no tracked file read beyond the task list). Writes only this directory.
- DEPENDS-ON: CAP_hM table (R/w7r3-r2-r3-multiprime-cap-adapter s.1), T_hM (R/w7r3-r3-multiprime-stein-trace s.0-2), S1 s.0-4, C/126 (disjointness of all M_j), Oka-Sakamoto (QC, registry l.139), registry l.136/139/248/249.
- CONTROLS (failing line): Briancon: no mate, row 0. Henon: mu=1, D empty, row 0 vacuous. Two parallel lines (Chau): r_i=1, outside the cell at row 2d; no claim, so we agree.
  Punctured plane C*xC: boundary S1xS2, fails row 4 / S1 Lemma 1.1 (no B4, and s.2(iv) "every torus compressible" is false in S1xS2). Fold cusp (z^3+wz,w) on C2 minus the parabola: X != A2, fails row 4.
  Danielewski A2 -> Y_(l+1): target not A2, so L_inf is no plane-curve link; fails s.2(i) (the Bezout linking lk=s_1 s_2 and the Hopf splitting V_1 u V_2).
  RK factory (ideas.md s.3): source not A2, fails row 4 / Lemma 1.1. C3 control: fails row 2a (Hodge index on a surface) and row 4 (no 4-dim trace).
- PLANE / BUDGET: S3=dW_X (chi(A2)=1) enters at row 4 / S1 Lemma 1.1, and in s.2(iv) (lifted JSJ tori must compress in S3). Budget (F)/(B) enters only at row 8c (o=1); row 8c is the clause with no reducible version.
- FIRST GAP: a reducible replacement of row 8c. That is fibre degree one on the missing tori of each component, i.e. e_j | k_j and the slope lambda_j=a_j m_j-h_{i(j)}. Then a global source datum,
  lk_{dW_Y}(dM_1,dM_2), equivalently the gluing of the source Seifert pieces along the lifts of the target JSJ torus (s.2 (v)). Without it the handle matrix Q and the knot types K_cap,j are undetermined.
- NOTE: the RED-mu6 (10,15) member is NOT in this sector (gcd(10,15)=5, so the link at infinity is an iterated cable, not a torus knot). It needs the R6 cable-end tube (s.3), not the coprime version.

## 1. Clause table (CAP_hM rows; T_hM / S1 steps). I = independent of irreducibility; R = needs replacement; F = false for reducible D

| clause | verdict | reason |
|---|---|---|
| row 0 hypotheses | R (restated) | each M_j lies over C_{i(j)}; f_j=1 means M_j -> C_{i(j)}^nu is an isomorphism |
| row 1 normalization T, pi_bar^-1(A2)=Y | I | uses Y smooth only |
| row 2a supp pi_bar^*L_inf connected | I | nef+big pullback of L_inf; D plays no role |
| row 2b/2c Mbar_j one edge, pairwise disjoint | I | C/126 tree argument uses only X=A2 (SNC tree boundary). It gives M_1 n M_2 = empty although C_1 n C_2 != empty (s_1 s_2 affine points) |
| row 2d Mbar_j=P1, pole orders (r_i,s_i) | I per component | use target linear coordinates adapted to the point p_i of C_i at infinity (a linear change keeps Keller) |
| row 3 separation of retained ends | I | finite union of all Mbar_j |
| row 4 full boundary = S3 | I | X=A2 |
| row 5 div omega = sum (e_j-1)M_j | I | Keller on X; only the M_j carry ramification |
| row 6 k_j=e_j b_j+r_i+s_i-1 | I per corner | adjunction on Mbar_j uses only Mbar_j.B=E1^(j), Mbar_i.Mbar_j=0 |
| row 7a ONE target isotopy, SAME (u,eta) tube, SAME A0 | R | corners over C_1, C_2 map into different tubes with different A0. Separated: the tubes lie over disjoint neighbourhoods of p_1 != p_2 in L_inf, so the product of two local Lemma-A isotopies works (proved). Shared p: the tubes are nested, so this is F as stated; R6-type (s.3) |
| row 7b collar flow fixing corners | I | local, corners distinct |
| row 7c mu=d+sum e_j | R (proved) | per component: mu=d_i+sum_{i(j)=i} e_j, since the cover over the tube of C_i has degree mu |
| row 7d hM disjoint caps | I | |
| row 7e e_j | k_j, a_j=(r_i+s_i-1)/e_j | R, conditional on 8c | the lift of h closes on the missing torus only if the fibre degree is 1 (u-loop -> l_C+k m, w-loop -> e m) |
| row 8a (F) with e=sum e_j | F as stated | the Euler identity gets contributions from both components and from C_1 n C_2; o_1 need not divide the C_2 terms |
| row 8c z central, o=1 | **F (first genuine failure)** | pi_1(S3 \ L_inf) has trivial centre (s.2 (iii)). h_1 is central only in the cable-space piece pi_1(V_1\K_1), whose monodromy need not be transitive |
| S1 L.1.1 pair-level W_X=B4 | I | X=A2; the boundary divisor is irrelevant |
| S1 s.1 handles: W_Y = B4 u hM 2-handles | I | one handle per Delta_j; the cores are disjoint normal disks |
| S1 s.3 Stein core, K_Y=sum(e_j-1)M_j, <M_i,Sigma_j>=delta_ij | I | f_0=abs(P)^2+abs(Q)^2 is proper; Seifert surfaces pushed into B4 miss the other cores |
| S1 (0.1), s.2 (2.1)-(2.4); T_hM s.1 (4.2'), s.2 (4.4'),(4.5'),(H.3) | F | they use ONE Seifert fibration of the filled source S3 extending the target torus-knot fibration. For separated D the target link complement is a graph manifold (s.2) |
| S1 s.4 / T_hM s.3 trace or adjunction inequality | I (see s.2 (vi)) | the per-component tau bound survives in a multi-handle trace; its INPUTS (n_j, K_cap,j) are not available |

## 2. Smallest sector: k=2, separated at infinity, one missing prime M_i over each C_i

(i) Target link. After a linear change, p_1=[0:1:0] and p_2=[1:0:0]. C_1=(p_1(t),q_1(t)) with deg (r_1,s_1), and C_2=(q_2(u),p_2(u)) with deg (s_2,r_2).
S3_R = V_1 u_T V_2, where V_1={abs(x)<=abs(y)} is a tube about U_y={x=0} and V_2 is a tube about U_x={y=0}. U_x u U_y is the positive Hopf link. K_i = C_i n S3_R is a torus curve deep in V_i:
    lk(K_1,U_y)=r_1, lk(K_1,U_x)=s_1;  lk(K_2,U_x)=r_2, lk(K_2,U_y)=s_2;  lk(K_1,K_2)=s_1 s_2 = #(C_1 n C_2 in A2).
The last equality is Bezout with I_inf=0, and also s_1*s_2*lk(U_y,U_x). Check (check_link_data.py, run.txt): deg_t Res_u = s_1 s_2 exactly and squarefree, and the Gauss linking
integral of the actual knots on S3_R (SO(4) rotation, stereographic projection, sign calibrated on the Hopf link) gives the same four numbers.
Types tested: (2,3|2,3), (2,3|2,5), (3,4|2,3), (2,5|3,5). ALL PASS.

(ii) Keller corner data per handle (rows 5-7, per component; the conditional part is marked). div omega = (e_1-1)M_1+(e_2-1)M_2, so c_j=<c1(T_Y),Sigma_j>=1-e_j.
Corner: Q=u^{-s_i}, P=u^{-r_i}(A0_i(u)+u^{k_j}w^{e_j}), k_j=e_j b_j+r_i+s_i-1, with b_j=-Mbar_j^2. IF the fibre degree on the missing torus is 1 (row 8c), then
    lambda_j = a_j m_j - h_{i(j)},   a_j=(r_i+s_i-1)/e_j in Z_{>0},
and the cap core is a fibre of multiplicity a_j of the SOURCE piece over V_{i(j)}. The number a_j is local. The framing n_j = Q_jj and the off-diagonal Q_12 are NOT local (see (v)).

(iii) Row 8c fails. On T take the basis l_y (core class of V_1) and l_x (core class of V_2). The fibre of the cable space V_1\K_1 is h_1 = s_1 l_y + r_1 l_x, and that of V_2\K_2 is
h_2 = r_2 l_y + s_2 l_x. Then h_1.h_2 = +-Delta with Delta = s_1 s_2 - r_1 r_2 >= 5. Each K_i winds s_i>=3 times in V_i, so T is incompressible on both sides.
Thus S3\L_inf = (cable space) u_T (cable space) with non-matching fibres, a graph manifold with one JSJ torus. pi_1 is an amalgam over Z^2 of two groups with centres <h_1>, <h_2>, and <h_1> n <h_2> = 1 in Z^2,
so the centre is trivial. rho(h_1) is central only in rho(pi_1(V_1\K_1)), which acts transitively only on each component of pi^-1(V_1\K_1). The proof of o=1 in row 8c uses
transitivity plus the global identity (F). Both steps fail: the orbit lengths o_c are per component, and (F) for D=C_1 u C_2 has C_2- and C_1nC_2-terms that o_1 need not divide.
(Distinct fibre slopes are also why no single Seifert fibration of the source S3 exists, and why S1 (0.1) and T_hM (4.2'), (4.4') are unavailable.)

(iv) What the plane still gives. The source S3=dW_X (row 4, chi(A2)=1) is cut by the lifted tori T~_c (components of pi^-1(T), sum deg = mu) into filled Seifert pieces over V_1 and V_2.
On each T~_c the adjacent fibre slopes meet in a nonzero multiple of Delta. S3 contains no incompressible torus, and each T~_c separates. So the piece tree has leaves that are solid tori
(base a disk with <=1 cone point among: lifted cores of U_y or U_x with orders dividing s_i or r_i, and caps of order a_j; retained fillings are regular) or torus-knot exteriors.
This is the natural replacement of the "one Seifert fibration of S3" clause. It is stated, not yet exploited.

(v) The missing global datum, in two equivalent Keller-free forms (AUTHOR derivation).
(a) H_2(V)=Z<B_k> + Z<Mbar_j> is unimodular (V\E_full=C2), and H_2(W_Y)=B-perp. So
    (Q^-1)_{ij} = Mbar_i.Mbar_j - (G_B^-1)_{E1^(i),E1^(j)} = -b_i delta_ij - (G_B^-1)_{E1^(i),E1^(j)},
where G_B is the Gram matrix of B and E1^(j) is the component that Mbar_j meets. -(G_B^-1)_{ab} is the linking of fibre circles in dN_B (splice formula along the B-tree path from p_1 side to p_2 side).
(b) pi^*C_i = e_i M_i + R_i is principal, so [R_i] = -e_i[M_i] in H^2(W_Y). The rational pairing is F_a.F_b = #(F_a n F_b) - lk_{dW_Y}(dF_a,dF_b), which gives
    (Q^-1)_{12} = -lk(dM_1,dM_2) = -(1/e_2)(s_1 s_2 - lk(dM_1,dR_2)),   (Q^-1)_{11} = -(1/e_1)(#(M_1 n R_1) - lk(dM_1,dR_1)).
Transfer along pi alone only reproduces lk(dM_1, e_2 dM_2 + dR_2) = s_1 s_2 (tautological with (i)). So Q is fixed by the gluing of the source pieces across T~_c (iv),
which no current clause supplies. This is the first gap.

(vi) The adjunction / trace step with several handles. Each Sigma_j is a Seifert surface of K_cap,j pushed into B4 and capped by its own core, so it misses the other cores (the
"classes meet other cores" worry disappears after the push-in). For W_Y = B4 u h_1 u h_2 with n_1 != 0, the intermediate S3_{n_1}(K_cap,1) is a QHS. The spin^c restriction is then unique,
the Stein cobordism map factors, and nonvanishing passes to the trace of K_cap,1. The MPV bound n_j + abs(1-e_j) <= 2 tau(K_cap,j) should then hold for each j, in either order.
Caveat (QC needed): S1 quotes MPV Thm 3.1 for a Stein structure ON the trace. The factorized use needs the map-level statement. Plain adjunction needs only the 4-genus of K_cap,j.
Either way the inputs n_j, K_cap,j are those of (v). K_cap,j is a fibre of a leaf or inner piece of (iv), hence an iterated torus knot, and tau is computable once (v) is known.

## 3. Shared infinity (p_1=p_2=p) versus the R6 cable end

* Same coprime type (r,s), distinct kappa (leading Puiseux coefficient). K_1, K_2 are parallel (r,s) curves on nested tori, so L is a torus link with lk=rs. S3\L is Seifert and h is central,
  so row 8c's centrality and (4.2') survive. Only 7a (two cores in one tube) and 8a ((F) with C_1nC_2 terms) change. This is the R_k sector (registry l.139), already reduced to one ramified component.
* Same type, same kappa, contact beyond the characteristic pair. K_2 is a winding-one satellite of K_1 in its tube: a (1,c) pushoff with c = lk = s^2 - I_inf(C_1,C_2) < rs.
  In the tube the fibre slope is c, outside it is rs, so there is a JSJ torus and 8c fails exactly as in s.2(iii). Row 7a now needs a two-level tube (companion T(r,s), inner tube where the strands split).
  That is the R6 cable-end situation. research/connector-20260923/recursive-end-descent/ gives one uniform end-tube isotopy preserving Q and eta along ONE branch's gcd chain (AP).
  The two-strand version is not there. So shared infinity reduces to R6 only at row 7a; the 8c/Seifert gap is the same as for separated D.
* Different slopes r_1/s_1 != r_2/s_2 at the same p: two cables of U_p with different slopes on nested tori. This is again a JSJ torus, the same as s.2(iii).

## 4. Checkpoint verdict and next step

The irreducible-to-reducible transfer of CAP_hM is clean through row 7d. The first genuinely new clause is row 8c. Its irreducible proof uses that the torus-knot fibre is central, and for every reducible D
whose link at infinity has a JSJ torus (separated components, different slopes, or same kappa with contact) that centre is trivial. Consequently the source S3 carries a graph structure (s.2 iv),
not one Seifert fibration, and the handle matrix needs the global datum (v). Next decisive test: in the transverse separated subsector, Oka-Sakamoto plus registry l.139 force one of e_1, e_2
to be the only ramified component. If rho(pi_1(C2\C_2)) is trivial, then rho(h_1) IS central in H and o_1=1 can be re-proved from the reducible Euler identity. Compute (F_red) there first.
Non-claims: no exclusion, no review, no graph change. JC2 remains OPEN.
