# Independent Luna Low review: pair-stabilizer descent

25 September 2026. Fresh independent audit of the frozen `pair-stabilizer` packet. This review does not edit the author packet or authoritative proof state.

## Frozen input and provenance

- Candidate: `../result.md`.
- Frozen base: `5dbb226b9f7143bef11317388d5f2f844c87bd3f`.
- Candidate SHA-256: `e50fe7d04e16e496bcb479a75452a83c309d8349d29f91f731ead04e0bc2adef`, matching the child freeze and final-provenance record.
- Live `main` is `7780bc1ca9b4e31a2990592e04a98e46a3de68cf`, three commits beyond the frozen base. It equals `origin/main`; the candidate remains reviewed against its recorded base. The input manifest's `docs/proof-graph.yaml`, `docs/literature.md`, and `docs/literature-statements.yaml` have since drifted. Other frozen inputs checked here match their recorded hashes. The frozen base remains an ancestor of live `main`.
- Read the frozen input manifest and the frozen literature registry/ledger. The result candidly labels its original use of `LAMY-JUNG-AMALGAM` as registry-only. I independently reopened Lamy's author's English translation and checked Theorem 2 (p. 1) and §4.2 (pp. 15–16): the stated amalgam structure of the affine and elementary/triangular subgroups is the cited input. No target involution linearization or source-lift statement was imported.

## VERDICT

**PASS** for the faithful-stabilizer theorem and the explicitly conditional involution consequences. No unsupported transfer found in the stated scope.

## Reviewed claims

### 1. Finite extension and finite kernel

For the actual Keller map, the nonzero Jacobian implies algebraic independence of (P,Q) in characteristic zero, so (R\cong\mathbb C[U,V]) and both (K=\operatorname{Frac}(R)) and (L=\mathbb C(x,y)) have transcendence degree two. Since (L/K) is finitely generated and algebraic, it is finite; characteristic zero makes it separable. A kernel element fixes (K) pointwise and its induced field automorphism is faithful on (L=\operatorname{Frac}(S)), so the kernel embeds in the finite group \(\operatorname{Aut}_K(L)\). Thus each kernel element has finite order. This uses neither finiteness nor properness of (F\).

### 2. Finite-order plane-automorphism fixed point

The projective argument has the needed subgroup orientation: a finite cyclic group acting on the Bass–Serre tree of (A *_C B) fixes a vertex after barycentric subdivision, and a vertex stabilizer is conjugate to one of the affine or triangular factors. The affine case has a fixed point by averaging an orbit. In the triangular case, the finite-order affine base map on the (y)-line has a fixed value (y_0); its invariant fiber carries a finite-order affine map in (x), which has a fixed point. Conjugation preserves fixed-point existence. The hypotheses are over \(\mathbb C\), as required. The cyclic tree action and fixed-point arguments are supplied in the packet rather than attributed to Lamy.

### 3. Fixed-point germ and injectivity

At a source fixed point (z), differentiating (F\circ\phi=F) gives (dF_z D\phi_z=dF_z); the Keller differential is invertible, hence (D\phi_z=I). For a finite-order holomorphic germ tangent to identity, the first nonzero homogeneous term of the difference from the identity would be multiplied by the order under iteration, contradicting finite order in characteristic zero. If there is no such term, the germ is identity. Equality on a neighborhood implies equality of the polynomial automorphism. This closes the kernel argument without a global linearization theorem.

### 4. Consequences under the actual-ring-stabilization hypothesis

The packet keeps \(\phi_m(R)=R\) as an additional hypothesis. Under it, restriction defines \(\tau^*|_R=\phi_m^*|_R\), giving exact equivariance with the stated pullback convention. Since \(\phi_m^2=1\), \(\tau^2=1\); the faithful-kernel theorem makes \(\tau\ne1\). The chain rule and dominance of (F) give (J(\tau)\circ F=-1), hence the polynomial identity (J(\tau)\equiv-1).

The change (z=x+y^m) conjugates \(\phi_m\) to \((z,y)\mapsto(-z,y)\), so its fixed line and differential are exactly as stated. Equivariance fixes the image pointwise under \(\tau\); invertibility of (dF) conjugates the tangent involutions and shows the restriction of (F) to that line is immersive and nonconstant. No target linearization follows or is needed.

For normalization, every element of (A\), the integral closure of (R) in (L), is integral over (S) and lies in (L). Since (S\) is normal, (A\subseteq S\), so the factorization through \(\operatorname{Spec}(A)\) is legitimate. The field automorphism induced by \(\phi_m\) preserves (A) because it preserves (R); thus the normalization map is equivariant and its non-étale locus, including any branch-divisor support, is \(\tau\)-invariant. This does not assert that \(\operatorname{Spec}(S)\to\operatorname{Spec}(A)\) is finite.

## Scope boundary

The theorem establishes faithful action for the source automorphism stabilizer of the literal ring (R=\mathbb C[P,Q]\) of any actual polynomial Keller pair. It does not establish that the selected \(\phi_m\) stabilizes any actual (R\), and it gives no proof that \(\phi_m\) preserves \(\mathbb C[x]\). Consequently it neither constructs an actual target involution for a selected pair nor closes the selected fibration bridge, chart classification, or JC2. The packet states these limits correctly. No first bad bridge found within the requested scope.
