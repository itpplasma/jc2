# Finite-map conductor theorem: exact curve adapter, no mixed eliminant consequence

**Disposition: precise scoped block for the requested mixed relation; an exact conductor theorem is available.** The theorem below controls the conductor of the full reduced source curve, including all factors and points at infinity after projective closure. It does not couple the two original-coordinate minimal polynomials over the m=9 target field. The obstacle is a missing hypothesis/bridge, not a counterexample to a source-quantified theorem.

## Literature check and primary source

Before searching externally, the local `literature/` inventory and full-text search contained no matching double-point/conductor source (the only local PDF is Gwozdziewicz, *Injectivity on One Line*, arXiv:alg-geom/9305008v1, which is unrelated). I then searched by the exact theorem topic/title and author names, and read the primary source PDF itself; no duplicate was added.

Steven Kleiman, Joseph Lipman, and Bernd Ulrich, “The multiple-point schemes of a finite curvilinear map of codimension one,” *Arkiv för Matematik* **34** (1996), 285–326; arXiv:alg-geom/9412010v2 (10 Jan 1996), 42-page PDF. The usable statement is Theorem 4.4, printed p. 313 (PDF p. 29); its setup is Theorem 4.2, printed pp. 309–312. [Primary paper PDF](https://www.math.purdue.edu/~jlipman/papers/m-point.pdf), [arXiv record/version](https://arxiv.org/abs/alg-geom/9412010).

The theorem assumes a finite map `f:X→Y`, with `f` a local complete intersection, locally codimension one, and curvilinear; `Y` satisfies Serre `(S_{r+1})`; and every component of `N_s` has codimension `s` for `s=1,…,r+1`. Here `N_s` is defined by the `(s−1)`st Fitting ideal of `f_* O_X`, and `Hilb_f^r` is the relative Hilbert scheme. Under these hypotheses, `h:Hilb_f^r→N_r` is finite birational and its conductor is the ideal `J_r` of `N_{r+1}` in `N_r`; also `h_* O_{Hilb_f^r}=Hom(J_r,O_{N_r})`. In particular, for `r=1`, normalization conductor is the double-point/Fitting ideal on the image, under the stated expected-codimension hypotheses. The theorem says nothing about two separately chosen primitive elements of a larger function-field extension.

## Exact m=9 adapter and its limit

For one unchanged hypothetical source pair put `F=G(P,Q)`, and take the reduced projective plane curve `C=V(F)^red⊂P²`, retaining every irreducible factor and every point over the line at infinity. Its normalization `ν:C̃→C⊂P²` is finite and birational; `C̃` is a smooth (possibly disconnected) curve, `P²` is smooth, and `ν` is curvilinear in the codimension-one sense. For `r=1`, the double locus of the full reduced image is finite, so the expected codimensions are 1 and 2. Thus the theorem applies componentwise (or to the disjoint normalization) and recovers the full plane-curve conductor, including cross-factor intersections and infinity. On a normalized branch this is precisely the intrinsic conductor order plus its intersections with every other branch. In the m=9 notation this accounts for the complete branchwise `A_B+Z_{K_B}` contribution; it must not be truncated to the two marked factors.

This adapter only normalizes the source pullback curve. The map relevant to the eliminants is instead the restriction of `(P,Q)` to a source component, with image on the nodal target cubic. Its normalization map to the target cubic can have degree `δ_B>1` and is a map of curves to curves, not a finite birational codimension-one map into a smooth surface. The whole-plane map `(P,Q):A²→A²` is not known finite in the open nonproper setting; assuming it finite would impose the missing global finiteness conclusion. The graph embedding `A²→A⁴` has codimension two and is not the codimension-one setup either.

Accordingly the theorem supplies no relation between `E_x(U,V,X)` and `E_y(U,V,Y)` in the same extension `C(x,y)/C(P,Q)`, no common multiplication table for `x,y`, and no bound on the complete factor/cofactor normal data of the two primitive equations. A source adapter would need an additional finite/birational codimension-one map whose Fitting double locus is proved to encode both primitive equations at once, together with its actual finite and infinity branches. The cited result does not construct that map. The graph-module records already show the direct differential determinant reduces to the known exact-J identity, so the conductor theorem cannot be used as a relabeling of that relation.

## Required controls and surviving scope

* The degree-46 squarefree scalar family is not a pair `(P,Q)`. At its expressly named missing pair-realization gate, `E_x`, `E_y`, and the graph algebra are undefined. It therefore neither falsifies nor verifies a theorem requiring the actual graph; do not invent a source lift. Its sharpness against scalar genus/conductor budgets remains intact.
* The polynomial non-Keller pair `Q=x^a y−1`, `P=xQ` has actual primitive equations `E_x=VX−U`, `E_y=U^aY−V^a(V+1)` and realizes the marginal eliminant budget for every `a≥1`. It fails the exact-J premise (`J=x^aQ`), so it cannot falsify a relation whose source adapter genuinely uses `J=1`. It does falsify any proposed consequence using only the two marginal eliminants / finite-map-style eliminant data without that exact-J input. This is consistent with the direct mixed-gradient formula already recorded in `continuation-mixed-gradient-20260926/result.md`.
* No `m=7` statement is transferred. The conductor identity for an actual reduced plane curve is general, but m=7 incidence and its two-output residual remain separate.

**Failed hypothesis/bridge:** no cited double-point, conductor, or polar theorem found here applies to the actual m=9 two-coordinate eliminant pair with a single finite birational codimension-one source map and all required branches. The available normalization theorem determines a known conductor ledger, not new mixed multiplication data. The requested mixed relation remains open.

Local primary PDF, exact v2 used: `literature/kleiman-lipman-ulrich-1996-multiple-point-schemes-alg-geom-9412010v2.pdf` (SHA-256 `f1cea8a235102f83bd7de78eb1a3771aef910c9c5501dee012a22ddd59f70475`).

## Follow-up test: higher multiplication data

I tested the missing mixed-information gate with the same-field power-basis
discriminant identity recorded in
`m9-joint-source-graph/cofactor-coupling/continuation-normal-extension-discriminant-20260926/result.md`.
For a genuine finite extension `L/K`, it couples the two primitive equations
through one change-of-basis matrix, so it is not a function of their marginal
characteristic polynomials alone. It still supplies no usable restriction for
the two specified controls:

* On the sharp degree-46 scalar polynomial `H_*`, there is no supplied pair
  `(P,Q)` with `H_*=G(P,Q)` and exact `J=1`. Thus `K`, `L`, the primitive
  equations, and the change-of-basis matrix are not instantiated. This is the
  named realization gate; manufacturing a lift would change the control.
* For `Q=x^a y-1`, `P=xQ`, the actual function fields coincide: in
  `K=C(P,Q)`, `x=P/Q` and `y=(Q+1)/x^a`, hence `L=K` and `mu=1`. Both
  coordinates have linear primitive equations. Their monic discriminants are
  both 1, and the one-by-one power-basis change matrix has determinant 1.
  Consequently the discriminant identity adds no mixed coefficient or
  valuation condition, despite this pair's exact marginal eliminants. Also
  `J=x^aQ`, so this is only the requested non-Keller eliminant control, not an
  exact-J counterexample.

This tests and rejects the power-basis discriminant as the needed adapter for
these controls: it is undefined at the scalar realization gate and vacuous on
the realized degree-one extension. It does not show that all mixed multiplication
classes are vacuous for an actual exact-J source. The precise remaining block is
to produce a nontrivial same-source multiplication/module invariant whose
valuation or coefficient is forced by the admitted chart equations and exact
`J=1`, while remaining defined on an actual source; neither control supplies
that missing input. No extension beyond the conductor theorem and this scoped
discriminator test is claimed.
