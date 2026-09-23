# CR1: symplectic cohomology of the Keller covering (creative mechanism 5)

| Card | |
|---|---|
| Claim | No-go. (N1) SH of the covering is a tautology: SC(U~)=SC(U;L_rho) for every finite etale cover. (N2) With SH(X)=0, all source Floer data (SH, SH^+, S^1-equivariant SH, Viterbo transfer) reduce to H^*(X). (N3) Every dimension-free SH consequence of "Keller + A^n + finite etale over the complement of S" holds for the 3D control. (N4) Every SH consequence of "the rho-cover of U is a curve complement in A^2 with pi^*Omega=Omega" holds for the RK control G1 (Jacobian 1, degree 4). The only Keller-specific Floer datum left is Prop D (deformation lifting through extension sheets). It is CONDITIONAL on a partial-compactification theorem not available for singular S, and it is not computable on any RED leaf. |
| Status | AUTHOR-PROOF (N1-N4, from standard Floer facts cited below, not quote-checked); EXACT-COMPUTATION-SCOPED (control facts, `check_controls.py`, ALL OK); Prop D CONDITIONAL/OPEN. No exclusion of any RED cell. |
| Base commit | beb26c00 |
| Cell (FA/08) | Cross-cutting mechanism; targets tried: row 8c (b) AM-stuck, R7 (ii) (V)/(L) |
| Mechanism | Exact symplectic finite covering U~ -> U, SH with local systems, Viterbo transfer, vanishing SH(A^2) |
| Depends on | Jelonek non-properness; Riemann existence; the tautological LES H^*(X)->SH^*(X)->SH^*_+(X); 3D control (docs/control-normalization.md, Thm C); RK control G1 (r1-rk-controls-t123) |
| Controls | 3D: passes N1-N3 and Prop D (Sec. 3, line C3). RK G1: passes N1 and N4, fails the etale-extension line (C4). Punctured plane (y^2-x^3,x) on CxC*: passes SH(source)=0, fails H^*(X)=pt (C1). Fold W: passes N1-N4, fails etale along D~ (C2). Danielewski: fails H^*(target)=pt, chi(Y_n)=2 (C5). Kulikov: fails finite-type Liouville/algebraicity in N2 and Prop D (C6). Briancon: no mate, so the pair-level mechanism is not posed (C7). |
| First gap | Prop D needs (a) a Borman-Sheridan-Varolgunes-type theorem for the non-compact partial compactification U subset A^2 with cuspidal, non-snc S tangent to L_inf, and (b) counts of holomorphic planes with tangency to S. Neither exists for any RED leaf, and the row-8c leaves lack an absolute embedding. |
| Retires | "SH of covers + Viterbo transfer + SH(A^2)=0 + SH of curve complements" as a mechanism beyond topology. It does not retire the 4D filling-rigidity channel (already used in R5(ii)). |

## 0. Setup

F: A^2 -> A^2 with det JF = c != 0; rescale so that c=1. Let Omega = dx^dy = d(x dy). Then
F^*Omega = Omega, and F^*(x dy) - x dy is closed on A^2, hence exact: F is an exact symplectic etale
map for Re Omega, which is a standard symplectic form on R^4. By Jelonek, S = S_F is a curve (or
empty) and pi = F restricted to U~ := A^2 - F^{-1}(S) is a finite etale cover of U := A^2 - S of
degree mu with monodromy rho: pi_1(U) -> S_mu. We write D~ = F^{-1}(S) (reduced; F is etale) and
E_j for the set of sheets over a generic point of S_j that extend etale across S_j (those points
lie on D~); the other sheets escape to infinity.

## 1. What SH sees: the exact constraint

**Prop C (covering tautology).** Let pi: U~ -> U be any finite etale cover of smooth affine
varieties, with a finite-type Stein structure (phi, J) on U. Then pi^*phi is an exhausting
strictly plurisubharmonic function with finitely many critical points, and
SC^*(U~; pi^*H, pi^*J) = SC^*(U; H, J; L_rho) as chain complexes. Here L_rho is the local system
on the free loop space with fibre C[Fix rho(gamma)] at gamma. The Z-gradings agree when they are
taken from Omega and pi^*Omega.
*Proof.* pi is proper, so pi^*phi is exhausting, and its critical set is pi^{-1}(crit phi).
Holomorphic immersions pull back spsh functions to spsh functions. The 1-periodic orbits of
pi^*H are the closed lifts of the orbits gamma of H. They correspond to Fix rho([gamma]) on the
fibre. A Floer cylinder upstairs projects to a cylinder downstairs. Conversely, a cylinder
downstairs lifts uniquely once the lift of its negative end is fixed, because the cylinder
retracts onto that end. Regularity is local, and pi is a local biholomorphism. The C^0 and
energy bounds pull back because pi is proper. The pulled-back structure is deformation
equivalent to U~'s intrinsic affine one. It is exhausting, finite type and algebraic, since U~
embeds in U x C^N with potential pi^*phi + t|z|^2 for t in [0,1]. This is the standard McLean
invariance input, cited from memory and not quote-checked. []

Consequence. Log Riemann-Hurwitz K_Ybar + Dbar = pi^*(K + D) (Ybar = normalization of P^2 in
C(U~)) pulls back the E1 data (boundary strata, discrepancies, local monodromy) of U's spectral
sequence. So SH(U~) = SH(U;L_rho) holds for EVERY rho defining a cover; it constrains (S, rho)
only when SH(U~) is computed independently from the SOURCE description A^2 - D~.

**Prop D (the only Keller-specific Floer datum; CONDITIONAL).** Assume a partial-compactification
theorem of Borman-Sheridan-Varolgunes type for (A^2, S) and for (A^2, D~). It would give
SH(A^2) as the cohomology of SC(U)[[T]] deformed by the class b_S that counts planes through S,
and likewise for D~. A plane in the target that meets S_j once lifts across S_j exactly on the
sheets in E_j. So b_{D~} = pi^*(b_S) restricted to E, and the Keller condition becomes: SC(U;L_rho)
deformed by b_S|E is acyclic (because SH(source A^2) = 0). The etale extension of F across D~
enters Floer theory through this statement and nowhere else.

## 2. Theorem N (no-go for the SH channel beyond Prop D)

**N1.** Prop C holds for every finite etale cover. The cover identity therefore excludes no
(S, rho) that defines a cover. Its Euler shadow chi(U~) = mu chi(U) is a Riemann-Hurwitz count
of the kind that the no-squeeze theorem (coordinate-squeeze, Cor. N) shows is an identity.

**N2 (the source enters only through H^*).** Let X be a finite-type Liouville manifold with
SH^*(X) = 0. The tautological exact sequence H^*(X) -> SH^*(X) -> SH^*_+(X) -> H^{*+1}(X) gives
SH^*_+(X) = H^{*+1}(X). The Gysin/S^1 sequences then give SH^{S^1}_+(X) = H^*(X) (x) H_*(BS^1),
up to shift. Viterbo transfer SH(X) -> SH(W0) is a unital ring map, so every Liouville subdomain
W0 of X has SH(W0) = 0. This holds in every such X. Moreover U~ is not in general a subdomain:
for A^2 minus two crossing lines, SH(C* x C*) != 0. So the Floer invariants of "source = A^2" are
SH = 0 and H^* = H^*(pt). SH = 0 is shared with C x C* (Kunneth, SH(C) = 0), and H^* is topology.

**N3 (dimension).** Let P_n be the list of hypotheses: F: A^n -> A^n polynomial with det JF a
nonzero constant; S_F a hypersurface with F finite etale over its complement (Jelonek); source
and target SH = 0 and H^* = H^*(pt); exact symplectic with Omega-compatible gradings; algebraic;
Prop D's formal consistency, which every actual etale map satisfies. The 3D control
(docs/control-normalization.md, Thm C: Jacobian -2, three points over (-1/4,0,0), replayed here)
satisfies P_3 and is not injective. Hence no dimension-free SH, wrapped-Floer, transfer or
deformation argument proves injectivity. An SH route must invoke a theorem valid only for n = 2.

**N4 (curve complements in A^2).** The RK control G1 = tau_2 o S o tau_2 (r1-rk-controls-t123)
is regular and etale with Jacobian identically 1 on Omega_G = A^2 - {x(y^2+4x^4) = 0}. It is
finite etale of degree 4 (rho = D_4) over A^2 - S_G1. So U~_G1 = A^2 - (D u closure G1^{-1}(S_G1))
is a curve complement in A^2 with the RESTRICTED form Omega, and it is a finite etale cover of a
curve complement U in A^2 with pi^*Omega = Omega. Every constraint of the form "SH(A^2 - D~) =
SH(A^2 - S; L_rho), graded, plus any computation of SH of plane-curve complements (Pascaleff/GHK
log CY, McLean spectral sequence)" is satisfied by a non-injective configuration. That
information is also dominated by the algebraic isomorphism "rho-cover of U = A^2 - D~". This is
the normalization datum (Y, Z_i, rho) that the pi_1-covering and Euler machinery already consume.

*Proof.* N1 is Prop C; N2 follows from the cited sequences; N3 and N4 hold because the controls
are actual maps with the listed properties (G1 Jacobian re-verified in `check_controls.py`; degree
4, rho = D_4, S_G1 quoted from the r1-rk card, EXACT-COMPUTATION-SCOPED there). []
**Honest reduction.** What remains is Prop D. In dimension 2 its E1 page is the Gysin/Thom split
H^*(A^2) = H^*(U~) + (tube of D~), which is no-squeeze bookkeeping. Its higher pages need counts of
planes in A^2 with prescribed contact with S: non-topological, and not available (first gap).

## 3. Controls: the line where each fails

- C1 punctured plane, F = (y^2 - x^3, x) on C x C*_y. The Jacobian is -2y, a unit, so
  F^*(du^dv) is a volume form. F is a 2-sheeted finite etale cover onto A^2 - {u + v^3 = 0}
  (checked). It passes N1, SH = 0 in N2 (Kunneth) and Prop D (D~ empty); it fails the H^*(X) = pt
  half of N2 (H^1 = Z). Vanishing SH cannot tell the source from A^2; only topology can.
- C2 fold W = (z^3 + wz, w). It is finite of degree 3 over A^2 - {4w^3 + 27a^2 = 0}. The source
  and target are A^2, and it passes N1, N2 and N4 (U~ = A^2 minus a curve). It fails the etale
  extension across D~ (Jacobian 3z^2 + w vanishes on the critical component of D~), so it fails
  Prop D's lifting b_{D~} = pi^* b_S|E. It is proper, so the budget has no missing A^1.
- C3 3D control. It passes P_3 (N3) in full. It fails only n = 2: every dimension-free argument
  fails here.
- C4 RK G1. It passes N1 and N4 with Jacobian 1 for the ambient Omega. It fails the etale (even
  regular) extension across D = {x(y^2+4x^4) = 0}, a part of D~, so Prop D is not posed. By Lemma
  R of r1-rk-controls-t123, RK maps can pass T1-T3 only through a retained unramified missing
  curve.
- C5 Danielewski phi: A^2 -> Y_n (n = ell+1 >= 2), etale, degree 2ell+1, image Y_n minus a point.
  The source passes N2. It fails at target = A^2: projecting Y_n = {P^n W = V(V-a)} to P gives
  fibres C over P != 0 (total chi 0) and two lines over P = 0, so chi(Y_n) = 2 and H^2(Y_n) != 0.
  H^*(target) != H^*(pt): a topological line. SH(Y_n) is not computed here.
- C6 Kulikov/Vitushkin, not algebraic (these sources are "Unread" in the frontier index, so
  nothing here is quote-checked). Over U the map is still a finite topological cover, so U~ is
  algebraic by Riemann existence and N1 holds. The lines that need algebraicity are N2 (SH(X) and
  Viterbo transfer need X of finite-type Liouville) and Prop D (a partial compactification by an
  algebraic D~). The repository's algebraic Kulikov source-cohomology control (route ledger,
  packet 07) has a nonzero de Rham period and fails the H^*(X) = pt line of N2.
- C7 Briancon u (deg 10, no mate): the mechanism needs the pair F; u-only Floer data are not posed.

## 4. Targets

- Row 8c (b), AM-stuck (deg_u P >= 3, m = u, p_N = 38, z = (1,6,1)). This leaf is a marked chart
  datum with no absolute P^2 embedding (FA/13, Sec. 3), so U = A^2 - S is not a defined variety,
  and N1 and Prop D cannot be posed. N3 predicts that even a posed version would need an n = 2
  input. The quadratic-output theorem already uses the one n = 2 feature available here, a global
  source coordinate. Verdict: the mechanism is powerless on this leaf, and its first gap is the
  same chart-universality gap.
- R7 (ii) equal kappa, strata (V) D = C + (0,d) and (L) y^2 = x^3 + q1 x + q0 against a (2,3)
  cusp C, absolute curves. U = A^2 - (C u D) has boundary divisor degree 6 > 3, so it
  is not log Calabi-Yau, and Pascaleff/GHK theta-function computations do not apply. By N1 the SH
  constraint is exactly "some transitive rho: pi_1(U) -> S_mu gives a cover isomorphic to A^2
  minus a curve". This is the same rho-existence question that the ZvK/pi_1 route already asks
  (bb5-r7-equal-kappa-zvk). By N4 no SH computation of plane-curve complements can separate it
  from RK-type data. Verdict: no new constraint.
- (N)/(1,9) j=2 mu > 54 and R7 sole-active (H3): same verdict (SH of covers depends on (U, rho) only).

## 5. What is retired and what remains

Retired, as an implication: "SH-of-covers identity + Viterbo transfer + SH(A^2) = 0 + SH of
curve complements => a constraint on (S_F, rho) beyond topology or the existence of the cover".
N1, N2 and N4 prove this with controls C1 and C4. The dimension-free version is refuted by C3.
Not retired: (i) Prop D, the lifted-deformation acyclicity, which is the unique Floer encoding
of the etale extension and needs plane counts in A^2 tangent to cuspidal S (OPEN, no current
target); (ii) dimension-2 filling rigidity of the contact boundary at infinity: U~ is a Stein
filling of a finite cover of the contact 3-manifold at the end of U. This is the channel R5(ii)
already used (C_20260923_R5_TWO_SINGULAR_LSPACE_EXCLUSION); it is not a new mechanism.
