# R6(b): the Stein trace cannot supply the B!=0 edge constraint (Y-side cap realization)

- CLAIM: For every e>=1 there is a smooth affine surface Y_(e+2) = A2 ⊔ M, M ≅ A1, with div(dx^dy) = (e-1)M,
  simply connected, H2 = Z, Stein core W_Y = B4 ∪ (2-handle on the unknot, framing n = -(e+1)), <c1,Sigma> = 1-e.
  It meets the SI trace bound n+e <= 2tau(K_cap)-1 with equality. At e=2 its cap package (unknot, n=-3, c1=-1) is
  the cap package of the nine-sheet control. So no Stein-trace or Seifert-S3 argument whose source input is
  (W_X=B4, K_cap, n, c1 = 1-e, affine algebraic Y ⊃ A2) can exclude B!=0. The input that is still missing
  couples the degree-mu map to Y (budget (B) and the finite branch data). This is not a property of Y or of the end.
- STATUS: Y-side realization AUTHOR-PROOF (s.1). Its numbers are EXACT-COMPUTATION-SCOPED (chain_tip.py, with an
  independent adjunction/cofactor/ampleness oracle in chain_tip_oracle.py). REFUTED as a closing mechanism: "Stein
  trace with special-infinity corner data" alone. Nothing is excluded. R6(b) stays OPEN.
- BASE: ecc349be (main; untracked w11r2 dirs not read). Writes only this directory.
- CELL: FA/08 s.4 R6(b), the B!=0 edge relation n = e*S_edge/(B*S_edge - m e); smallest: I=1 (4,6).
- MECHANISM: S1/T_hM Stein trace (B4 + one 2-handle, Keller Chern c = 1-e, trace/adjunction bound) at special infinity.
- DEPENDS-ON: C_20260922_SI_CHART_TRACE_IDENTITY, SI_BRIDGE_B_PERIPHERAL_REDUCTION, SI_B0_COMPANION_EXCLUSION,
  SI_NONZERO_B_ZERO_EDGE_EXCLUSION, SI_NINE_SHEET_END_ACTION_CONTROL (all IPWS); CAP-SI audit w7r3 (IPWS, rows M8/M10);
  ledger w8r2-r6b-edge-source-ledger (AP/ECS). Standard: Nakai-Moishezon; Castelnuovo blowup formulas.
- CONTROLS: nine-sheet: passes s.1-s.2 entirely, and fails only at (B) (ledger D3, E_actual=0 != 6). C*xC: fails at
  s.1 line "V\D = A2" (chi = 0, and W_X is not B4). Danielewski A2 -> Y_(l+1) (review-luna: étale, omitted point, non-Galois):
  its target is not A2. It fails at s.2 "Missing input" (a finite map to A2), and the target sphere and trace
  of s.0 are absent. Fold cusp W=(z^3+wz,w): e=2 local model only,
  no completion V, fails s.1 "tip of an A2 completion". Briancon: no mate, so no Y (row 0). 3D control
  (docs/control-normalization.md): a threefold, fails s.1 at "boundary is a tree of P1s / S3 plumbing".
  RK maps: source is not A2 (Omega != C2), fails s.1 at "V\D = A2".
- FIRST GAP: an original-source inequality that couples the end action with the finite singularity budget
  E = mu-1-e <= (e-1) sum(n_beta-1) (ledger D3-D4). No cap/trace statement can supply it (s.2). For (4,6),
  cover-side (K_cap, n, S_edge) per action class has not been computed (s.3).

## 0. What the S1 argument consumes

S1/P2/T_hM exclude the coprime cell with three kinds of input. (i) Cover side: the exterior of T(r,s) is Seifert.
Filling gives a Seifert S3, so there are at most two exceptional fibres and |H1| = Pi|E_fill| = 1.
(ii) Cap side: W_Y = B4 ∪ 2-handles, <c1,Sigma_j> = 1-e_j, and the trace/adjunction bound.
(iii) The slope integrality lambda_j = a_j m_j - h with a_j = (L0-1)/e_j in Z (FA/08 s.3, (H.1)).
By the CAP-SI audit table, (iii) is row M10. It rests on row M8 ("monodromy trivial", e|k, i.e. SP4'),
and SP4' is where budget (B)/(1.2) enters (audit, PLANE INPUT line). At special infinity M8 FAILS (audit row M8,
IPWS). It is replaced by N_* = e/gcd(e,B), A_* = B/gcd(e,B). So the coprime contradiction takes its original-source
content from (iii). At special infinity only (i) and (ii) survive. (i) is the BB/B0/zero-edge chain, whose
end-only content the nine-sheet control realizes with equality n+e = -1 = 2tau(unknot)-1. The task mechanism
therefore rests on (ii). The question is whether (ii), strengthened by everything the original Y knows, can
exclude a cap package that (i) permits. Section 1 shows it cannot.

## 1. Y-side realization (AUTHOR-PROOF; numbers ECS)

Let L ⊂ P2 be the line at infinity, A2 = P2\L with form omega = dx^dy, and div(omega) = -3L on P2. Fix p1 ∈ L and a smooth
germ gamma at p1, transverse to L, with contact exactly 2 with its tangent line. Blow up successively the j
infinitely near points p1, p2, ..., pj of gamma. Each p_(i+1) lies on E_i and not on E_(i-1) (free points).
Let V_j be the result and D = L' ∪ E1 ∪ ... ∪ Ej.
(a) D is an SNC chain [0, -2^(j-1), -1], and V_j \ D = A2, since every centre lies over L.
(b) Canonical orders. Blowing up a free point on a component of order k gives order k+1, so ord(omega) is
    (-3, -2, ..., j-3) along the chain. Oracle: the unique boundary-supported K solving K.C = -2-C^2 for every
    boundary curve C gives the same vector (log). Put M-bar = E_j, a tip meeting B = D - E_j once and
    transversally. Then ord_(Ej) omega = j-3 =: e-1.
(c) Y_j := V_j \ B = A2 ⊔ (E_j minus a point) is smooth, with M ≅ A1 and div(omega) = (e-1)M on Y_j.
(d) Y_j is affine for j >= 3. Take Z = sum z_i B_i with z = (T_(j-1), ..., T_2, T_1), where T_k are the
    triangular numbers. The log checks Z.B_i > 0 for every i and Z^2 > 0.
    Next let C ⊄ B be an irreducible curve. If C = E_j, it meets E_(j-1) ⊂ B. Otherwise C is the proper
    transform of a plane curve Gamma. To miss L', Gamma must have multiplicity deg(Gamma) at p1, so Gamma is a
    union of lines through p1. Such a line misses E_1 only if it has the direction p2. It then misses E_2 only
    if it has contact >= 3 with gamma, which is excluded. So Z.C > 0 for j >= 3. By Nakai-Moishezon Z is ample,
    and Y_j = V_j \ supp Z is affine.
(e) Topology. The boundary D is a linear plumbing whose boundary is S3 (the source sphere of CAP row A4). The tip
    circle over E_j bounds the handle core. It is the core of a genus-one Heegaard solid torus, hence the unknot. The
    handle framing is the self-intersection of the dual class Sigma (Sigma.B_i = 0, Sigma.M-bar = 1):
    n = (Q^-1)_(MM) = det Q_B / det Q = -(j-1) = -(e+1). Oracle: cofactor and LU solve agree (logs).
    Also <c1,Sigma> = -K.Sigma = -(e-1) = 1-e, which is the SI 02-result c1 value.
Hence (e = j-2 >= 1): K_cap = unknot, n = -(e+1), c = 1-e, n+e = -1 = 2tau(unknot)-1. Equality holds for every e.
j=3 is the affine quadric xz = y^2-y (e=1, n=-2). By hand: v = (y-1)/x = z/y gives Y \ {x=y=0} ≅ A2(x,v), and
dx^dv is the nowhere-zero residue form, consistent with e-1 = 0.
Since e=1 is excluded (FA/08 s.3.1, RO lines 60-63), the first relevant member is j=4.

## 2. Consequence for the mechanism

Take e=2 (j=4). Y_4 has exactly the nine-sheet cap package: unknot, n=-3, one missing A1 with index e=2, c = -1,
W_X = B4 with S3 boundary, and Y affine and algebraic with div(dx^dy) = M. The nine-sheet control independently
realizes this package from the cover side: n = e S/(BS-me) = 6/(6-8) = -3 with B=2, S_edge=3, and A_* = B/gcd(e,B) = 1,
so K_cap is a regular fibre, the unknot. So the pair (nine-sheet end action, Y_4) passes every clause of (i) and (ii):
the Seifert/graph S3 filling and cap (IPWS control), the Stein core, the Keller Chern value, affineness, and the
algebraic A2 ⊂ Y embedding with the Keller canonical divisor. Missing input: a finite map Y_4 -> A2 of degree 9,
étale on A2, extending the action. That is the coupling of the cover with Y. The ledger shows this pair fails there
by budget (B) (E_req = 6 vs. 0 on its actual curve), and that end data alone do not bound E.
Conclusion: the Stein trace, even when strengthened by the complete original Y, is sharp on this pair. A B!=0
contradiction must use (B) or the finite branch data of C, through an SI replacement of SP4'/M8. It cannot come
from a sharper trace inequality.
Remark (AUTHOR, unchecked): when B!=0 the lambda-filling of T_M is not along h_*, because lambda.h_* = ±A_* != 0.
So the cable-block Seifert fibration extends over the cap, and K_cap is a fibre of multiplicity |A_*|. This is
the SI analogue of T_hM's "K_j is a fibre of multiplicity a_j", with a_j replaced by A_* = B/gcd(e,B).

## 3. Checkpoint: the (4,6) member class

(m,r,s) = (2,2,3), Delta = 12-a, B = a-3, special a ∈ {1,5,7,9}, so B ∈ {-2,2,4,6}. At e=2, A_* = B/2 ∈ {-1,1,2,3}.
Y side: Y_4 realizes the e=2 unknot package, and Y_(e+2) realizes every e. So for no (4,6) action class does
the Y side exclude a cover-side cap of the form (unknot, n <= -(e+1)). The Stein trace can refute a (4,6) class only
if the cover side forces n+e > 2tau(K_cap)-1, and that needs S_edge per class. The ledger's 121 classes (mu<=6)
carry no S_edge, D_j, delta_j or X_j. Hence (4,6) is undecided at this checkpoint. The next computation is to
extend enum_46_actions.py to output (D_j, delta_j, X_j, S_edge, n, A_*) and to test n+e <= 2tau-1 per class.
By s.2, a class passing that test cannot be excluded by the trace and needs (B).

## 4. Non-claims

No exclusion and no R6(b) closure. Nothing is said about deeper cables, R6(c), singular Y, or several primes.
Y_j is not claimed to carry any Keller map. It is a Y-side control: it shows which inputs cannot produce the
contradiction. Section 1 (d)-(e) are topological/algebraic steps that the scripts do not certify.
Files: chain_tip.py (+.log, sha256 6f69c96f39f02f55), chain_tip_oracle.py (+.log, sha256 769bb012a8d2183b). Each runs in under 10 s.
