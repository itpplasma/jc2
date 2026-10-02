# Exact source adapters, read depth, and methodological provenance

This is an author-level application and reconstruction, not a priority claim.
No source below proves the plane Jacobian conjecture, and no review of this
new packet has been performed.

## Internal source actually consumed

All files were read through the GitHub connector at
c697a39c4e84bc43cd6fc90cec815f9573d7513e or are unchanged pinned inputs.

- `research/jobs/B0/sol-global-critical-20261002/sol-20261002-q1-global-root-continuation.md`,
  blob `1f3077d1ad120d06d8f8159894435ec8437c26fa`.
  Read the complete 205-line argument. It supplies the full polynomial residue
  row, classification of roots of B including roots outside A, the earlier
  cyclic gcd bound, and the uniform controls. The new packet does not claim
  that row or those controls anew. Its full signed-divisor gcd can differ
  from the earlier cyclic gcd; the complete passport converse was absent
  from that input.
- `research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/sol-source-adapter.md`,
  blob `f91e6cab9d4aa0b64e2feff147c700149d7e6947`, and its source audit,
  blob `398bcc5c221384111bcbf27bf4b45028ee186b1a`.
  The conversation retains the complete source and review. These establish
  the actual row's provenance from both polynomial outputs; no single-root,
  degree-one field extension, or generic curve is substituted.
- `.../coupled-adapter/edge-valuation-20261002/result.md`,
  blob `3097355760b0f1c84330f7cbe9ec196dad076d92`.
  Its coordinate-infinity degree identity remains an UNREVIEWED author
  premise, used only in the explicitly conditional comparison in Section 6.
  The classification in Sections 1-5 does not depend on this identity.

## [S1] Covering and monodromy correspondence

Jeroen Sijsling and John Voight, *On computing Belyi maps*, Publications
mathematiques de Besancon, 2014/1, pp.73-131, DOI 10.5802/pmb.5.
Primary PDF: https://www.numdam.org/item/10.5802/pmb.5.pdf

Read the introduction and Section 1, particularly printed pp.76-78,
Propositions 1.2 and 1.4. Parsed text and page images of printed pp.77-78
were inspected. The imported statement is the equivalence between finite
three-point covers and permutation triples, with connectedness corresponding
to transitivity and cycle lengths to ramification indices. It gives finiteness
for fixed degree, not a classification by cycle lengths alone.

Adapter: the map here is F=E^g/(eta^g*A) on the coefficient P1. Its rationality,
all branch values, complete passport and distinguished point are proved from
the row before this correspondence is applied. It is NOT the original
mu-sheet plane cover. Marking source infinity and two roots removes source
Mobius freedom. Arithmetic of the normalized coefficients is also justified
by an explicit finite Q-defined coefficient scheme in the proof.

## [S2] The exact multiplicity-existence theorem

Fedor Pakovich and Alexander K. Zvonkin, *Minimum Degree of the Difference
of Two Polynomials over Q, and Weighted Plane Trees*, arXiv:1306.4141v1.
Primary exact-version PDF: https://arxiv.org/pdf/1306.4141v1

Read the introduction, Theorem 2.24 on printed p.10, Theorem 3.1 on p.11,
and Sections 3.1-3.3 through p.13. The fetched file labels the arXiv version
18 June 2013 and displays a later typesetting date; provenance is therefore
pinned to the exact v1 URL, not inferred from the cover date. Parsed theorem
statements were read; page-image requests for this PDF failed with a cache
miss, so no inspection of its figures is claimed.

For two partitions of D with N parts altogether and joint gcd delta,
Theorems 2.24 and 3.1 give monic coprime U,V with those root multiplicities
and deg(U-V)=D+1-N exactly when N<=D/delta+1. No claim about prescribed root
positions or two-variable Keller pairs is included in that theorem.

Adapter: N=p, the first partition is (g-m_i) over m_i<g, the second is
(m_i-g) over m_i>g. Both are partitions of the same D. All parts are positive,
there are exactly p of them, and their gcd is precisely delta in (3.1).
Section 4 reconstructs A and E directly from U,V; it does not infer the
source from the tree. Necessity of the inequality has a separate elementary
rational-power proof in Section 3.

A corroborating author-hosted presentation was also read in Adrianov,
Pakovich and Zvonkin, *Davenport-Zannier Polynomials and Dessins d'Enfants*,
https://pakovich.github.io/book.pdf , Chapter 3, Theorem 3.3 and its text proof.
This is corroboration, not a second independent proof or a new version pin.
Its figure screenshots likewise failed; they are not used as evidence.

## [S3] Historical method, not a mathematical source premise

Alexandre Grothendieck, *Esquisse d'un Programme* (1984), Section 3,
printed pp.14-17 in the accessed reproduction:
https://matematicas.unex.es/~navarro/res/esquissefr.pdf

Read the exact correspondence between finite maps, three-point covers and
arithmetic, including the discussion of fixing three points on a genus-zero
source. The page image of printed p.16 was inspected. The lesson used here is
to preserve the complete object while changing its representation, and to
prove a converse rather than merely attach an invariant. It does not license
an analogy-based inference from one curve to a whole polynomial plane map.
No assertion about all historically great proofs is made.

## Retrieval and evidence limitations

Repository searches for `Belyi B_edge`, the exact identifier `1306.4141`,
and `Sijsling Voight computing Belyi` found no matching current packet.
This is a duplication check, NOT a literature novelty certification.
Attempts to download the public PDFs into the container failed on DNS.
Consequently no new local literature PDF, PDF byte hash, or archived binary
is claimed. Browser text/page-image read depth above is the actual evidence.
The finite permutation oracle checks small degrees through a different
calculation; it does not replace the imported unbounded theorem.
