# Fresh independent review: Theorem M (mixed line b=-2/3 of nodal III*), bl3-r7

| Card | |
|---|---|
| VERDICT | **INDEPENDENT-PASS-WITH-SCOPE** for Theorem M(a) and M(b) as stated. I found no bad bridge. |
| SCOPE | A plane Keller map with mu>=2, any excess and any Y, whose ramified part is exactly C1 u C2, where C1: y^2=x(x+1)^2 and C2: (y-e0)^2=(x+2/3)^3 (the bb6 nodal III* normal form, al=1, b=-2/3), or an affine image of it, and e0 is not in E*={0, 27e0^2=-1, 27e0^2=-2}. The two genuine point pairs, k>=3 and the rest of Delta are not covered. |
| DECISIVE | (a) pi_1(C^2-C1uC2) = <m1> x B_3 with the C1 meridian m1 central. A central element is its own only conjugate, so the branch meridians g0 and g1 at the node n1=(-1,0) are both equal to m1. (b) Lemma N, i.e. (*) at n1 from [TA], then gives rho(m1)=1. So C1 is unramified, a contradiction. |
| ORACLE | My own code on a different path, review-opus/bm.py: numpy root tracking, a braid convention derived by hand (s.2), and a generic fibre rotation. It is neither sirocco nor Sage, and GAP does the Tietze simplification. After Tietze the relators are literally [m,a], [m,c], aca=cac, and both C1 base meridians map to the same central generator. This holds at e0=1, -5/2, 7/5, 1/3, 1/2+i/3 and directly at 27e0^2=8. |
| CONTROLS | Same code: y^2=x^3 gives B_3; the nodal cubic gives Z; N3's point (1/3,2/5) gives Z^2 with profile [1,3,4,7,6,12,8]. At e0=0 I get profile [1,3,5,11,7,36,14] (= P_L) and m1 is NOT central (index-4 witness). At 27e0^2=-1 I get [1,3,5,10,7,32,14], NOT central. Both agree with the author's FIRST GAP. |
| EXC. SET | Recomputed with sympy (disc_check.log): disc_x of x(x+1)(3x+2)M is c*e^2(27e^2-8)^4(27e^2+1)^6(27e^2+2)^7, lc_x M = -4e^2. The meaning of each factor is checked by direct substitution. This agrees with local.log. |
| DEPENDS | Lemma N (Opus IPWS, bl2 N3 review s.2). [TA] Theorem A (IPWS). [S6] (IPWS). bb6 normal form (IPWS, via N3 review s.1). Classical affine ZvK for curves monic in y. Braid-monodromy constancy (s.3). Thm L is NOT used; it covers only e0=0, which is outside M. |
| STATUS | (a) EXACT-COMPUTATION-SCOPED, now with 2 engines: sirocco-certified Sage and my float tracker. (b) Independent pass at the stated scope. |
| BASE | HEAD 6f7457273d3d. Inputs: proof.md aa943e779f53, zvk.sage d91edf6a9db2, sheardisc.sage 706b791d327f, local.sage c49ada917c2c. Reviewer files: bm.py 004ad2aff506, an.g 7b6046986aa5, disc_check.py 8666ff7d6a5a. Writes are in review-opus/ only. |

## 1. Applicability
- The N3 review (s.1) establishes the setting. Every nodal III* pair, with C1 labelled nodal and scaled to al=1, is (b,e0) in the bb6 normal form. C2 is cuspidal exactly when c1=1+3b/2=0, i.e. b=-2/3.
- Checked here: C2=(s^2-2/3, s^3+e0) has its cusp at (-2/3,e0), and f1-f2 is linear. So the two curves meet affinely in 3 points (lc_x M = -4e0^2 != 0), and the III* place at [0:1:0] carries I_inf=9-3=6.
- n1=(-1,0) has tangent cone y=+-i(x+1), so it is a transverse self-node of C1. C2 passes through n1 iff 27e0^2=-1 (f2(-1,0)=(27e^2+1)/27). So off E*, n1 is a transverse self-node of W, which is Lemma N's hypothesis.
- Extra unramified components do not matter, by [S6], as in the N3 review s.1.
- e0=0 is exactly Thm L's orbit. After x -> x-2/3, C2 is y^2=x^3 and C1 is D_a with a=2/3. So the author's side remark "e0=0 is Thm L" is correct, but it is not a dependency of M.

## 2. Oracle convention (derived, then validated)
- Fibre base point at y=-i*inf, and g_k is the lasso to the k-th root from the left.
- A ccw half-twist (the left strand passes below) acts by g_i -> g_{i+1}, g_{i+1} -> g_{i+1} g_i g_{i+1}^-1, composed in time order. Relations are g = h(g) for star lassos from a base point below all bad x, which is an affine free basis.
- The e0=0 fibres are symmetric under y -> -y, so two commuting swaps can happen at the same instant. The tracker records both; the step logic accepts only disjoint adjacent swaps.
- The controls in the card fix the convention. The P_L match at e0=0 and the N3 Z^2 match are the discriminating ones, because they depend on the tail conjugations.

## 3. Constancy step (reconstructed; stronger than needed)
- For e0 in C \ E_x, the squarefree bad polynomial has constant degree 6, nonzero lc and nonzero disc. So its roots form an unramified 6-sheeted cover of C \ E_x, and f stays monic of degree 4 in y.
- An isotopy of C_x that follows the moving punctures carries a geometric basis of lassos to a geometric basis. Braids are discrete, so each braid is constant along the path.
- The ZvK presentation is therefore constant on the connected set C \ E_x. The multiplicity pattern is not even needed.
- 27e0^2=8 (C2 through v1): the author's shear route is correct. 27t^2-8 is irreducible over Q and divides no factor in sheardisc_3d7.log, so both roots lie in the connected sheared-generic region with e0=1. My direct x-projection run at e0=sqrt(8/27) independently gives Z x B_3 with m1 central (gap_mixedsq_8d27.log).

## 4. Step (b) line by line
1. W=C1uC2 and n1 is a transverse self-node (s.1): VALID.
2. g0 and g1 are meridians of the irreducible C1, so they are conjugate to m1. m1 is central by (a), so g0=g1=m1, independent of the path: VALID.
3. Lemma N (reviewed IPWS): supp rho(g0) n supp rho(g1) is empty, so rho(m1)=1. All C1 meridians are conjugate, so C1 is unramified, contradicting "ramified part exactly C1uC2": VALID.
4. Keller maps and pi_1 are invariant under affine changes, and nothing depends on mu, excess or Y: VALID.

Dimension two enters only through [TA] (the source is C^2) and through plane ZvK. The mechanism fails exactly where it should:
- e0=0 and 27e0^2=-1: m1 is not central (both engines).
- C x C* and RK: no [TA].
- Danielewski, and the 3D control of docs/control-normalization.md: no plane complement group.
- Fold cusp: no self-node and not etale.
- Briancon: no mate.

## 5. Remarks (non-blocking)
- R1. Wording: "m1 generates the central Z" should read "G = <m1> x B_3 with m1 central". The centre of G is larger, <m1> x <(ac)^3>.
- R2. Name clash: registry l.312 already uses "Theorem M" (T/36). The coordinator should rename it on integration, e.g. to "Thm MX".
- R3. At 27e0^2=-2, my oracle's presentation is in bm_mixedsq_-2d27.g and gap_mixedsq_-2d27.log. The profile matches Z x B_3 to index 7 and there is no witness, but it is not a proof. The two C1 meridians f2 and f1 f2 f1^-1 commute and f2 commutes with f3; the question is whether [f1,f2]=1. That is the author's next step (i).
- R4. My tracker is floating point with adaptive steps and separation guards. It is not interval-certified, so it corroborates the certified sirocco words and does not replace them.
- Novelty: a registry grep found no prior claim on the b=-2/3 III* line. The mechanism is the known central-meridian kill (the author cites l.187), transported to the equal-kappa III* place.
