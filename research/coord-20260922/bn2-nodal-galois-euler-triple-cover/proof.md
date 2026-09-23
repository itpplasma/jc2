# bn2: Galois type of the lift cubic Phi_F, and the Euler count for the triple cover X (first checkpoint)

| card | |
|---|---|
| claim | (GS) For every polynomial Keller pair F with F\|L0=(u^2,u^3+eta u), eta!=0, at every h_N, Gal(Phi_F/C(f,u))=S_3; the quadratic resolvent is C(f,u)(sqrt D), D=F^*c squarefree. (GF) The formal h19 pair and all its polynomial truncations have group S_2 (split 1+2). (NG-X) Every Euler-characteristic or branch-degree count for X, its S_3 closure W or its resolvent Y is an identity valid for every polynomial map F, so no such count excludes the nodal form |
| status | GS, GF, NG-X: AUTHOR-PROOF (short proofs below), not reviewed. Exact checks, two engines: check.py (sympy+numpy, 15/15 PASS), oracle.gp (PARI/GP, 10/10 PASS). The nodal exclusion stays OPEN. No class is excluded |
| base commit | task base 94a2552d; read at HEAD 7a64bc9b (diff since base: one strategy-note line, no dependency). check.py sha256 25aee6985832bd5c |
| cell | FA/08 row 8c (b1), NQ nodal normal form, uniform in h_N (the reviewed floor h_N>=80 is not used) |
| mechanism | discriminant of Phi_F = 108 F^*c, where c is the cusp equation of Delta=G(fold); etale pullback of a reduced divisor is reduced; Chevalley S_3 cover of G; Euler integrals of constructible fibre-count functions |
| exact implication | GS and GF as stated. Retired (NG-X): "RH for X->A^2_src branched on F^-1(Delta), against the etale degree-d count of X->A^2_(a,u), with the Galois type, the 1+2 splitting along L0, (B), Theorem A and the self-node rule, gives a contradiction" |
| removed hypothesis | none. GS uses only polynomial + Keller + nodal restriction; NG-X holds for every polynomial map |
| depends-on | bn1-nodal-identity-system-keyroot Theorem L (irreducibility of Phi_F; AUTHOR-PROOF, unreviewed) and Theorem FU; bn1-nodal-vh-global-geometry model M_d; (B)=C_20260922_KELLER_GENUS_DROP_BUDGET (IPWS), used only inside M_d |
| control: formal h19 pair | fails GS at "Phi_F irreducible" (s.1 step 1): T=sigma_u is a root; group S_2 over C(u)((f)), and its D is squarefree because 2eta+3a(f) is a unit (s.2) |
| control: truncations F_k=G(a_k(f),u), fold W=G | fail GS at "D squarefree" (s.1 step 2): D=(1/108)(9u^2+8eta+12a_k)(2eta+3a_k)^2 carries the squared fold; J nonconstant; group S_2 (C1-C3, E2, O5-O6) |
| control: C x C* (u^2,u^3+lam f/u) | fails at "eta!=0": then D(0,u) is identically 0 (B4 with eta=0), so L0 lies in the branch curve and Theorem L's Hensel unit -2eta vanishes. It gives no 1+2 splitting |
| control: M_d and Luna C* x A1 | M_d with Delta meeting pi(Z_1) in k points satisfies every NG-X count: chi(X)=3-2d+2k both ways (F1, O10). The counts are identities, so M_d has no failing line there. That is the no-go. Luna: the identity holds for any source, so only (B) separates it, as in bn1-vh |
| control: 3D, Danielewski, RK, Briancon | 3D (docs/control-normalization.md): no plane cubic image, so no Phi_F; the NG-X identity is dimension-free, which confirms it has no 2D content. Danielewski: the target Y_(l+1) is not A^2, so there is no G or Delta. RK: GS needs a factorial source ring and Theorem L needs C[f,u]. Briancon: no mate |
| first gap | GS and NG-X show that neither the Galois type nor Euler numbers of X, W, Y see polynomiality beyond etaleness. Any obstruction must use finer data of W, the S_3-equivariant etale map W->A^2_roots with W/S_3=A^2 (for example H_1 or pi_1 of W with its S_3-action, or boundary data), or the actual NQ carrier |

Conventions follow bn1-nodal-identity-system-keyroot (bn1-ISK). G(a,u)=(u^2+a,u^3+(eta+3a/2)u), and Phi_F(T)=T^3-(2eta+3P)T+2Q. The target cubic Delta={c=0} with c(x,y)=(x+2eta/3)^3-y^2 is G(fold), with fold {a=-2eta/3}. The source is A^2_src=Spec C[f,u].
X=A^2_src x_F A^2_(a,u) is the pullback of G. Its projections are pi: X->A^2_src (finite, degree 3) and psi: X->A^2_(a,u) (etale, degree d=deg F).

## 1. Theorem GS: the Galois group is S_3 at every h_N

Statement. Let F=(P,Q) be a polynomial Keller pair with F(0,u)=(u^2,u^3+eta u), eta!=0. Then:
- disc_T Phi_F=108 D with D:=c(P,Q);
- D is squarefree and nonconstant in C[f,u];
- Gal(Phi_F/C(f,u))=S_3. The quadratic resolvent field is C(f,u)(sqrt D).
The Galois closure W of X is the normalization of A^2_src x_F A^2_roots, where pi_3: A^2_roots={T1+T2+T3=0} -> A^2 is the Chevalley quotient by S_3. W is smooth and irreducible, and W->A^2_roots is S_3-equivariant and etale of degree d.

Proof.
- Step 0. disc_T(T^3-(2e+3x)T+2y)=108((x+2e/3)^3-y^2) holds as an identity (A1). Substituting (x,y)=F gives the first bullet.
- Step 1. Phi_F is irreducible over C(f,u) by bn1-ISK Theorem L, which uses that F is polynomial and Keller. So the group is transitive, i.e. S_3 or A_3.
- Step 2. F is etale at every point p. Hence the completed local rings satisfy O^_(F(p)) ≅ O^_p, and this isomorphism carries c to D. The germ of c is reduced (Delta is reduced, and reducedness passes to completions of excellent rings), so D is reduced in every O_p. In the UFD C[f,u], D is therefore squarefree.
- D is nonconstant by Theorem L: otherwise F(A^2) would lie in a curve.
- A squarefree nonconstant polynomial is not a constant times a square, so disc Phi_F is not a square in C(f,u). The group is not contained in A_3, so it is S_3.
- The Chevalley map pi_3 is finite and flat, and its generic Galois group is S_3. So the fibre product with F is finite and flat of degree 6 over A^2_src. It is etale over A^2_roots as a base change of F, hence smooth. It is irreducible because the group is S_3. QED.

Remarks.
- The proof is uniform in h_N and in the NQ support. What it needs is exactly "polynomial" (Step 1) and "etale everywhere" (Step 2).
- In fact GS says only that F is etale and does not factor through G. The two routes the checkpoint asked for check both steps on a positive control, the Keller automorphism F_A of check.py and oracle.gp: J=1, D squarefree, Phi irreducible (D1, O7, O8). Two independent confirmations of S_3 follow.
  - Numerical monodromy on a generic complex line, with star loops around the 18 branch points: the group has order 6 (E1).
  - Six random rational specializations, all irreducible, give PARI polgalois order 6. Specialization can only shrink the group, so the generic group contains an S_3 (O9).
- An actual nodal pair would be a JC2 counterexample, so no exact polynomial instance at h_N=19 exists to compute. At h_N=19 the exact statement is GS for any polynomial realization and GF for the formal pair.

## 2. Proposition GF: the formal h19 pair and its truncations have group S_2

Statement. Put Phi_G(a,u)=Phi_(G(a,u)). Then
Phi_G(a,u)(T)=(T-u)(T^2+uT-(2u^2+2eta+3a)) identically in a (B1).
The quadratic factor has discriminant 9u^2+8eta+12a (B2), and disc Phi_G=(9u^2+8eta+12a)(2eta+3a)^2 (B3).
(i) For F0=G(a(f),u), with a(f) the formal root, B1 gives the root T=u over C[u][[f]]. The quadratic factor stays irreducible, since its discriminant mod f is 9u^2+8eta, which is squarefree (B6, O4). So the group over Frac C[u][[f]] is S_2, and X splits 1+2 along L0. Here 2eta+3a(f) is a unit, so D is squarefree formally: the formal pair passes GS Step 2 and fails only Step 1 (not polynomial).
(ii) For the polynomial truncations F_k=G(a_k(f),u), k=1,2,3: Phi splits as 1+2 over Q(f,u), D has the square factor (2eta+3a_k)^2, and J is nonconstant (C1-C3 sympy; O5-O6 PARI factor). Numerical monodromy gives order 2 with one fixed sheet (E2). They fail GS Step 2 (not etale) exactly on the pulled-back fold.
(iii) Along L0, D(0,u)=(eta^2/27)(9u^2+8eta) (B4). So L0 meets B=F^-1(Delta) transversally at exactly 2 points, the fibre of X over L0 is L0' ⊔ L0'' ≅ A^1 ⊔ C*, and the decomposition group of the prime (f) in the S_3 closure is S_2 and unramified. This matches GS (the decomposition group is a subgroup) and gives no contradiction.

Thus the Galois type separates the global polynomial object (S_3, D squarefree) from every formal or truncated stand-in (S_2). Section 3 shows this separation carries no Euler-number information.

## 3. Theorem NG-X: the Euler counts are identities

Lemma T. Let F: A^2_src->A^2 be any morphism, and let h: V->A^2 be any finite morphism, such as G or pi_3. Put X_h=A^2_src x A^2 V. Then
chi(X_h)=∫_(A^2) chi(F^-1(y))·#h^-1(y) dchi(y) (for quasi-finite F, chi(F^-1(y))=#F^-1(y)).
Both "Riemann-Hurwitz over A^2_src" and "the etale count over V" are this integral computed in two orders.
Proof. For an algebraic map, chi of the source equals the integral over the target of chi of the fibres, where chi is Euler characteristic with compact support, which equals ordinary chi for complex varieties. Apply this to X_h->A^2 and factor the fibres, since fibres of a fibre product are products. QED.

Consequences, with c:=#F^-1(p0) (p0 the cusp of Delta) and B=F^-1(Delta):
- For h=G (fibres 3, 2, 1 off Delta, on Delta-p0, at p0): chi(X)=3-chi(B)-c.
- For h=pi_3 (fibres 6, 3, 1): chi(W)=6-3chi(B)-2c.
- For the resolvent Y=W/A_3 (fibres 2, 1): chi(Y)=2-chi(B).
- Character theory: H^i(W;Q)=triv^(a_i)+sgn^(b_i)+std^(c_i) with a_1=a_2=0, because W/S_3=A^2. This gives chi(W)=chi(Y)+2chi(X)-2, which is again an identity.
- For a smooth affine surface, chi=1-b_1+b_2 with b_1 unbounded. Neither psi nor the map W->A^2_roots is finite, so no transfer bounds b_1.
None of these uses J=const beyond etaleness, which only fixes the local fibre types already built into the integrand.

NG-X (no-go, first-class deliverable). Extend M_d of bn1-nodal-vh-global-geometry by placing Delta so that it meets Gamma=pi(Z_1) transversally at k general points, away from pi(x*), the node and p0. Then:
- chi(B)=d-2k and c=d;
- RH over the source gives chi(X)=3-2d+2k;
- the six-stratum integral over the target gives the same value (F1 symbolic in d and k; O10 in PARI);
- chi(W)=6-5d+6k and chi(Y)=2-d+2k;
- the source check ∫#F^-1 dchi=1 holds (F2);
- the 1+2 splitting along L0 is realized by (iii) of section 2, with its 2 transverse points in C∩Delta.
So (B), Theorem A, the self-node rule, the S_3 type and the L0 splitting are all consistent with every Euler and branch-degree count on X, W and Y, for every d>=4. Retired implication: "an Euler-characteristic or branch-degree count for the triple cover X (or its S_3 closure W, or its resolvent Y), with the Galois type, the L0 splitting and (B) plus Theorem A, excludes the nodal form". Lemma T is dimension-free, the same identity holds for any fibre product in any dimension, and it is blind to the source (it holds for the Luna C* x A1 and C x C* sources as well). By the rule in docs/control-normalization.md it therefore cannot carry the decisive 2D property.
This is distinct from the two ledger retirements: it concerns the triple cover and its Galois closure, not the residual curve V(H), and its cause is the fibre-product identity, not a model omitting finite places.

## 4. What survives, and the next checkpoint

- Survives: the S_3-equivariant etale map Phi_W: W->A^2_roots, with W smooth irreducible affine, W/S_3=A^2_src (stabilizers equal to reflection subgroups, which is equivalent to F being etale), and a section-type component over L0. Nonnumerical invariants are untested: pi_1, the S_3-module H_1(W;Z), torsion, and the boundary of W at infinity against the NQ carrier.
- First gap: an S_3-equivariant obstruction that sees W/S_3≅A^2 through more than Euler numbers. Candidate: the sign-isotypic part b_i(Y) against the Alexander polynomial of B=F^-1(Delta) at -1, since Y is the double plane branched on B. This is untried here.
- Non-claims: no h_N is excluded, no equivalence with JC2 is claimed, and no review exists.

Files: check.py and check.log (sympy+numpy, 15/15 PASS, about 20 s); oracle.gp and oracle.log (PARI/GP, 10/10 PASS, independent closed-form a(f), multivariate factor and specialization polgalois). Both run under timeout 120.
