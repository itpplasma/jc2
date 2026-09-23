# bb8-lit-ggv-abh-quote-check: quotes.md

Base commit dd735ccc. Cell: row 8c(b), in-chart composite u-degree residual of
Theorem T (bb7-c3-faber-prime-degree/proof.md s.4(iii)). All PDFs read locally
via `helpy_pdf` (text mode, page ranges, no pdftotext/pypdf). Local files:
`literature/abhyankar-vdput-heinzer-sathaye-1994.pdf` (28pp, journal pp515-542),
`literature/ggv-2017-shape.pdf` (71pp arXiv:1401.1784v3), `literature/gghv-2022-degree.pdf`.

## Q1. ABH94-T36, second independent primary-text reading

id: ABH94-T36 | Abhyankar, van der Put, Heinzer, Sathaye, Proc. Indian Acad.
Sci. Math. Sci. 104 (1994), Theorem 3.6, p.530 (pdf p.16 of the local scan;
OCR-degraded but legible).

Verbatim (OCR-cleaned of scan artifacts, symbols as printed): "Theorem 3.6.
Let f, g ∈ k[x,y] satisfy the Jacobi-condition and suppose that their degrees
n and m satisfy n∤m and m∤n. Then GCD(n,m) cannot be 1, a prime number or 4."

Hypotheses (from proof, s.3, and the paper's standing setup): k alg. closed
char 0; "Jacobi-condition" = df∧dg = θ dx∧dy, θ a nonzero constant (defined
earlier in the paper, ss.1-2, matching the yaml's paraphrase); deg f=n,
deg g=m; neither n|m nor m|n.

Our notation: exactly as already recorded in `docs/literature-statements.yaml`
id ABH94-T36 — a PER-PAIR statement (any f,g with the stated hypotheses, no
minimality assumption). Confirmed word-for-word against a second, independent
reading of the primary text (not merely the arithmetic re-derivation R16-C0
did earlier).

Status: QUOTED-CHECKED (second reading). The yaml's `review:` note "the
statement rests on one parallel reader until a second reading confirms it"
is now satisfied — recommend clearing that caveat (see proposed-yaml.md).

Reader note: the local scan is a noisy OCR (e.g. "Jacobi-condition" renders
oddly, subscripts are mangled) but Theorem 3.6's statement and the proof's
opening line ("suppose the contrary... one sees that after a linear change of
variables...") are unambiguous. No divergence from the yaml's existing
transcription was found.

## Q2. GGV17 core definitions (primary text, arXiv:1401.1784v3)

id: GGV17-DEF-V (proposed, see proposed-yaml.md) | Guccione-Guccione-Valqui,
J. Algebra 471 (2017) 13-74 = arXiv:1401.1784v3, Section 1 "Preliminaries",
Definitions 1.1, 1.2, Notation 1.6 (pdf pp.3-4).

Verbatim:
- "Definition 1.1. For all (ρ,σ) ∈ V and (i/l, j) ∈ (1/l)Z × Z we write
  v_{ρ,σ}(i/l, j) := ρi/l + σj."
- "Definition 1.2. Let (ρ,σ) ∈ V. For P = Σ a_{i/l,j} x^{i/l} y^j ∈ L^{(l)}\{0},
  we define: - The support of P as Supp(P) := {(i/l,j) : a_{i/l,j} ≠ 0}. -
  The (ρ,σ)-degree of P as v_{ρ,σ}(P) := max{v_{ρ,σ}(i/l,j) : a_{i/l,j}≠0}. -
  The (ρ,σ)-leading term of P as ℓ_{ρ,σ}(P) := Σ_{ρ i/l+σj=v_{ρ,σ}(P)} a_{i/l,j} x^{i/l} y^j."
- "Notation 1.6. Let (ρ,σ) ∈ V arbitrary. We let st_{ρ,σ}(P) and en_{ρ,σ}(P)
  denote the first and the last point that we find on H(ℓ_{ρ,σ}(P)) when we
  run counterclockwise along the boundary of H(P). Note that these points
  coincide when ℓ_{ρ,σ}(P) is a monomial."
  (H(P) := convex hull of Supp(P), the Newton polygon, defined in the
  paragraph immediately before Notation 1.6.)

Our notation: v_{ρ,σ} is the weighted-degree functional our repository also
calls v_{1,1} (ordinary total degree, at (ρ,σ)=(1,1)); st/en are the
first/last support points of the (ρ,σ)-leading form's own Newton polygon,
in counterclockwise order — i.e. the two endpoints of the H(P)-edge that
ℓ_{ρ,σ}(P) supports.

Status: QUOTED-CHECKED (new — these definitions were not previously
transcribed verbatim in the yaml; GGV17-C79/T76/C72/DEFB already cite results
that USE them but the definitions themselves were absent).

## Q3. GGV17 "standard (m,n)-pair" (Definition 4.3, pdf p.13-14)

Verbatim: "Definition 4.3. Let m, n ∈ N be coprime with n, m > 1. A pair
(P,Q) of elements P,Q ∈ L^{(l)} (respectively P,Q ∈ L) is called an
(m,n)-pair in L^{(l)} (respectively in L), if [P,Q] ∈ K^×, and
v_{1,1}(P)/v_{1,1}(Q) = v_{1,0}(P)/v_{1,0}(Q) = m/n < 0. An (m,n)-pair (P,Q)
is called a standard (m,n)-pair if P,Q ∈ L^{(1)} = L and v_{1,-1}(st_{1,0}(P)) < 0."

(Context, same page: "A minimal pair is a counterexample (P,Q) to JC such
that B = gcd(v_{1,1}(P), v_{1,1}(Q))"; and Prop. 4.7: every minimal pair is
equivalent under Aut(L) to an (m,n)-pair.)

Our notation: an (m,n)-pair is any actual Jacobian pair whose (1,1)- and
(1,0)-degree ratios both equal m/n (with a sign convention forcing m/n<0
under the paper's weight sign convention — NOT to be confused with our r/s or
r/g). "Standard" additionally requires the pair to live in the ordinary
polynomial ring L=K[x,y] (l=1, no fractional x-powers) and a further sign
condition on the (1,0)-leading form's start point.

Status: QUOTED-CHECKED. This resolves task item (2)'s literal request: a
"standard (m,n)-pair" is a normalized representative reached from a minimal
pair (Prop. 4.7) — it is NOT automatically our (P,Q~) from Theorem T, whose
Q~ has no established minimality.

## Q4. GGV17 Corollary 7.9 (pdf pp.45-46), second/independent confirmation

Verbatim: "Corollary 7.9. Let (P,Q) be a standard (m,n)-pair in L. Write
(a,b) := (1/m) en_{1,0}(P). Then (a,b) ∈ N×N and gcd(a,b) > 2. Furthermore
B ≠ p and B ≠ 2p for any prime p, where B is as at the beginning of Section 4."

This matches the existing yaml entry GGV17-C79 verbatim; independently
re-located and re-read at pdf pages 43-46 (the proof of the gcd(a,b)>2 half
runs to "Corollary 5.21" and the B≠p/2p half runs from "Now assume that
(P,Q) is as in Corollary 5.21 ... a+b=B, which implies gcd(a,b) | B").

Status: QUOTED-CHECKED (second reading, confirms the existing entry with no
discrepancy).

## Q5. Key question (task item 2): is (a,b) a vertex of Π, bounded by u-height?

From Def 1.1/Notation 1.6 (Q2) and Corollary 7.9's proof text read here: (a,b)
is explicitly identified in the proof as "the first component of a regular
corner of (P,Q)" (citing the paper's own Remark 5.12), i.e. it IS a vertex
(corner) of the Newton polygon H(P) by the paper's own machinery — but this
is H(P) itself (or its "regular corners" stratification via §5), not a
statement about a normalized SIMILAR polygon Π with N(P)=rΠ in our sense.
The paper does not use a symbol "Π"; our repository's N(P)=rΠ_0/N(Q)=sΠ_0
notation (Lang/Heitmann style, HEIT90-P114) is a DIFFERENT normalization
(the primitive polygon under similarity) from GGV's "regular corner" data.
Whether (a,b) sits at the SAME vertex as our repository's (u,v) corner, and
whether its second coordinate b is bounded by "the u-height of Π" (undefined
in GGV's own vocabulary — the closest analogue is v_{1,0}, the x-degree, not
a "u-height"), was NOT found stated or provable from what was read here.

VERDICT (task's non-claim instruction honored): this coordinate
identification is AUTHOR-READING, not a theorem. GGV17's own frame (a,b) is a
regular-corner endpoint of H(P) in their (Def 1.1) v_{1,0}/v_{1,1} weights;
mapping it onto this repository's (u,v)/Π conventions needs the same
translation step already flagged as open in yaml id GGV16-CORNERS-DISCARDED's
caveat (a distinct but analogous open translation problem for the companion
2016 paper). No claim of identity or non-identity is made.

## Q6. GGHV22-125 hypothesis (used in residual.py; not one of the four named
   tasks but load-bearing for task item 4)

Guccione-Guccione-Horruitiner-Valqui, arXiv:2204.14178v1, Abstract and
Introduction (pdf p.1). Verbatim: "We list all the pairs (deg(P), deg(Q))
with max{deg(P), deg(Q)} < 125 for any hypothetical counterexample to the
plane Jacobian Conjecture and discard them all, except the pair (72,108)
(and the symmetric pair (108,72))." Introduction, first line: "The plane
Jacobian Conjecture ... can be rephrased: If a pair of polynomials (P,Q) in
K[x,y] satisfies [P,Q] := P_xQ_y - P_yQ_x ∈ K^×, then there exists a
polynomial inverse to the morphism (P,Q): K^2 → K^2."

Our notation: the hypothesis is just "(P,Q) ∈ K[x,y]^2 with [P,Q] ∈ K^×" —
no minimality, no global-counterexample bookkeeping. This is exactly the
hypothesis Theorem T's own (P, Q~) satisfies (proof.md s.4(ii): [P,Q~]=k∈C^×
since Q~=Q-E(P) and J(P,E(P))=0). See residual.py's finding below.

Status: QUOTED-CHECKED (abstract + intro only; the internal degree-list
derivation, sections 2-6, was NOT read here — out of this task's 30-minute
budget. The applicability hypothesis quoted above is what residual.py uses;
it is sufficient for that purpose without reading the internal case analysis).

## Q7. Items not completed (report, do not fabricate)

- Task (3): Nagata 1988/89 and Appelgate-Onishi 1985 exclusions of
  gcd(deg P,deg Q) prime, and any min(deg P,deg Q)/ratio=2 theorem. The
  Appelgate-Onishi 1985 PDF is NOT present in `literature/` (manifest marks
  it "access: subscription (Elsevier)"), and no Nagata 1988/89 two-dim-Jacobian
  paper is present either (only `nagata-1959-purity.pdf`, a different paper).
  `docs/literature-statements.yaml` has no id for either claim. STATUS: OPEN,
  not attempted beyond this check — flagged for acquisition, not guessed.
- GGHV22-125 sections 2-6 (the actual degree-list derivation) were not read;
  only the abstract-level applicability hypothesis was confirmed (Q6).
