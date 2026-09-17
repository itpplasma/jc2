# Prior-art audit: the slope-one residue closure (checkpoint 13)

Audited claim (from `research/general-pq-carry-20260911/r16/c0-terminal-referee/checkpoint-13-slope-one-and-liouville.md`):
for a polynomial Keller pair `J(P,Q)=kappa`, `dR = Q dP + kappa x dy` (R, A_F explicit
polynomial integrals) forces `Res_gamma(x dy) = 0` on every normalized branch gamma of a
fibre of P; for `x=tau^A X(tau), y=tau^-B, X(0)!=0` this gives
`Res(x dy) = -B[tau^(B-A)]X(tau)` (eq. 3), so `A=B` is contradictory for arbitrary root
multiplicity (the "slope-one" exclusion); and `Res(XdY)=delta*Res(x dy)` under any
polynomial source automorphism of Jacobian `delta` (eq. 2, invariance).

## Verdict

**NOT FOUND in the sources checked (22 local PDFs in `literature/` — the directory
holds 22, not the 23 the task brief mentioned — plus the web searches listed below,
run across five independent search passes: four covering disjoint groups of the 22
PDFs and one dedicated web-search pass; see "Methodology" below).** No source states equation (3), the branch-residue vanishing
`Res_gamma(x dy)=0` as a theorem about Jacobian pairs, the slope-one exclusion, or the
automorphism-invariance identity (2), in this or an equivalent notation.

Confidence: **moderate, not high.** This is an absence-of-hits verdict, not a proof of
novelty (per instructions, absence alone does not establish novelty). Two things would
raise confidence to high:

1. A full read of Heitmann 1990 (`heitmann-1990.pdf`, all of Section 2, pp. 51-72) and
   the corrected Theorem 2.5 proof — I read pp. 51-56 and the abstract/corrigendum only.
   Heitmann builds a structurally близкий (closely analogous) one-form from a Jacobian
   pair and computes its local behaviour at branches at infinity by an explicit
   valuation-resolution algorithm; I did not verify page-by-page that no residue
   coefficient equivalent to eq. (3) appears later in the paper.
2. A direct read of Guccione–Guccione–Valqui, "The two-dimensional Jacobian conjecture
   and the lower side of the Newton polygon" (arXiv:1605.09430) and "On the Newton
   polytope of a Jacobian pair" (arXiv:2106.06869) — **not in the local corpus**. A web
   search summary (unverified, see below) paraphrased a claim that "no edge of the
   Newton polygon of a Jacobian pair has slope 1," which would be a different notion of
   "slope" (Newton-polygon edge slope vs. the checkpoint's Puiseux-exponent ratio A/B)
   but is close enough in wording that it must be checked against primary text before
   anyone asserts (*) is new. I could not confirm or refute the exact statement from the
   abstract text my tools returned.

## Methodology

This audit was assembled from five independent, parallel search passes over the 22
local PDFs and the web, followed by one targeted follow-up read, then consolidated into
this single file: (a)-(d) four passes each covering a disjoint ~5-6 paper subset of
`literature/`, (e) one dedicated web-search pass (17+ queries against the terms in the
task brief, covering every named author: Kaliman, Chau, Nowicki, Żołądek, Lê-Weber,
Artal Bartolo), and (f) a direct read of `le-weber-1994.pdf` pp. 7-8 to close a gap left
by passes (a)-(d). Two of the four PDF-group passes each independently escalated beyond
their assigned subset and produced their own full-corpus draft audit; both converged
independently on Heitmann 1990 as the closest near-hit, which is corroborating evidence
for that verdict. This file merges all findings; nothing here overwrites a finding, it
only adds detail and resolves one open discrepancy (see the Lê-Weber entry below).

## Near-hits, in descending order of closeness

**Heitmann 1990** (`heitmann-1990.pdf`, *On the Jacobian Conjecture*, J. Pure Appl.
Algebra 64 (1990) 35-72; corrigendum `heitmann-1993-corrigendum.pdf`, J. Pure Appl.
Algebra 90 (1993) 199-200). Closest documented precedent found.
- Abstract: JC2 "is equivalent to: if C is the generic curve given by f(x,y) and
  dx/f_y is an exact differential on this curve, then C has genus zero." Corrigendum
  restates Theorem 2.5 requiring f-y irreducible for all y.
- Lemma 2.1 (p. 51): for g in C[x,y], `dg = J(f,g) dy/f_x = -J(f,g) dx/f_y`; the divisor
  of `dy/f_x` is supported only at points at infinity of the (birational model of the)
  fibre curve C; hence if J(f,g)=1, `[dg]` is supported only at infinity too.
- Section 2 (pp. 51-56+) then computes the order of `dy/f_x` branch-by-branch at points
  at infinity via an explicit "resolution of a valuation" algorithm (monomial
  valuations, Props. 2.7-2.10), i.e. the same kind of individual-branch local analysis
  the checkpoint performs with Puiseux exponents A, B.
- Match: same mechanism in spirit — a specific one-form built from a Jacobian pair
  whose pole/exactness structure is controlled and analysed branch-by-branch at
  infinity via Newton-Puiseux-type valuations.
- Difference: the primitive one-form is `dy/f_x` (equivalently `-dx/f_y`), not `x dy`;
  the target statement is a **global genus** criterion (exactness of one specific
  differential implies genus 0), not a **per-branch residue vanishing** `Res_gamma=0`
  forced by an explicit polynomial primitive R; I found no explicit residue-coefficient
  formula analogous to eq. (3), no slope-one-specific corollary, and no
  automorphism-invariance statement analogous to eq. (2).

**Friedland 2001** (`friedland-2001.pdf`, *Some finitely generated modules and
cohomologies and the Jacobian conjecture*, Ann. Pol. Math. 76 (2001) 101-...).
- Defines `L(u) = -f_y u_x + f_x u_y` (i.e. `L(u)=J(f,u)`), the module
  `M = C[C^2]/L(C[C^2])`, and relates its structure to the Gauss-Manin connection,
  monodromy, and `H^1(V_t,Z)` of the generic fibre `V_t={f=t}`.
- Match: same underlying object (the obstruction to writing a target Jacobian-partner
  polynomial `g` from `f`), attacked cohomologically.
- Difference: global topological/cohomological (rank of H^1, monodromy triviality),
  not a local branch-residue computation; no differential form `x dy`, no Puiseux
  exponents A, B, no slope-one statement found in the introduction I read.

**Chau 1999, 2004, arXiv:0710.5212** (`chau-1999.pdf`, `chau-2004.pdf`,
`chau-arxiv-0710.pdf`, Nguyen Van Chau). Structurally the closest *setup* match: all
three study Jacobian pairs (P,Q) via Newton-Puiseux expansions of branches **at
infinity** of level sets of P and Q.
- 1999 Theorem A: JC2 <=> Q restricted to {P=0} has only one pole at infinity.
- 2004, 0710: non-proper value set `A_f`, parameterised via Newton-Puiseux series of
  branches at infinity, resultants.
- Difference: pure valuation/combinatorial (orders, multiplicities, resultant
  coefficients gϕ), never a differential form or a residue. No `x dy`, no exact
  differential, no eq. (1)-(3) analogue found in the sections read (pp. 287-291 of the
  1999 paper; first two pages of the other two).

**Lê–Weber 1994** (`le-weber-1994.pdf`, *A geometrical approach to the Jacobian
conjecture for n=2*, Kodai Math. J. 17 (1994) 374-381). Explicitly named in the task as
a likely dicritical-school source. **Now read in full (all 8 pages, pp. 374-381,
including the reference list) across three independent passes.**
- Compactifies fibres, builds the minimal resolution at infinity, defines "dicritical"
  components of the divisor at infinity, and reformulates JC2 via the Hà-Lê atypical
  value theorem (Milnor numbers at points at infinity), not via a differential form.
- p. 380: a Proposition does use a 2-form `dφ∧dψ` (φ,ψ the two coordinate morphisms
  after resolution) and states its divisor is a canonical divisor "confined at
  infinity," with multiplicities computable from the blow-up sequence — a genuine
  cousin of "poles/zeros confined to infinity," but expressed as intersection-theoretic
  divisor multiplicities on the resolved surface Z, not as a residue of a 1-form on a
  Puiseux-normalized branch. No occurrence of the word "residue" (or a French/other
  equivalent) anywhere in the 8 pages.
- Difference: topological/intersection-theoretic (Milnor numbers, canonical-divisor
  multiplicities from a resolution), not a residue-of-a-one-form-on-a-branch
  computation, and no per-branch formula analogous to eq. (3).
- **Resolved discrepancy**: a web-search auto-summary (see Methodology) paraphrased
  this paper's method as using "residue and intersection theory." Having now read the
  whole primary text, that phrase is not supported by `le-weber-1994.pdf` itself — it
  most likely describes the companion 1995 C. R. Acad. Sci. Paris note (same authors,
  not held locally, listed under "papers not in the corpus" below) or is an imprecise
  search-engine paraphrase of the intersection-theory content described above.

**Guccione–Guccione–[Horruitiner]–Valqui lineage** (`ggv-2017-shape.pdf` =
arXiv:1401.1784, *On the shape of possible counterexamples...*; `gghv-2022-degree.pdf`
= arXiv:2204.14178, *Increasing the degree of a possible counterexample from 100 to
108*). Both explicitly minimal-counterexample, pure Newton-polygon / discrete-geometry
combinatorics extending Abhyankar/Heitmann/Moh (directions, crossed products, edge
endpoints). No differential forms, no residues, in either introduction.
- Same group also has two papers **not in the local corpus**:
  arXiv:1605.09430 (*The two-dimensional Jacobian conjecture and the lower side of the
  Newton polygon*) and arXiv:2106.06869 (*On the Newton polytope of a Jacobian pair*).
  A WebSearch-tool auto-summary (not a primary-source quote) asserted "no edge of the
  Newton polygon of a Jacobian pair has slope 1" — **unverified**, could be a paraphrase
  of Lang 1991's "no edges of positive slope," and needs a direct read before use. This
  is the single item most likely to either duplicate or bound the checkpoint's
  slope-one claim, and should be read first of anything on this list.

**Not relevant** (checked, no differential-form/residue machinery found even after
reading beyond the abstract): `jelonek-1993-nonproper.pdf` (properness-locus degree
bound, no branch residues), `kaliman-1993.pdf` (reduces JC2 to irreducible-fibre case
via covering-space/fundamental-group argument), `oka-1983-boundary.pdf` (Newton-polygon
boundary obstructions; PDF only has 1 OCR'd page extractable — see Access limits
below), `bass-connell-wright-1982.pdf` (survey; reduction-to-degree-3 + formal tree
expansion of the inverse, no residue section per its table of contents),
`abhyankar-moh-1973-I.pdf`/`-II.pdf` (Tschirnhausen/G-adic expansion combinatorics),
`abhyankar-vdput-heinzer-sathaye-1994.pdf` (module-of-differentials used only to state
`J(u)=c <=> A=B`, plus conductor/semigroup formulas — no per-branch residue),
`bonnet-venereau-2008.pdf` (leading-term ideal, locally nilpotent derivations),
`lang-1991-newton-polygons.pdf` (Newton-polygon similarity; the classical result this
project already found — no residue argument), `moh-1975/1980/1982/1983` (four papers,
all pure approximate-roots / characteristic-pair combinatorics, no differential forms).
Of these, `moh-1983-configurations.pdf` ("On the Jacobian conjecture and the
configurations of roots," Crelle 340 (1983)) deserves a specific note: it compares
"configuration/tree data" of the roots of f and g, as elements of a non-archimedean
Puiseux-series field, under the Jacobian condition `f_x g_y - f_y g_x = 1` — the same
general object (branch behaviour of both coordinates of a Keller pair, compared under
the Jacobian condition) as the checkpoint, but the comparison is combinatorial
(root-disc/tree structure), not a residue of a 1-form.

## Access limits

- `oka-1983-boundary.pdf`: the PDF tool reports `page_count: 1` and returns only ~1900
  characters total (an ABBYY FineReader OCR artifact — the printed paper is pp.
  419-433, ~15 pages). Only the abstract/introduction was accessible; **this paper is
  effectively unread** and should be re-acquired in a better-OCR'd copy before
  publication, since "boundary obstructions to the Newton polygon" is on-topic
  vocabulary.
- All other PDFs: read via `helpy_pdf` (mode=text), 1-8 pages each (deepest reads:
  Heitmann 1990 pp. 1-6 and 16-23 of ~38; Lê–Weber pp. 1-6 of 8; Chau 1999 pp. 1-6 of
  ~15). No PDF was read to completion; time/budget did not allow full-text reads of all
  22 papers.

## Papers not in the corpus that should be read before publication

1. Guccione–Guccione–Valqui, arXiv:1605.09430, "The two-dimensional Jacobian
   conjecture and the lower side of the Newton polygon" — highest priority, see above.
2. Guccione–Guccione–Valqui, arXiv:2106.06869, "On the Newton polytope of a Jacobian
   pair."
3. Lê–Weber, "Polynômes à fibres rationnelles et conjecture jacobienne à 2 variables,"
   C. R. Acad. Sci. Paris 320 (1995) — direct sequel to `le-weber-1994.pdf`, referenced
   in web search results, not fetched.
4. Abhyankar–Artal Bartolo–Luengo–Melle-Hernández and related dicritical-divisor
   papers found by web search but not read in depth: arXiv:1408.0743
   ("High-school algebra of the theory of dicritical divisors: atypical fibres for
   special pencils and polynomials"), arXiv:1508.06015 ("Existence of Dicritical
   Divisors Revisited"), arXiv:1707.06733 ("Abhyankar's Work on Dicritical Divisors").
   These are the "dicritical school" the task flagged as most likely; only abstracts
   were seen via search-engine summaries, not primary text.
5. N. V. Chau has additional papers beyond the three in the corpus (his 1999 paper
   cites [Ka],[H],[LW],[O1-O3],[P],[St] as "recent partial results" — several of these
   short-codes were not individually resolved).
6. H. Żołądek, "An application of Newton–Puiseux charts to the Jacobian problem"
   (2008, ScienceDirect; DOI not confirmed — fetch attempt returned 403). Surfaced by
   web search as using multi-valued Newton-Puiseux charts near the resolution divisor
   at infinity of a Jacobian map to derive new analytic/topological properties. Same
   branch-at-infinity territory as the checkpoint; could not confirm or rule out a
   residue mechanism — abstract/full text not accessible via the tools used.
7. B. El Hilany, "Around the topological classification problem of polynomial maps:
   A survey," arXiv:2501.03828 (2025), forthcoming in Japanese J. Math. A recent survey
   of exactly this territory (topological classification of plane polynomial maps,
   Jacobian conjecture). Only an abstract-level auto-summary was checked (no
   residue/exactness/slope content surfaced at that depth) — this is the single most
   likely place to find whether the residue technique has already been tried, and
   should be read in full before any novelty claim.
8. Yu. Ilyashenko et al. on the "Gelfand–Leray residue" — the standard name in the
   dynamical-systems literature for the residue of a 1-form on a fibre of a
   polynomial/holomorphic map, i.e. the general theory Heitmann's `dy/f_x` and the
   checkpoint's `x dy` are both instances of. Not Jacobian-conjecture-specific, but is
   very likely the correct umbrella citation regardless of the verdict, and should be
   checked for any existing Jacobian-conjecture specialization.
9. A 2026 preprint on the toric Euler–Jacobi vanishing theorem (arXiv:2601.13977,
   "Toric Euler-Jacobi vanishing theorem and zeros at infinity") generalizes the
   classical Jacobi 1835 / Khovanskii 1978 "sum of residues at infinity vanishes"
   theorem — the same *family* of vanishing-residue argument as (*), in a general toric
   setting. Its abstract shows no direct connection to Jacobian pairs / Keller maps,
   so it reads as a technique precedent (the residue-vanishing idea is old and general)
   rather than a prior statement of (*), but should be read to see whether its
   machinery specializes to give (*) for free.

## Context flag (adjacent to this audit, not part of the verdict)

A July 2026 Terence Tao blog post ("A digestion of the Jacobian conjecture
counterexample") reports a claimed **n=3** counterexample to the general Jacobian
conjecture, credited to Levent Alpöge with Claude Fable 5, status "pending peer review"
per a blog comment. The **plane case n=2 is stated as still open**, so this does not
bear on the residue argument's novelty, but the parent project should be aware a
disproof event for n>=3 is circulating.

## Searches run (reproducibility log)

PDF reads (`helpy_pdf`, mode=text, via `mcp__sloppy__sloppy_helper`), file / pages:
- `le-weber-1994.pdf` pp. 1-3, 4-8
- `jelonek-1993-nonproper.pdf` pp. 1-3
- `oka-1983-boundary.pdf` pp. 1-3 (and metadata call; only 1 page extractable)
- `kaliman-1993.pdf` pp. 1-3
- `bass-connell-wright-1982.pdf` pp. 1-3
- `abhyankar-moh-1973-I.pdf` pp. 1-2
- `abhyankar-moh-1973-II.pdf` pp. 1-2
- `abhyankar-vdput-heinzer-sathaye-1994.pdf` pp. 1-2, 3-6
- `bonnet-venereau-2008.pdf` pp. 1-2
- `chau-1999.pdf` pp. 1-2, 3-6
- `heitmann-1990.pdf` pp. 1-2, 3-6, 16-19, 20-23
- `heitmann-1993-corrigendum.pdf` p. 1
- `lang-1991-newton-polygons.pdf` pp. 1-2
- `moh-1975-approximate-roots.pdf` p. 1
- `moh-1980-approximate-roots-algebra.pdf` p. 1
- `moh-1982-two-fundamental-theorems.pdf` p. 1
- `moh-1983-configurations.pdf` p. 1
- `chau-2004.pdf` pp. 1-2
- `chau-arxiv-0710.pdf` pp. 1-2
- `friedland-2001.pdf` pp. 1-2
- `gghv-2022-degree.pdf` pp. 1-2
- `ggv-2017-shape.pdf` pp. 1-2

WebSearch queries run:
- Jacobian conjecture residue at infinity polynomial map two variables
- "Res(x dy)" Keller map Jacobian
- dicritical divisor residue Jacobian conjecture Artal Bartolo
- Nowicki Zoladek Jacobian conjecture differential form residue
- Liouville residue theorem polynomial map two variables exact differential
- Zoladek Jacobian conjecture residue polynomial foliation
- "slope one" OR "slope-one" Jacobian conjecture Newton polygon branch exclusion
- Le Weber polar curve Jacobian conjecture residue dicritical component
- Guccione Guccione Valqui Heitmann Newton polygon Jacobian conjecture shape degree
  arxiv

WebFetch calls run:
- arxiv.org/abs/math/9905044 ("On some generalizations of Jacobi's Residue Formula")
  — no Jacobian-conjecture / branch-residue content found.
- terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/
  — n=3 counterexample, n=2 still open (context flag above).
- arxiv.org/abs/2107.03587 ("The Jacobian Conjecture and Integrability of Associated
  [PDEs]") — PDE-integrability method, not residues.
- arxiv.org/abs/2512.23614 ("On the origin of the Jacobian conjecture") — historical
  attribution paper (Kraus 1884 vs. Keller 1939); abstract shows no residue content.
- arxiv.org/abs/2202.04585 ("Abelian pole systems and Riemann-Schottky type systems")
  — false lead, "Jacobian" there means Jacobian variety (abelian variety), unrelated.
- arxiv.org/abs/1605.09430 and arxiv.org/pdf/1605.09430 (fetched PDF directly, read pp.
  1-2 via helpy_pdf on the saved file) — Guccione-Guccione-Valqui, confirmed as
  Newton-polygon combinatorics for minimal counterexamples; slope-1 statement not
  located in the two pages read; **needs a full read**.
- arxiv.org/abs/2106.06869 — abstract only, no slope-1 statement visible.

A parallel research fork was also dispatched early in this session to independently
check `chau-2004.pdf`, `chau-arxiv-0710.pdf`, `friedland-2001.pdf`,
`gghv-2022-degree.pdf`, `ggv-2017-shape.pdf`; its completion notification had not
arrived by the time this report was finalized, so all five papers were additionally
read directly (see PDF list above) to guarantee complete coverage regardless of the
fork's outcome. If the fork's report arrives later with findings beyond what is
recorded here, it should be reconciled against this file.

Consolidation follow-up (this pass): `le-weber-1994.pdf` pp. 7-8 (final pages,
covering the paper's remaining Proposition/Corollary and reference list — completes a
full read of all 8 pages across the merged passes; see Lê-Weber entry above).
Consolidated findings from three additional independent search passes not reflected in
the search list above: one pass covering `heitmann-1990/1993-corrigendum`,
`jelonek-1993-nonproper`, `kaliman-1993`, `lang-1991-newton-polygons`, `le-weber-1994`
(pp. 1-6 each); one pass covering `moh-1975/1980/1982/1983`, `oka-1983-boundary`; one
web-search pass running 17 queries (Jacobian conjecture residue at infinity; Liouville
residue polynomial map; "Res(x dy)" Keller map; dicritical residue Jacobian two
variables; Abhyankar residue theorem Jacobian problem; residue theorem plane polynomial
automorphism; Newton-Puiseux branch residue vanishing; Kaliman/Le-Weber/Nowicki/
Żołądek/Artal Bartolo + dicritical residue Jacobian; reduction to one variable residue
argument; Euler-Jacobi vanishing theorem Keller map) plus WebFetch attempts on the
Lê-Weber 1994 PDF (unreadable), Żołądek 2008 (403 forbidden), El Hilany 2025 survey
abstract, and two arXiv preprint abstracts (2601.13977, 1306.3314). All findings from
these passes are folded into the sections above; no new near-hit beyond what is already
listed was found.
