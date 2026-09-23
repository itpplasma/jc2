# NA_rho at N=1: an admissible neighbourhood model exists, so only the thimble relation can kill it

| Card | |
|---|---|
| Claim | Checkpoint outcome (b). Model N1: mu=4, d=2, e=2, k=1 (one A_2 cusp), N=1 node, on NG = pi_1(N(C)\C) = (K_1 * <l>)/<<[m, l m l^-1]>>. M=(34), M2=(23) (so rho(K_1)=S_3 on {2,3,4}), L=(13)(24). It satisfies every local Keller count, (4.2), budget (B), chi(X)=1+s, Z=A^1, Theorem L and unibranch Z at the cusp, the node rules, and H_1 compatibility (L in [H,H]=A_4). rho(NG)=S_4 is transitive, but rho(H_T)=<M,M2> fixes sheet 1. So NA_rho does NOT follow from local data + (4.2) + (B): the missing input is the single thimble relation v of Lemma P (G = NG/<<v>> when N=1). Lemma 1: with A_2 cusps and e=2, k=1 forces (mu,d)=(4,2). |
| Status | Model N1: EXACT-COMPUTATION-SCOPED (check_node_model.py; own BFS + sympy oracle; 0.3 s). Lemma 1 and the reformulation of NA_rho(N=1) (section 3): AUTHOR-PROOF. G=NG/<<v>> with exactly one v: CONDITIONAL on Lemma P's count (Abhyankar-Moh, Ha-Le; QUOTED-UNCHECKED there). NA_rho itself: OPEN. |
| Base | 62b6a07c. Writes only this directory. |
| Depends on | C/284 (3.1),(4.1),(4.2) (IPWS via C/285); w5r2 Lemma D, Theorem R; r2-r5 Lemma P + thimble count; C126 node count 2d-mu; budget (B) (IPWS); excess-cost Theorem L (AP). |
| Novelty | repo-atlas has no hit for "node term", "neighbourhood group", "permutation model". The model is new; it is also a W-germ plus one retained sheet (section 2). |
| Control W (fold cusp) | N=0, so there is no l. The cusp orbit {2,3,4} of N1 IS the W germ, but W alone has n_1=0 and fails at (4.2) (line chi_src). N1 passes (4.2) only because of the extra source sheet 1, which the node letter L joins to the rest. |
| Control PP | k=0, so class (I) is empty; PP fails at (4.2) (chi(C*xC)=0), the line eq42/chi_src. |
| Control RK D_4 | Its local data can be matched, but it fails at chi_src/(4.2): Omega != A^2. |
| Control C3 | No plane curve and no pencil, so NG and Lemma P (the definition of v) do not exist. It fails at section 1, line NG. |
| Briancon / Henon | Briancon has no mate, so there is no rho at all. Henon has mu=1, so the question is vacuous. |
| Cross-control k=0 | NA_rho is NOT claimed. N1 has E=1, so zero-excess Thm 1 (E=0) is untouched. For k=0, (4.2) reads 0=1-d, so d=1 and mu<=2d=2. That is consistent with no claim of abelianness. |
| First gap | rho(v) != 1 for every admissible transitive rho of NG. This needs the nonabelian word of the unique Morse thimble v (or, equivalently, the braid at infinity, w5r2 Lemma A). The abelian part of v is powerless: [v]=±[l] is killed in every admissible model because L lies in [H,H]. |
| Files | proof.md, check_node_model.py (sha256 7dbbfce6d7e1d15d...), check.log |

## 1. Setting and the neighbourhood group

C = nu(A^1) with k cusps w and N=1 ordinary node x, in generic coordinates. By w5r2 Lemma D and r2-r5 Lemma P, pi_1(N(C)\C) is the graph of groups with the following pieces.
- Vertex P = C° x S^1, with pi_1 = <m> x F(a_w, b^+, b^-), where m is central. P is a trivial circle bundle and C° is open.
- Cusp vertices K_w, glued along the peripheral tori (m, a_w) -> (meridian, longitude.m^a).
- The node vertex Z^2 = <mu_A, mu_B>, glued along two tori. Because the dual graph has a cycle, this contributes a stable letter l with mu_A = m, mu_B = m' := l m l^-1, b^+ = m' m^a and b^- = (l^-1 m l) m^a'.
Eliminating a_w and b^± gives
 NG = ( *_{<m>} K_w ) * <l> / << [m, l m l^-1] >>,
and for an A_2 cusp K_w = <m, m2_w | m m2 m = m2 m m2>. Lemma P also gives G = NG/<<V_c : c != 0>>. For N=1 the Morse thimbles number sum(r_p-1) = 1, so G = NG/<<v>> with a single v in Pi = ker f_*. (This is conditional on the Lemma P quotes.)

A rho: NG -> S_mu is Keller-admissible when all of the following hold (task list, plus the reviewed local inputs).
- (a) M = rho(m) has type e^{(mu-d)/e} 1^d, and R = Fix M.
- (b) At each cusp, orbits of rho(K_w) inside R are singletons. Every other orbit O is one point x of Z. Its image is nonabelian, because the branch is singular (Theorem L). The peripheral group <M, lambda_w> is transitive on O \ R, so Z is unibranch (A). Here lambda = (m m2)^3 m^-6 is the trefoil longitude.
- (c) n_w = |Fix rho(K_w)|, with sum n_w = (k-1)d+1 (4.2).
- (d) Node: [M, M']=1 and |Fix M' ∩ R| = 2d-mu, where M' = L M L^-1.
- (e) (B): mu-1 = e s + E, where E = sum over non-singleton cusp orbits of (|O|-e).
- (f) chi(X) = 1+s: mu N + (1-2N-k)(d+c) + sum_w #orb(K_w) + #orb(node) = 1+s, where c = #M-cycles.
- (g) Every component Z_i of the M-cycle covering over C° is A^1, i.e. chi(Z_i^nu)=1.
- (h) H_1: G^ab = Z via f_*, and f_*(l) = 0, so L lies in [H,H], H = rho(NG).

Remark (node supports, used in the script). (d) forces supp M' ⊂ R. Indeed |Fix M'| = d and |Fix M' ∩ R| = 2d-mu, so Fix M' contains all mu-d sheets of R^c. The same holds for l^-1 m l. So the node group acts with disjoint supports, and b^± act trivially on R^c: the Z-covering over C° sees only the lambda_w.

## 2. Model N1 (outcome (b)) and why local data + (4.2) cannot prove NA_rho

The data, in 1-based sheets:
- mu=4, d=2, e=2, R={1,2}.
- M=(34), M2=(23), L=(13)(24), so M' = L M L^-1 = (12) and T_x = ∅ (2d-mu=0).
- rho(K_1) = S_3 on {2,3,4} with fixed sheet 1, so n_1 = 1 = (k-1)d+1.
- The cusp orbit {2,3,4} has cycle type 2^1 1^1 (r=1, eps=1), cost 1 and a 2-transitive S_3, exactly the E=1 germ of the excess-cost paper. lambda=1, so the peripheral group is <M>, which is transitive on {3,4} (Z unibranch).
- Z: one M-cycle, so s=1 and Z_1 ≅ A^1. (B): 3 = 2·1 + (3-2). chi(X): 4 - 2·3 + 2 + 2 = 2 = 1+s. chi(source): 4 + 2(-2) + 0 + 1 = 1.
- H = <M,M2,L> = S_4 and L ∈ A_4 = [H,H]. [H,H] is transitive (Lemma K form).
- H_T = <M, M2> has orbits {1}, {2,3,4}: intransitive, with common fixed sheet 1, as (4.1) demands.

So the model passes every line of (a)-(h), rho(<m, K_1, l>) is transitive, and rho(H_T^star) is not. The check_node_model.py `check` recomputes each item: orbits by its own BFS, and transitivity and the derived subgroup independently by sympy. It prints all 14 flags True (check.log).

Where (4.2) is used: it is exactly what pins n_1 = 1. Without the node letter, the group <M, M2> is the fold-cusp W germ plus a disjoint fixed sheet. That configuration is the "W + one source point" that (4.1) declares intransitive. L is the only element joining sheet 1 to the cusp orbit. So the node term does what 4.3 of w5r2 predicted: (4.2) cannot absorb it. Conclusion: NA_rho(N=1) is not a consequence of (a)-(h). Any proof must use a relation of G that is not in NG.

**Lemma 1 (A_2 cusps, e=2, k=1 force mu=4).** Every non-singleton orbit O of rho(K_w) is a transitive S_3-set: the image is a quotient of <x,y | xyx=yxy, x^2=1> ≅ S_3. Size 2 is abelian, which (b) excludes. Size 6 is regular, so lambda = 1 and <M> has 3 orbits on the 6 moved sheets, which is not unibranch. Hence |O| = 3, and O contains exactly one R-sheet and one M-cycle. So n_w ≥ d - (mu-d)/2. With k=1, (4.2) gives 1 ≥ (3d-mu)/2, i.e. mu ≥ 3d-2. The node needs 2d ≥ mu. Together 3d-2 ≤ mu ≤ 2d, so d ≤ 2. d=1 is impossible: mu-d is a positive multiple of e=2, so mu ≥ 3 > 2d. Hence (d, mu) = (2, 4). QED. This matches the exhaustive search: none for (k,mu,e) in {(1,5,2),(1,6,2),(1,6,3),(2,6,2),(2,7,2),(2,7,3),(3,7,2)}. Larger cusps (A_4, E_6, T(p,q)) and k ≥ 2 at larger mu were NOT searched.

## 3. The global relation that must kill N1

**Reformulation (AUTHOR; Lemma P conditional).** Assume N=1 in the generic Morse case, so G = NG/<<v>> with one Morse thimble v in Pi. Then NA_rho(N=1) is equivalent to: for every Keller-admissible rho of NG with rho(NG) transitive, rho(v) ≠ 1.
Proof. NA_rho(N=1) says that no Keller-admissible rho of G exists: transitivity of rho(<m,K_w,l>) = rho(G) (Lemma P) would give rho(H_T) transitive, against (4.1). A Keller rho of G restricts to an admissible transitive rho of NG with rho(v) = 1. Conversely, an admissible transitive rho of NG with rho(v) = 1 factors through G. QED.

Homology does not suffice. In H_1(NG) = Z m ⊕ Z l we have [v] = ±[l], because H_1(G) = Z is generated by m and v ∈ Pi has f-degree 0. Any v = l^{±1} w with w ∈ [NG,NG] satisfies rho(v) = 1 for suitable w, whenever L ∈ [H,H]. N1 satisfies this (flag H1_compatible). So only the nonabelian word of v can kill N1. This is the rho-level form of r2-r5 step (4), with an explicit surviving witness.

Realization check (AUTHOR, elementary). The neighbourhood type of N1 (one A_2 cusp and one node) is realized by the polynomial curve t -> (t^2, t^3(t^2+a)), a != 0, which is y^2 = x^3(x+a)^2. It has a cusp at 0 and a node at x = -a. Its x-projection is 2-sheeted and monic in y, so ZvK gives G = <x1,x2 | x1x2x1 = x2x1x2, x1x2 = x2x1> = Z, since B_2 is abelian and there are no conjugations. On this curve v collapses NG onto Z, and N1 (image S_4) does not factor. The killing relation is therefore the thimble v, equivalently the braid-monodromy relations beyond the local ones. This does not settle other A_2+node one-place curves or other cusp types.

## 4. Next decisive test

(i) Lift Lemma 1: classify admissible NG models for k=1 with a general cusp T(p,q) or A_{2j}, and for k=2 with A_2 cusps at mu ≤ 9. Each survivor names a finite rho that v must kill. (ii) For each survivor type, compute v on a realizing curve (for example B4 for k=2) and test rho(v). A survivor with rho(v) = 1 on an actual class-(I) curve would be an admissible transitive rho of G, i.e. a refutation of NA_rho and a candidate for the torsion-note-19 tests T1-T3, not a counterexample by itself. The live question is whether any structural property of v (Picard-Lefschetz position relative to h_0, or the braid at infinity) forces rho(v) ≠ 1 uniformly.
