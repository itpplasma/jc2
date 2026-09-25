# W16 pair stabilizer: faithful descent and an involution bridge

25 September 2026. **PROVED GENERAL LEMMA; SELECTED FIBRATION BRIDGE NARROWED, NOT CLOSED.** For every actual polynomial Keller pair, the source automorphism stabilizer of its literal target ring acts faithfully on that ring. Consequently a source involution cannot disappear on the target. For the reviewed selected control \(\phi_m\), actual ring stabilization would force a target reflection satisfying explicit equivariance, Jacobian, fixed-curve, and normalization-branch constraints. I do not prove that such a target reflection is impossible for the selected actual pair, or that any such source involution preserves \(\mathbb C[x]\).

## Carrier and hypotheses

Let \(S=\mathbb C[x,y]\), \(F=(P,Q):\mathbb A^2\to\mathbb A^2\) be an actual polynomial map with \(J(P,Q)=\kappa\in\mathbb C^*\), and let \(R=\mathbb C[P,Q]\subset S\), \(K=\operatorname{Frac}(R)\), \(L=\operatorname{Frac}(S)\). The Jacobian criterion makes \(P,Q\) algebraically independent, so \(R\simeq\mathbb C[U,V]\). Since \(L/K\) is finitely generated algebraic, it is finite and separable. No properness, finiteness of the polynomial map, or Jacobian conjecture conclusion is assumed.

Write
\[
G=\{\phi\in\operatorname{Aut}_{\mathbb C}(S):\phi(R)=R\}.
\]
The restriction map is \(\rho:G\to\operatorname{Aut}_{\mathbb C}(R)\). The literal embedding \(R\subset S\) is retained throughout.

## Theorem: the pair-stabilizer descent has trivial kernel

**Claim.** \(\ker\rho=1\). Equivalently, an automorphism of the source preserving \(R\) is uniquely determined by its induced automorphism of the target coordinate ring. In particular, if \(\phi\in G\) has finite order and \(\rho(\phi)=1\), then \(\phi=1\).

**Proof.** An element in the kernel fixes \(K\) pointwise. The natural action on \(L\) embeds the kernel in \(\operatorname{Aut}_K(L)\), a finite group of size at most \([L:K]\). Thus every kernel element \(\phi\) has finite order.

Every finite-order polynomial automorphism of \(\mathbb A^2_{\mathbb C}\) has a fixed point. Here is the plane-specific input and its reduction. The Jung–van der Kulk amalgam decomposition is \(\operatorname{Aut}(\mathbb A^2)=A*_C B\), with \(A\) affine and \(B\) triangular (the project registry entry `LAMY-JUNG-AMALGAM` in `docs/literature-statements.yaml` identifies Lamy, *A geometric proof of Jung’s Theorem*, Theorem 2 p.1 and §4.2 p.15, and records “primary-statement-and-proof” checked. Read-depth limitation for this capsule: no local Lamy PDF was present in `literature/`, and I relied on that existing registry record rather than re-opening the primary source; the amalgam statement is an inherited literature premise here, not a fresh primary-source audit). A finite cyclic subgroup acting on its Bass–Serre tree fixes a vertex after barycentric subdivision; hence a finite-order element is conjugate into \(A\) or \(B\). A finite-order affine transformation has a fixed point by averaging the orbit of any point. A triangular transformation has form \((x,y)\mapsto(a x+p(y),b y+c)\), after possibly interchanging coordinates. Its finite-order base map \(y\mapsto by+c\) has a fixed value \(y_0\); on that invariant fiber the induced finite-order affine map \(x\mapsto ax+p(y_0)\) has a fixed point. Conjugation preserves existence of a fixed point.

Choose a fixed point \(z\) of \(\phi\). Since \(\phi\) fixes \(P,Q\), \(F\circ\phi=F\). Differentiating at \(z\) and using \(dF_z\) invertible gives \(D\phi_z=I\). A finite-order holomorphic germ with identity derivative is identity: if its first nonzero term beyond the identity has homogeneous degree \(d\), the degree-\(d\) term of its \(N\)-th iterate is \(N\) times that term, nonzero in characteristic zero. Thus the germ, and hence the polynomial automorphism, is identity. This proves the claim. □

This proves injectivity only; it gives no description of the image \(\rho(G)\), and no fibration preservation.

## Exact constraints if the reviewed involution stabilizes an actual \(R\)

Take the reviewed source involution
\[
\phi_m(x,y)=(-x-2y^m,y),\qquad m\ge1,
\]
which preserves the selected \(q=1,e=2,n=3,\beta(w)=w\) marked valuation but moves \(\mathbb C[x]\). Suppose, as an additional unproved hypothesis, that \(\phi_m(R)=R\). Let \(\tau\in\operatorname{Aut}(\mathbb A^2_{U,V})\) be its induced target automorphism, defined by \(\tau^*|_R=\phi_m^*|_R\). Then:

1. **Exact equivariance:** \(F\circ\phi_m=\tau\circ F\). The injectivity theorem implies \(\tau\ne1\), and since \(\phi_m^2=1\), also \(\tau^2=1\).
2. **Jacobian:** \(J(\tau)\equiv-1\). Indeed \(J(F\circ\phi_m)=\kappa(-1)\), whereas \(J(\tau\circ F)=J(\tau)(F)\kappa\); dominance of \(F\) gives the identity on the whole target. (In general, for any \(\phi\in G\), its induced \(\tau\) satisfies \(J(\tau)\equiv\det D\phi\).)
3. **Fixed-curve differential:** In source coordinates \(z=x+y^m,y\), \(\phi_m(z,y)=(-z,y)\), with fixed line \(L_m=\{z=0\}=\{x=-y^m\}\). Thus \(F(L_m)\subset\operatorname{Fix}(\tau)\), and at every \(p\in L_m\), \(D\tau_{F(p)}\) is conjugate via \(dF_p\) to \(\operatorname{diag}(-1,1)\). In particular \(F|_{L_m}\) is nonconstant and immersive and its image is a curve in the target fixed locus. No target linearization is asserted.
4. **Finite-normalization branch constraint:** Let \(A\) be the integral closure of \(R\) in \(L\), and let \(\nu:\operatorname{Spec}A\to\operatorname{Spec}R\) be its finite normalization map. Since \(S\) is normal and \(R\subset S\), every element of \(A\) is integral over \(S\) and lies in \(L=\operatorname{Frac}(S)\), hence \(A\subset S\). Thus the actual source morphism factors lawfully as \(\operatorname{Spec}S\to\operatorname{Spec}A\xrightarrow{\nu}\operatorname{Spec}R\). The field action induced by \(\phi_m\) preserves \(A\), because it carries monic equations over \(R\) to monic equations over \(R\), and the factorization is \(\tau\)-equivariant. Therefore the non-étale locus (in particular its branch divisor) of \(\nu\) is \(\tau\)-invariant. This imposes a constraint on the actual finite normalization map; it does not make the source-to-normalization map finite.

These are genuinely additional consequences of \(\phi(R)=R\) beyond the reviewed source-ring-plus-valuation control: a nontrivial target involution must exist, with determinant \(-1\), the displayed fixed-curve tangent representation, and compatible action on the finite normalization and its branch locus. None follows from \(\phi_m\in\operatorname{Aut}(S)\) and \(\phi_m(v)=v\) alone.

## Relation to the chart and precise remaining bridge

The exact marked beta-orbit result applies only after \(\mathbb C[x]\) is preserved. It classifies transformations \(x\mapsto ax,\ y\mapsto by+h(x)\), but does not establish this premise. The present theorem rules out a different gap: a nontrivial source symmetry of an actual pair cannot be invisible on \(R\). It does not show that the visible target involution is impossible or that its source lift preserves the selected fibration.

**First checkpoint.** For a named actual selected pair \(F\), write it in \((z,y)=(x+y^m,y)\) and test the exact polynomial identities
\[
F(-z,y)=\tau(F(z,y)),\quad \tau^2=1,\quad J(\tau)=-1,
\]
then compare the induced target fixed curve and normalization branch divisor with those computed from that same \(F\). Excluding all such \(\tau\) would rule out this particular \(\phi_m\); finding one gives an actual three-way control and disproves an unconditional fibration-preservation bridge. The identities are pair-specific, so no surrogate \(R\) is admissible.

**Hostile control / falsifier.** The reviewed \(\phi_m\) already preserves \(S\) and the selected marked valuation while moving \(\mathbb C[x]\). Any proof that uses only those two data is falsified. It is not an actual-pair counterexample until literal \(\phi_m(R)=R\) is verified. Conversely, any claimed nontrivial pointwise kernel for an actual Keller pair falsifies the theorem above; its proof checkpoint is the finite-order fixed-point lemma followed by the invertible differential at the fixed point.

**Stop condition.** Stop at the displayed pair-specific equivariance/branch checkpoint unless either (i) a concrete actual admitted pair and exact \(\tau\) are produced, or (ii) an argument excludes all candidate \(\tau\) for that pair. No arbitrary-target-ring construction, target linearization, source fibration classification, or JC2 conclusion is supplied here.

## Frozen inputs and provenance

Base commit: `5dbb226b9f7143bef11317388d5f2f844c87bd3f`. Initial `git diff --binary HEAD` SHA-256: `f4917bcfcb4621bb14ef8646b6601414b7e4e258b2db4a9d727791036d411934`. The exact input hashes are recorded in the sibling `freeze.json`. Existing unrelated shared-tree edits were preserved. Only this child directory was written. No CAS, finite search, external download, commit, push, or promotion was used.
