# Literature read depth and access record

All downloads and extracts are confined to this owned directory, overriding
the usual contract's literature/ download location. No library file was edited.
The local literature inventory had no matching BMY/classification PDF.

## Primary text actually read

**VERIFIED — Langer statement/hypothesis read, not a reconstruction of its
proof.** Adrian Langer, *Logarithmic orbifold Euler numbers of surfaces with
applications*, arXiv math/0012180v1, 19 December 2000.
[Primary PDF](https://arxiv.org/pdf/math/0012180v1).
Read printed p.2 Theorem 0.1, p.12 Corollary 3.7 and its proof, p.15
Theorem 4.9 statement and opening proof, p.16 Theorem 5.1 and Corollary 5.2,
p.17 Proposition 6.1/Corollary 6.2, plus the introduction.
Exact local PDF and pdftotext extract are frozen. This is the preprint
version, not a claim to have checked every page of the 2003 journal text.

Theorem 0.1 requires: normal projective surface, boundary coefficients
between zero and one, log canonicity, and an effective multiple of K+D.
Its conclusion is about the raw square (K+D)^2. It does not identify that
square with the log volume on an arbitrary blowup. Corollary 5.2 contains
the negative-part correction with coefficient 1/4, not the stronger
positive-part inequality P^2<=3e. That stronger inequality is not used as
a premise of result.md's redundancy proof. For our SNC pair the orbifold
Euler number is e(open); Corollary 3.7 supplies its finite-cover scaling.

**VERIFIED — Miyanishi–Sugie statement read in author-uploaded primary
text, proof only partly read.** M. Miyanishi and T. Sugie, *Affine surfaces
containing cylinderlike open sets*, J. Math. Kyoto Univ. 20-1 (1980), 11–42,
DOI 10.1215/kjm/1250522319.
[Author-uploaded paper](https://www.researchgate.net/publication/243777353_Affine_surfaces_containing_cylinderlike_open_sets).
Read introduction pp.11–12, Lemma 1.3 and its proof pp.14–15, and the
added-in-proof statement p.42. The latter states the equivalence under
normal crossings, completing the affine-ruledness implication. Merely
reading the original introduction would miss that addition. The actual
Keller complements are smooth affine surfaces, and have SNC completions,
so the statement's hypotheses fit IF kappa_bar=-infinity is established.
It yields an A1 cylinder and no numerical control of our marked E.
Web extraction read depth: paper text at lines 995–1259 and 11507–11545;
the paper's internal page numbers above identify the stable locations.

**VERIFIED — Kuramoto statement and adapter read, full proof not audited.**
Yoshiyuki Kuramoto, *On the logarithmic plurigenera of algebraic surfaces*,
Compositio Math. 43 (1981), 343–364.
[Primary PDF](https://www.numdam.org/article/CM_1981__43_3_343_0.pdf).
Read pp.343–345 (setup, Theorems 1–3, corollary and finite-cover lemma),
pp.362–363 (proof of the corollary and Proposition 7). The corollary's
vanishing P4=P6=0 for an irreducible plane-curve complement gives
A1 times C*. Its proof reduces to a general fibre of the defining
polynomial being A1. Irreducibility and plurigenera vanishing are not
automatically known for our C or Gamma, so no exclusion uses it here.
Local PDF and extraction frozen.

**VERIFIED — Jelonek theorem statement only, via primary first-page
extraction and repository registry.** Z. Jelonek, *The set of points at
which a polynomial map is not proper*, Ann. Polon. Math. 58 (1993),
259–266, Theorem 15, DOI 10.4064/ap-58-3-259-266.
[Primary-paper extraction](https://citeseerx.ist.psu.edu/document?doi=09580dc4881370557ffab1db79b030fcff348e53&repid=rep1&type=pdf).
The first page, printed p.259, includes Theorem 15's uniruledness and
the degree bounds quoted in docs/literature-statements.yaml JEL93-T15.
That excerpt was readable in web search; subsequent full-PDF access failed.
The proof was NOT read this run. We retain the existing registry's
primary-checked status without promoting it. In the plane, uniruled
components are rational. We make no extra one-place-at-infinity inference
from a remembered later Jelonek theorem.

## Unread or unavailable literature

**HYPOTHESIS — RECALLED, not premises.** Kawamata, *On the classification
of non-complete algebraic surfaces*, LNM 732 (1979), 215–232, DOI
10.1007/BFb0066646: log abundance/classification and the log Iitaka
C*-fibration in the affine kappa_bar=1 case. The Springer PDF was
inaccessible. No universal torus description for kappa_bar=0 is asserted.

**HYPOTHESIS — RECALLED, not premises.** Fujita, *On the topology of
non-complete algebraic surfaces*, J. Fac. Sci. Univ. Tokyo IA 29 (1982),
503–566: classification and boundary analysis of low log Kodaira dimension.
The repository landing page identified jfs290302.pdf, but the file URL
returned 404 and a later landing-page request returned 429. No theorem
from its 64 pages was read or imported.

**HYPOTHESIS — RECALLED, not premises.** Kobayashi–Nakamura–Sakai's
logarithmic BMY and the positive-part inequality associated with
Miyaoka/Sakai. No original KNS/Miyaoka/Sakai paper was obtained. Langer
supplies the precise raw-square statement actually used. No equality-case
uniformization, log-general-type conclusion or strong P^2 bound is
silently imported from recollection.

## Traced access and tooling failures

**VERIFIED — Non-mathematical failures.** The attempted local reads
/Users/ert/.codex/skills/r0/SKILL.md and .../r0/pdf/SKILL.md did not exist;
the exact catalog path for the PDF skill was subsequently read. They have
no bearing on any theorem. No missing-file symptom was a mathematical result.
The Miyanishi–Sugie Project Euclid URL returned an HTML anti-bot page,
identified by file(1) and line 1, not a PDF. It was renamed
miyanishi-sugie-access.html; reading used the author-uploaded primary text.
The Jelonek download failed with curl exit 56 after a 404 redirect;
web reopening gave 403. Fujita failed with curl exit 22 / HTTP 404.
Springer and the attempted KNS journal link returned access errors;
the attempted IMPAN URL timed out. None is mathematical evidence.

**VERIFIED — Computation failure traced and repaired.** The initial
check.py:77 used sp.gcd(f,df_du,df_dv), but SymPy's third positional slot
does not request the gcd with a third polynomial. The assertion for the
left tangent cone failed there. The final line nests two gcd calls; both
left/right reduced tangent cones then pass. No assertion was dropped.
