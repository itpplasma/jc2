You are doing one exact source-geometry job. Work only from the frozen facts below. Do not import mutable repository evidence or claim actual source realization from a curve ledger. Return a concise derivation, at most 150 lines.

TASK
For two distinct actual finite-normalizer primes B_0,B_1 over Gamma_3 and the actual marked exceptional divisors M_0,M_1, determine the constraints on their intersection matrix forced by the original-source completion and SNC boundary tree. Do not assign arbitrary self-intersections to an abstract graph. Decide whether these constraints exclude the surviving split incidence (C_{B_0} meets M_0, C_{B_1} meets M_1, with neither B meeting both). If insufficient, identify exactly which blowup/proximity and intersection data are missing and what source-valid matrix would need to be computed.

FROZEN PROVENANCE
Base commit 570518ba1380042ca20d526f0702443abc0bb823. Exact working-tree input hashes are in source-pins.json in the assigned package output; all 12 were checked against SHA-256 and matched before this prompt. The relevant pinned results are the actual source-divisor order result, source-boundary RH result, all-root incidence result, m9-source-incidence result/review, and m9-split-prime profile/review.

EXACT SOURCE INTERFACE / TREE CONTROLS
The smooth source completion is obtained from P^2 by a finite sequence of point blowups supported on its original line at infinity L. Its full reduced boundary consists of the strict transform L' and all exceptional curves; the graph begins as one vertex and remains a tree (smooth-point blowup adds a leaf; crossing blowup subdivides the edge). The common chart has E=(t=0), with h(s)=s(s-1),
P=t^{-2}h(s)^2+O(t^{-1}), Q=lambda*t^{-3}h(s)^3+O(t^{-2}), lambda != 0.
Thus ord_E(P,Q)=(-2,-3), so E maps to target infinity and is not a finite-normalizer prime. M_0,M_1 are the actual first exceptional divisors from blowing up the two distinct smooth points (t,s)=(0,0),(0,1) on E. They are disjoint, each initially meets E once; later point blowups cannot make them intersect. In the boundary tree E is their only possible common neighbor. Hence a single C_B cannot meet both M_0,M_1. No across-prime prohibition is known.

Each actual B over an affine target point has ord_B(P),ord_B(Q)>=0. The original line L has a pole for every nonconstant polynomial coordinate, so its strict transform cannot be B; any B is an exceptional component. Each M_i is also exceptional. All curves in the completion are strict transforms of the original line or exceptional divisors under the actual blowup sequence. Keep the blowup sequence/proximity data symbolic if not pinned.

PINNED m=9 PROFILE CONTROL
H|Gamma_3 and (H+kappa)|Gamma_3 have root multiplicities (2,1,1) and (1,1,1,1), kappa !=0. The reviewed equation-level split control uses two distinct degree-three maps q_j:P^1->P^1. It places one marked simple-root incidence on M_0 at B_0 and one on M_1 at B_1, with no B meeting both. At either marked point (e,m,k,rho,beta,S,T,I)=(3,1,0,2,0,3,0,1). Other roots retain the pinned full residual profile; the ledger is not claimed actual. The one-prime paired profile is source-tree excluded; the split profile is not.

KNOWN REVIEWED SOURCE IDENTITIES
For each actual B, its normalization is P^1, q_B extends with degree delta_B, and at every selected root b over alpha:
S_{i,B,b}=sum_D c_{i,D} I_b(C_B,D)=e_b*m_i(alpha), retaining all actual zero-divisor components.
The full Jacobian gives e_b(m_i-k_i)=rho_b+1-beta_b, with rho the sum of intersections with all other boundary components weighted by their actual Jacobian vanishing orders. RH gives sum_b(e_b-1)=2delta_B-2. For the simple marked profile this forces e=3,beta=T=0 and spends 2 RH units. There is no supplied full blowup/proximity sequence or all-prime degree/incidence table.

DERIVATION REQUIREMENTS
1. Derive actual self-intersection formulas from the point-blowup basis/proximity matrix, including why exceptional strict transforms satisfy C^2=-1-r_C (r_C = later blowup centers lying on the evolving strict transform, counted with multiplicity), while the original line has its own formula. Explain which exact values are not known.
2. Give the conditional 4x4 intersection matrix on ordered (B_0,B_1,M_0,M_1) for the split incidence, retaining possible B_0.B_1 and the graph-forced zeros/ones. Distinguish graph adjacency (SNC intersection 1) from possible self-intersection values; account for later blowups.
3. State universal form constraints genuinely forced by the actual completion (Hodge index / blowup-basis inertia or unimodularity, if applicable), without asserting a false condition for a principal submatrix. Test whether those constraints contradict the split incidence. If not, show why negative exceptional self-intersections make the split block compatible and name the missing data needed for a stronger obstruction.
4. Preserve actual B primes, residue degrees, signed a_B, M divisors, exceptional terms: do not infer primes from degree divisibility, do not realize the split ledger, and do not repeat the already excluded same-prime pairing.

Required output sections:
STATUS: proved conditional constraint | blocked with exact missing data
DERIVATION:
SPLIT-MATRIX:
OBSTRUCTION TEST:
FIRST GAP:
