# Dig: existing results/tools/literature that could bite the current open cells

23 Sep 2026. Read-only pass over the SLICE (`research/literature/`,
`research/external-intake/`, `research/coord-20260922/literature-*`,
`research/coord-20260922/literature-t3/`) plus `docs/frontier-index.md`,
`research/final-assembly-20260921/13-coverage-refresh-20260923f.md` §3/§5,
`docs/literature.md`, `docs/literature-statements.yaml`, `docs/repo-atlas.md`
section N. No computation, no proof claims, nothing invented; every row cites
an opened file. Column 3 status vocabulary follows the repo's own tags
(QUOTED-CHECKED, bibliographic/abstract-only, UNREAD, mismatch/retired).

## Top finds

| cell-or-mechanism | what the existing result says | status | path(section) | why it might bite |
|---|---|---|---|---|
| R7(ii) equal kappa, mu=6 H=S_3 datum | Mueller 1995: indecomposable-polynomial monodromy group is C_p/D_p, A_n/S_n, or a named finite sporadic list (PSL2(11), PGL3(2,3), PGL4(2), PΓL3(4), PGL5(2), M11, M23, PGL2(5,7), PΓL2(8,9)) | QUOTED-CHECKED (primary, pp.3-4); torsion note 44's own exceptional list found INCOMPLETE against it | `research/coord-20260922/literature-t3/audit-2.md` §3 | Directly classifies which monodromy groups an indecomposable poly can realize; H=S_3 datum is exactly this question, and the local note using it is already known wrong |
| R6(c)/R6(a') "protected-rigid" class | Orevkov-Zaidenberg 1996: rigid (no equisingular deformation) rational cuspidal plane curves form a short explicit finite list | title/MR record only, NOT the 2-page note read | `research/coord-20260922/literature-polynomial-curves/audit.md` (Details, item 3) | R6(c)/R6(a') use "protected-rigid" as a load-bearing term; an actual finite classification of rigid rational cuspidal curves could bound or dissolve the class directly |
| Row 8c / R6(c) non-ordinary members, m'>1 | Koras-Palka 2014/17 (Coolidge-Nagata, now unconditional): every complex rational cuspidal plane curve is Cremona-equivalent to a line | abstract only, MMP proof unread | `research/coord-20260922/literature-polynomial-curves/audit.md` (card + Details) | S_F components of a Keller counterexample are rational; a full rectifiability classification bounds admissible singularity types on the residual leaves (8c, R6c) |
| R6(c) graph duals, cusp bounds | Tono 2009/12/14: sharp upper bound on the self-intersection of the proper transform for curves with 1, 2, >=3 cusps; equality forces a specific curve | abstract only | `research/coord-20260922/literature-polynomial-curves/audit.md` (Details, item 4) | Stated in terms of the resolution-graph total weight -- plausible sharp numeric constraint on R6(c)'s graph duals B_(r+1) |
| Row 8c (N)/(1,9) leaf, and R6(c) singular-curve typing | Lin-Zaidenberg 1983 Thm A: p irreducible, {p=0} simply connected => exists a in Aut(C^2), coprime k,l with p(a)=x^k-y^l; irreducible s.c. curve has <=1 singular point | QUOTED-CHECKED (sketch only, Dokl. announcement -- proof-level rigor NOT established) | `research/coord-20260922/literature-t3/audit-2.md` §1; also `docs/literature.md:331` (already imported) | If an 8c/R6c residual leaf is irreducible and simply connected, this pins its exact normal form x^k-y^l and caps it at one singular point -- but stays CONDITIONAL until a full-proof source is checked |
| Mechanism (5) symplectic/Floer/Stein, extend to R6/R7 | Ozsvath-Szabo Heegaard Floer machinery + Mark-Piccirillo-Vafaee Stein-cobordism tau bound already closed R5(ii) (all-singular, two-singular, mixed-prime sectors) via positive-square classes in Stein fillings of lens-space boundaries | QUOTED-CHECKED, actively used (not abstract) | `docs/literature.md:39`; coverage-refresh §3 R5 closure lines; `docs/literature-statements.yaml:147,154` | Same Stein-filling/lens-space machinery that closed R5(ii) is the exact shape of mechanism (5); R6/R7 shared-end and cable-end residuals are the natural next target for the identical adjunction argument |
| Mechanism (3) flat connection / Fuchs / residues | Deligne 1970 (LNM163), regular Gauss-Manin: generic relative de Rham comparison, regularity at singular points, full faithfulness for regular algebraic connections -- already imported and used to identify a generic Hamiltonian cokernel with curve de Rham H^1 | QUOTED-CHECKED (II.6.13, II.7.9-10, II.5.9 + erratum, primary) | `docs/literature.md` "Regular Gauss-Manin subconnection input" section (~line 521) | This IS mechanism (3) already partially deployed (finite-connection-consumer); its "finite stable submodule inherits regularity at infinity" step is exactly a Fuchs-relation/residue argument, reusable for row 8c AM-stuck or R6 depth>=2 cable ends |
| Mechanism (4) char p / Frobenius | W. Zhang arXiv:2609.10180 "Keller maps and holonomic D-modules": arbitrary-extension uniqueness proved in characteristic p; Thm 1.3 holonomicity/finite-length is characteristic-free | QUOTED-CHECKED primary (Thms 1.1-1.3, Prop 2.3, Rmk 2.4, Ex 2.6) | `docs/literature.md:498` | A live char-p Keller-map uniqueness result sitting in the repo, unconnected to any RED cell; worth checking whether its finite-length statement gives a mod-p obstruction usable on row 8c/R6c families |
| Row 8c / R6(c) genus/monodromy at infinity | Neumann-Norbury 2000 (Duke), monodromy and vanishing cycles of a Keller-component pencil; read but explicitly NOT imported into docs/literature.md | read, not imported (flagged [MISSING] in repo-atlas) | `docs/repo-atlas.md:246` "Monodromy/vanishing cycles" row; `research/coord-20260922/literature-genus-drop/audit.md` | A read-but-orphaned monodromy result on exactly the fibre/cable-end objects R6(depth>=2)/row-8c work with; cheap to re-surface and import |
| R6(c) / row 8c genus>=2 fibre gap | Razar 1979 Thm 3 (genus bound for fibres), Heitmann genus, Le-Weber genus: all cited by Friedland 1999 as the source of the underlying genus inequality but never independently read in this repo before this session | Razar now QUOTED-CHECKED (intro paraphrase, Thm 3 pp.97-98) resolving a stale UNREAD flag; Heitmann/Le-Weber genus still UNREAD | `research/coord-20260922/literature-t3/audit-2.md` §4; `docs/literature.md:444` | The local genus>=2 gap (`docs/irreducible-fiber-genus.md`, own admission) is exactly what Razar/Heitmann/Le-Weber's original arguments cover; closing genus>=2 upstream would remove a standing local gap feeding R6/row-8c fibre arguments |
| R6(a')/R6(c) rigid/finite classification, near-maximal cusps | Flenner-Zaidenberg 1995/97: complete list of rational cuspidal curves with a cusp of multiplicity deg-2 or deg-3; all projectively rigid, Cremona-rectifiable | abstract only | `research/coord-20260922/literature-polynomial-curves/audit.md` (Details, item 2) | Explicit finite family bounding "non-ordinary members" when a residual member has a near-maximal cusp -- same "protected-rigid" vocabulary as R6(a')/R6(c) |

## Other finds (not in top 10, may still be worth a follow-up read)

| cell-or-mechanism | what the existing result says | status | path(section) | why it might bite |
|---|---|---|---|---|
| R6(c) graph duals | Borodzik-Livingston 2013/Forum Math Sigma: Heegaard-Floer d-invariants bound the Alexander polynomial of a one-cusp link, odd degree | abstract only | `research/coord-20260922/literature-polynomial-curves/audit.md` (Details) | Another HF-flavoured numeric constraint (mechanism 5-adjacent) on cuspidal-curve topology, on the same objects as R6(c) |
| R7 shared-end (B) proof, T123 gluing | Artal Bartolo-Dimca 2015: topological properties of plane curves with abelian complement pi_1 | abstract only | `research/coord-20260922/literature-polynomial-curves/audit.md` (card) | Attack 5's target next attack is exactly proving/using pi_1 abelian-or-not at shared ends; a stated theorem exists, unread |
| Row 8c / R6 "protected-rigid" completeness gap | repo-atlas explicitly flags rational-cuspidal-curve literature (Coolidge-Nagata, Flenner-Zaidenberg, Koras-Palka, Tono, Fenske, Orevkov-Zaidenberg rigidity) as "NOT IN REPO" | gap, [MISSING] tag | `docs/repo-atlas.md:229-231` (section N) | This whole cluster is the single largest literature gap sitting directly under R6(c)/row-8c's protected-rigid and non-ordinary-member language |
| Mechanism (3)/(4), background only | Borisov-Gabber-Vasiu 2026 arXiv:2609.05746: image-stabilization theorem for endomorphisms of an affine surface containing A^2 with irreducible complement, under quasi-finite/dimension hypotheses, with characteristic qualifications | QUOTED-CHECKED (Thm 11.2, Thm 16.8, Prop 16.15) | `docs/literature.md` BGV entry (~line 495); full dossier `research/literature/bgv-2026-endomorphisms-dossier.md` | "Stabilization is not inversion" per the repo's own caveat, but the characteristic-p qualifications sit exactly where mechanism (4) would look; also has an unresolved dossier |
| R7 sole-active / fixed-core (H3) | Nori 1983 Prop 3.27, Dolgachev-Libgober 1981, Artin 1947 braids, Lin 2004 (Thms A,E,F,G read): pi_1 of plane-curve complements | Nori/Lin QC; Dolgachev-Libgober/Artin bibliographic | `docs/repo-atlas.md:247` | Already the toolkit behind the R7 tube-longitude/fixed-core controls; a fresh read of Dolgachev-Libgober could sharpen the sole-active global-group argument (attack 5) |
| R6(b)/R6(c) degree-of-cover census | Orevkov 1986 N=3 (QC elsewhere), Domrina-Orevkov 1998 mu=4, Chau 1999/2004 (QC), Lin-Zaidenberg, Abhyankar-Moh | mixed QC/bibliographic | `docs/repo-atlas.md:242-244` | Same family of degree/cover results already load-bearing for R6(b)'s cable-end census (attack 3); worth a fresh scan against (4,10)/(4,14) e>=6 |
| grok-ideas triage, "rank-zero forcing" bank | 10 candidate mechanisms for the old rank-zero/I=2/same-tube/coupled-word residuals; triage: mostly KILL (false premises re: pole-order bookkeeping, non-closed flat-family exclusion), 2 TESTABLE, 2 LOCAL | triaged, not new proof | `research/external-intake/grok-ideas-20260921/grok-ideas.md`, `.../README.md` §Triage | Predates the current R6/R7/row-8c framing (older "rank-zero"/I=2 naming); the two TESTABLE items (common base-point of pole divisors; finite-dim Artin obstruction) could still transfer to row-8c AM-stuck if re-scoped |
| grok.md Theorem 34, chart integrality | Constant-leading (3,4)-degree chart forces u integral over C[A,B] via a depressed-cubic/quartic Jacobian identity, AUTHOR-PROOF, replayed by `check_theorem34.py` | AUTHOR-PROOF + independent exact-oracle PASS; fresh review still owed | `research/external-intake/grok-20260921/01-theorem34-constant-leading-34-chart.md`, `implementation-note-20260921.md` | Not one of the 5 named mechanisms and scoped to an older chart residual (route-A packet 03), but the same chart-integrality technique (RL/CI) is the tool attack 2 wants for row-8c AM-stuck's cubic-fibre QK analogue |
| R6(c)/row 8c prior-art collision warning | Lang 1991 Thm 1.9(iv)/Abhyankar Tata-notes p.143: JC2 <=> deg P divides deg Q (or reverse) for every Keller pair -- an *equivalent* reformulation, not a sub-problem | QUOTED-CHECKED | `research/literature/03-prior-art-collisions.md` | Standing warning: any cheap-looking closure of a divisibility-shaped residual (row 8c pattern forcing, R6 index arguments) must not silently assume what is JC2-equivalent |
| Row 8c fibre/Euler bookkeeping | Chau 1999 Thm A (JC2 <=> single pole of Q|{P=0}); Thm C, deg P*(chi_Q - mu) = deg Q*(chi_P - mu) | QUOTED-CHECKED | `research/literature/02-fibre-and-euler-constraints.md` | Same Euler-count family already listed as hard-blocker item 2 ("per-side Euler") in coverage-refresh §4; the branches-vs-points correction noted there (checkpoint 14) is a reusable caution for any new 8c pole-counting attempt |
| Mechanism (1)/(2)/valuative-tree keyword sweep | No hits for Hodge/weight purity, intersection cohomology, VMHS, valuative tree, log discrepancy, skewness, Favre-Jonsson in `docs/literature.md`, `docs/literature-statements.yaml`, or the SLICE | absent (negative finding) | grep of `docs/literature.md`, `docs/literature-statements.yaml`, `docs/repo-atlas.md` | Mechanisms (1) and (2) as named have essentially no imported literature yet -- either genuinely unexplored or the repo uses different vocabulary (e.g. Jelonek's uniruled-hypersurface bound, `research/literature/01-nonproper-value-set.md`, is the closest analogue to a valuative/log-discrepancy style bound already in hand) |

## `literature/` PDF folder contents (56 files) and QC status

Full listing (`ls literature/`): abhyankar-moh-1973-{I,II}, abhyankar-vdput-heinzer-sathaye-1994,
artal-dimca-2015-fundamental-groups-complements, artin-1947-braids(-permutations),
bass-connell-wright-1982, bonnet-venereau-2008, borisov-gabber-vasiu-2026-endomorphisms,
borodzik-livingston-2013, budney-2006-jsj-knot-link-complements,
burde-murasugi-1970-links-seifert-fiber-spaces, chau-1999, chau-2004, chau-arxiv-0710,
dolgachev-libgober-1981, domrina-2000-four-sheeted-general, donaldson-1983-gauge-four-manifolds,
friedland-2001, fujita-1982-noncomplete (MISLABELED, see below), gghv-2022-degree,
ggv-2016-standard-pairs, ggv-2017-shape, gordon-luecke-1987-integral-reducible,
gordon-luecke-1989-knots-complements, gurjar-miyanishi-2005-automorphisms-a1-fibrations,
heitmann-1990, heitmann-1993-corrigendum, jelonek-1993-nonproper, kaliman-1993,
kaneko-1985-MISLABELED-was-fujita-1982, koras-palka-2014-complex-planar-curves,
koras-palka-2017-coolidge-nagata, lang-1991-newton-polygons, le-weber-1994, lin-2004-braids-permutations,
lin-zaidenberg-1983-quasihomogeneous, makar-limanov-2021-polytope,
miyanishi-tsunoda-1984-noncomplete-nonconnected, moh-{1975,1980,1982,1983}, mueller-1995-primitive-monodromy,
nagata-1959-purity, neumann-1981-plumbing-calculus, nollet-taylor-xavier-2007-birationality-etale-surgery,
nori-1983, oka-1983-boundary, oka-sakamoto-1978-product-theorem, orevkov-{1986-degree-2-3,
1988-fundamental-group-retracted-reduction,1990-example-ramanujam,2017-remark-tono}, palka-2012-cuspidal-curves,
ramanujam-1971, razar-1979, tono-{2009,2012,2014}.

**File-integrity flag already on record**: `literature/fujita-1982-noncomplete.pdf` is actually Kaneko
1985 (PDE existence theory) -- confirmed on pages 1 and 27 via `helpy_pdf` image mode
(`research/coord-20260922/literature-t3/audit.md` §"Fujita 1982"). A *different*, correctly labeled
Fujita 1982 text was located and QUOTED-CHECKED (Cor. 2.5, p.513) in the follow-up audit
(`research/coord-20260922/literature-t3/audit-2.md` §2) -- so the genuine Fujita 1982 statement is
now checked, but the file at `literature/fujita-1982-noncomplete.pdf` itself remains mislabeled and
should be replaced with the real Fujita text.

**PDFs present locally, relevant to the open cells, but never quote-checked (title/abstract or
bibliographic record only, primary text not read in this repo)**, based on the audits read above and
a filename cross-check against `docs/literature.md`/`docs/literature-statements.yaml`:
- `koras-palka-2014-complex-planar-curves.pdf`, `koras-palka-2017-coolidge-nagata.pdf` -- Coolidge-Nagata,
  relevant to R6(c)/row-8c non-ordinary members (top find above).
- `orevkov-1986-degree-2-3.pdf`, `orevkov-1988-fundamental-group-retracted-reduction.pdf`,
  `orevkov-2017-remark-tono.pdf` -- degree-of-cover / T3 chain, relevant to R6(b)/T3.
- `palka-2012-cuspidal-curves.pdf` -- cited abstractly (Palka 2012, >=5 singular points bound) in
  the polynomial-curves audit; relevant to R6(c).
- `tono-2009.pdf`, `tono-2012.pdf`, `tono-2014.pdf` -- self-intersection bounds, relevant to R6(c)
  (top find above).
- `dolgachev-libgober-1981.pdf` -- pi_1 of complements, relevant to R7 sole-active/(H3).
- `oka-sakamoto-1978-product-theorem.pdf` -- the very product theorem attack 1 invokes by name
  ("Oka-Sakamoto at the limit"), grep shows 0 hits in `docs/literature.md`/`literature-statements.yaml`,
  i.e. cited informally in coverage-refresh but not itself imported with a quote.
- `neumann-1981-plumbing-calculus.pdf` -- per git log ("Neumann 1981 filed but incomplete, 10 of 46
  pages"), only partially read; relevant to R6 cable-end plumbing.
- `mueller-1995-primitive-monodromy.pdf` -- now QC (top find above) but still absent from
  `docs/literature.md` itself (only in the literature-t3 audit); not yet imported into the canonical
  file per `docs/repo-atlas.md:249` [MISSING] tag.
- `gordon-luecke-1987-integral-reducible.pdf` -- a QC file exists for the 1989 companion
  (`literature-t3/gordon-luecke-1989-qc.md`); the 1987 paper itself has no matching QC note found.
- `donaldson-1983-gauge-four-manifolds.pdf` -- per git log, "filed (route retired)"; historical,
  not a current-cell hit but explains why it should not be re-tried on R5/R6.

## Non-claims

This is a read-only literature/tooling inventory. No cell status changed, no proof was written or
verified, nothing here promotes any graph node. Several "top find" rows point at abstract-only or
title-only records (Orevkov-Zaidenberg, Flenner-Zaidenberg, Tono, Koras-Palka MMP argument itself)
that need an actual primary-text read before any hypothesis-matching claim can be trusted.
