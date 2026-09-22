# Rational and elliptic fibre literature audit

22 September 2026. Astra Low first attempt. Research evidence only; no authoritative promotion. **Historical novelty: UNRESOLVED.** Observed HEAD `4af9b3310d61166869cedef5d0604475f0c13fcd`; shared changes preserved and origin fetched. Read PLAN's current two-map slice, frontier tree, mathematical-contract literature/source clauses, and the assigned source proofs and scoped reviews.

## Required correction and immediate consequence

Friedland uses **Jacobian pair to mean a noninvertible Keller map**. This definition occurs on printed p.220 and again on p.242 immediately before Corollary 5.2. Correct canonical wording:

> A noninvertible complex plane Keller map whose every first-coordinate fibre is irreducible has generic compactified first-coordinate genus at least two.

The identity map therefore does not contradict Friedland. The wording in `docs/state-of-art-and-novelty.md` must include noninvertibility when translating his terminology into this repository's convention. The broader “Jacobian pair” convention must not silently replace his definition. [Primary PDF](http://matwbn.icm.edu.pl/ksiazki/apm/apm72/apm7233.pdf).

The current elliptic-one-polar proof already proves every completed fibre integral. Every original affine fibre is a nonempty open subset of it: the sole marked point is smooth, and its punctured neighbourhood meets the original exterior cover. Thus every original fibre is irreducible and connected. This is an actual-source adapter to classical elliptic exclusions below. Its later relative-dualizing contradiction is an alternative proof, not a necessary new exclusion. Preserve the reviewed source adapter and existing validity review; make no priority claim.

## Exact applicability table

Here `g` is the generic first-coordinate genus and `k` counts **mate-polar ends**, not all punctures.

| Primary theorem/version | Exact relevant hypotheses and proof dependence | Application to current packets |
|---|---|---|
| Némethi–Sigray, author DVI, §3, pp.5–6, Corollaries 3.1–3.2 | Before either corollary, **every** fibre of `f:C^n -> C^(n-1)` is connected; `(f,g)` is Keller. Smoothness then gives irreducibility. Corollary 3.1 adds rational fibres; Corollary 3.2 forbids generic elliptic fibres. The invariant-cohomology theorem, p.2, gives zero invariants from the all-fibre condition. Rational proof constructs invariant residues; elliptic proof uses `d log(omega/dg)`. | Excludes `g1k1` after the reviewed integrality adapter. Does not alone exclude `g0k2` or `g0k3`: their special completed fibres may have two/three components and deleting nodes can disconnect the source fibre. Abstract omits the decisive all-fibre condition. |
| Friedland 1999, Theorems 2.5 and 2.11, pp.228–231; Corollary 5.2, p.242 | Primitive `f`; generic fibre rational or elliptic; polynomial `g` restricts without critical points and noninjectively outside finitely many parameters. Theorem 2.11 produces a reducible fibre via a nonzero invariant cohomology class; Theorem 2.5 identifies the obstruction. Corollary uses noninvertibility and all fibres irreducible. | Same elliptic application. Does not imply irreducibility from rational generic fibre alone. No bound on mate-polar `k` follows. |
| Lê 2008, Theorem 3.2, p.651; Corollary 3.8, p.658 | One component is rational **and simple**. §3.1, p.650 defines simplicity by degree one on **every** dicritical of that component in its compactification. Proof uses this in special-fibre geometry, negative dicritical equisingularity, and final boundary-tree cases. | `g0k2` and `g0k3` supply degree-one mate-polar sections only. Missing finite-mate horizontal components are not controlled; simplicity is not established. No direct exclusion from the current packet. Not an elliptic theorem. |
| Chau 2011, published Theorem 1, p.47, proof p.52 | Finite fibres of `F`; **all** curves `aP+bQ=0`, `(a:b) in P1`, irreducible and rational. Keller then gives invertibility. Lemma 1 counts horizontal components of the **pencil** after resolving `P:Q`; all-member irreducibility is used to force two horizontals. | A single rational coordinate or three polar sections is insufficient. Pencil horizontals are not `k`. None of the three source classes alone supplies this hypothesis. |
| Chau 2014, linked arXiv 0804.3172v3, Theorem 2, p.1; proof pp.4–5 | **Both** components have irreducible rational generic fibres. Degree/genus comparison and the rational pencil then produce one polar branch and all-fibre irreducibility. | If the actual mate is also rational, exclude the rational classes immediately. The current `g0k2/g0k3` hypotheses do not say that. Section 5's two-polar assertion is announced without proof in v3; do not import it. |

Némethi–Sigray source: [author publication index](https://www.renyi.hu/~nemethi/pub.html), [author DVI](http://www.renyi.hu/~nemethi/sigray.dvi). Entire seven-page text, theorem, proof and both corollaries read. These are author-version page numbers; printed-page alignment has not been asserted. In the elliptic proof the ratio is nonconstant because a nonconstant function on a complete elliptic curve has a pole, so its differential cannot be everywhere holomorphic. This confirms the nonzero logarithmic-class step.

Lê source: [publisher PDF](https://ems.press/content/serial-article-files/41042), [RIMS PDF](https://www.kurims.kyoto-u.ac.jp/~prims/pdf/44-2/44-2-23.pdf). Exact §3.1 definition, theorem and decisive proof through Corollary 3.8 read, including Lemmas 3.4–3.7 and final cases. Sections 1–2 were scoped for relevant hypotheses, not independently audited in full. The two multiplicity-one infinity components in Proposition 2.4 do not by themselves count all attached sections.

Chau 2011: [published PDF](https://www.impan.pl/shop/publication/transaction/download/product/85398), pp.47–53, full text and proof read. Published Theorem **1** corresponds to arXiv v3 Theorem **2**. Use published numbering.

Chau 2014: [publisher record](https://link.springer.com/article/10.1007/s10013-014-0088-9), [complete author version](https://arxiv.org/pdf/0804.3172v3). Full six-page author text read; publisher full-text comparison remains uncompleted. Version labels must remain explicit.

## Original chain and remaining access gaps

Razar 1979, Heitmann 1990/corrigendum 1993, and Lê–Weber 1995 are repeatedly cited as predecessors in the primary sources above. Their original full texts were **not obtained in this pass**; do not label those individual records FULL-READ or independently audited. Their rational all-irreducible-fibres consumer is available with complete proof in Némethi–Sigray, and the rational/elliptic obstruction in Friedland. No application here depends on an unread original theorem number.

Friedland read depth: full exact Corollary 5.2 and surrounding definitions; complete proofs of Theorems 2.5 and 2.11 and the relevant preceding monodromy setup. The other operator and resolution sections are not claimed fully audited. This suffices to resolve the terminology error, not to independently certify every theorem in that paper.

These access gaps require further primary retrieval if the controller wants every historical original FULL-READ; they do not justify replacing exact later theorem hypotheses with abstract-level summaries.

## Corrections and withdrawal checks

Chau v3, p.5 acknowledges serious mistakes in earlier versions; use v3, not the earlier stronger claims. The [arXiv version record](https://arxiv.org/abs/0804.3172) links the 2014 journal reference. [Assi 1807.03991v3](https://arxiv.org/abs/1807.03991) is explicitly withdrawn because the main argument was incomplete; it cannot close generic rationality. Heitmann's 1993 corrigendum is listed by the checked primary bibliographies and must accompany his 1990 record. Searches for corrections to Némethi–Sigray, Friedland 1999, Lê 2008 and Chau 2014 returned no correction notice in this pass; this is a search result, not proof that none exists.

## Canonical bibliography rows ready for intake

| Key | Verified bibliographic identity | Stable source / depth |
|---|---|---|
| NemethiSigray2002 | A. Némethi and I. Sigray, *On the monodromy representation of polynomial maps in n variables*, Studia Sci. Math. Hungar. **39** (2002), 361–367. | Author index/DVI above; entire author version read. DOI `10.1556/SScMath.39.2002.3-4.7` found in indexes, but publisher endpoint inaccessible: retain as metadata awaiting publisher verification. |
| Friedland1999 | S. Friedland, *Monodromy, differential equations and the Jacobian conjecture*, Ann. Polon. Math. **72** (1999), 219–249. | [DOI 10.4064/ap-72-3-219-249](https://doi.org/10.4064/ap-72-3-219-249), verified publisher record; primary PDF above; scoped proof read. |
| Le2008 | Lê Dũng Tráng, *Simple Rational Polynomials and the Jacobian Conjecture*, Publ. RIMS **44** (2008), 641–659. | [DOI 10.2977/PRIMS/1210167339](https://doi.org/10.2977/PRIMS/1210167339), verified EMS record; scoped decisive proof read. |
| Chau2011Pencils | Nguyen Van Chau, *Pencils of irreducible rational curves and plane Jacobian conjecture*, Ann. Polon. Math. **101** (2011), 47–53. | [DOI 10.4064/ap101-1-5](https://doi.org/10.4064/ap101-1-5), printed in primary PDF; full published text read. |
| Chau2014Rational | Nguyen Van Chau, *Jacobian Pairs of Two Rational Polynomials are Automorphisms*, Vietnam J. Math. **42** (2014), 401–406. | [DOI 10.1007/s10013-014-0088-9](https://doi.org/10.1007/s10013-014-0088-9), publisher verified; proof read in linked arXiv v3. |
| Razar1979 | M. Razar, *Polynomial maps with constant Jacobian*, Israel J. Math. **32** (1979), 97–106. | Primary bibliographies checked; original full text pending. |
| Heitmann1990 | R. Heitmann, *On the Jacobian conjecture*, J. Pure Appl. Algebra **64** (1990); corrigendum **90** (1993), 199–200. | Original full text pending; page-start disagreement 35/36 in indexes/citations should be resolved from original, not copied silently. |
| LeWeber1995 | Lê Dũng Tráng and C. Weber, *Polynômes à fibres rationnelles et conjecture jacobienne à 2 variables*, C. R. Acad. Sci. Paris Sér. I Math. **320** (1995), 581–584. | Primary bibliographies checked; original full text pending; no DOI asserted. |

## Reproducibility

Local primary cache outside the repository: `/tmp/jc2-lit-rational/`. HTTP rather than HTTPS was necessary for the Némethi DVI and Friedland publisher PDF. Converted DVI with `dvipdfmx`, then extracted with `pdftotext -layout`; no mathematical computation claimed.

SHA256:

```text
sigray.dvi       8532fc1d841e7419079299066594b23f98ed3b9dcf4f341523c7835010ca8a86
friedland1999.pdf 28be837836f4c6f417d8d70f9660d1273a302e7b0fd7c24b4c056db519cbb202
le2008.pdf       f2b525dee30e125f31c16d4ee18ac5245c9b2389bc4cccaa04ac2cf0b219c449
chau2011.pdf     7b9c383c280dd8fd8c7262d0c1d57aaac2ba40a450ed283f5e93443a51300c29
```

No authoritative files were edited and no commit or push was made.


Coordinator metadata follow-up: the official Crossref API resolved Némethi–Sigray DOI 10.1556/SScMath.39.2002.3-4.7 and Heitmann DOI 10.1016/0022-4049(90)90005-3 with pages 35–72; the corrigendum is DOI 10.1016/0022-4049(93)90130-L, pages 199–200. This resolves the bibliographic gaps above, not original-text access.
