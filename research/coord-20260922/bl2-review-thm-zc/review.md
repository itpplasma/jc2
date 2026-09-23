# Fresh independent review of Theorem ZC (docs/zero-correction-cyclic-germs.md)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE. First checkpoint (s.2-s.3): PASS. No bad bridge found in s.1-s.5.
- SCOPE: every boundary point z of the full normalization X of an ORIGINAL plane Keller map F:A^2->A^2 over C, with b=ell-e*k=0 at z. Conclusion: X is smooth at z, E and C are smooth, k=1 and ell=e, and the germ is (u,w)->(u^e,w). Imported inputs: Orevkov jc86 Lemma 2.1 (statement read on primary text p.2, proof on p.4; Lemma 2.2's induction not re-audited); budget doc item 1 (the Z_j are pairwise disjoint) and (B5); good-neighbourhood/conical structure; the Milnor fibration; normal extension of finite covers.
- CONSUMERS COVERED: bb6 R2 "D' has only smooth branches" (research/coord-20260922/bb6-r4-f2-smallest/proof.md l.157), and bb7 s.4 dropping the cusp partners (V)/S5c/S4c and a1=0 (research/coord-20260922/bb7-r4f2-mu11-shared/proof.md l.21, l.80, l.82). Both are now UNCONDITIONAL on ZC at this scope.
- NOT COVERED: nodal or tacnodal D' (these have smooth branches, and ZC says nothing about how branches meet); (L); mu>=12; global gluing; JC2.
- BASE: HEAD 0e45682c7cd22def94ad3639b283b066cdb3e710. Reviewed file sha256 3b8452189a68878f8ea5bc0593e8bac913e15ba31bd7800ec7da5a20345ab8da (116 lines).
- ORACLE: zc_oracle.py (sha256 3460ccb5...), log zc_oracle.log. It uses sympy: Groebner singular locus and fibre lengths of the controls, Reidemeister-Schreier on the trefoil index-2 subgroup (H1 = Z+Z/3) cross-checked by Fox calculus (|Delta(-1)|=3), Smith forms of endpoint-chain plumbing groups (H1 = Z open end, finite closed end), and the fold-cusp and A_{n-1} separation controls.
- CONTROLS: the s.6 germ and w^2=x^2-y^3 fail at l.78 (the l.44 input). The new A_{n-1} separation control fails at l.68. The fold cusp fails the hypothesis b=0 (b=1). Details in s.3.
- EDITORIAL (non-blocking): l.68 asserts "no other boundary component in this local summand" without a citation, yet the assertion is load-bearing (control E). Cite budget item 1 or Orevkov 2.1(a),(c). The l.74 phrase "and from its endpoint complement" is superfluous, because normality alone gives connectedness.
- REGISTRY GAP: docs/literature-statements.yaml has no entry for Orevkov Lemma 2.1, and the results registry has no ZC row. The coordinator should add both.
- NOVELTY: not certified. ZC is a short extension of Orevkov's Lemma 5.2 (ell=e) to ell=e*k. No independent literature source for it was found.

## 1. Checkpoint: s.2-s.3 and where the endpoint input enters

**Primary-text check of s.2 (l.38).** Orevkov, jc86 (literature/orevkov-1986-degree-2-3.pdf), s.1 assumes only a locally invertible
polynomial f:C^2->C^2. Lemma 2.1 (p.2): X~ may be chosen so that each connected component K of L_FC = L - L_inf satisfies (a) K meets
L_inf in one point p, and f(K-p) lies in C^2; (b) K is a linear chain l_1..l_k with p on l_k; (c) l_k is non-constant and l_1..l_{k-1}
are constant. The proof (p.4) uses only Lemma 2.2 on the polar divisors of f1 and f2. It applies to the actual row with no extra hypothesis,
and it comes before any degree restriction. The author's paraphrase at l.38 is accurate.

**Reconstruction of l.40.** X~_Y = f^{-1}(C^2) -> Y is proper. Its Stein factorisation is normal, finite and birational over Y with
field C(x,y), so it is the integral closure X. The contracted curves are exactly the f-constant ones. Take z0 in E, the image of l_1..l_{k-1}
(which is connected, so its image is one point). By Zariski's main theorem the fibre over z0 is connected. So no further point of l_k lies over z0,
and the fibre is exactly l_1 u..u l_{k-1}. Chains in other components K' lie over other points. Near z0 the pair is therefore an SNC chain
with the strict transform l_k of E meeting only l_{k-1}, the END of the exceptional chain, transversally at a point on no other
component. At every other point of E the map X~_Y -> X is a local isomorphism, so X and E are smooth there (the empty-chain case). l.40 holds.

**l.44-50 (local group).** For an open end, the relations a_{i-1}a_{i+1}=a_i^{b_i} (i=1..r, a_0=1) with a_{r+1} free (the E-meridian)
solve every a_i in terms of a_1, so the group is cyclic. The oracle confirms H1 = Z for random chains, whereas closing the end gives a
finite lens-space H1 [chain rows]. Identifying the plumbing complement with X_z - E for X_z = pi^{-1}(B) is the standard fact that the
good-neighbourhood systems of an isolated pair (Durfee) agree. The author invokes this at l.52. Acceptable.

**s.3.** (ZC2) is the budget identity (B5) verbatim (normalization-boundary-budget.md s.5). It requires every non-E point of X_z over a
generic point of C to lie in U. That holds because E is the only boundary curve through z, by budget item 1 or by Orevkov 2.1(a),(c): each K has
exactly one dicritical. Given b=0, any second curve of pi_z^{-1}(C) through z dominates C and contributes to the retained count, which gives (ZC3).
Then pi_z^{-1}(B-C) = X_z - E. This is finite, and it is unramified because it lies in U (l.68). So (ZC4) is a finite covering of degree ell. It is
connected because X_z is a normal, hence locally irreducible, germ. VALID.

**Where the plane input enters (answer to the checkpoint).** There are two load-bearing places.
(i) The ENDPOINT input: Orevkov 2.1(b),(c) at l.38-40, turned into pi_1(X_z-E)=Z at l.44 and consumed at l.78 (the first sentence of s.4).
(ii) SEPARATION: the uniqueness of the dicritical in K (Orevkov 2.1(c)), or budget item 1, used at l.58 and l.68.
Both are justified on the actual row, because R4 f=2 mu=11 concerns a hypothetical original Keller map, to which Lemma 2.1 and
budget item 1 apply unconditionally.

## 2. s.4-s.5
s.4. (ZC4) makes pi_1(X_z-E)=Z a subgroup of index ell in pi_1(B-C), the link group of the irreducible plane branch C. If C were singular,
the Milnor fibration would give a normal free subgroup F_{2g}, 2g=mu(C)>=2, with quotient Z. The intersection of this subgroup with a
finite-index cyclic subgroup would be a finite-index cyclic subgroup of F_{2g}, which Schreier's rank formula forbids. So C is smooth. VALID.
s.5. With C={r=0}, the group pi_1(B-C) is Z, so the connected degree-ell cover is u->u^ell. X_z is normal and finite over B, so it is the
normalisation of B in that cover (Grauert-Remmert) and is isomorphic to {(u,w)}. E={u=0} maps isomorphically to C. Hence the index is ell=e and
k=1 (compare the generic transverse index). The converse holds trivially. VALID.

## 3. Hostile controls (each fails at a named line)
- s.6 germ X0={w^2=r^3-s^2} and the bl1 germ {w^2=x^2-y^3}. The oracle gives ell=2, e=2, k=1, b=0, a singular locus of the origin only,
  and a cuspidal branch. (ZC2)-(ZC4) all HOLD, since X0-E0 -> B-C0 is the connected double cover. The germ FAILS at l.78: pi_1(X0-E0) is the
  index-2 subgroup of the trefoil group, with H1 = Z+Z/3 (Reidemeister-Schreier; the Fox value |Delta(-1)|=3 agrees). This group is not Z,
  so l.44 is false for (X0,E0): E0 is the image of a NON-axis line in C^2/mu_3 and is not an endpoint curvette. The failing line is the
  plane-endpoint input, as the task requires.
- A_{n-1} separation control (new; oracle row [sep]). X={uv=r^n} -> (u,v). E1={u=r=0} IS an endpoint curvette (the image of the axis in C^2/mu_n,
  where pi_1(X-E1)=Z holds), and b=0 at the origin, yet X is singular. It fails at l.68: pi is also ramified along E2={v=r=0} through
  the origin, so (ZC4) is not unramified. This is exactly the separation input (ii), and it is justified on the plane by budget item 1
  and Orevkov 2.1(c). The endpoint input alone is therefore not sufficient. l.68 should cite (ii) explicitly.
- Fold cusp W=(z^3+wz,w). ell=3, e=2 and k=1, and the fibre over the cusp factors as (z-s)^2(z+2s), so b=1. The hypothesis b=0 fails
  at (ZC2)-(ZC3), l.60-64. This agrees with ZC's corollary that a singular selected branch has b>=1 (l.32).
- Punctured plane C*xC, e.g. (x,y)->(x^2,y). The source is not A^2, so Orevkov 2.1 fails at l.38. The local conclusion happens to hold
  there (smooth, e=2, b=0). ZC proves no invertibility, so this control contradicts nothing.
- Danielewski etale maps A^2->Y_(l+1). The target is not A^2 (l.8), and Orevkov's regularisation to P^1xP^1 via Lemma 2.2 (l.38) needs
  polynomial f1 and f2 on C^2. The map is excluded at l.8/l.38. Nothing global is claimed.
- Briancon. There is no Jacobian mate, hence no F. It fails at l.8.
- RK maps (e.g. G1 in research/coord-20260922/r1-rk-controls-t123). These are rational maps on Omega, not polynomial maps on C^2, so they fail at l.8/l.38.
- 3D control (docs/control-normalization.md, Theorem C). ZC uses dimension two at l.38-40 (point blowups of P^2, a curve boundary with
  chains), at l.44-50 (the complement of a curve in a surface germ is a knot complement in a 3-manifold), and at l.80 (plane-branch Milnor
  fibre). In the 3D control the boundary is a surface. Its generic fold points satisfy the analogous conclusion, and its triple-root
  stratum has b>0, so the hypothesis fails there. ZC is a local statement and does not make the control invertible: no dimension-free
  step of ZC over-proves.

## 4. Actual-source applicability
bb6 R2 at mu=11: E' has (e',f')=(2,1) and sum b' <= 2-e'f' = 0, so b'=0 at EVERY point of E'. The budget's b (budget doc (B5)) is ZC's b.
Since f'=1, psi' is an isomorphism A^1 -> D'^nu, so every branch of D' at every point is the selected branch of some t. ZC then
makes every branch of D' smooth, which is exactly the claim at l.157. The bl1 cusp cost "ell=2, b'=0 at a D' cusp point" is thereby
impossible. bb7 s.4 (l.21, l.80, l.82) drops the cusp-type partners (V), S5c, S4c and a1=0 for the same reason. That is COVERED. The branch
types bb7 keeps (A_1, A_3, A_5, D_4: smooth branches) are consistent with ZC, which leaves open how smooth branches meet (l.32).

## 5. Files
review.md (this file), zc_oracle.py, zc_oracle.log, proof.md (harness card). docs/ was not edited, and nothing was staged or committed.
