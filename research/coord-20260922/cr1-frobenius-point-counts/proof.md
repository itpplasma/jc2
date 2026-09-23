# Frobenius point counts on a Keller covering: exact content and no-go

- **Claim.** Theorem N. For a Keller map spread out over Z and reduced mod p >> 0, the whole family of
  Frobenius and Lefschetz point-count identities is equivalent to the Galois-module isomorphisms (I1)-(I4).
  These hold for EVERY etale G: S -> A^2 finite over U=A^2\D whose source S is a smooth rational-homology plane.
  Their content is the Betti numbers of S\C, U, C, D plus Deligne weights, and it never involves Z, rho or dim 2.
  The mechanism is therefore no stronger than "Y\Z is Q-acyclic" plus the Hodge-weight route. It excludes nothing.
- **Evidence status.** Theorem N: AUTHOR-PROOF (standard l-adic inputs, not quote-checked here). Control counts:
  EXACT-COMPUTATION-SCOPED (`check_counts.py`, `check_3d_control.py`). Mechanism verdict: REFUTED as a route (no-go).
- **Base commit.** `beb26c00` (clean for this directory; nothing committed).
- **Cell.** Universal (every cell of FA/08 and FA/13), tested on row 8c (b), the AM-stuck leaf.
- **Mechanism / depends on.** Grothendieck-Lefschetz on V_0 = (pi_* Q_l)/Q_l over U with Deligne weights; G0
  (D_j A^1-normalized), SGA 4 1/2 generic base change, Artin comparison, Weil II.
- **Controls (s.4).** Vitushkin/Kulikov: Step 0. C*xC: Step 1 (#S = q^2-q, checked). Fold W: passes (*),(I1)-(I4)
  verbatim (checked). Briancon: Step 1 (no V_0). 3D control: passes n=3 analogue (checked; dimension-free).
  Danielewski: Step 1 line #U = q^2-#D, passes corrected identity. RK maps: not tested.
- **First gap.** The mechanism has no gap because it has no content. The only non-topological piece is the
  weight-1 identity (W1), which belongs to the Hodge/IH route (sibling `cr1-hodge-ih-purity`).

## 0. Setting (task notation)

F=(P,Q): X=A^2 -> A^2 is etale of generic degree mu >= 2 and noninjective. pi: Y -> A^2 is its finite
normalizer, with X ⊂ Y open, Z = Y\X = ⊔ Z_i and D = pi(Z) (the non-properness curve, S_F).
Put U = A^2\D, E = F^{-1}(U) and C = F^{-1}(D) = X\E, a closed curve in the source. E -> U is finite etale of
degree mu, since F is proper and quasi-finite over U. Let pi_* Q_l|_U = Q_l ⊕ V_0 be the trace splitting
(mu is invertible in Q_l). The source is connected, so V_0 has no geometric invariants or coinvariants.
d = #geometric components of D, c = the same for C, and g(C) = sum of the genera of the normalized components.

**Step 0 (spreading out).** Every coefficient involved (F, Y, Z, D, C and the normalizations) lies in a
finitely generated Z-algebra R ⊂ C. After inverting finitely many elements of R: Jac F is a unit; Y is
finite over A^2_R; E_s -> U_s is finite etale of degree mu at every closed point s; components and genera
specialize; H^i_c of E, U, C, D, V_0 at s agree with complex Betti groups (SGA 4 1/2 [Th. finitude], Artin
comparison). This is the first line that needs algebraicity.

## 1. The identity (Step 1)

Fix s with residue field F_q. Partition the q^2 source points X(F_q) according to their images.
For y in U(F_q), n_y := #F^{-1}(y)(F_q) is the number of geometric points fixed by Frob_y, which is
1 + Tr(Frob_y|V_0). Points over D are exactly C(F_q). Since #U(F_q) = q^2 - #D(F_q):

    sum_{y in U(F_q)} Tr(Frob_y | V_0) = #D(F_q) - #C(F_q)      for all q = p^k.        (*)
The only global inputs are #X(F_q) = q^2 (the source) and #A^2(F_q) = q^2 (the target).

## 2. Exact Frobenius-module content (Step 2)

Use excision for (A^2_source, C) and (A^2_target, D), H^i_c(A^2) = 0 for i != 4 and H^0_c(C) = H^0_c(D) = 0
(affine curves). Combine this with the Frob-equivariant splitting H^i_c(E) = H^i_c(U) ⊕ H^i_c(U,V_0). This gives:

    (I1) H^0_c(U,V_0) = H^1_c(U,V_0) = 0;
    (I2) H^2_c(U,V_0) ⊕ H^1_c(D) ≅ H^1_c(C)           [via H^2_c(E) ≅ H^1_c(C), H^2_c(U) ≅ H^1_c(D)];
    (I3) H^3_c(U,V_0) ⊕ Q_l(-1)[pi_0(D)] ≅ Q_l(-1)[pi_0(C)]   [via H^3_c(E) ≅ H^2_c(C)];
    (I4) H^4_c(U,V_0) = 0                              [H^4_c(E) ≅ H^4_c(A^2) ≅ H^4_c(U) = Q_l(-2)].

Grothendieck-Lefschetz turns (I1)-(I4) into (*) for every k. Conversely, (*) for all k is equivalent (linear
independence of the power sums alpha^k) to equality of the VIRTUAL Frobenius characters in (I1)-(I4) only.

**Step 3 (weights).** By G0 each D_j has normalization A^1, so H^1_c(D) is pure of weight 0: it comes only
from branch identifications, with eigenvalues that are roots of unity. H^1_c(C) has Gr_1 = ⊕_k H^1 of the
compact normalized components (dimension 2g(C)), and its Gr_0 has eigenvalues that are roots of unity.
Hence exactly:

    (W2) H^3_c(U,V_0) is pure of weight 2, of dimension c - d, with eigenvalues q * (roots of unity);
    (W1) Gr^W_1 H^2_c(U,V_0) ≅ ⊕_k H^1(\bar{C~}_k): the eigenvalues are those of the Jacobians of C~;
    (W0) Gr^W_0 H^2_c(U,V_0) has dimension h^1_c(C) - h^1_c(D) - 2g(C), with eigenvalues that are roots of unity;
         there is no weight 2 in H^2_c(U,V_0), and no weight 3 anywhere.

The alternating sum of dimensions is the Euler identity 1 = mu*chi(U) + chi(C) (with chi(U) = 1 - chi(D)).
After a finite extension of F_q that splits components and branches, the eigenvalues of weights 0 and 2
become exactly 1 and q. Any congruence (Ax-Katz type, or mod q) and any slope statement derived from (*)
therefore holds on both sides of (I2) at once, because it is the same Galois module.

## 3. Theorem N (no-go) and proof

**Theorem N.** (a) Let S be a smooth, geometrically connected surface over R with H^j(S(C); Q) = 0 for
all j > 0 (a rational-homology plane). Let G: S -> A^2 be etale and finite over U = A^2\D, and put
C = G^{-1}(D). Then (*), (I1)-(I4) and (W0)-(W2) hold for G at all p >> 0.
(b) For a Keller map, the family (*) (all q, all good p) is equivalent to [H_c(Y\Z)] = [Q_l(-2)[-4]] in the
Grothendieck group of Frobenius modules. This is implied by, and weaker than, the rational acyclicity of Y\Z.
Refined by weights, it adds exactly the weight-graded Euler characteristics e_w(Y\Z) = delta_{w,4}, which
by comparison are statements about the complex mixed Hodge structure.
(c) (*) and (I1)-(I4) never involve Z, the multiplicities m_i or rho beyond the vanishing of the invariants
of V_0. They also never involve the dimension: the n-dimensional analogue (q^n, H^i_c(A^n) = 0 for i != 2n)
holds verbatim.

*Proof.* (a) Poincare duality gives H^i_c(S) = 0 for i < 4 and H^4_c(S) = Q_l(-2) (geometric irreducibility).
Section 2 used nothing else about the source: replace A^2_source by S word for word. Step 3 uses only the
target side (G0 for D) and the curve C. (b) X = Y\Z, so #X(F_q) = #(Y\Z)(F_q). Lefschetz plus the
power-sum argument turn "#(Y\Z)(F_{q^k}) = q^{2k} for all k" into the stated virtual identity. Section 2
shows that this identity is equivalent to (*), given only the target data (D, U, V_0) and the curve C.
Rational acyclicity implies it by (a). The converse fails, because virtual cancellation is allowed.
The weight-graded Euler characteristics are additive over the decomposition used in Section 2, and they
match the Hodge-Deligne weights for p >> 0 (the weight spectral sequence of a good compactification
specializes). (c) Read off from Sections 1-2. □

## 4. Controls, with the line where each fails (Step 4)

- **Vitushkin/Kulikov (non-algebraic).** These fail at Step 0: a non-algebraic map has no model over a
  finitely generated R and no F_q-points.
- **Punctured plane C* x C.** Take G(x,y) = (x^2, y/x) (Jacobian 2, D = {a=0}, C empty). It fails at Step 1,
  since #S(F_q) = q^2 - q. The plane identity would demand sum_U(n_y - 1) = #D - #C = q, but the exact value is 0.
  The defect q is H^3_c(C* x C) = Q_l(-1), which is H^1 of the source, a topological invariant.
  (`check_counts.py`, p = 5, 7, 11.)
- **Fold W = (z^3 + wz, w).** This map is proper and branched on B: 4w^3 + 27v^2 = 0. Run Sections 1-2 with
  D := B, C := W^{-1}(B) (two parabolas tangent at 0) and Z empty. Etaleness is never used, so (*) and
  (I1)-(I4) hold verbatim. (W2) and (W0) give H^3_c = Q_l(-1) and H^2_c = Q_l(0), which predicts
  sum_U(n_y - 1) = 1 - q. Exact at p = 5, 7, 11, 13 by two oracles: source enumeration, and target-side root
  counts of z^3 + wz - v. So the identity cannot tell missing curves from branching.
- **Briancon (no mate).** This fails at Step 1: without a second coordinate there is no finite cover and no V_0.
  The count sum_t #P^{-1}(t)(F_q) = q^2 is vacuous.
- **3D control** (`docs/control-normalization.md`, Theorem C). Jacobian -2 is replayed, as is the triple
  fibre over (-1/4,0,0) (`check_3d_control.py`). By Theorem N(c) the n = 3 identity holds, and
  `check_counts.py` confirms sum_U(n_y - 1) = #D - #C with D = {Delta = 0} from (C2): values 0, 4, 6 at
  p = 3, 5, 7. The reductions stay noninjective: 3, 18 and 51 values have n_y >= 2, and 6, 36 and 102 points
  are missed. So no dimension-free consequence of the mechanism can prove invertibility. This is the
  CLAUDE.md test, and it is passed in the negative sense.
- **Danielewski etale A^2 -> Y_(l+1).** This fails at "#U = q^2 - #D" (Step 1): the target count is
  #Y_(l+1)(F_q). With that replacement the identity holds verbatim, so target = A^2 enters only through
  one point count.
- **RK maps.** chi(X) = 1 passes the Euler identity; (W1) needs their covers' MHS. NOT TESTED.

## 5. Target attack: row 8c (b), AM-stuck, deg_u P >= 3, m = u, p_N = 38, z = (1,6,1)

By Theorem N, the mechanism supplies exactly three numbers per realisation:
weight 2: c - d = dim H^3_c(U,V_0) = rank H^1(U,V_0^v) (the meridian/linking count, FA/13 s.4 blocker 1);
the alternating total: the per-side Euler identity (blocker 1); weight 1: 2g(C) = dim Gr^W_1 H^2_c(U,V_0).
Only the weight-1 identity (W1) is not already in the toolbox. Evaluating its left side requires the
irregularity and the boundary-curve genera of the compactified cover of P^2 branched on D ∪ L_inf with
monodromy rho. The leaf fixes neither: it carries leading forms and Newton data with no absolute P^2
embedding (FA/13 s.3). So the checkpoint gives no exclusion and no new constraint at this leaf. The same
holds for the (N)/(1,9) j = 2 leaf and for the R7 strata, whose data are also Newton/pi_1 data, not covers.

## 6. What this retires, and what it transfers

- **Retired.** "Frobenius/Lefschetz point counts, congruences or eigenvalue identities on a Keller covering
  give constraints beyond topology." Any exclusion from (*) is already an exclusion by rational acyclicity
  of Y\Z = A^2 (Theorem N(b)), or by weight-graded Euler characteristics (a complex MHS statement).
  Family versions (Katz-Laumon uniformity) add nothing, because (I1)-(I4) are pointwise isomorphisms.
  This extends the no-squeeze verdict (`../coordinate-squeeze/`) from Euler and Riemann-Hurwitz counts to
  all finite-field counts.
- **Consistency check (not new).** For smooth Y, the same bookkeeping on Y = X ⊔ Z gives
  H^1_c(Y) ≅ H^1_c(Z), and Artin vanishing (H^3(Y) = 0) forces H^1_c(Z) = 0. In other words the Z_i are
  disjoint and unibranch, which recovers genus-drop Theorem A and so again adds nothing to topology.
- **Transferred.** (W1) is the only non-topological residue. It states that the weight-1 part of H^2_c(U,V_0),
  computed from the cover, equals ⊕_k H^1 of the normalized components of C. The cover's boundary contains
  C itself, so (W1) is not a free constraint; any use of it is the Hodge/IH question (`../cr1-hodge-ih-purity/`).
- **Not claimed.** No cell is excluded. Nothing about realisability of any RED leaf is claimed.

**Reproduce.** `timeout 120 python3 check_counts.py` (fold OK p=5,7,11,13; C*xC defect q; 3D OK p=3,5,7) and
`timeout 120 python3 check_3d_control.py` (Jacobian -2; three points over (-1/4,0,0)).
