# Singularities of the non-proper value set of a Keller map: literature record

13 September 2026. Route/handoff record subordinate to `PLAN.md`; verified
by a web pass (gpt-5.6-luna, 58 fetches) against primary sources, each item
carrying its own confidence label. Question: does the published literature
exclude cuspidal (non-immersive) boundary parametrizations for plane Keller
counterexamples? Answer: no. Checked positive content: Jelonek's uniruled
non-proper set; Nguyen Van Chau 1999, Theorem 4.4: every dicritical
component C[phi] of the non-proper value set of a non-invertible Keller map
is a singular curve (so the immersed strata of the repository carry at
least a node); the 2004/2007/2011 forbidden forms exclude line-isomorphic
components; Orevkov and Domrina--Orevkov exclude geometric degrees 2, 3, 4.
No source proves componentwise smoothness, immersion, injectivity or the
absence of self-intersections.

Date checked: 2026-09-13. The target is a Keller map \(F=(P,Q):\mathbb C^2\to\mathbb C^2\), \(J(P,Q)\in\mathbb C^*\), assumed non-invertible. For a Keller map there are no critical values, so the finite-fibre exceptional-value set used by Chau equals the non-proper value set \(A(F)=S_F\).

## 1. Jelonek: what is actually asserted

Jelonek, *The set of points at which a polynomial map is not proper*, Ann. Polon. Math. **58** (1993), 259–266, DOI 10.4064/ap-58-3-259-266, proves in Theorem 15:

> Let \(f=(f_1,\ldots,f_n):\mathbb C^n\to\mathbb C^n\) be a dominant polynomial map. The set \(S\) of points at which \(f\) is not proper is either empty or a **uniruled hypersurface** (and the paper gives the degree bound \(\deg S\le(\prod_i\deg f_i-\mu(f))/\min_i\deg f_i\), and \(\deg f^{-1}(S)\le\prod_i\deg f_i-\mu(f)\)). Proposition 14 identifies \(S\) as the projection of the boundary of the projective closure of the graph.

In dimension two this says that \(S_F\), if nonempty, is a plane curve and is uniruled. Jelonek's definition of uniruled is generic coverage by rational curves; the 1993 paper does **not** state that each irreducible component is the image of one polynomial map \(\mathbb C\to\mathbb C^2\), and does not claim that such a map is injective or an immersion. Example 23 goes in the opposite direction: if a given curve is already “parametric” (the image of a nonconstant polynomial map), one can construct a finite-fibre map having exactly that curve as non-proper set; it is not a converse for all components.

Later Jelonek–Lasoń work makes the terminology explicit: an irreducible affine curve is “parametric” if it is the image of a nonconstant polynomial map \(\mathbb C\to\Gamma\), and the non-proper set of a generically finite map from a \(\mathbb C\)-uniruled affine variety is \(\mathbb C\)-uniruled. Their Theorem 3.2 states that for a generically finite \(f:\mathbb C^n\to\mathbb C^m\) of algebraic degree \(d\), \(S_f\) is covered by parametric curves of degree at most \(d-1\), with the bound best possible. “Parametric” still means neither injective nor immersive.

Jelonek's 2001 note, *Note about the set \(S_f\) for a polynomial mapping \(f:\mathbb C^2\to\mathbb C^2\)*, states in its introduction that \(S_f\), when nonempty, is a union of affine parametric curves, and Theorem 2.1 gives a resultant equation and a degree bound. Again, “union of parametric curves” is not a claim of injectivity, immersion, or a componentwise singularity classification.

URL(s) actually read: [Jelonek 1993 PDF](https://matwbn.icm.edu.pl/ksiazki/apm/apm58/apm5834.pdf); [Jelonek–Lasoń, arXiv:1411.5011](https://arxiv.org/abs/1411.5011); [Jelonek 2001 note (author-uploaded full text)](https://www.researchgate.net/publication/268249284_Note_about_the_set_S_f_for_a_polynomial_mapping_fC_2_C_2). **Confidence: verified full text** for the 1993 theorem and the checked 2001 note; **verified full text** for the cited later definitions/theorem (the 2014 paper was read in full enough to check the statements).

## 2. Nguyen Van Chau: component parametrizations and singularity statements

### 2.1 1999, *Non-zero constant Jacobian polynomial maps of \(\mathbb C^2\)*

Nguyen Van Chau, Ann. Polon. Math. **71** (1999), 287–310, DOI 10.4064/ap-71-3-287-310. In §4 he writes the branched/exceptional value set as

\[
 E_f=\bigcup_{[\varphi]} C[\varphi],\qquad
 C[\varphi]=\{(P_\varphi(\xi),Q_\varphi(\xi)):\xi\in\mathbb C\}.
\]

For a non-zero-constant-Jacobian map monic in \(y\), Theorem 4.4 states (notation retained):

> \(E_f=\bigcup C[\varphi]\), with (E1) \(\deg P_\varphi/\deg Q_\varphi=\deg P/\deg Q\); (E2) if \(i_\varphi>1\), then \(0\in E_\varphi\) and \((P_\varphi,Q_\varphi)(0)\) is singular on the image germ; and (E3) **every curve \(C[\varphi]\) has a singularity**.

The proof of (E3) is important: if \(C[\varphi]\) were smooth, \((P_\varphi,Q_\varphi)\) would be a regular embedding \(\mathbb C\hookrightarrow\mathbb C^2\); Abhyankar–Moh–Suzuki then forces a degree-divisibility relation contradicting (E1) after the coprime degree normalization. Thus Chau rules out smooth components in this Keller setting. He does **not** identify the singularity as a cusp, node, or any other type, and he does not assert that the displayed parametrization is injective or an immersion. A singular plane image can still come from an immersive but non-injective normalization (for example, a node), so (E3) is not a no-immersion theorem.

Remark 4.9 says that, using the reduction formula and Theorem 4.4, the branched value set can never be the image of an embedding of \(\mathbb C\), and cites his separate paper [C1] for the stronger statement that it can never be the image of a polynomial injection from \(\mathbb C\). This is a statement about the whole \(E_f\), not a theorem that every individual irreducible component has no injective parametrization. Chau also notes that irreducibility of \(E_f\) itself is conjecturally impossible as part of JC2.

For a Keller map, there are no critical values, hence \(E_f=A(F)\). Consequently Theorem 4.4 gives the strongest directly relevant positive statement found: every irreducible component is polynomially parametrized and is singular.

URLs: [official IMPAN record/PDF](https://www.impan.pl/en/publishing-house/journals-and-series/annales-polonici-mathematici/all/71/3/110837/non-zero-constant-jacobian-polynomial-maps-of); [PDF](https://matwbn.icm.edu.pl/ksiazki/apm/apm71/apm7135.pdf). **Confidence: verified full text**.

### 2.2 2004, *Note on the Jacobian condition and the non-proper value set*

The paper is Nguyen Van Chau, Ann. Polon. Math. **84** (2004), 203–210, DOI 10.4064/ap84-3-2 (the arXiv version is titled *Non-proper value set and the Jacobian condition*). Its introduction records that \(A_f\), when nonempty, is a plane curve whose irreducible components are polynomial images of \(\mathbb C\). Theorem 1 characterizes exceptional values of \(P\) by tangent lines to local branches of \(A_f\). Theorem 2 states exactly:

> The exceptional value set cannot be isomorphic to a curve composed of images of polynomial maps \(t\mapsto(t^k,q(t))\), \(k\in\mathbb N\), \(q(t)\in\mathbb C[t]\).

Corollary 3 says it cannot be a simply connected curve. These are special forbidden global shapes; they are not a general no-cusp or no-self-intersection theorem for components.

URLs: [arXiv abstract/full text](https://arxiv.org/abs/math/0408048), [journal record](https://www.impan.pl/en/publishing-house/journals-and-series/annales-polonici-mathematici/all/84/3/110837/note-on-the-jacobian-condition-and-the-non-proper-value-set). **Confidence: verified full text** (arXiv source/PDF and theorem text checked).

### 2.3 2007, *A note on singularity and non-proper value set of polynomial maps of \(\mathbb C^2\)*

Theorem 1.2 says that a dicritical series \(\varphi\) with \(a_\varphi=0,b_\varphi<0\) is either a singular series of \(f\), or precedes a horizontal series \(\psi\) of \(Q\) which is singular for \(f\). In the constant-Jacobian case there are no singular series, so the paper deduces that an \(A_f\)-component cannot be isomorphic to the affine line: by Abhyankar–Moh–Suzuki such a component would be straightenable and would produce the forbidden \(a=0,b<0\) situation. The introduction also states the degree-ratio parametrization

\[
 \xi\longmapsto(p(\xi),q(\xi)),\qquad
 \deg p/\deg q=\deg P/\deg Q
\]

for every irreducible component when \(J(P,Q)\) is a nonzero constant. No immersion or cusp exclusion is claimed.

URL: [arXiv:0710.5212](https://arxiv.org/abs/0710.5212). **Confidence: verified full text** (PDF text checked; arXiv abstract alone only summarizes the Newton–Puiseux relation).

### 2.4 2011, *Pencils of irreducible rational curves and plane Jacobian conjecture*

Nguyen Van Chau, Ann. Polon. Math. **101** (2011), 47–53, DOI 10.4064/ap101-1-5. Theorem 4 repeats the exact relevant assertion:

> If \(F=(P,Q)\) has nonzero constant Jacobian, every irreducible component of \(A_F\), if it exists, can be parametrized by \(t\mapsto(\varphi(t),\psi(t))\), \(\varphi,\psi\in\mathbb C[t]\), with \(\deg\varphi/\deg\psi=\deg P/\deg Q\). In particular \(A_F\) can never contain a component isomorphic to the line \(\mathbb C\).

The main theorems of the paper concern invertibility when a pencil \(aP+bQ\) consists of irreducible rational curves; they do not assert smoothness, immersion, injectivity, or absence of cusps for \(A_F\).

URLs: [arXiv:0905.3939](https://arxiv.org/abs/0905.3939); [IMPAN journal record](https://www.impan.pl/en/publishing-house/journals-and-series/annales-polonici-mathematici/all/101/1/85398/pencils-of-irreducible-rational-curves-and-plane-jacobian-conjecture). **Confidence: verified full text** (Theorem 4 and the main statements were checked).

### 2.5 Chau's 1999 “A remark on Vitushkin's covering”

Theorem 1.1 states:

> If \(f\) has nonzero constant Jacobian and there is a curve \(\Gamma\) homeomorphic to \(\mathbb C\) such that \(f:\mathbb C^2-f^{-1}(\Gamma)\to\mathbb C^2-\Gamma\) is an unbranched covering, then \(f\) is bijective.

The proof uses the Zaidenberg–Lin theorem to put a curve homeomorphic to \(\mathbb C\) into the quasihomogeneous form \(t\mapsto(t^n,t^m)\), \(\gcd(n,m)=1\). This excludes the special whole-exceptional-set/homeomorphic-line configuration, not cusps on arbitrary individual components.

URLs: [official article page](https://math.ac.vn/acta/1999-volume24/1); [full PDF](https://math.ac.vn/uploads/files/9901109.pdf). **Confidence: verified full text**.

## 3. Vitushkin, Orevkov, and Domrina–Orevkov

The 1975 Vitushkin reference is A. G. Vitushkin, “On polynomial transformation of \(\mathbb C^n\),” in *Manifolds (Tokyo 1973)*, University of Tokyo Press (1975), 415–417. The primary source checked here is Orevkov's detailed 1987 paper, which says Vitushkin constructed a **three-fold simplicial (not analytic)** branched covering of \(\mathbb C^2\) satisfying the desired conditions except algebraicity of the branch set. This is not a theorem about singularities of \(A(F)\) for a polynomial Keller map.

Orevkov, “On three-sheeted polynomial mappings,” *Mat. Zametki* **42** (1987) (English translation), proves Theorem 1.1: the Jacobian of a two- or three-sheeted polynomial map \(\mathbb C^2\to\mathbb C^2\) cannot be a nonzero constant (equivalently multiplicity \(N\ne2,3\)). In the \(N=3\) analysis he proves the relevant branch/ramification curve is nonsingular/isomorphic to \(\mathbb C\) in the low-sheet configuration and invokes Abhyankar–Moh–Suzuki; this is a low-degree contradiction, not a general smoothness theorem for all non-proper curves. Lemma 5.3 specifically says that when an irreducible line has multiplicity \(N-1\), its image is a nonsingular curve, again under that multiplicity hypothesis.

Domrina–Orevkov, “On four-sheeted polynomial mappings of \(\mathbb C^2\) into itself. I. Irreducible ramification curve,” *Mat. Zametki* **64** (1998), 847–862 (English *Math. Notes* 64, 732–744), states in its abstract that no four-sheeted polynomial map with nonzero constant Jacobian exists when resolution at infinity leaves only one added non-point, non-infinity curve. Part II (2000) states the unconditional conclusion that there are no four-sheeted polynomial mappings \(\mathbb C^2\to\mathbb C^2\) with nonzero constant Jacobian. Neither paper gives a theorem that arbitrary Keller \(A(F)\)-components are smooth, immersed, unicuspidal, or free of self-intersections.

URLs: [Orevkov 1987 full PDF](https://www.math.univ-toulouse.fr/~orevkov/jc86.pdf); [Domrina–Orevkov I MathNet record](https://www.mathnet.ru/eng/mzm1464); [Domrina 2000 record](https://geodesic.mathdoc.fr/item/MZM_2000_67_2_a4/). **Confidence: verified full text** for Orevkov 1987; **abstract or review only** for Domrina–Orevkov I and II (the official records/abstracts were read; a complete journal text was not available in this run).

The often-cited “Vitushkin, Mat. Zametki 2004” attribution could not be verified. MathNet's author bibliography for A. G. Vitushkin lists his 2004 item as “On Hilbert's thirteenth problem and related questions,” while the Jacobian-related article in *Mat. Zametki* 75 (2004), issue 5, is A. S. Bystrikov, “On Linear Chains of Blow-Ups Related to the Jacobian Conjecture.”

URLs: [Vitushkin MathNet bibliography](https://www.mathnet.ru/rus/person11659); [MathNet 2004 issue/article record](https://www.mathnet.ru/eng/mzm?vol=75&issue=5). **Confidence: verified official index; the alleged Vitushkin 2004 paper is not verified and appears misattributed.**

## 4. One place at infinity, cusps, and classical curve theorems

No checked source states that a Keller non-proper set is a union of smooth, unicuspidal, or rational-cuspidal components. Chau's 2003/2004 theorem gives the **whole** \(A_F\) one point at infinity and Newton–Puiseux expansions for its irreducible branches there, of the form \(u=c\,v^{d/e}+\) lower terms (with the stated degree normalization). This does not by itself say that every irreducible component has only one branch at that point: “one point at infinity” is weaker than “one place at infinity” componentwise. In either formulation, control at the line at infinity does not imply smoothness in the affine part.

Abhyankar–Moh–Suzuki (S. S. Abhyankar and T. T. Moh, “Embeddings of the line in the plane,” *J. reine angew. Math.* **276** (1975), 148–166, DOI 10.1515/crll.1975.276.148) says that a **polynomial embedding** \(\mathbb C\hookrightarrow\mathbb C^2\) is rectifiable by a polynomial automorphism (its image is a coordinate line). This theorem applies only after one knows smoothness/regularity and injectivity. It cannot be applied to a cusp parametrization such as \(t\mapsto(t^2,t^3)\), whose derivative vanishes at \(0\).

Zaidenberg–Lin, “An irreducible simply connected algebraic curve in \(\mathbb C^2\) is equivalent to a quasi-homogeneous curve,” *Soviet Math. Dokl.* **28** (1983), 200–204, gives the global classification of an irreducible affine curve homeomorphic to \(\mathbb C\): after a polynomial automorphism it is quasihomogeneous, represented in the standard parametrization \(t\mapsto(t^n,t^m)\), \(\gcd(n,m)=1\). Such a curve can itself be cuspidal when \(n,m>1\); therefore this theorem is not a no-cusp result.

Modern rational-cuspidal-curve work is about arbitrary projective curves, not Keller boundary curves. Koras–Palka, *The Coolidge–Nagata conjecture*, arXiv:1502.07149, states the exact projective result: every complex rational cuspidal curve \(E\subset\mathbb P^2\) is Cremona equivalent to a line. This is a birational classification statement and does not make \(E\) smooth or immersed. A separate Koras–Palka result, arXiv:1905.11376, states that a projective-plane curve homeomorphic to the projective line has at most four singular points (with a classified degree-5 equality case); Palka–Pełka study rational cuspidal curves and their complements. None of these results, as checked, contains a hypothesis identifying the curve with \(A(F)\) of a non-invertible Keller map or concludes that such an \(A(F)\) component is smooth/immersed.

URLs: [Abhyankar–Moh journal record](https://www.degruyterbrill.com/document/doi/10.1515/crll.1975.276.148/xml); [Zaidenberg–Lin discussion/arXiv survey](https://arxiv.org/abs/math/0507136); [Koras–Palka, Coolidge–Nagata](https://arxiv.org/abs/1502.07149); [Koras–Palka, at most four singular points](https://arxiv.org/abs/1905.11376); [Palka–Pełka](https://arxiv.org/abs/1609.03992). **Confidence: verified full text** for the AMS use and Chau's quoted Zaidenberg–Lin consequence; **abstract or review only** for the modern Koras–Palka/Palka–Pełka statements.

## 5. What is not known from the checked literature

No checked paper proves that every irreducible component of \(A(F)\) for an arbitrary non-invertible plane Keller map is smooth, that its polynomial parametrization is an immersion, that it is injective, or that it has no affine self-intersections. Chau 1999 actually proves the opposite of smoothness: every component \(C[\varphi]\) in his dicritical decomposition has a singularity. The papers exclude special global cases (whole exceptional set a line/homeomorphic \(\mathbb C\), the forms \(t\mapsto(t^k,q(t))\), and low-sheet multiplicities \(2,3,4\)); those exclusions do not classify the remaining singularities. In particular, “one point/place at infinity,” “rational,” and “polynomially parametrized” do not exclude an affine cusp or a non-immersive parametrization.

**Verdict.** The literature checked does **not** already exclude cuspidal boundary parametrizations for Keller maps. It establishes polynomial parametrizations, one point at infinity, fixed degree-ratio constraints, and (Chau 1999) singularity of every dicritical component, while ruling out several special whole-set and low-sheet configurations. It does not establish a componentwise no-cusp, immersion, injectivity, or no-self-intersection theorem; hence cuspidal/non-immersive \(A(F)\)-components remain unexcluded (and the unrestricted plane JC2 target remains open).
