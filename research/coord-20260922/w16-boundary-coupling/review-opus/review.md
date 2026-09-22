# Independent review: same-source dictionary (DT, DW, LOC, MU, CUSP, S1, CAL)

- Target: `../dictionary.md`, `../check_dictionary.sage`, `../run.log`; base 4abaefc6 (inputs unchanged since aeebf746).
- Reviewer: fresh Opus, not the author; no subagents.
- DT, DW: INDEPENDENT-PASS-WITH-SCOPE.
- LOC, MU: INDEPENDENT-PASS-WITH-SCOPE (NOVELTY-UNRESOLVED).
- CUSP, S1, CAL, 7.4 infinite class: CONDITIONAL on a Lin-Zaidenberg quote-check; every other step checks.
- First bad bridge: none. Imprecise only: "x generic linear" (W16 Thm 1 gives some linear coordinates) and "the" oversized cluster (unique only at eta=q).
- DW scope: selected prime M with V=C^2 u M smooth, M reduced A1 (admission boundary).
- Oracle: `oracle.sage`/`oracle.log` (GF(10007) function-field places); 6 controls x 2 fibres and the DW chart OK; Briancon not rerun.
- Gate: DT/DW alone are bookkeeping; the non-derivable constraints are in Section 4.
- JC2: OPEN. The coupling excludes nothing beyond HEIT90's gcd>=16 except the LZ-conditional 7.4 class.

## 1. DT, reconstructed
(a) Because P is monic in y, y is finite over finite x, and deg x|Cbar_T=deg_y P. (b) On C_T, dQ=-kappa*omega,
with omega regular and nowhere zero. ord dQ is -j-1 (pole) or m-1>=0, never -1, so A!=0. The sums are
deg Q|Cbar_T=mu (generic c misses the finite boundary values) and deg K. (c) If A>0, then P and Q are finite,
so O(X), which is integral over C[P,Q], is finite at gamma; gamma is centred on X\C^2=Z. Conversely, for
generic T, L_T avoids the finite bad set of S_F (Sing S_F, pi(Sing X), images of special points of Z, and
meetings of the closure of F^{-1}(S_F) with Z). At a general point of Z_i the germ is (s,w)->(s,w^{m_i}),
and L_T is transversal to Gamma_j. So Cbar_T is transversal to Z_i, Q-Q(p) has order m_i, and
ord x=v_{Z_i}(x). Also q_i>=1, since gamma is at infinity. P is nonconstant on Z_i because
CHAU07-LINECOMP excludes the lines P=c. N_i=f_i*delta^P_j is the fibre count of
Z_i->Gtilde_j->Gamma_j. (d) is an elementary Puiseux identity and is not load-bearing. DT needs only P
monic in y.

## 2. DW, reconstructed from reviewed inputs only
The inputs are the admission (IPWS, eqs. (1),(7),(10),(16): Pi(c,0) finite onto D of degree f) and
degree coverage (IPWS, Theorems 1-2, eqs. (1)-(11)). e and f are by definition the DVR ramification and
residue degree at M, so e=m_{i0} and f=deg h_{i0}. lambda is a local isomorphism at M_0 (rho is etale
there) and u is a local equation of M. Since x=u^{-q}, q=-v_M(x)=r_gamma. A(c,0)=P|M gives
deg_c A(c,0)=f*delta^P=N_M. An M-place has uniformizer u and z=u^n c(u) with c(0)!=0, so ord z=n>-eta
and it lies in the zero cluster. (11) re-derivation: exactly d-s_0 roots have order -eta (the steepest
top slope), the others exceed -eta, and prod z_k=+-(alpha_0-T) has order 0. Hence N_M(n+eta)<=eta*d,
with equality iff s_0=N_M, which matches the reviewed clause (boundary degree=ma iff equality in (10)).
The ratio row survives CHAU04-T1's properness caveat since gcd(a,b)=1. Every polar place lies in *an*
oversized weight-eta cluster, by ST (10): (q+eta)s>eta*d. The retained-line and (15) rows are
interpretations, not theorems. Normalizer points of Z_{i0} where X is singular lie outside DW.

## 3. LOC, MU, CUSP, S1, CAL
ST with q=1, L=0, eta=1 has f=P_d(1,Z), b=r, m=d, v=r=1, so its (10) is exactly (PP):
A>=r(g/rho_t-2). A polar place therefore needs 2rho_t>g, which gives the unique l_0. y/x is constant on
each Z_i (finitely many values, all bounded by monicity). Summing r over direction t gives s_t=a*rho_t.
MU: sum j <= (2-g/rho_0)*a(rho_0-X). The Q-side has the same H and the same X (N_i^Q=f_i m''_i b).
CUSP, given LZ: the weighted retraction gives transitive local monodromy, normality gives one point of
local degree mu, disjointness gives s=1, and (B) gives a contradiction. S1: RH gives mu<=N_1(m_1-1)+2-n,
and (B) gives mu>=1+m_1. With N_1=2, mu<2m_1, so pi|Z_1 is injective (this also covers f_1=2) and a
homeomorphism onto S_F. CAL arithmetic: mu<=4(3-X)/3, so X>=1 forces mu<=2<3. The 7.5 window (g=16,
a=2, rho=(15,1): m_1>=14, 16<=mu<=26) is consistent. All of these are CONDITIONAL on LZ, which is
statement-level only.

## 4. Gate: constraints not derivable from the other side
- Bookkeeping: DT and DW produce no constraint of their own. Each row is an identification (e=m,
  f=deg h, q=-v(x), N_M=deg_c A(c,0)) or a count ((11) is the product of the Puiseux roots; A=e is F3).
- Chart / polynomial-source only: (PP) and LOC's direction localization of polar places, the per-direction
  partition sum f m'' q=rho_t of H, the upper bound MU, and W16 (14)/(15) (unused). The boundary
  data (m_i, f_i, delta, d_x, s, S_F) carry no source degree or direction except the ratio a:b, and (B)
  bounds mu only from below.
- Boundary only: (B) with chi(C^2)=1, Theorem A (Z_i=A1, disjoint), the local excess d_x-m_i, pi_1/LZ, and
  special-fibre drop sites. Witnesses: C2 meets every generic-fibre constraint (MU with equality) but has
  no finite normalizer; the punctured-plane pairs satisfy DT but break the constant in (B).
- Force of the coupling: only CAL (gcd 4, already excluded) and the boundary-hypothesized 7.4 class.
  At gcd>=16 the combined system is feasible (7.5).

## 5. Oracle (a different code path from the author's MacLane valuations over Q(T))
Places at infinity of P=T0 are computed with Sage global function fields over GF(10007) (all place
degrees, two random T0 per control), with differential valuations, `L.genus()` and a Groebner mu count.
The oracle checks DT(a), the RH sum, the J-corrected identity A+ord J=-j or m, full (PP), A!=0, LOC(i) and
MU on C1, C1swap, two new Keller automorphisms (d=8, d=6) and C2 (MU equality 3=3). It also checks that
(8,12) violates MU. For DW it builds the (8,12) W16 chart x=1/u, y=u^3c-u^2 over QQ. It confirms A,B in
QQ[c,u] with A(c,0)=c^2 and B(c,0)=-c^3, e_M=ord_u(B^2-A^3)=2, v_M(J)=0 and ord_u J_(c,u)=1, and matches
N_M=2, r=q=1 and A=e_M-v_M(J)=m against the fibre places. The normalizer side of DT(c) is therefore read
from the surface. My first run missed a non-split M-pair: Sage's `places_infinite()` defaults to degree
1. The sum(f r)=d check caught this, and the bug is fixed. Briancon (d=10) was not rerun because of the
time budget; it is not decisive. No Keller pair with a missing curve exists to test, so for constant kappa
DT(c) rests on the reconstruction in Section 1.
